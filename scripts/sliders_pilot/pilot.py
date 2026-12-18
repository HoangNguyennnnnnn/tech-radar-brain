#!/usr/bin/env python3
"""Thử SLIDERS (Stanford, NeurIPS 2026) trên radar-vault, rồi mở rộng nếu đạt.

SLIDERS đọc từng đoạn tài liệu → chép vào bảng (mỗi ô kèm câu gốc) → agent dọn bảng
(gộp trùng, chọn giá trị mâu thuẫn) → trả lời bằng SQL. Script này so nó với 2 cách
quen thuộc trên CÙNG model, CÙNG 83 paper, CÙNG đáp án (gold.json):
  · Đọc hết  — nhét cả 83 tóm tắt vào 1 prompt (chỉ làm được khi kho nhỏ)
  · RAG      — BM25 lấy 12 paper liên quan nhất rồi hỏi (cách mở rộng được)

Chạy qua run.sh (venv riêng .venv-sliders, không đụng venv chính):
  bash scripts/sliders_pilot/run.sh check              # kiểm model trước (1 phút)
  bash scripts/sliders_pilot/run.sh pilot              # chạy thử 83 paper + chấm điểm
  bash scripts/sliders_pilot/run.sh score              # chấm lại từ kết quả đã lưu
  bash scripts/sliders_pilot/run.sh full --limit 500   # in ước tính; thêm --yes để chạy thật

Model: mặc định dùng ĐÚNG Gemini của vault — GEMINI_API_KEY + SB_LLM_MODEL trong .env (hoặc Secret
GEMINI_API_KEY khi chạy bằng workflow sliders-pilot trên GitHub). Việc gọi nhiều (lọc/trích từng
đoạn) đi model rẻ SLIDERS_MODEL_MINI (mặc định gemini-3.5-flash-lite). Tuỳ chọn:
  SLIDERS_MODEL / SLIDERS_MODEL_MINI   đổi model · SLIDERS_RPM=30 trần lời gọi/phút (gói free)
  SLIDERS_PROVIDER=openai + OPENAI_BASE_URL + OPENAI_API_KEY   endpoint OpenAI-compatible khác
  (Ollama: http://localhost:11434/v1) · SLIDERS_MAX_TOKENS=8192
Khoá chỉ gõ vào .env hoặc Secret — KHÔNG dán vào chat.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import os
import re
import shutil
import sys
import time
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

KIT = Path(__file__).resolve().parent
ROOT = KIT.parents[1]
VAULT = ROOT / "radar-vault"
OUT = KIT / "out"
GOLD = KIT / "gold.json"
ID_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
DESC = (
    "A collection of recent arXiv paper abstracts (2026) on applied AI and machine learning, many "
    "from industry. Each section is one paper: its title, arXiv ID, date and abstract."
)
FULL_QUESTION = (
    "For every paper, record its arXiv ID, title, application domain, whether its own system was "
    "deployed in a real production environment or used with real users (and the organization if "
    "stated), the main "
    "reported improvement with numbers, whether code, data or model weights are released, and any "
    "open-weight models used. Which papers report a real deployment, and what did each one improve?"
)
STOP = set(
    "a an and any are as at be by do does each every for from has have how in is it its list "
    "many of on or other our such than that the their them these they this to use used using was "
    "were what which with id ids arxiv paper papers report reports answer number single".split()
)


# ── môi trường ───────────────────────────────────────────────────────────────


def load_env(path: Path = ROOT / ".env") -> None:
    """Đọc KEY=VALUE từ .env (không ghi đè biến đã có). LiteLLM hay dùng OPENAI_API_BASE."""
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("'\""))
    if not os.environ.get("OPENAI_BASE_URL") and os.environ.get("OPENAI_API_BASE"):
        os.environ["OPENAI_BASE_URL"] = os.environ["OPENAI_API_BASE"]


GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta/openai"


def _bare(name: str) -> str:
    """'gemini/gemini-3.6-flash' (kiểu litellm của vault) hay 'models/x' → tên trần cho endpoint."""
    return (name or "").strip().split("/")[-1]


def provider() -> str:
    p = os.environ.get("SLIDERS_PROVIDER", "").strip().lower()
    if p:
        return p
    has_gemini = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    return "gemini" if has_gemini else "openai"


def creds() -> tuple[str, str, str, str]:
    """(base_url, key, model, model_mini). Mặc định Gemini của vault; key không bao giờ được in."""
    if provider() == "gemini":
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY", "")
        if not key:
            sys.exit("Thiếu GEMINI_API_KEY trong .env (tự gõ vào file, không dán vào chat).")
        model = _bare(os.environ.get("SLIDERS_MODEL") or os.environ.get("SB_LLM_MODEL")
                      or "gemini-3.6-flash")
        mini = _bare(os.environ.get("SLIDERS_MODEL_MINI") or "gemini-3.5-flash-lite")
        return GEMINI_BASE, key, model, mini
    base = os.environ.get("OPENAI_BASE_URL", "").rstrip("/")
    key = os.environ.get("OPENAI_API_KEY", "")
    model = os.environ.get("SLIDERS_MODEL", "")
    mini = os.environ.get("SLIDERS_MODEL_MINI", "") or model
    missing = [n for n, v in (("OPENAI_BASE_URL", base), ("OPENAI_API_KEY", key)) if not v]
    if missing:
        sys.exit(f"Thiếu {', '.join(missing)} trong .env (tự gõ vào file, không dán vào chat).")
    return base, key, model, mini


# ── đọc paper từ radar-vault ─────────────────────────────────────────────────


def clean_abstract(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    m = re.search(r"\s(?:Comments:|Subjects:|Cite as:|Submission history)", text)
    if m and m.start() > 200:
        text = text[: m.start()].strip()
    return text[:4000]


def load_papers(vault: Path = VAULT) -> list[dict]:
    """Mọi note thô arXiv trong 00_Inbox (source: arxiv.org/abs/ID + 'Abstract:').

    Mỗi ID giữ 1 bản có tóm tắt dài nhất."""
    best: dict[str, dict] = {}
    for p in sorted((vault / "00_Inbox").glob("*.md")):
        t = p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^source:\s*https?://arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})", t, re.M)
        ab = re.search(r"Abstract:\s*(.+)", t, re.S)
        if not m or not ab:
            continue
        title = re.search(r"^#\s+(.+)$", t, re.M)
        rec = {
            "arxiv": m.group(1),
            "title": title.group(1).strip() if title else m.group(1),
            "date": p.name[:10],
            "abstract": clean_abstract(ab.group(1)),
        }
        if len(rec["abstract"]) > len(best.get(rec["arxiv"], {}).get("abstract", "")):
            best[rec["arxiv"]] = rec
    return sorted(best.values(), key=lambda r: (r["date"], r["arxiv"]))


def paper_block(p: dict) -> str:
    return f"## {p['title']}\narXiv ID: {p['arxiv']}\nDate: {p['date']}\n\n{p['abstract']}\n"


def export_packs(papers: list[dict], out_dir: Path, pack: int = 10) -> list[Path]:
    """Gom `pack` paper/file (như khi chạy cả kho) để SLIDERS đọc ít đoạn hơn."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    files = []
    for k in range(0, len(papers), pack):
        f = out_dir / f"pack_{k // pack:04d}.md"
        body = "\n".join(paper_block(p) for p in papers[k : k + pack])
        f.write_text(f"# arXiv papers, pack {k // pack:04d}\n\n{body}", encoding="utf-8")
        files.append(f)
    return files


