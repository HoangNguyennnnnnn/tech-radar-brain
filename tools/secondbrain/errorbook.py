"""Error Book — tự sửa lỗi BỀN (evolvability) theo LLM-Wiki SOTA (arXiv 2605.25480).

Khác `lint` (phát hiện 1-lần, dry-run): Error Book GIỮ SỔ lỗi lâu dài + biến mỗi lỗi lặp thành
LUẬT ngôn ngữ tự nhiên nhét vào prompt `ingest` LẦN SAU (constraint injection) → LLM ngừng lặp
lỗi. Vòng đời: discover → attribute → constrain → inject → verify → close. 2 lớp sửa: Layer 1
code tự-fix (index, an toàn), Layer 2 LLM (opt-in). Ablation bài gốc: +3.4…4.0 F1. Lõi 0 LLM.

Taxonomy 7 loại lỗi (bài gốc). Mỗi loại gắn (root_cause, constraint) — constraint nhét vào
compile prompt để LLM tránh lặp. Sổ ghi ở `_Wiki/_meta/.error_book.jsonl` (JSONL, append-friendly).
"""

from __future__ import annotations

import datetime
import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path

# 7 category → (root_cause NL, constraint NL). Constraint = luật nhét vào compile prompt.
_RULES: dict[str, tuple[str, str]] = {
    "dangling_link": (
        "Ghi [[X]] mà chưa kiểm tra X có tồn tại.",
        "Chỉ [[link]] tới trang ĐÃ CÓ trong danh sách, hoặc entity bạn đang tạo trong CÙNG lần "
        "này. Không link tới trang không tồn tại.",
    ),
    "incomplete_page": (
        "Trang thiếu section bắt buộc (frontmatter/aliases/summary).",
        "Mỗi trang PHẢI đủ: type + summary 1 dòng; entity/concept phải có aliases đa ngữ.",
    ),
    "malformed_ref": (
        "Trích nguồn sai định dạng hoặc nguồn không truy được.",
        "Trích nguồn đúng dạng [[slug|Nhãn]] hoặc URL đầy đủ ĐÃ capture; không để ref rỗng/sai.",
    ),
    "unseen_overwrite": (
        "LLM sửa trang KHÔNG liên quan tới nguồn đang nạp.",
        "Chỉ tạo/sửa trang liên quan trực tiếp tới nguồn; không đụng trang không liên quan.",
    ),
    "index_inconsistency": (
        "index.md lệch với file thực tế trên đĩa.",
        "",  # sửa bằng code (Layer 1 rebuild_index), không cần constraint cho LLM.
    ),
    "unsupported_fact": (
        "Trang chứa claim không có trong nguồn (suy diễn/bịa).",
        "Chỉ ghi fact CÓ trong nguồn; không suy diễn số liệu, tên, quan hệ, kết luận.",
    ),
    "cross_page_contradiction": (
        "Trang liên quan mâu thuẫn nhau (thuộc tính/ngày/quan hệ) mà không gắn cờ.",
        "Nếu fact trái claim trang đã có: gắn cờ '> ⚠️ Mâu thuẫn:' thay vì ghi đè im lặng.",
    ),
}


def book_path(vault: str | Path) -> Path:
    from .wiki import meta_dir

    return meta_dir(vault) / ".error_book.jsonl"


@dataclass
class ErrorEntry:
    id: str
    category: str
    page: str
    detail: str
    status: str = "open"          # open | closed
    occurrences: int = 1
    first_seen: str = ""
    last_seen: str = ""


def _eid(category: str, page: str, detail: str) -> str:
    return hashlib.sha1(f"{category}|{page}|{detail}".encode()).hexdigest()[:12]


def load_book(vault: str | Path) -> list[ErrorEntry]:
    p = book_path(vault)
    if not p.exists():
        return []
    out: list[ErrorEntry] = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            out.append(ErrorEntry(**json.loads(ln)))
        except (ValueError, TypeError):
            pass
    return out


