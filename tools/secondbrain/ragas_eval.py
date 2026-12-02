"""RAGAS native — chấm CÂU TRẢ LỜI của compiled-wiki (LLM-as-judge, 4 metric).

`eval.py` đo tầng truy hồi (recall@k). Module này chấm tầng GENERATION theo RAGAS
(Es et al., arXiv:2309.15217; định nghĩa khớp thư viện `ragas`):
  faithfulness       mệnh đề trong answer suy ra được từ contexts / tổng mệnh đề (từ chối → N/A)
  answer_relevancy   cosine(câu hỏi, câu hỏi sinh ngược từ answer); answer né tránh → 0
  context_precision  trung bình precision@i tại các context HỮU ÍCH (context tốt xếp trên → cao)
  context_recall     ý trong đáp án tham chiếu quy được về contexts / tổng ý (cần `answer`)

0 dep mới: judge = `llm.complete`, embed = `embeddings.embed`. Contexts = đúng đường production
(`query_context`), chạy trên bản sao vault. answer_relevancy kèm TRẦN đo được (câu hỏi ↔ bản
diễn đạt lại cùng nghĩa): cosine không bao giờ chạm 1 → đọc điểm theo % trần.
"""

from __future__ import annotations

import datetime
from collections.abc import Callable
from pathlib import Path

from .llm import parse_json as _parse_json

METRICS = ("faithfulness", "answer_relevancy", "context_precision", "context_recall")
CTX_CHARS = 4000        # trần ký tự mỗi context đưa judge
ABSTAIN = "không đủ thông tin"

Ask = Callable[[str], str]

_GEN_PROMPT = (
    "Trả lời câu hỏi CHỈ dựa trên NGỮ CẢNH. Ngữ cảnh không đủ → trả lời đúng cụm "
    f"'{ABSTAIN.capitalize()}'. Ngắn gọn (≤ 5 câu), tiếng Việt, giữ thuật ngữ gốc.\n\n"
    "# Ngữ cảnh\n{ctx}\n\n# Câu hỏi\n{question}"
)


# ── Tiện ích ─────────────────────────────────────────────────────────────────────────────
def _bit(v) -> int | None:
    try:
        return 1 if int(v) else 0
    except (TypeError, ValueError):
        return None


def _verdicts(raw, n: int) -> list[int] | None:
    """List đúng `n` phán quyết 0/1, sai định dạng → None (tính là lỗi parse, KHÔNG phải điểm 0)."""
    if not isinstance(raw, list) or len(raw) != n:
        return None
    bits = [_bit(v) for v in raw]
    return None if None in bits else bits


def abstained(answer: str) -> bool:
    return ABSTAIN in (answer or "").lower()


def _numbered(items: list[str]) -> str:
    return "\n\n".join(f"[{i}] {c}" for i, c in enumerate(items, 1))


def _mean_pair_cos(left: list[str], right: list[str]) -> float:
    """Cosine TB từng cặp (left[i], right[i]) — embed kiểu so-câu (STS) của embeddings."""
    from . import embeddings

    v = embeddings.similarity_vectors([*left, *right])
    n = len(left)
    return sum(embeddings.cosine(v[i], v[n + i]) for i in range(n)) / n


# ── 4 metric ─────────────────────────────────────────────────────────────────────────────
def faithfulness(ask: Ask, question: str, answer: str, contexts: list[str]) -> float | None:
    """B1 tách answer thành mệnh đề nguyên tử; B2 phán từng mệnh đề có suy ra được từ contexts."""
    stmts = _parse_json(ask(
        "Tách CÂU TRẢ LỜI thành các mệnh đề nguyên tử, tự đứng được (thay đại từ bằng danh từ). "
        'Chỉ trả JSON list chuỗi, vd ["...", "..."].\n\n'
        f"Câu hỏi: {question}\nCâu trả lời: {answer}"
    ))
    if not isinstance(stmts, list) or not stmts:
        return None
    bits = _verdicts(_parse_json(ask(
        "Với MỖI mệnh đề, xét nó có suy ra TRỰC TIẾP được từ NGỮ CẢNH không (1 = có, 0 = không). "
        f"Chỉ trả JSON list {len(stmts)} số 0/1 theo đúng thứ tự.\n\n"
        f"# Ngữ cảnh\n{_numbered(contexts)}\n\n# Mệnh đề\n"
        + "\n".join(f"{i}. {s}" for i, s in enumerate(stmts, 1))
    )), len(stmts))
    return None if bits is None else sum(bits) / len(bits)