def load_gold(papers_all: list[dict]) -> tuple[dict, list[dict]]:
    gold = json.loads(GOLD.read_text(encoding="utf-8"))
    have = {p["arxiv"]: p for p in papers_all}
    want = [g["arxiv"] for g in gold["papers"]]
    missing = [a for a in want if a not in have]
    if missing:
        print(
            f"⚠ {len(missing)} paper của bộ thử không còn trong vault, "
            f"chấm trên phần còn lại: {missing[:5]}…"
        )
    return gold, [have[a] for a in want if a in have]


# ── chấm điểm (không cần thư viện ngoài) ─────────────────────────────────────


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def found_ids(answer: str, papers: list[dict]) -> set[str]:
    """Paper được nêu trong câu trả lời: theo arXiv ID, hoặc theo tiêu đề/tên ngắn trước dấu ':'."""
    valid = {p["arxiv"] for p in papers}
    ids = {m for m in ID_RE.findall(answer or "")} & valid
    na = f" {_norm(answer or '')} "
    for p in papers:
        t = _norm(p["title"])
        raw_short = p["title"].split(":")[0].strip() if ":" in p["title"] else ""
        short = _norm(raw_short)
        if len(t) >= 20 and f" {t} " in na:
            ids.add(p["arxiv"])
        elif short and 4 <= len(short) <= 40 and len(short.split()) <= 4:
            if len(short.split()) > 1:
                hit = f" {short} " in na
            else:  # tên 1 từ (TRACE, Loom…) khớp đúng hoa/thường: "trace-backed" ≠ TRACE
                hit = (
                    re.search(rf"(?<![\w-]){re.escape(raw_short)}(?![\w-])", answer or "")
                    is not None
                )
            if hit:
                ids.add(p["arxiv"])
    return ids