def save_book(vault: str | Path, entries: list[ErrorEntry]) -> None:
    p = book_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        "\n".join(json.dumps(asdict(e), ensure_ascii=False) for e in entries) + "\n",
        encoding="utf-8",
    )


def _detect_index_inconsistency(vault: str | Path) -> list[tuple[str, str, str]]:
    """ENTRY index (link ĐẦU mỗi mục '- [[Title]]') trỏ tới trang đã biến mất → stale entry.
    Chỉ xét link ENTRY, KHÔNG xét link trong phần tóm tắt sau '—' (tránh false-positive).
    rebuild_index (Layer-1 autofix) sinh lại đúng danh sách → verify_close đóng lỗi này."""
    import re

    from . import wiki

    idx = wiki.index_path(vault)
    if not idx.exists():
        return []
    titles = {p.title for p in wiki.iter_wiki_pages(vault) if wiki._is_active(p)}
    entries = {
        m.strip() for m in re.findall(r"^-\s*\[\[([^\]|]+)", idx.read_text("utf-8"), re.MULTILINE)
    }
    return [
        ("index_inconsistency", "index.md", f"liệt kê trang không tồn tại: {t}")
        for t in entries - titles
    ]


def _detect(vault: str | Path) -> list[tuple[str, str, str]]:
    """0-LLM: trả [(category, page, detail)] các lỗi cấu trúc HIỆN TẠI (tái dùng lint)."""
    from . import wiki

    rep = wiki.lint(vault)
    found: list[tuple[str, str, str]] = []
    for b in rep.broken_links:                       # "P → [[X]]"
        found.append(("dangling_link", b.split(" → ")[0].strip(), b))
    for t in rep.missing_frontmatter:
        found.append(("incomplete_page", t, "thiếu type/updated"))
    for t in rep.missing_meta:
        found.append(("incomplete_page", t, "thiếu aliases/summary"))
    for t in rep.contradictions:
        found.append(("cross_page_contradiction", t, "cờ ⚠️ Mâu thuẫn chưa xử lý"))
    for u in rep.untraceable_sources:                # "P → url"
        found.append(("malformed_ref", u.split(" → ")[0].strip(), u))
    found += _detect_index_inconsistency(vault)
    return found


def discover(vault: str | Path) -> dict:
    """Detector 0-LLM → upsert sổ lỗi (mở lại nếu tái xuất, +occurrences). Trả thống kê."""
    book = {e.id: e for e in load_book(vault)}
    today = datetime.date.today().isoformat()
    new = 0
    for cat, page, detail in _detect(vault):
        eid = _eid(cat, page, detail)
        e = book.get(eid)
        if e is None:
            book[eid] = ErrorEntry(
                id=eid, category=cat, page=page, detail=detail,
                first_seen=today, last_seen=today,
            )
            new += 1
        else:
            e.status = "open"                        # tái xuất → mở lại
            e.occurrences += 1
            e.last_seen = today
    save_book(vault, list(book.values()))
    open_n = sum(1 for e in book.values() if e.status == "open")
    return {"total": len(book), "open": open_n, "new": new}


def verify_close(vault: str | Path) -> int:
    """Re-detect → lỗi mở không còn hiện diện → đóng (close). Trả số đã đóng."""
    book = load_book(vault)
    current = {_eid(c, p, d) for c, p, d in _detect(vault)}
    closed = 0
    for e in book:
        if e.status == "open" and e.id not in current:
            e.status = "closed"
            closed += 1
    if closed:
        save_book(vault, book)
    return closed


def open_constraints(vault: str | Path) -> list[str]:
    """Luật NL cho CATEGORY đang có lỗi mở → nhét vào compile prompt (dedup theo category,
    giữ thứ tự taxonomy). Bỏ luật rỗng (loại sửa-bằng-code)."""
    cats = {e.category for e in load_book(vault) if e.status == "open"}
    return [_RULES[c][1] for c in _RULES if c in cats and _RULES[c][1]]