def answer_relevancy(ask: Ask, question: str, answer: str, n: int = 3) -> float | None:
    """Sinh `n` câu hỏi ngược từ answer → cosine trung bình với câu hỏi gốc; né tránh → 0."""
    out = _parse_json(ask(
        f"Viết {n} câu hỏi khác nhau mà CÂU TRẢ LỜI dưới đây đang trả lời, và cho biết nó có NÉ "
        "TRÁNH không (noncommittal = 1 nếu kiểu 'không biết'/'không đủ thông tin', ngược lại 0). "
        'Chỉ trả JSON: {"questions": ["..."], "noncommittal": 0}.\n\n'
        f"Câu trả lời: {answer}"
    ))
    if not isinstance(out, dict) or not out.get("questions"):
        return None
    if _bit(out.get("noncommittal")):
        return 0.0
    qs = [str(q) for q in out["questions"]][:n]
    return _mean_pair_cos([question] * len(qs), qs)


def context_precision(ask: Ask, question: str, contexts: list[str],
                      reference: str) -> float | None:
    """Phán từng context có HỮU ÍCH để tới `reference` → mean precision@i tại vị trí hữu ích."""
    if not contexts:
        return None
    bits = _verdicts(_parse_json(ask(
        "Với MỖI đoạn ngữ cảnh, xét nó có HỮU ÍCH để đi tới ĐÁP ÁN cho câu hỏi không "
        f"(1 = có, 0 = không). Chỉ trả JSON list {len(contexts)} số 0/1 theo thứ tự đoạn.\n\n"
        f"Câu hỏi: {question}\nĐáp án: {reference}\n\n# Ngữ cảnh\n{_numbered(contexts)}"
    )), len(contexts))
    if bits is None:
        return None
    if not any(bits):
        return 0.0
    hits, total = 0, 0.0
    for i, b in enumerate(bits, 1):
        if b:
            hits += 1
            total += hits / i
    return total / hits


def context_recall(ask: Ask, question: str, contexts: list[str],
                   reference: str) -> float | None:
    """Tách `reference` thành ý → tỷ lệ ý quy được về contexts."""
    out = _parse_json(ask(
        "Tách ĐÁP ÁN THAM CHIẾU thành các ý, rồi với MỖI ý xét nó có quy được về NGỮ CẢNH không "
        '(1 = có, 0 = không). Chỉ trả JSON list: [{"claim": "...", "attributed": 1}].\n\n'
        f"Câu hỏi: {question}\nĐáp án tham chiếu: {reference}\n\n# Ngữ cảnh\n{_numbered(contexts)}"
    ))
    if not isinstance(out, list) or not out:
        return None
    bits = [_bit(o.get("attributed")) if isinstance(o, dict) else None for o in out]
    return None if None in bits else sum(bits) / len(bits)


def relevancy_ceiling(ask: Ask, questions: list[str]) -> float | None:
    """Trần answer_relevancy với embedder hiện tại: cosine TB giữa câu hỏi và bản diễn đạt lại
    CÙNG NGHĨA (1 call judge). Câu trả lời hoàn hảo cũng chỉ chạm quanh mức này."""
    if not questions:
        return None
    para = _parse_json(ask(
        "Viết lại MỖI câu hỏi dưới đây bằng cách diễn đạt khác nhưng GIỮ NGUYÊN nghĩa. "
        f"Chỉ trả JSON list {len(questions)} chuỗi theo đúng thứ tự.\n\n"
        + "\n".join(f"{i}. {q}" for i, q in enumerate(questions, 1))
    ), list)
    if not para or len(para) != len(questions):
        return None
    return _mean_pair_cos(questions, [str(p) for p in para])