def first_count(answer: str) -> int | None:
    text = ID_RE.sub(" ", answer or "")
    m = re.search(r"(?<![\d.,])(\d{1,4})(?![\d.,]*\d)", text)
    return int(m.group(1)) if m else None


def score_answer(q: dict, answer: str, papers: list[dict]) -> dict:
    if q["type"] == "count":
        n = first_count(answer)
        return {"count": n, "ok": n in q["accept"], "f1": 1.0 if n in q["accept"] else 0.0}
    valid = {p["arxiv"] for p in papers}
    req, opt = set(q["required"]) & valid, set(q.get("optional", [])) & valid
    pred = found_ids(answer, papers)
    tp = len(pred & req)
    judged = pred - opt
    prec = tp / len(judged) if judged else 0.0
    rec = tp / len(req) if req else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {
        "p": round(prec, 3),
        "r": round(rec, 3),
        "f1": round(f1, 3),
        "n_pred": len(pred),
        "missed": sorted(req - pred),
        "wrong": sorted(judged - req),
    }


def report(res: dict, papers: list[dict], gold: dict) -> str:
    systems = [s for s in ("sliders", "full_context", "rag") if s in res["answers"]]
    names = {"sliders": "SLIDERS", "full_context": "Đọc hết", "rag": "RAG (BM25 top-12)"}
    lines = [
        f"# Thử SLIDERS trên radar-vault — {res.get('model', '?')} — {len(papers)} paper",
        "",
        "| Câu hỏi | " + " | ".join(names[s] for s in systems) + " |",
        "|---|" + "---|" * len(systems),
    ]
    means = {s: [] for s in systems}
    asked = set(res.get("questions") or [q["id"] for q in gold["questions"]])
    for q in [q for q in gold["questions"] if q["id"] in asked]:
        cells = []
        for s in systems:
            sc = score_answer(q, res["answers"][s].get(q["id"], ""), papers)
            if q["type"] == "list":
                means[s].append(sc["f1"])
            cells.append(
                f"đếm {sc['count']} ({'đúng' if sc['ok'] else 'sai'})"
                if q["type"] == "count"
                else f"F1 {sc['f1']:.2f} (P {sc['p']:.2f} / R {sc['r']:.2f})"
            )
        lines.append(f"| {q['id']} | " + " | ".join(cells) + " |")
    avg = {s: sum(v) / len(v) for s, v in means.items() if v}
    lines.append(
        "| **F1 TB (câu danh sách)** | " + " | ".join(f"**{avg[s]:.2f}**" for s in systems) + " |"
    )
    t = res.get("seconds", {})
    lines += [
        "",
        "Thời gian (giây): " + " · ".join(f"{names[s]} {t.get(s, 0):.0f}" for s in systems),
    ]
    if {"sliders", "rag", "full_context"} <= set(avg):
        ok = avg["sliders"] - avg["rag"] >= 0.15 and avg["sliders"] >= avg["full_context"] - 0.05
        lines += [
            "",
            f"Quyết định: {'ĐẠT → mở rộng' if ok else 'KHÔNG ĐẠT → chưa mở rộng'} "
            f"(cần SLIDERS hơn RAG ≥ 0,15 và không kém Đọc hết quá 0,05; "
            f"hiện {avg['sliders'] - avg['rag']:+.2f} so với RAG, "
            f"{avg['sliders'] - avg['full_context']:+.2f} so với Đọc hết)",
        ]
    return "\n".join(lines)