# ── Kho luật TIẾN HOÁ (MemSkill, arXiv 2602.02474, NeurIPS 2026) ─────────────────────────────
# 7 luật taxonomy ở trên là "skill nguyên thuỷ" viết tay. MemSkill: designer (LLM) đọc CA KHÓ, đề
# xuất luật mới; chỉ GIỮ luật nào làm điểm tăng (snapshot/rollback), và khi kho lớn thì controller
# chọn Top-K luật hợp ngữ cảnh thay vì nạp hết. Ở đây: ca khó = fact bị RƠI khi biên dịch (sổ pin)
# + lỗi mở trong sổ; điểm = độ phủ fact (`facts.coverage`, 0 LLM) khi biên dịch lại các bộ fact đã
# lưu CÓ vs KHÔNG có luật. Luật học được lưu `_meta/.error_rules.json` (status active|rejected|
# disabled) — luật bị loại vẫn ghi lại để không đề xuất lặp.
LEARNED_TOP_K = 4
_HARD_CATEGORIES = (
    "unsupported_fact", "cross_page_contradiction", "dangling_link", "malformed_ref",
)


def rules_path(vault: str | Path) -> Path:
    from .wiki import meta_dir

    return meta_dir(vault) / ".error_rules.json"


def load_rules(vault: str | Path) -> list[dict]:
    p = rules_path(vault)
    try:
        data = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    except (ValueError, OSError):
        return []
    return [r for r in data if isinstance(r, dict) and r.get("rule")] if isinstance(data, list) \
        else []


def save_rules(vault: str | Path, rules: list[dict]) -> None:
    p = rules_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rules, ensure_ascii=False, indent=2), encoding="utf-8")


def select_constraints(vault: str | Path, context: str = "", k: int = LEARNED_TOP_K) -> list[str]:
    """Luật nạp vào prompt ingest = luật taxonomy của loại lỗi đang mở (`open_constraints`) + tối
    đa `k` luật HỌC được hợp `context` nhất (cosine mô tả luật ↔ nguồn — controller kiểu MemSkill).
    Chưa có luật học được → y hệt `open_constraints`."""
    base = open_constraints(vault)
    learned = [r for r in load_rules(vault) if r.get("status") == "active"]
    if len(learned) > k and context.strip():
        from . import embeddings

        try:
            vecs = embeddings.embed([context[:2000]] + [r.get("description") or r["rule"]
                                                         for r in learned])
            ranked = sorted(zip(learned, vecs[1:], strict=False),
                            key=lambda x: embeddings.cosine(vecs[0], x[1]), reverse=True)
            learned = [r for r, _ in ranked]
        except Exception:  # noqa: BLE001 — embed lỗi → lấy k luật đầu (mới nhất sau cùng)
            pass
    return base + [r["rule"] for r in learned[:k] if r["rule"] not in base]


def hard_cases(vault: str | Path, limit: int = 12) -> list[str]:
    """Ca khó tiêu biểu, xen kẽ theo NGUỒN/loại (giữ đa dạng như phân cụm của MemSkill): fact bị
    rơi khi biên dịch (sổ pin — lỗi biên dịch nặng nhất) + lỗi mở loại liên quan nội dung."""
    from .wiki.base import load_fact_pins

    groups: list[list[str]] = [
        [f"[fact bị rơi khi biên dịch · {key}] {f}" for f in facts[:3]]
        for key, facts in load_fact_pins(vault).items() if facts
    ]
    by_cat: dict[str, list[str]] = {}
    for e in load_book(vault):
        if e.status == "open" and e.category in _HARD_CATEGORIES:
            by_cat.setdefault(e.category, []).append(f"[{e.category} · {e.page}] {e.detail}")
    groups += list(by_cat.values())
    out: list[str] = []
    while len(out) < limit and any(groups):
        for g in groups:
            if g and len(out) < limit:
                out.append(g.pop(0))
    return out