# ── Orchestration ────────────────────────────────────────────────────────────────────────
def contexts(vault: Path, question: str, k: int) -> list[str]:
    """Đúng đường truy hồi production (`query_context`: hybrid search + index bù + 1-hop)."""
    from . import wiki

    pages = wiki.query_context(vault, question, k=k, full_body=True)["pages"][:k]
    # Chỉ trang CÓ THÂN là context thật. Trang hết ngân sách chỉ còn THẺ (outline/links) — đưa vào
    # thì context_precision bị chia cho những mục rỗng, không phản ánh gì (đo sai chính mình).
    return [f"# {p['title']}\n{p['body']}"[:CTX_CHARS] for p in pages if p.get("body")]


def score_one(ask: Ask, question: str, answer: str, ctxs: list[str],
              reference: str | None) -> dict[str, float | None]:
    """4 metric cho 1 (question, answer, contexts). Thiếu reference → precision dùng answer
    (biến thể 'without reference' của ragas), recall bỏ qua. Answer từ chối → faithfulness N/A:
    metric đo BỊA, từ chối không bịa (đã bị answer_relevancy phạt + đếm ở tỷ lệ trả lời)."""
    return {
        "faithfulness": (None if abstained(answer)
                         else faithfulness(ask, question, answer, ctxs)),
        "answer_relevancy": answer_relevancy(ask, question, answer),
        "context_precision": context_precision(ask, question, ctxs, reference or answer),
        "context_recall": context_recall(ask, question, ctxs, reference) if reference else None,
    }


def evaluate(
    vault: str | Path, golden: list[dict], *, k: int = 5, limit: int = 0,
    gen_task: str = "compile", judge_task: str = "cheap", judge_model: str | None = None,
    progress: Callable[[str], None] | None = None,
) -> dict:
    """Chạy RAGAS trên golden set (bản sao vault) → {rows, ceiling, config}."""
    from . import llm
    from .eval import vault_snapshot

    def ask(p: str) -> str:
        return llm.complete(p, task=judge_task, model=judge_model, temperature=0.0)

    items = golden[:limit] if limit else golden
    rows: list[dict] = []
    with vault_snapshot(vault) as snap:
        for i, g in enumerate(items, 1):
            q, ref, kind = g["question"], g.get("answer"), g.get("type", "single-hop")
            if progress:
                progress(f"[{i}/{len(items)}] {q[:70]}")
            row = {"question": q, "type": kind, "reference": ref}
            try:
                ctxs = contexts(snap, q, k)
                prompt = _GEN_PROMPT.format(ctx=_numbered(ctxs) or "(trống)", question=q)
                ans = llm.complete(prompt, task=gen_task, temperature=0.0).strip()
                row.update(answer=ans, abstained=abstained(ans),
                           contexts=[c.split("\n", 1)[0][2:] for c in ctxs])
                if kind != "abstention":
                    row.update(score_one(ask, q, ans, ctxs, ref))
            except Exception as e:  # noqa: BLE001 — 1 câu lỗi (quota…) không làm sập cả lượt
                row["error"] = f"{type(e).__name__}: {str(e)[:160]}"
            rows.append(row)
    try:
        ceiling = relevancy_ceiling(ask, [r["question"] for r in rows if r["type"] != "abstention"])
    except Exception:  # noqa: BLE001 — trần chỉ để đọc số, lỗi thì bỏ
        ceiling = None
    return {"rows": rows, "ceiling": ceiling,
            "config": _config(k, len(items), gen_task, judge_task, judge_model)}


