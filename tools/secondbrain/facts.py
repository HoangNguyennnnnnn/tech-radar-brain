"""2-phase ingest helpers (WiCER / Online-WiCER style).

Phase 1 — ``extract_facts``: chunk raw → atomic fact sentences + source_ref (task=cheap).
Phase 2 — ``compile_from_facts``: wiki pages from fact list (task=compile).

Không trần số chunk / số fact / độ dài nguồn — model 1M ctx chịu được; raw Inbox vẫn đủ để fallback.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

# Kích thước cửa sổ chunk (chia để extract song song / ổn định) — KHÔNG phải trần cắt mất đuôi.
CHUNK_CHARS = 8000
CHUNK_OVERLAP = 400


def chunk_text(
    text: str,
    *,
    max_chars: int = CHUNK_CHARS,
    overlap: int = CHUNK_OVERLAP,
    max_chunks: int | None = None,
) -> list[str]:
    """Chia raw thành đoạn chồng lấn; ``max_chunks=None`` = không trần số đoạn."""
    text = (text or "").strip()
    if not text:
        return []
    if len(text) <= max_chars:
        return [text]
    chunks: list[str] = []
    start = 0
    n = len(text)
    while start < n:
        if max_chunks is not None and len(chunks) >= max_chunks:
            break
        end = min(start + max_chars, n)
        if end < n:
            window = text[start:end]
            cut = max(window.rfind("\n\n"), window.rfind("\n"), window.rfind(". "))
            if cut >= max_chars // 3:
                end = start + cut + 1
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= n:
            break
        start = max(end - overlap, start + 1)
    return chunks


def _parse_facts_json(raw: str) -> list[dict[str, str]]:
    """Bóc JSON list từ output LLM (chịu fence ```json). Không trần số fact."""
    s = (raw or "").strip()
    if not s:
        return []
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", s)
    if m:
        s = m.group(1).strip()
    if not s.startswith("["):
        i, j = s.find("["), s.rfind("]")
        if i >= 0 and j > i:
            s = s[i : j + 1]
    # LaTeX trong JSON: LLM hay viết `\text`, `\frac`, `\{` KHÔNG nhân đôi '\' → (a) `\t`/`\f`/`\b`
    # hợp lệ nhưng thành ký tự điều khiển (hỏng công thức âm thầm), (b) `\{`, `\;` sai cú pháp → cả
    # đoạn rơi xuống chế độ đọc-từng-dòng ra fact rác '"fact": "…' (A-MEM 2026-12-05: 2 đoạn chỉ
    # còn 1 fact). Lệnh LaTeX ≥2 chữ cái luôn nhân đôi; '\' lẻ còn lại chỉ sửa khi parse lỗi.
    s = re.sub(r"(?<!\\)((?:\\\\)*)\\(?=[A-Za-z]{2})", r"\1\\\\", s)
    try:
        data = json.loads(s)
    except json.JSONDecodeError:
        try:
            data = json.loads(re.sub(r'(?<!\\)((?:\\\\)*)\\(?![\\"/bfnrtu])', r"\1\\\\", s))
        except json.JSONDecodeError:
            data = None
    if data is None:
        out = []
        for ln in (raw or "").splitlines():
            t = ln.strip().lstrip("-*• ").strip()
            if len(t) > 20:
                out.append({"entity": "", "fact": t, "category": "claim"})
        return out
    if not isinstance(data, list):
        return []
    facts: list[dict[str, str]] = []
    for item in data:
        if isinstance(item, str) and item.strip():
            facts.append({"entity": "", "fact": item.strip(), "category": "claim"})
            continue
        if not isinstance(item, dict):
            continue
        fact = str(item.get("fact") or item.get("text") or "").strip()
        if not fact:
            continue
        facts.append({
            "entity": str(item.get("entity") or "").strip(),
            "fact": fact,
            "category": str(item.get("category") or "claim").strip() or "claim",
        })
    return facts


def extract_facts_from_chunk(
    chunk: str, source_ref: str, source_title: str = ""
) -> list[dict[str, Any]] | None:
    """Phase 1a: LLM trích fact từ 1 chunk (task=cheap) — diễn giải tiếng Việt.

    ``source_title`` neo CHỦ ĐỀ để LỌC ví dụ minh hoạ: paper hay dùng sự kiện lịch sử/nhân vật/
    câu hỏi mẫu để DEMO phương pháp (vd CoVe dùng 'Chiến tranh Mỹ–Mexico' minh hoạ verify) →
    extractor cũ 'trích MỌI fact' biến chúng thành trang off-topic. Nay BỎ QUA nội dung minh hoạ.
    """
    from . import llm

    topic = f' về CHỦ ĐỀ "{source_title}"' if source_title else ""
    prompt = (
        f"Trích fact quan trọng{topic} từ đoạn văn (paper/note). Mỗi fact = 1 câu tiếng Việt, "
        "giữ thuật ngữ/định danh/số liệu/công thức gốc (LaTeX nếu có). "
        "Công thức trong fact dùng LaTeX inline $...$ (vd $\\theta$, $V_\\theta(z_t)$).\n"
        "BỎ QUA nội dung chỉ để MINH HOẠ, KHÔNG thuộc chủ đề: ví dụ/giai thoại/phép loại suy, "
        "câu hỏi mẫu, dữ liệu demo (vd sự kiện lịch sử, nhân vật, trận đánh, thành phố dùng LÀM "
        "VÍ DỤ cho phương pháp/benchmark). Nếu một 'fact' chỉ minh hoạ CÁCH phương pháp hoạt "
        "động (không phải tri thức của tài liệu) → ĐỪNG trích.\n"
        "BẢNG kết quả (dòng bắt đầu bằng '|'): MỖI hàng có số → 1 fact nêu đủ tên hàng + tên cột "
        "+ giá trị (vd 'Mem0 trên LOCOMO Multi-Hop: F1 28.64, J 51.15'). KHÔNG gộp cả bảng thành "
        "1 câu chung chung.\n"
        "Trả về CHỈ JSON array (trong chuỗi JSON nhân đôi '\\' của LaTeX: \"$\\\\frac{a}{b}$\"):\n"
        '[{"entity":"...","fact":"...","category":"metric|method|claim|result"}]\n\n'
        f"# Đoạn nguồn\n{chunk}\n"
    )
    try:
        raw = llm.complete(prompt, task="cheap")
    except Exception:  # noqa: BLE001 — báo LỖI (None) khác với 'đoạn không có fact' ([])
        return None
    return [{**f, "source_ref": source_ref} for f in _parse_facts_json(raw)]


def extract_facts(
    body: str,
    *,
    source_id: str = "src",
    source_title: str = "",
    max_chunks: int | None = None,
    failed: list[int] | None = None,
) -> list[dict[str, Any]]:
    """Phase 1: chunk → extract toàn bộ. Dedup gần đúng; không trần số fact.

    ``source_title`` truyền xuống mỗi chunk → LỌC ví dụ minh hoạ off-topic (xem hàm chunk ở trên).
    Đoạn LỖI (LLM hỏng/hết quota) hoặc ra 0 fact → thử lại 1 lần; vẫn lỗi → ghi số đoạn vào
    ``failed`` để caller BÁO + không neo hash. Trước đây đoạn lỗi = [] im lặng: Mem0 mất 3/8 đoạn,
    A-MEM 4/10 đoạn (2026-12-05) mà độ phủ vẫn trông 67–82% (đo trên fact CÒN LẠI).
    """
    chunks = chunk_text(body, max_chunks=max_chunks)
    if not chunks:
        return []
    all_facts: list[dict[str, Any]] = []
    seen: set[str] = set()
    for i, ch in enumerate(chunks):
        ref = f"{source_id}#chunk_{i}"
        got = extract_facts_from_chunk(ch, ref, source_title)
        if not got:
            got = extract_facts_from_chunk(ch, ref, source_title) or got
        if got is None and failed is not None:
            failed.append(i)
        for f in got or []:
            key = re.sub(r"\s+", " ", f["fact"].lower())[:160]
            if key in seen:
                continue
            seen.add(key)
            all_facts.append(f)
    return all_facts


def facts_to_note_body(facts: list[dict[str, Any]]) -> str:
    """Gói fact list thành 'nguồn' cho WiCER probe/diagnose."""
    lines = []
    for i, f in enumerate(facts, 1):
        ent = f.get("entity") or ""
        prefix = f"**{ent}**: " if ent else ""
        ref = f.get("source_ref") or ""
        lines.append(f"{i}. {prefix}{f.get('fact', '')}  _(src: {ref})_")
    return "# Extracted facts\n\n" + "\n".join(lines)


def format_facts_for_compile(facts: list[dict[str, Any]]) -> str:
    lines = []
    for i, f in enumerate(facts, 1):
        ent = f.get("entity") or "?"
        ref = f.get("source_ref") or ""
        lines.append(f"{i}. [{ent}] {f.get('fact', '')}  ^{{ref:{ref}}}")
    return "\n".join(lines)


def compile_prompt_from_facts(
    facts: list[dict[str, Any]],
    existing_titles: list[str],
    pinned: list[str],
    constraints: list[str] | None = None,
) -> str:
    """Phase 2 prompt: biên dịch wiki TỪ toàn bộ fact list."""
    avail = ", ".join(f"[[{t}]]" for t in sorted(existing_titles)) or "(chưa có trang nào)"
    pin_block = ""
    if pinned:
        pin_block = (
            "\n# BẮT BUỘC giữ các fact sau (nguồn có, đừng bỏ sót):\n"
            + "\n".join(f"- {f}" for f in pinned) + "\n"
        )
    con_block = ""
    if constraints:
        con_block = (
            "\n# LUẬT TRÁNH LỖI (rút từ lỗi đã gặp — TUÂN THỦ nghiêm):\n"
            + "\n".join(f"- {c}" for c in constraints) + "\n"
        )
    fact_block = format_facts_for_compile(facts)
    return (
        "Bạn là người bảo trì wiki theo pattern LLM-Wiki (Karpathy). "
        "Biên dịch các FACT dưới đây thành 1 HOẶC NHIỀU trang wiki liên kết chéo.\n"
        "- 1 trang Anchor (chủ đề chính). Trang Sub-concept riêng khi: "
        "Reusability ✅ + Named ✅ + ≥300 từ + Scope tổng quát (≥3/4 → tách). "
        "KHÔNG tách theo section, KHÔNG mỗi claim=1 trang.\n"
        "- TÍCH HỢP **MỌI** fact vào narrative tiếng Việt — không bỏ sót số liệu/công thức/tên.\n"
        "- CẤM tạo header `## Facts`, `## Narrative`, `## Extracted facts` (dump list).\n"
        "- Chia `##` theo CHỦ ĐỀ (Phương pháp, Kết quả, Liên quan…), không theo pipeline.\n"
        "- Giữ số liệu/benchmark ĐÚNG; công thức display `\\[...\\]` (hoặc `$$` riêng dòng); "
        "inline `$...$`. Subscript: `\\theta`, `\\mathrm{JVP}_{sg}`, `u_\\theta` — "
        "KHÔNG viết dính chữ (tránh JVPsg, uθ, JVP{sg}).\n"
        "- Bảng markdown cho so sánh số liệu khi có nhiều biến thể model.\n"
        "- Nối [[Tên trang]] CHỈ khi đích có trong danh sách ĐÃ CÓ hoặc trang bạn tạo cùng lần.\n"
        "- KHÔNG bịa fact ngoài danh sách; KHÔNG lặp bullet trùng nghĩa.\n"
        f"\n# Trang ĐÃ CÓ:\n{avail}\n"
        f"{pin_block}{con_block}"
        f"\n# FACTS (ràng buộc — tích hợp vào narrative, không dump list):\n{fact_block}\n\n"
        "TRẢ VỀ đúng format, mỗi trang một khối:\n"
        "=== PAGE: <Tên trang> ===\n"
        "<body markdown tiếng Việt + [[link]] + bảng/công thức LaTeX>\n"
    )


# ── Phase 2 ĐỆ QUY cho nguồn nhiều fact (Recursive Language Models, arXiv 2512.24601, NeurIPS 2026)
# Một lời gọi viết MỌI trang từ vài trăm fact thì bị trần output → trang bị nén (ca lịch sử: paper
# 65 KB thành 1 trang 4 KB, giữ 4/99 số). RLM: coi nguồn là môi trường, phân rã bằng chương trình
# rồi gọi con trên từng lát → lời gọi 1 LẬP DÀN TRANG (gán từng fact cho đúng một trang), rồi MỖI
# trang một lời gọi con chỉ thấy fact của nó.
RECURSIVE_MIN_FACTS = 40
MAX_PLANNED_PAGES = 12
# Nhóm fact KHÔNG viết thành trang (trích dẫn, ví dụ minh hoạ, chi tiết vụn). Thử vá HippoRAG
# 2026-12-02: thiếu nhóm này → dàn trang đẻ 'Knowledge Graph and Retrieval Literature References',
# 'Geographical and Contextual Entities' — đúng loại trang rác "mỗi claim một trang".
SKIP_TITLE = "_BỎ_QUA"


# Fact là MỤC TÀI LIỆU THAM KHẢO / lời cảm ơn tài trợ — bước trích (Phase 1) hay vơ cả danh mục
# tham khảo của paper. Đo HippoRAG 2026-12-02: ~60% fact đã lưu là loại này → (1) dàn trang đẻ trang
# rác 'Literature References'; (2) độ phủ tính trên cả chúng nên PHÓNG ĐẠI mức mất kiến thức.
_REF_RE = re.compile(
    r"\bet al\b|và cộng sự|\barxiv(?:[:\s]|\.org)|\bpreprint\b|\bproceedings\b|kỷ yếu|"
    r"\bdoi:|\bauthored\b|\bsupported in part by\b|\bgrant(?:s)?\b|tài trợ|\bfunded by\b|"
    r"\b(?:published|presented)\b[^.]{0,120}\b(?:19|20)\d{2}\b",
    re.I,
)


def is_reference_fact(fact: dict[str, Any]) -> bool:
    """Fact chỉ là trích dẫn tài liệu / tài trợ (không phải kiến thức của nguồn) — 0 LLM."""
    return bool(_REF_RE.search(str(fact.get("fact", ""))))


def substantive(facts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Fact KIẾN THỨC (bỏ trích dẫn/tài trợ) — mẫu số đúng cho độ phủ và đầu vào lập dàn trang."""
    return [f for f in facts if not is_reference_fact(f)]


def plan_prompt(
    facts: list[dict[str, Any]], existing_titles: list[str], constraints: list[str] | None = None,
) -> str:
    """Lời gọi 1: lập dàn trang — CHỈ phân nhóm fact, chưa viết chữ nào."""
    avail = ", ".join(sorted(existing_titles)[:300]) or "(chưa có trang nào)"
    con = ("\n# LUẬT TRÁNH LỖI:\n" + "\n".join(f"- {c}" for c in constraints) + "\n"
           if constraints else "")
    lines = "\n".join(f"{i}. [{f.get('entity') or '?'}] {str(f.get('fact', ''))[:200]}"
                      for i, f in enumerate(facts, 1))
    return (
        "Bạn lập DÀN TRANG wiki (pattern LLM-Wiki) cho các FACT dưới đây — CHƯA viết nội dung.\n"
        "- Trang ĐẦU là Anchor (chủ đề chính của nguồn). Thêm trang khái niệm con khi khái niệm "
        "có TÊN RIÊNG (method/dataset/tool) hoặc đủ rộng để nguồn khác cũng nhắc; tách theo "
        f"KHÁI NIỆM, không theo section; tối đa {MAX_PLANNED_PAGES} trang.\n"
        "- Tên trang = tên khái niệm tự nhiên, KHÔNG phải nguyên tiêu đề paper. Trùng khái niệm "
        "với trang ĐÃ CÓ → dùng đúng tên đó.\n"
        "- GÁN MỖI fact (theo số thứ tự) vào ĐÚNG MỘT trang hợp nhất.\n"
        f"- CHỈ khi CHẮC fact là ví dụ minh hoạ (nhân vật/địa danh/câu hỏi mẫu dùng làm ví dụ) "
        f"hoặc trích dẫn tài liệu → gán vào trang đặc biệt \"{SKIP_TITLE}\" (không viết). Fact về "
        "phương pháp, công thức, cấu hình/thiết lập thí nghiệm, kết quả, hạn chế → PHẢI gán vào "
        "trang thật. KHÔNG tạo trang kiểu 'Tài liệu tham khảo', 'Các thực thể ví dụ'.\n"
        f"{con}\n# Trang ĐÃ CÓ: {avail}\n\n# FACTS\n{lines}\n\n"
        'Trả DUY NHẤT JSON: [{"title": "...", "role": "anchor|sub|entity", "facts": [1, 2]}]\n'
    )


def parse_plan(raw: str, n_facts: int) -> list[dict[str, Any]]:
    """Dàn trang hợp lệ hoặc [] (→ caller rơi về một lời gọi như cũ). Mỗi fact thuộc ĐÚNG một
    trang (trang đầu thắng khi trùng); fact bị sót gom vào Anchor — không fact nào rơi khỏi đợt."""
    from . import llm

    data = llm.parse_json(raw, list)
    if not isinstance(data, list):
        return []
    plan: list[dict[str, Any]] = []
    used: set[int] = set()
    titles: set[str] = set()
    for item in data:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        skip = title.upper() == SKIP_TITLE
        if not title or title.lower() in titles or (len(plan) >= MAX_PLANNED_PAGES and not skip):
            continue
        idx = []
        for v in item.get("facts") or []:
            try:
                i = int(v)
            except (TypeError, ValueError):
                continue
            if 1 <= i <= n_facts and i not in used:
                used.add(i)
                idx.append(i)
        titles.add(title.lower())
        if not skip:                       # fact nhóm bỏ qua: đã "dùng" nhưng không thành trang
            plan.append({"title": title, "role": str(item.get("role") or "sub"), "facts": idx})
    if not plan:
        return []
    plan[0]["facts"] += [i for i in range(1, n_facts + 1) if i not in used]
    return [p for p in plan if p["facts"]]


def compile_page_prompt(
    title: str, role: str, facts: list[dict[str, Any]], sibling_titles: list[str],
    existing_titles: list[str], constraints: list[str] | None = None,
) -> str:
    """Lời gọi con: viết ĐÚNG một trang `title` chỉ từ fact của nó."""
    con = ("\n# LUẬT TRÁNH LỖI (TUÂN THỦ nghiêm):\n" + "\n".join(f"- {c}" for c in constraints)
           + "\n" if constraints else "")
    linkable = ", ".join(f"[[{t}]]" for t in [*sibling_titles, *sorted(existing_titles)[:300]])
    return (
        f"Viết ĐÚNG MỘT trang wiki tên «{title}» (vai trò: {role}) theo pattern LLM-Wiki, CHỈ từ "
        "các FACT dưới đây.\n"
        "- TÍCH HỢP **MỌI** fact vào narrative tiếng Việt, giữ thuật ngữ Anh; KHÔNG bỏ sót số "
        "liệu/công thức/tên; KHÔNG bịa fact ngoài danh sách.\n"
        "- Giữ số liệu ĐÚNG; công thức display `\\[...\\]`, inline `$...$`; bảng markdown khi so "
        "sánh nhiều biến thể.\n"
        "- Chia `##` theo chủ đề; CẤM header `## Facts`/`## Narrative`. Không frontmatter.\n"
        f"- Nối [[Tên trang]] CHỈ tới các trang sau (trang cùng đợt trước): {linkable or '(không)'}"
        f".\n{con}\n# FACTS\n{format_facts_for_compile(facts)}\n\n"
        "TRẢ VỀ chỉ thân trang markdown."
    )


_METRIC_NUM = re.compile(r"\d+(?:[.,]\d+)?")
_FORMULA = re.compile(r"\$[^$\n]+\$")


def _metric_nums(text: str) -> set[str]:
    """Số kiểu 'metric/benchmark' (thứ HAY bị rụng khi tóm tắt): thập phân HOẶC ≥2 chữ số.

    Bỏ số 1 chữ số (nhiễu: 'bước 1', '3 tầng'); giữ '1.72', '91', '256' — đúng loại eval/FID.
    Dấu nghìn về một dạng: '16,900' ≡ '16 900' ≡ '16900' (fact LLM viết kiểu Việt '16 900' còn
    trang/nguồn viết '16,900' → trước đây báo mất oan). Chỉ nối khoảng trắng khi nhóm trái 1–2
    chữ số, để danh sách '128 256 512' không bị nối thành một số.
    """
    text = text.replace("{,}", ",")                       # LaTeX '98{,}844' = 98,844
    text = re.sub(r"(?<![\d.,])(\d{1,2})[   ](\d{3})(?![\d.,])", r"\1\2", text)
    text = re.sub(r"(\d)[  ](\d{3})(?!\d)", r"\1\2", text)
    out = set()
    for m in _METRIC_NUM.findall(text):
        if re.fullmatch(r"\d{1,3},\d{3}", m):
            m = m.replace(",", "")                          # '16,900' = mười sáu nghìn
        if "." in m or "," in m or len(m) >= 2:
            out.add(m)
    return out


def coverage(
    facts: list[dict[str, Any]], pages_text: str, *, min_word_overlap: float = 0.5,
) -> tuple[int, list[dict[str, Any]]]:
    """0-LLM anti-loss guard: fact nào KHÔNG vào được trang wiki đã biên dịch → coi là MẤT.

    Ưu tiên tín hiệu HAY-RỤNG nhất: SỐ benchmark + CÔNG THỨC $…$. Một fact bị coi MISSING khi:
      · có số-metric / công thức mà pages KHÔNG chứa (mất định lượng — nghiêm trọng), HOẶC
      · fact thuần chữ mà <``min_word_overlap`` từ-có-nghĩa của nó xuất hiện trong pages.
    Thiên GIỮ (ít báo oan): chỉ chốt MISSING khi bằng chứng rõ. Trả (số_covered, list_missing).
    """
    from .wiki.consolidation import _math_covered, _math_set

    ptext = re.sub(r"\s+", " ", (pages_text or "")).lower()
    pnums = _metric_nums(pages_text or "")
    # Công thức so SAU CHUẨN HOÁ + khớp chứa-nhau (cùng hàm với source_coverage): so chuỗi LaTeX
    # y nguyên thì `$e_{q}=f_{\text{enc}}(q)$` ≠ `\[ e_{q} = f_{\text{enc}}(q) \]` → báo mất oan.
    pmath = _math_set(pages_text or "")
    missing: list[dict[str, Any]] = []
    for f in facts:
        ft = str(f.get("fact", ""))
        if not ft.strip():
            continue
        fmath = _math_set(ft)
        if (_metric_nums(ft) - pnums) or _math_covered(fmath, pmath) < len(fmath):
            missing.append(f)                              # số/công thức mới KHÔNG có trong trang
            continue
        words = {w for w in re.findall(r"\w+", ft.lower()) if len(w) >= 4}
        if words and sum(1 for w in words if w in ptext) / len(words) < min_word_overlap:
            missing.append(f)                              # fact chữ gần như biến mất khỏi trang
    return len(facts) - len(missing), missing


def save_source_facts(vault: Path, key: str, facts: list[dict[str, Any]]) -> Path:
    """Lưu fact list bền để WiCER / audit (`_Wiki/_meta/.source_facts/`)."""
    d = vault / "_Wiki" / "_meta" / ".source_facts"
    d.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^\w.\-]+", "_", key)[:120] or "src"
    path = d / f"{safe}.json"
    path.write_text(
        json.dumps({"key": key, "facts": facts}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return path


def load_source_facts(vault: Path, key: str) -> list[dict[str, Any]]:
    safe = re.sub(r"[^\w.\-]+", "_", key)[:120] or "src"
    path = vault / "_Wiki" / "_meta" / ".source_facts" / f"{safe}.json"
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        facts = data.get("facts") if isinstance(data, dict) else data
        return list(facts) if isinstance(facts, list) else []
    except (OSError, json.JSONDecodeError, TypeError):
        return []