# ── LLM ──────────────────────────────────────────────────────────────────────


def list_models(base: str, key: str) -> list[str]:
    req = urllib.request.Request(f"{base}/models", headers={"Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return sorted(_bare(m.get("id", "")) for m in json.load(r).get("data", []))


def patch_rate_limit(rpm: float) -> None:
    """Một bộ hãm CHUNG cho mọi client của SLIDERS (bản gốc: 40 lời gọi/giây cho MỖI client)."""
    if rpm <= 0:
        return
    import sliders.llm.llm as sl
    from langchain_core.rate_limiters import InMemoryRateLimiter

    shared = InMemoryRateLimiter(requests_per_second=rpm / 60, check_every_n_seconds=0.05,
                                 max_bucket_size=1)
    sl._build_rate_limiter = lambda slow_rate_limiter=False: shared


def patch_structured_output(method: str) -> None:
    """SLIDERS gọi with_structured_output(Model) không nêu method; ép method đã kiểm chạy được."""
    if not method or method == "json_schema":
        return
    import langchain_openai.chat_models.base as lcb

    for cls in (lcb.BaseChatOpenAI, lcb.ChatOpenAI):
        orig = cls.__dict__.get("with_structured_output")
        if orig is None or getattr(orig, "_sb_patched", False):
            continue

        def wso(self, schema=None, *, _orig=orig, **kw):
            kw.setdefault("method", method)
            return _orig(self, schema, **kw)

        wso._sb_patched = True
        cls.with_structured_output = wso


def chat(messages: list[dict], max_tokens: int = 4096) -> str:
    from openai import OpenAI

    base, key, model, _ = creds()
    cli = OpenAI(base_url=base, api_key=key, timeout=900)
    r = cli.chat.completions.create(
        model=model, messages=messages, temperature=0, max_tokens=max_tokens
    )
    return r.choices[0].message.content or ""


def cmd_check(args) -> int:
    base, key, model, mini = creds()
    print(f"Nhà cung cấp: {provider()} · model chính {model or '?'} · model rẻ {mini or '?'}")
    try:
        models = list_models(base, key)
        print(f"✓ Endpoint trả lời — {len(models)} model")
    except Exception as e:  # noqa: BLE001
        models = []
        print(f"⚠ Không lấy được danh sách model ({str(e)[:160]}) — vẫn thử gọi trực tiếp.")
    if not model:
        print("→ Đặt SLIDERS_MODEL=<tên model> trong .env rồi chạy lại `check`.")
        print("  Có: " + ", ".join(models[:30]))
        return 2
    for m in {model, mini}:
        if models and m not in models:
            print(f"⚠ {m} không có trong danh sách của endpoint. Có: {', '.join(models[:30])}")
    from langchain_openai import ChatOpenAI
    from pydantic import BaseModel

    class Probe(BaseModel):
        city: str
        count: int

    class Field(BaseModel):  # lồng nhau như schema bảng của SLIDERS ($defs/$ref)
        name: str
        data_type: str

    class Table(BaseModel):
        name: str
        fields: list[Field]

    class Tables(BaseModel):
        tables: list[Table]

    def probe(m: str, method: str) -> tuple[bool, str]:
        llm = ChatOpenAI(model=m, base_url=base, api_key=key, temperature=0, max_tokens=1024,
                         timeout=180)
        try:
            a = llm.with_structured_output(Probe, method=method).invoke(
                "Return the city Sapporo and the count 3 as JSON with keys city and count.")
            b = llm.with_structured_output(Tables, method=method).invoke(
                "Return JSON describing one table named Paper with two fields: "
                "arxiv_id (data_type str) and deployed (data_type bool).")
            ok = (isinstance(a, Probe) and a.count == 3 and isinstance(b, Tables)
                  and len(b.tables) >= 1 and len(b.tables[0].fields) >= 2)
            return ok, "" if ok else "trả lời sai nội dung"
        except Exception as e:  # noqa: BLE001
            return False, str(e).splitlines()[0][:160]

    chosen = ""
    for method in ("json_schema", "function_calling", "json_mode"):
        t0 = time.time()
        res = {m: probe(m, method) for m in dict.fromkeys([model, mini])}
        ok = all(r[0] for r in res.values())
        msg = "; ".join(f"{m}: {r[1]}" for m, r in res.items() if not r[0])
        print(f"  {'✓' if ok else '✗'} structured output kiểu {method} "
              f"({time.time() - t0:.1f}s) {msg}")
        if ok:
            chosen = method
            break
    if not chosen:
        print("✗ Model không trả được JSON theo schema — SLIDERS sẽ không chạy được với model này.")
        return 2
    OUT.mkdir(exist_ok=True)
    (OUT / "llm_check.json").write_text(
        json.dumps({"model": model, "mini": mini, "so_method": chosen}), encoding="utf-8")
    print(f"✓ Sẵn sàng: SLIDERS dùng {model} (+ {mini} cho việc gọi nhiều), "
          f"structured output kiểu {chosen}. Chạy tiếp: run.sh pilot --questions q1,q3,q5")
    return 0


# ── SLIDERS ──────────────────────────────────────────────────────────────────


def sliders_config(model: str, mini: str, out_dir: Path) -> dict:
    import sliders.run as sliders_run  # `sliders` là namespace package: không có __file__
    import yaml

    cfg = yaml.safe_load(
        (Path(sliders_run.__file__).parent / "default_config.yaml").read_text(encoding="utf-8")
    )
    cap = int(os.environ.get("SLIDERS_MAX_TOKENS", "8192"))

    def walk(o):
        if isinstance(o, dict):
            if "model" in o:  # mỗi cấu hình model: thử lại lâu hơn khi bị giới hạn tốc độ (429)
                o.setdefault("max_retries", 8)
            for k, v in list(o.items()):
                if isinstance(v, str) and v.startswith("gpt-"):
                    o[k] = mini if "mini" in v else model
                elif k == "max_tokens" and isinstance(v, int):
                    o[k] = min(v, cap)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(cfg)
    conc = os.environ.get("SLIDERS_CONCURRENCY") or ("4" if provider() == "gemini" else "")
    ext = cfg.get("system_config", {}).get("extract_schema")
    if conc and isinstance(ext, dict):
        ext["max_concurrent_calls"] = int(conc)
    (out_dir / "sliders_config.yaml").write_text(
        yaml.safe_dump(cfg, allow_unicode=True), encoding="utf-8"
    )
    return cfg


def run_sliders(
    docs_dir: Path, questions: list[str], out_dir: Path, debug: bool = False, verbose: bool = False
) -> list[str]:
    """Như sliders.run.run_sliders, nhưng nhiều câu hỏi/1 lần nạp tài liệu, mô tả đúng kho paper."""
    base, key, model, mini = creds()
    if not model:
        sys.exit("Thiếu SLIDERS_MODEL trong .env — chạy `run.sh check` để xem tên model.")
    out_dir.mkdir(parents=True, exist_ok=True)
    os.environ["SLIDERS_LLM_PROVIDER"] = "openai"
    os.environ.setdefault("SLIDERS_RESULTS", str(out_dir))
    os.environ.setdefault("SLIDERS_LOGS_DIR", str(out_dir / "logs"))
    chk = OUT / "llm_check.json"
    patch_structured_output(
        os.environ.get("SLIDERS_SO_METHOD")
        or (json.loads(chk.read_text())["so_method"] if chk.is_file() else "")
    )
    patch_rate_limit(float(os.environ.get("SLIDERS_RPM") or (30 if provider() == "gemini" else 0)))
    from sliders.llm.llm import set_llm_credentials

    set_llm_credentials(openai_api_key=key, openai_base_url=base)
    if not verbose:
        from sliders.log_utils import suppress_console_logging

        suppress_console_logging()
    from sliders.experiments.wiki_celeb import WikiCeleb
    from sliders.system import SlidersAgent

    class PaperCorpus(WikiCeleb):  # WikiCeleb = bộ chạy chung của CLI SLIDERS, chỉ đổi mô tả kho
        @property
        def description(self) -> str:
            return DESC

    cfg = sliders_config(model, mini, out_dir)
    qfile = out_dir / "questions.txt"
    qfile.write_text("\n".join(q.replace("\n", " ") for q in questions) + "\n", encoding="utf-8")
    cfg["experiment_config"].update(
        questions_path=str(qfile), files_dir=str(docs_dir), num_questions=None
    )
    cfg["system_config"]["output_folder"] = str(out_dir)
    if debug:
        cfg["system_config"].setdefault("merge_tables", {}).setdefault("reconciliation", {})[
            "debug_mode"
        ] = True

    async def go():
        exp = PaperCorpus(cfg["experiment_config"])
        return await exp.run(SlidersAgent(cfg["system_config"]), sample_size=None, random_state=42)

    results = asyncio.run(go())
    (out_dir / "sliders_results.json").write_text(
        json.dumps(results, default=str, indent=1), encoding="utf-8"
    )
    by_q = {r.get("question", ""): r for r in results.get("results", [])}
    return [
        (
            by_q.get(q, {}).get("predicted_answer")
            or f"[Error] {by_q.get(q, {}).get('error', 'không có kết quả')}"
        )
        for q in questions
    ]


# ── baseline ─────────────────────────────────────────────────────────────────

SYSTEM = (
    "You are given abstracts of research papers. Answer the question using only these abstracts. "
    "Cite every paper you mention by its arXiv ID."
)


def bm25_top(papers: list[dict], query: str, k: int = 12) -> list[dict]:
    tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())  # noqa: E731
    docs = [tok(p["title"] + " " + p["abstract"]) for p in papers]
    n, avg = len(docs), sum(map(len, docs)) / max(len(docs), 1)
    df = Counter(w for d in docs for w in set(d))
    q = [w for w in tok(query) if w not in STOP]
    scores = []
    for i, d in enumerate(docs):
        tf, s = Counter(d), 0.0
        for w in q:
            if w in tf:
                idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf[w] * 2.2 / (tf[w] + 1.2 * (0.25 + 0.75 * len(d) / avg))
        scores.append((s, i))
    return [papers[i] for s, i in sorted(scores, reverse=True)[:k]]


def ask_with(papers: list[dict], question: str) -> str:
    body = "\n".join(paper_block(p) for p in papers)
    return chat(
        [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"{body}\n\nQuestion: {question}"},
        ]
    )