# ── Đối chứng "ngữ cảnh dài": đọc THẲNG nguồn thô, không qua wiki ───────────────────────────
# EvoMemBench (arXiv 2605.18421, NeurIPS 2026): baseline đưa thẳng ngữ cảnh gốc cho model "vẫn
# rất mạnh" — một hệ bộ nhớ phải chứng minh nó hơn việc đó. Nhánh THÔ được cho sẵn đúng nguồn của
# trang gold (oracle, 0 lỗi truy hồi) → là TRẦN TRÊN của đọc-ngữ-cảnh-dài; wiki thua ở đâu thì
# lớp biên dịch đang làm rơi thông tin ở đó, thắng ở đâu thì biên dịch đáng tiền ở đó.
RAW_BUDGET = 120_000        # ký tự nguồn thô tối đa mỗi câu (~30–40k token)


def answer_correctness(ask: Ask, question: str, answer: str, reference: str) -> float | None:
    """Tỷ lệ ý của `reference` mà CÂU TRẢ LỜI nêu đúng (từ chối → 0). Chỉ nhìn answer + reference
    nên so được giữa hai nhánh có ngữ cảnh khác cỡ hẳn — faithfulness/context_* thì không (judge
    chỉ thấy `CTX_CHARS` mỗi context, nhánh thô dài gấp chục lần)."""
    if abstained(answer):
        return 0.0
    out = _parse_json(ask(
        "Tách ĐÁP ÁN THAM CHIẾU thành các ý, rồi với MỖI ý xét CÂU TRẢ LỜI có nêu đúng ý đó không "
        '(1 = có, 0 = không hoặc sai). Chỉ trả JSON list: [{"claim": "...", "stated": 1}].\n\n'
        f"Câu hỏi: {question}\nĐáp án tham chiếu: {reference}\nCâu trả lời: {answer}"
    ))
    if not isinstance(out, list) or not out:
        return None
    bits = [_bit(o.get("stated")) if isinstance(o, dict) else None for o in out]
    return None if None in bits else sum(bits) / len(bits)


def raw_contexts(vault: Path, gold_notes: list[str], budget: int = RAW_BUDGET) -> list[str]:
    """Nguồn THÔ (frontmatter `sources`) của các trang gold, nguyên văn tới `budget` ký tự. Bỏ
    note nhạy cảm (không gửi cloud LLM) và cite trỏ ngược vào `_Wiki`."""
    from . import wiki
    from .wiki.pages import title_resolver

    pages = {p.title: p for p in wiki.iter_wiki_pages(vault)}
    canon = title_resolver(pages)
    out: list[str] = []
    seen: set[str] = set()
    left = budget
    for g in gold_notes:
        page = pages.get(canon(g) or "")
        if page is None:
            continue
        for n in wiki.load_raw_sources(vault, page.meta.get("sources") or []):
            key = str(n.path)
            if key in seen or "_Wiki" in n.path.parts or wiki.is_sensitive_note(n):
                continue
            seen.add(key)
            text = f"# {n.title}\n{n.body}"[:left]
            out.append(text)
            left -= len(text)
            if left <= 0:
                return out
    return out


