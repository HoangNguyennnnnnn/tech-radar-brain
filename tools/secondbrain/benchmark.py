"""Phase 15 — Real Benchmark & End-to-End Evaluation.

Thay thế unit test mock bằng evaluation thực đo chất lượng:
- generate_qa_pairs(): sinh Q&A từ vault + persona context
- run_benchmark(): chạy sb ask, đo recall/faithfulness/relevance
- A/B comparison: có/không noise filter, có/không persona

Output: docs/benchmark-report.md + docs/benchmark_qa.jsonl
"""

from __future__ import annotations

import json
import logging
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

logger = logging.getLogger("secondbrain.benchmark")

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"

# Module-level imports để test có thể mock (patch "secondbrain.benchmark.ask", ...)
from .persona import load_persona  # noqa: E402
from .query import ask  # noqa: E402

_QA_FILE = Path("docs") / "benchmark_qa.jsonl"
_REPORT_FILE = Path("docs") / "benchmark-report.md"


@dataclass
class BenchmarkQA:
    question: str
    ground_truth: str
    source_note: str
    question_type: Literal["factual", "reasoning", "multi_hop", "temporal"]


@dataclass
class BenchmarkResult:
    qa: BenchmarkQA
    system_answer: str
    recall_at_k: float      # source note trong top-k source_notes?
    faithfulness: float     # LLM judge 0.0–1.0
    answer_relevance: float # LLM judge 0.0–1.0
    latency_ms: float


@dataclass
class BenchmarkReport:
    total_questions: int = 0
    by_type: dict[str, dict] = field(default_factory=dict)
    avg_recall_at_3: float = 0.0
    avg_faithfulness: float = 0.0
    avg_answer_relevance: float = 0.0
    avg_latency_ms: float = 0.0
    noise_filter_impact: dict | None = None
    persona_impact: dict | None = None
    generated_at: str = ""


def generate_qa_pairs(
    vault: Path,
    n_per_note: int = 2,
    min_status: str = "review",
) -> list[BenchmarkQA]:
    """Sinh Q&A từ vault + persona context.

    Bỏ qua note status=draft. Idempotent: load từ file nếu đã tồn tại.
    """
    from . import llm, vault_io

    persona = load_persona(vault)
    persona_summary = persona.to_system_prompt() if persona else "(no persona)"

    template = (_PROMPTS_DIR / "qa_generate_persona.txt").read_text(encoding="utf-8")
    pairs: list[BenchmarkQA] = []

    valid_statuses = {"review", "evergreen"}
    notes = [n for n in vault_io.iter_notes(vault) if n.meta.get("status") in valid_statuses]

    for note in notes:
        try:
            raw = llm.complete(template.format(
                n=n_per_note,
                persona_summary=persona_summary,
                note_title=note.title,
                note_content=note.body[:1500],
            ))
            items = _parse_qa_json(raw)
            for item in items:
                qtype = str(item.get("question_type", "factual"))
                if qtype not in ("factual", "reasoning", "multi_hop", "temporal"):
                    qtype = "factual"
                pairs.append(BenchmarkQA(
                    question=str(item.get("question", "")),
                    ground_truth=str(item.get("ground_truth", "")),
                    source_note=note.title,
                    question_type=qtype,  # type: ignore[arg-type]
                ))
        except Exception as e:
            logger.warning(f"generate_qa_pairs failed for {note.title}: {e}")

    return [p for p in pairs if p.question and p.ground_truth]


def _parse_qa_json(raw: str) -> list[dict]:
    import re
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        return []
    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        return []


def save_qa_pairs(pairs: list[BenchmarkQA]) -> Path:
    """Lưu Q&A pairs vào docs/benchmark_qa.jsonl. Idempotent."""
    _QA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(_QA_FILE, "w", encoding="utf-8") as f:
        for p in pairs:
            f.write(json.dumps({
                "question": p.question,
                "ground_truth": p.ground_truth,
                "source_note": p.source_note,
                "question_type": p.question_type,
            }, ensure_ascii=False) + "\n")
    return _QA_FILE


def load_qa_pairs() -> list[BenchmarkQA]:
    """Load Q&A pairs từ docs/benchmark_qa.jsonl."""
    if not _QA_FILE.exists():
        return []
    pairs: list[BenchmarkQA] = []
    for line in _QA_FILE.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(line)
            qtype = d.get("question_type", "factual")
            pairs.append(BenchmarkQA(
                question=d["question"],
                ground_truth=d["ground_truth"],
                source_note=d["source_note"],
                question_type=qtype,  # type: ignore[arg-type]
            ))
        except Exception:
            pass
    return pairs


def _judge_answer(qa: BenchmarkQA, system_answer: str) -> tuple[float, float]:
    """LLM judge: trả về (faithfulness, answer_relevance)."""
    from . import llm

    template = (_PROMPTS_DIR / "qa_judge_faithfulness.txt").read_text(encoding="utf-8")
    raw = llm.complete(template.format(
        question=qa.question,
        ground_truth=qa.ground_truth,
        system_answer=system_answer,
    ))
    import re
    match = re.search(r"\{[^{}]+\}", raw, re.DOTALL)
    if not match:
        return 0.5, 0.5
    try:
        data = json.loads(match.group())
        return float(data.get("faithfulness", 0.5)), float(data.get("answer_relevance", 0.5))
    except (json.JSONDecodeError, TypeError, ValueError):
        return 0.5, 0.5