def safe(fn, *a) -> str:
    try:
        return fn(*a)
    except Exception as e:  # noqa: BLE001
        return f"[Error] {str(e)[:300]}"


# ── lệnh ─────────────────────────────────────────────────────────────────────


def cmd_pilot(args) -> int:
    _, _, model, mini = creds()  # dừng sớm nếu thiếu khoá, trước khi tốn lời gọi nào
    gold, papers = load_gold(load_papers())
    run_dir = OUT / "pilot"
    docs = export_packs(papers, run_dir / "docs", pack=args.pack)
    qs = gold["questions"]
    if args.questions:
        keep = {x.strip() for x in args.questions.split(",")}
        qs = [q for q in qs if q["id"] in keep or q["id"].split("_")[0] in keep]
    print(
        f"Bộ thử: {len(papers)} paper → {len(docs)} file, {len(qs)} câu hỏi, "
        f"model {model} (+ {mini} cho việc gọi nhiều trong SLIDERS)"
    )
    saved = run_dir.parent / "pilot_results.json"  # ngoài thư mục bị xoá khi xuất lại
    res = {"model": f"{model} + {mini}", "questions": [q["id"] for q in qs],
           "answers": {}, "seconds": {}}
    old = json.loads(saved.read_text(encoding="utf-8")) if saved.is_file() else {}
    if args.skip_baselines and old.get("questions", res["questions"]) == res["questions"]:
        res["answers"] = {k: v for k, v in old["answers"].items() if k != "sliders"}
        res["seconds"] = {k: v for k, v in old["seconds"].items() if k != "sliders"}
    for name, fn in (
        ("full_context", lambda q: ask_with(papers, q)),
        ("rag", lambda q: ask_with(bm25_top(papers, q), q)),
    ):
        if name in res["answers"]:
            continue
        t0 = time.time()
        res["answers"][name] = {q["id"]: safe(fn, q["text"]) for q in qs}
        res["seconds"][name] = time.time() - t0
        print(f"  ✓ {name}: {res['seconds'][name]:.0f}s")
        saved.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    t0 = time.time()
    try:
        ans = run_sliders(
            run_dir / "docs", [q["text"] for q in qs], run_dir / "sliders", verbose=args.verbose
        )
    except Exception as e:  # noqa: BLE001
        ans = [f"[Error] {str(e)[:300]}"] * len(qs)
    res["answers"]["sliders"] = {q["id"]: a for q, a in zip(qs, ans, strict=True)}
    res["seconds"]["sliders"] = time.time() - t0
    saved.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    rep = report(res, papers, gold)
    (OUT / "pilot_report.md").write_text(rep, encoding="utf-8")
    print("\n" + rep + f"\n\nĐã lưu: {OUT / 'pilot_report.md'} · câu trả lời đầy đủ: {saved}")
    return 0