_DESIGNER_PROMPT = (
    "Bạn thiết kế LUẬT cho bước biên dịch danh sách fact → trang wiki (LLM-Wiki). Dưới đây là các "
    "CA KHÓ gần đây (fact bị rơi khi biên dịch, claim không nguồn, link gãy…) và các LUẬT ĐANG "
    "CÓ.\nBước 1: phân tích hành vi biên dịch nào còn THIẾU hoặc luật nào ĐẶC TẢ CHƯA ĐỦ để tránh "
    "các ca này. Bước 2: đề xuất tối đa {n} luật MỚI — cụ thể, kiểm chứng được, KHÔNG trùng ý luật "
    "đang có, áp dụng chung (không nhắc tên trang/nguồn cụ thể).\n\n# LUẬT ĐANG CÓ\n{existing}\n\n"
    "# CA KHÓ\n{cases}\n\nTrả DUY NHẤT JSON: "
    '[{{"description": "khi nào áp dụng (1 câu)", "rule": "luật (1–2 câu, mệnh lệnh)"}}]'
)


def _validation_sets(vault: str | Path, n: int, rng, lo: int = 12, hi: int = 39) -> list[list]:
    """Bộ fact đã lưu cỡ vừa (biên dịch MỘT lời gọi như production với nguồn < 40 fact)."""
    from .wiki import meta_dir

    sets = []
    for f in sorted((meta_dir(vault) / ".source_facts").glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        fs = data.get("facts") if isinstance(data, dict) else None
        if isinstance(fs, list) and lo <= len(fs) <= hi:
            sets.append(fs)
    return rng.sample(sets, k=min(n, len(sets)))


def _coverage_with(fs: list, titles: list[str], constraints: list[str]) -> float:
    """Biên dịch `fs` (1 lời gọi, temperature 0) với `constraints` → tỷ lệ fact được phủ."""
    from . import facts as facts_mod
    from . import llm
    from .wiki.ingestion import _parse_pages

    raw = llm.complete(facts_mod.compile_prompt_from_facts(fs, titles, [], constraints),
                       task="compile", temperature=0.0)
    text = "\n".join(b for _, b in _parse_pages(raw, "fb"))
    return facts_mod.coverage(fs, text)[0] / len(fs)


def evolve_rules(
    vault: str | Path, *, max_new: int = 3, samples: int = 3, min_gain: float = 0.03,
    apply: bool = False, seed: int | None = None,
) -> dict:
    """Một vòng designer: ca khó → LLM đề xuất ≤ `max_new` luật → biên dịch lại `samples` bộ fact
    đã lưu CÓ/KHÔNG luật → giữ luật nào tăng độ phủ TB ≥ `min_gain` và không làm bộ nào tụt > 5
    điểm. `apply=False` (mặc định) chỉ báo cáo; `apply=True` ghi luật đạt vào kho (active) và luật
    trượt (rejected).

    ponytail: điểm là độ phủ fact trên VÀI bộ fact (nhiễu LLM ~vài điểm dù temperature 0) → ngưỡng
    `min_gain` + chặn tụt; mở rộng = nhiều bộ hơn / lặp nhiều lần lấy trung bình."""
    import random

    from . import llm, wiki

    rng = random.Random(seed)
    cases = hard_cases(vault)
    if not cases:
        return {"error": "chưa có ca khó (sổ pin + lỗi mở trống)"}
    known = load_rules(vault)
    existing = [c for _, c in _RULES.values() if c] + [r["rule"] for r in known]
    out = llm.parse_json(llm.complete(_DESIGNER_PROMPT.format(
        n=max_new, existing="\n".join(f"- {c}" for c in existing),
        cases="\n".join(f"- {c}" for c in cases)), task="compile"), list) or []
    cands = [{"description": str(c.get("description") or "").strip(),
              "rule": str(c.get("rule") or "").strip()}
             for c in out if isinstance(c, dict) and str(c.get("rule") or "").strip()][:max_new]
    sets = _validation_sets(vault, samples, rng)
    if not cands or not sets:
        return {"cases": len(cases), "candidates": [], "validation_sets": len(sets),
                "error": "designer không đề xuất được luật" if not cands else "thiếu bộ fact"}
    titles = [p.title for p in wiki.iter_wiki_pages(vault)]
    base_cons = open_constraints(vault)
    base = [_coverage_with(fs, titles, base_cons) for fs in sets]
    today = datetime.date.today().isoformat()
    results = []
    for c in cands:
        scores = [_coverage_with(fs, titles, [*base_cons, c["rule"]]) for fs in sets]
        deltas = [s - b for s, b in zip(scores, base, strict=False)]
        mean = sum(deltas) / len(deltas)
        ok = mean >= min_gain and min(deltas) > -0.05
        results.append({**c, "delta": round(mean, 4), "worst": round(min(deltas), 4),
                        "accepted": ok})
    records = [{
        "id": hashlib.sha1(r["rule"].encode()).hexdigest()[:10],
        "description": r["description"], "rule": r["rule"],
        "status": "active" if r["accepted"] else "rejected",
        "delta": r["delta"], "worst": r["worst"], "created": today, "origin": "designer",
    } for r in results]
    if apply:
        save_rules(vault, known + records)
    else:                                   # DRY-RUN: giữ đúng kết quả đã kiểm để --apply sau
        pending_path(vault).write_text(json.dumps(records, ensure_ascii=False, indent=2),
                                       encoding="utf-8")
    return {"cases": len(cases), "validation_sets": len(sets),
            "baseline": round(sum(base) / len(base), 4), "candidates": results, "applied": apply}


def pending_path(vault: str | Path) -> Path:
    return rules_path(vault).with_name(".error_rules_pending.json")


def apply_pending(vault: str | Path) -> int:
    """Ghi kết quả DRY-RUN gần nhất vào kho luật (không chạy lại designer — lần chạy lại sẽ ra luật
    KHÁC lần người dùng đã xem). Trả số luật được bật (active)."""
    p = pending_path(vault)
    try:
        pending = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    except (ValueError, OSError):
        pending = []
    known = load_rules(vault)
    ids = {r.get("id") for r in known}
    new = [r for r in pending if isinstance(r, dict) and r.get("rule") and r.get("id") not in ids]
    if new:
        save_rules(vault, known + new)
    p.unlink(missing_ok=True)
    return sum(1 for r in new if r.get("status") == "active")


def disable_rule(vault: str | Path, rule_id: str) -> bool:
    """Rollback một luật học được (status → disabled). Trả False nếu không thấy id."""
    rules = load_rules(vault)
    hit = False
    for r in rules:
        if r.get("id") == rule_id:
            r["status"] = "disabled"
            hit = True
    if hit:
        save_rules(vault, rules)
    return hit


def autofix(vault: str | Path) -> dict:
    """Layer 1 (0 LLM, AN TOÀN): rebuild index (sửa index_inconsistency) rồi verify_close.
    KHÔNG tự xoá dangling link — [[X]] có thể là forward-link cố ý (đánh dấu trang sẽ viết);
    dangling để `lint`/người xử lý. Trả {reindexed, closed}."""
    from . import wiki

    wiki.rebuild_index(vault)
    closed = verify_close(vault)
    return {"reindexed": True, "closed": closed}


_FACT_CHECK_PROMPT = (
    "Đối chiếu TRANG WIKI với NGUỒN. CHỈ liệt kê claim bạn CHẮC CHẮN không có trong nguồn — "
    "số liệu/tên/ngày/quan hệ BỊA rõ ràng. BỎ QUA diễn giải, tóm tắt, hay claim chỉ khác CÁCH "
    "NÓI; NGHI NGỜ (kể cả do nguồn có thể chưa đầy đủ) thì coi là CÓ căn cứ. Tối đa 3 claim, mỗi "
    "dòng '- '. Nếu mọi claim đều có căn cứ (hoặc không chắc), trả DUY NHẤT 'OK'."
    "\n\n# NGUỒN\n{src}\n\n# TRANG WIKI\n{page}"
)


def _sources_text(vault: str | Path, page) -> str:
    """Gộp nội dung các nguồn raw mà trang trích dẫn (frontmatter sources) → đối chiếu fact."""
    from . import wiki

    raws = {n.title: n for n in wiki.all_notes_outside_wiki(vault)}
    out: list[str] = []
    for s in page.meta.get("sources") or []:
        slug = str(s).split("|")[0].strip("[] ")
        n = raws.get(slug)
        if n:
            out.append(n.body[:4000])   # nới (cũ 1500): claim ở CUỐI nguồn hay bị cờ oan
    return "\n\n".join(out)


def verify_facts_llm(vault: str | Path, *, limit: int = 10) -> dict:
    """Layer-2 (LLM opt-in, task=cheap): trang CÓ nguồn → LLM đối chiếu claim vs nguồn → gắn cờ
    `unsupported_fact` vào sổ. Tốn token (1 call/trang) → có `limit`. Trả {checked, flagged}."""
    from . import llm, wiki

    today = datetime.datetime.now().date().isoformat()
    pages = [
        p for p in wiki.iter_wiki_pages(vault)
        if wiki._is_active(p) and p.meta.get("sources")
    ]
    book = {e.id: e for e in load_book(vault)}
    checked = flagged = 0
    for p in pages[:limit]:
        src_txt = _sources_text(vault, p)
        if not src_txt:
            continue
        checked += 1
        try:
            # Cửa sổ rộng (cũ 3000/2000) chống dương-tính-giả do CẮT nguồn — Gemini flash 1M ctx.
            out = llm.complete(
                _FACT_CHECK_PROMPT.format(src=src_txt[:12000], page=p.body[:4000]), task="cheap",
            ).strip()
        except Exception:  # noqa: BLE001 — LLM lỗi → bỏ qua trang này
            continue
        if not out or out.upper().startswith("OK"):
            continue
        for ln in out.splitlines()[:3]:
            claim = ln.strip("-•* ").strip()
            if not claim or claim.upper() == "OK":
                continue
            eid = _eid("unsupported_fact", p.title, claim)
            if eid not in book:
                book[eid] = ErrorEntry(
                    id=eid, category="unsupported_fact", page=p.title, detail=claim,
                    first_seen=today, last_seen=today,
                )
                flagged += 1
    save_book(vault, list(book.values()))
    return {"checked": checked, "flagged": flagged}


def report(vault: str | Path) -> str:
    """Báo cáo markdown: lỗi mở theo category + luật đang inject vào ingest."""
    book = load_book(vault)
    by_cat: dict[str, list[ErrorEntry]] = {}
    for e in book:
        if e.status == "open":
            by_cat.setdefault(e.category, []).append(e)
    lines = [
        "# Error Book — sổ lỗi tự-tiến-hoá (LLM-Wiki SOTA)",
        "",
        f"> `sb wiki errorbook` · {datetime.date.today().isoformat()} · "
        f"{sum(len(v) for v in by_cat.values())} lỗi mở / {len(book)} tổng · 0 LLM.",
        "",
        "## Lỗi mở theo loại (taxonomy 7 loại)",
        "| Loại | Số | Ví dụ |",
        "|---|---:|---|",
    ]
    for cat in _RULES:
        items = by_cat.get(cat, [])
        ex = items[0].detail[:60] if items else "—"
        lines.append(f"| {cat} | {len(items)} | {ex} |")
    cons = open_constraints(vault)
    lines += [
        "",
        "## Luật đang INJECT vào compile prompt (constraint injection)",
        "> Mỗi lần `ingest`, các luật này được nhét vào prompt để LLM tránh lặp lỗi:",
        "",
    ]
    lines += [f"- {c}" for c in cons] or ["- (chưa có luật mở)"]
    learned = load_rules(vault)
    if learned:
        lines += ["", "## Luật HỌC được (designer kiểu MemSkill — `--evolve`)",
                  f"> Nạp tối đa {LEARNED_TOP_K} luật hợp nguồn nhất mỗi lần ingest. Tắt: "
                  "`sb wiki errorbook --disable-rule <id>`.", "",
                  "| id | Trạng thái | Δ độ phủ | Luật |", "|---|---|---:|---|"]
        lines += [f"| {r.get('id', '?')} | {r.get('status', '?')} | {r.get('delta', '—')} | "
                  f"{r['rule'][:110].replace('|', '/')} |" for r in learned]
    return "\n".join(lines) + "\n"