def compare_long_context(
    vault: str | Path, golden: list[dict], *, k: int = 5, budget: int = RAW_BUDGET,
    limit: int = 0, gen_task: str = "compile", judge_task: str = "cheap",
    judge_model: str | None = None, progress: Callable[[str], None] | None = None,
    system: bool = True,
) -> dict:
    """Cùng câu hỏi, cùng prompt sinh, hai nhánh ngữ cảnh: WIKI (đường production `query_context`,
    k trang) vs THÔ (nguồn thô của trang gold). Chỉ câu có đáp án tham chiếu + có nguồn thô.
    `system=True`: thêm nhánh HỆ THỐNG = `wiki.answer` (wiki, thiếu thì tự quét nguồn thô — đúng
    đường trả lời thật; nhánh 'wiki' thuần đánh giá thấp hệ thống vì không có bước này)."""
    from . import llm
    from .eval import vault_snapshot

    def ask(p: str) -> str:
        return llm.complete(p, task=judge_task, model=judge_model, temperature=0.0)

    items = [g for g in golden
             if g.get("answer") and g.get("gold_notes") and g.get("type") != "abstention"]
    items = items[:limit] if limit else items
    rows: list[dict] = []
    skipped = 0
    with vault_snapshot(vault) as snap:
        for i, g in enumerate(items, 1):
            q, ref = g["question"], g["answer"]
            if progress:
                progress(f"[{i}/{len(items)}] {q[:70]}")
            raw = raw_contexts(snap, g["gold_notes"], budget)
            if not raw:
                skipped += 1                          # trang gold tự viết, không có nguồn thô
                continue
            row: dict = {"question": q, "type": g.get("type", "single-hop")}
            arms = [("wiki", contexts(snap, q, k)), ("raw", raw)] + (
                [("system", None)] if system else [])
            for arm, ctxs in arms:
                try:
                    if ctxs is None:          # đường trả lời PRODUCTION: wiki → thiếu thì nguồn thô
                        from . import wiki

                        out = wiki.answer(snap, q, k=k, task=gen_task, refine=False)
                        ans = (out.get("answer") or ABSTAIN).strip()
                        size = None
                    else:
                        prompt = _GEN_PROMPT.format(ctx=_numbered(ctxs) or "(trống)", question=q)
                        ans = llm.complete(prompt, task=gen_task, temperature=0.0).strip()
                        size = sum(len(c) for c in ctxs)
                    row[arm] = {
                        "answer": ans, "abstained": abstained(ans), "ctx_chars": size,
                        "answer_correctness": answer_correctness(ask, q, ans, ref),
                        "answer_relevancy": answer_relevancy(ask, q, ans),
                    }
                except Exception as e:  # noqa: BLE001 — 1 nhánh lỗi (quota…) không sập cả lượt
                    row[arm] = {"error": f"{type(e).__name__}: {str(e)[:160]}"}
            rows.append(row)
    return {"rows": rows, "skipped_no_raw": skipped,
            "config": {**_config(k, len(items), gen_task, judge_task, judge_model),
                       "raw_budget": budget}}


def _arm_summary(rows: list[dict], arm: str) -> dict[str, tuple]:
    sel = [r[arm] for r in rows if "error" not in r.get(arm, {"error": 1})]
    out: dict[str, tuple] = {"answer_rate": (
        sum(0.0 if s["abstained"] else 1.0 for s in sel) / len(sel) if sel else None, len(sel))}
    for m in ("answer_correctness", "answer_relevancy", "ctx_chars"):
        vals = [s[m] for s in sel if s.get(m) is not None]
        out[m] = (sum(vals) / len(vals) if vals else None, len(vals))
    return out