def cmd_score(args) -> int:
    gold, papers = load_gold(load_papers())
    saved = OUT / "pilot_results.json"
    if not saved.is_file():
        print("Chưa có kết quả — chạy `run.sh pilot` trước.")
        return 1
    res = json.loads(saved.read_text(encoding="utf-8"))
    print(report(res, papers, gold))
    if args.detail:
        for q in gold["questions"]:
            for s, a in res["answers"].items():
                sc = score_answer(q, a.get(q["id"], ""), papers)
                print(f"{q['id']:<22} {s:<13} {json.dumps(sc, ensure_ascii=False)}")
    return 0


def cmd_full(args) -> int:
    papers = load_papers()
    if args.limit:
        papers = papers[-args.limit :]  # mới nhất trước
    packs = math.ceil(len(papers) / args.pack)
    calls = int(packs * 3.6) + 50
    print(
        f"Mở rộng: {len(papers)} paper → {packs} file. "
        f"Ước tính ≈{calls:,} lời gọi LLM cho phần đọc "
        f"(chưa tính dọn bảng). Câu hỏi gốc:\n  {args.question}"
    )
    if not args.yes:
        print("→ Thêm --yes để chạy thật.")
        return 0
    run_dir = OUT / f"full_{date.today().isoformat()}"
    export_packs(papers, run_dir / "docs", pack=args.pack)
    t0 = time.time()
    ans = run_sliders(
        run_dir / "docs", [args.question], run_dir / "sliders", debug=True, verbose=args.verbose
    )
    dest = VAULT / "_meta" / "sliders" / run_dir.name
    dest.mkdir(parents=True, exist_ok=True)
    tables = sorted((run_dir / "sliders").rglob("*.csv"))
    for f in tables:
        shutil.copy2(f, dest / f.name)
    (dest / "answer.md").write_text(f"# {args.question}\n\n{ans[0]}\n", encoding="utf-8")
    print(
        f"✓ Xong sau {(time.time() - t0) / 60:.0f} phút · {len(tables)} bảng CSV "
        f"+ câu trả lời → {dest}"
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    load_env()
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="kiểm LiteLLM + kiểu structured output")
    p = sub.add_parser("pilot", help="83 paper: SLIDERS vs Đọc hết vs RAG, chấm điểm")
    p.add_argument("--pack", type=int, default=10)
    p.add_argument("--verbose", action="store_true")
    p.add_argument("--questions", default="", help="vd q1,q3,q5 (mặc định: cả 6 câu)")
    p.add_argument(
        "--skip-baselines",
        action="store_true",
        help="giữ câu trả lời Đọc hết/RAG đã lưu, chỉ chạy lại SLIDERS",
    )
    s = sub.add_parser("score", help="chấm lại từ out/pilot_results.json")
    s.add_argument("--detail", action="store_true")
    f = sub.add_parser("full", help="chạy SLIDERS trên mọi paper arXiv trong radar-vault")
    f.add_argument("--limit", type=int, default=0, help="chỉ N paper mới nhất (0 = tất cả)")
    f.add_argument("--pack", type=int, default=10)
    f.add_argument("--question", default=FULL_QUESTION)
    f.add_argument("--yes", action="store_true")
    f.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv)
    return {"check": cmd_check, "pilot": cmd_pilot, "score": cmd_score, "full": cmd_full}[args.cmd](
        args
    )


if __name__ == "__main__":
    sys.exit(main())