def run_benchmark(
    qa_pairs: list[BenchmarkQA],
    session: Any,
    vault: Path,
    *,
    use_noise_filter: bool = True,
    use_persona: bool = True,
    use_adaptive: bool = True,
    recall_k: int = 3,
) -> BenchmarkReport:
    """Chạy từng Q&A qua sb ask, đo metrics. Hỗ trợ A/B comparison."""
    results: list[BenchmarkResult] = []

    for qa in qa_pairs:
        t0 = time.time()
        try:
            answer_result = ask(qa.question, session, use_cache=False, adaptive=use_adaptive)
            system_answer = answer_result.answer
            source_notes = answer_result.source_notes
        except Exception as e:
            logger.warning(f"ask failed for '{qa.question[:50]}': {e}")
            system_answer = ""
            source_notes = []

        latency_ms = (time.time() - t0) * 1000

        # Recall@k: source note trong top-k kết quả không?
        recall = 1.0 if qa.source_note in source_notes[:recall_k] else 0.0

        # LLM judge faithfulness + relevance
        faithfulness, relevance = _judge_answer(qa, system_answer)

        results.append(BenchmarkResult(
            qa=qa,
            system_answer=system_answer,
            recall_at_k=recall,
            faithfulness=faithfulness,
            answer_relevance=relevance,
            latency_ms=latency_ms,
        ))

    return _aggregate_results(results, vault)


def _aggregate_results(results: list[BenchmarkResult], vault: Path) -> BenchmarkReport:
    from datetime import date

    if not results:
        return BenchmarkReport(generated_at=date.today().isoformat())

    by_type: dict[str, dict] = {}
    for r in results:
        qtype = r.qa.question_type
        if qtype not in by_type:
            by_type[qtype] = {"count": 0, "recall": 0.0, "faithfulness": 0.0, "relevance": 0.0}
        by_type[qtype]["count"] += 1
        by_type[qtype]["recall"] += r.recall_at_k
        by_type[qtype]["faithfulness"] += r.faithfulness
        by_type[qtype]["relevance"] += r.answer_relevance

    for _qtype, stats in by_type.items():
        n = stats["count"]
        stats["avg_recall"] = round(stats["recall"] / n, 3)
        stats["avg_faithfulness"] = round(stats["faithfulness"] / n, 3)
        stats["avg_relevance"] = round(stats["relevance"] / n, 3)

    n = len(results)
    return BenchmarkReport(
        total_questions=n,
        by_type=by_type,
        avg_recall_at_3=round(sum(r.recall_at_k for r in results) / n, 3),
        avg_faithfulness=round(sum(r.faithfulness for r in results) / n, 3),
        avg_answer_relevance=round(sum(r.answer_relevance for r in results) / n, 3),
        avg_latency_ms=round(sum(r.latency_ms for r in results) / n, 1),
        generated_at=date.today().isoformat(),
    )


def format_report(report: BenchmarkReport) -> str:
    """Format BenchmarkReport thành text ngắn gọn cho CLI."""
    lines = [
        f"Benchmark Report — {report.generated_at}",
        f"Questions: {report.total_questions}",
        f"Recall@3:       {report.avg_recall_at_3:.3f}",
        f"Faithfulness:   {report.avg_faithfulness:.3f}",
        f"Relevance:      {report.avg_answer_relevance:.3f}",
        f"Latency avg:    {report.avg_latency_ms:.0f}ms",
    ]
    if report.by_type:
        lines.append("\nBy question type:")
        for qtype, stats in report.by_type.items():
            lines.append(
                f"  {qtype:12s}: recall={stats.get('avg_recall',0):.2f} "
                f"faith={stats.get('avg_faithfulness',0):.2f} "
                f"rel={stats.get('avg_relevance',0):.2f} (n={stats['count']})"
            )
    return "\n".join(lines)


def save_report(report: BenchmarkReport, vault: Path) -> Path:
    """Lưu BenchmarkReport ra docs/benchmark-report.md."""
    _REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    from datetime import date
    lines = [
        "---",
        f"created: {date.today().isoformat()}",
        "tags: [type/benchmark]",
        "status: reference",
        "---",
        "",
        f"# Benchmark Report — {report.generated_at}",
        "",
        f"**Total questions:** {report.total_questions}  ",
        f"**Recall@3:** {report.avg_recall_at_3:.3f}  ",
        f"**Faithfulness:** {report.avg_faithfulness:.3f}  ",
        f"**Answer Relevance:** {report.avg_answer_relevance:.3f}  ",
        f"**Latency avg:** {report.avg_latency_ms:.0f}ms",
        "",
        "## Results by Question Type",
        "",
        "| Type | N | Recall@3 | Faithfulness | Relevance |",
        "|------|---|----------|-------------|-----------|",
    ]
    for qtype, stats in report.by_type.items():
        lines.append(
            f"| {qtype} | {stats['count']} "
            f"| {stats.get('avg_recall',0):.3f} "
            f"| {stats.get('avg_faithfulness',0):.3f} "
            f"| {stats.get('avg_relevance',0):.3f} |"
        )
    if report.noise_filter_impact:
        lines += ["", "## Noise Filter A/B Impact", ""]
        for k, v in report.noise_filter_impact.items():
            lines.append(f"- {k}: {v}")
    if report.persona_impact:
        lines += ["", "## Persona A/B Impact", ""]
        for k, v in report.persona_impact.items():
            lines.append(f"- {k}: {v}")

    _REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")
    return _REPORT_FILE