def report_long_context(result: dict) -> str:
    rows, cfg = result["rows"], result["config"]
    w, r, s = (_arm_summary(rows, a) for a in ("wiki", "raw", "system"))
    both = [x for x in rows if all(x.get(a, {}).get("answer_correctness") is not None
                                   for a in ("wiki", "raw"))]
    win = sum(x["wiki"]["answer_correctness"] > x["raw"]["answer_correctness"] for x in both)
    loss = sum(x["wiki"]["answer_correctness"] < x["raw"]["answer_correctness"] for x in both)

    def f(v: tuple, pct: bool = False) -> str:
        if v[0] is None:
            return "—"
        return f"{v[0]:,.0f}" if not pct else f"{v[0]:.3f}"

    out = [
        "# Đối chứng ngữ cảnh dài — wiki đã biên dịch vs đọc thẳng nguồn thô", "",
        f"> `sb eval longctx` · {cfg['date']} · {len(rows)} câu có nguồn thô "
        f"(bỏ {result['skipped_no_raw']} câu trang gold không có nguồn thô) · wiki k={cfg['k']} · "
        f"thô ≤{cfg['raw_budget']:,} ký tự/câu", ">",
        f"> generator `{cfg['generator']}` · judge `{cfg['judge']}`", "",
        "| Nhánh | answer_rate | answer_correctness | answer_relevancy | Ký tự ngữ cảnh TB |",
        "|---|---|---|---|---|",
        f"| Wiki (production) | {f(w['answer_rate'], 1)} | {f(w['answer_correctness'], 1)} | "
        f"{f(w['answer_relevancy'], 1)} | {f(w['ctx_chars'])} |",
        f"| Nguồn thô (oracle) | {f(r['answer_rate'], 1)} | {f(r['answer_correctness'], 1)} | "
        f"{f(r['answer_relevancy'], 1)} | {f(r['ctx_chars'])} |",
        *([f"| Hệ thống (wiki → nguồn thô khi thiếu) | {f(s['answer_rate'], 1)} | "
           f"{f(s['answer_correctness'], 1)} | {f(s['answer_relevancy'], 1)} | — |"]
          if s["answer_rate"][1] else []), "",
        f"Theo từng câu (answer_correctness): wiki hơn **{win}**, thua **{loss}**, "
        f"hoà **{len(both) - win - loss}** / {len(both)}.", "",
        "## Đọc số cho đúng", "",
        "- Nhánh thô là **oracle**: được cho sẵn đúng nguồn của trang gold, không có lỗi truy hồi →"
        " trần trên của đọc-ngữ-cảnh-dài. Wiki phải tự tìm trang trong toàn vault.",
        "- `answer_correctness` = tỷ lệ ý của đáp án tham chiếu mà câu trả lời nêu đúng (judge "
        "chỉ thấy câu trả lời + tham chiếu → so được giữa hai nhánh). Câu từ chối = 0.",
        "- Golden set nhỏ, toàn `draft` → chỉ báo xu hướng.", "",
        "## Chi tiết", "",
        "| # | Câu hỏi | AC wiki | AC thô | AC hệ thống | ký tự wiki | ký tự thô |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, x in enumerate(rows, 1):
        cells = []
        for a in ("wiki", "raw", "system"):
            s = x.get(a, {})
            v = s.get("answer_correctness")
            cells.append("lỗi" if "error" in s else ("—" if v is None else f"{v:.2f}"))
        q = x["question"].replace("|", "/")[:70]
        out.append(f"| {i} | {q} | {cells[0]} | {cells[1]} | {cells[2]} | "
                   f"{x.get('wiki', {}).get('ctx_chars', '—')} | "
                   f"{x.get('raw', {}).get('ctx_chars', '—')} |")
    return "\n".join(out) + "\n"


def _config(k, n, gen_task, judge_task, judge_model) -> dict:
    from .config import get_settings

    s = get_settings()
    return {
        "date": datetime.date.today().isoformat(), "k": k, "n": n,
        "generator": s.model_for(gen_task), "judge": judge_model or s.model_for(judge_task),
        "embedding": s.embedding_model, "ctx_chars": CTX_CHARS,
    }


# ── Báo cáo ──────────────────────────────────────────────────────────────────────────────
def summarize(rows: list[dict], *, kind: str | None = None) -> dict[str, tuple]:
    """{metric: (mean | None, n)} — bỏ None (lỗi parse / thiếu reference / N/A). Kèm `answer_rate`
    = tỷ lệ câu TRẢ LỜI (không từ chối)."""
    sel = [r for r in rows if kind is None or r["type"] == kind]
    answered = [0.0 if r["abstained"] else 1.0 for r in sel if "abstained" in r]
    out = {"answer_rate": (sum(answered) / len(answered) if answered else None, len(answered))}
    for m in METRICS:
        vals = [r[m] for r in sel if r.get(m) is not None]
        out[m] = (sum(vals) / len(vals) if vals else None, len(vals))
    return out


def _table(summary: dict[str, tuple]) -> list[str]:
    lines = ["| Metric | Điểm | n |", "|---|---|---|"]
    for m, (mean, n) in summary.items():
        lines.append(f"| {m} | {'—' if mean is None else f'{mean:.3f}'} | {n} |")
    return lines


def report(result: dict) -> str:
    rows, cfg, ceil = result["rows"], result["config"], result.get("ceiling")
    scored = [r for r in rows if r["type"] != "abstention"]
    errors = [r for r in rows if "error" in r]
    parse_fail = sum(1 for r in scored if "error" not in r for m in METRICS[:3]
                     if r.get(m) is None and not (m == "faithfulness" and r.get("abstained")))
    summary = summarize(scored)
    ar = summary["answer_relevancy"][0]
    out = [
        "# RAGAS — chấm câu trả lời của compiled-wiki", "",
        f"> `sb eval ragas` · {cfg['date']} · {cfg['n']} câu · k={cfg['k']} · "
        f"trần {cfg['ctx_chars']} ký tự/context", ">",
        f"> generator `{cfg['generator']}` · judge `{cfg['judge']}` · "
        f"embed `{cfg['embedding']}` (judge có fallback chain → model thực tế có thể khác)", "",
        "## Tổng hợp", "", *_table(summary), "",
    ]
    if ceil and ar is not None:
        out += [f"> **answer_relevancy {ar:.3f} = {ar / ceil:.0%} trần.** Trần đo được "
                f"{ceil:.3f} = cosine TB giữa câu hỏi và bản diễn đạt lại CÙNG NGHĨA (cùng "
                "embedder) — câu trả lời hoàn hảo cũng chỉ chạm quanh mức này, không bao giờ 1.0.",
                ""]
    for kind in sorted({r["type"] for r in scored}):
        out += [f"### {kind}", "", *_table(summarize(scored, kind=kind)), ""]
    abst = [r for r in rows if r["type"] == "abstention" and "error" not in r]
    if abst:
        ok = sum(r["abstained"] for r in abst)
        out += ["## Abstention (câu KHÔNG trả lời được — đúng là phải từ chối)", "",
                f"Từ chối đúng: {ok}/{len(abst)}", ""]
    out += [
        "## Đọc số cho đúng", "",
        "- Golden set nhỏ, toàn `status: draft` → số là CHỈ BÁO xu hướng, không phải kết luận.",
        "- `answer_rate` = tỷ lệ câu TRẢ LỜI (không 'Không đủ thông tin'). `faithfulness` đo BỊA "
        "nên N/A với câu từ chối — đã bị `answer_relevancy` phạt (noncommittal → 0).",
        "- `answer_relevancy` là cosine embedding → so với TRẦN ở trên, không so với 1.0. Câu trả "
        "lời thêm chi tiết ngoài câu hỏi làm câu hỏi sinh ngược lệch nhẹ (RAGAS cố ý phạt).",
        "- `context_recall` chỉ tính câu có `answer` tham chiếu; `context_precision` thiếu "
        "reference thì dùng chính answer (biến thể *without reference* của ragas).",
        f"- Lỗi parse judge: {parse_fail} (KHÔNG tính là điểm 0) · lỗi gọi LLM: {len(errors)}.",
        "", "## Chi tiết từng câu", "",
        "| # | Câu hỏi | F | AR | CP | CR |", "|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(rows, 1):
        vals = ["lỗi" if "error" in r else ("—" if r.get(m) is None else f"{r[m]:.2f}")
                for m in METRICS]
        q = r["question"].replace("|", "/")[:70]
        out.append(f"| {i} | {q} | " + " | ".join(vals) + " |")
    return "\n".join(out) + "\n"
