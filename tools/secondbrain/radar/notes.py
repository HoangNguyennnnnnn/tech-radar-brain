"""Chủ đề 2 lớp: parse output LLM → note TÓM TẮT ↔ note CHI TIẾT (zero-loss), decay."""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import date
from pathlib import Path

_NOTES_PROMPT = """Bạn là biên tập viên tin công nghệ/AI người Việt, xây "bộ não" giúp người đọc \
NẮM THÔNG TIN nhanh và chính xác. CHỈ tổng hợp THÔNG TIN — KHÔNG gợi ý ý tưởng kinh doanh, KHÔNG \
lời khuyên hay chiến lược. Dưới đây là các tin (đánh số, phần lớn tiếng Anh).

NHIỆM VỤ: GOM tin liên quan thành các CHỦ ĐỀ (tự quyết số lượng; tin lẻ đứng riêng được, nhiều tin \
cùng mảng gộp 1 chủ đề, 1 tin có thể ở >1 chủ đề). Mỗi chủ đề viết TIẾNG VIỆT, mở đầu \
'### <Tên chủ đề>', mỗi nhãn xuống dòng riêng (nội dung có thể nhiều dòng / nhiều gạch đầu dòng):

### <Tên chủ đề ngắn, cụ thể>
BÀI: <số thứ tự các tin thuộc chủ đề, vd 2, 5, 9>
LOẠI: <thông tin|xu hướng|vấn đề|nghiên cứu>
TỪ KHOÁ: <3–6 tên riêng/công nghệ NGẮN nổi bật trong chủ đề, cách nhau dấu phẩy — vd: OpenAI, \
Claude Code, AI Agent, GhostApproval. Dùng làm alias nối wiki-link giữa các trang>
VẤN ĐỀ: <CHỈ khi LOẠI = vấn đề: 1–3 gạch đầu dòng, mỗi dòng nêu RÕ một sự cố / rủi ro / hạn chế \
CÒN TỒN TẠI mà các tin phản ánh (cái gì đang hỏng hoặc chưa giải quyết được, ai bị ảnh hưởng). \
LOẠI khác → ghi '—'>
ĐIỂM CHÍNH:
- <3–6 gạch đầu dòng CÔ ĐỌNG NHẤT: ý cốt lõi, số liệu, tên công ty/sản phẩm — đủ để nắm tin ngay \
mà chưa cần đọc thêm>
CHI TIẾT:
<bản tổng hợp ĐẦY ĐỦ, mạch lạc (nhiều đoạn / gạch đầu dòng) cho người muốn hiểu sâu: bối cảnh, \
diễn biến, số liệu, các bên liên quan, công nghệ/sản phẩm cụ thể, điều đáng theo dõi tiếp>

ĐIỂM CHÍNH = bản RÚT GỌN; CHI TIẾT = bản ĐẦY ĐỦ của cùng chủ đề. Chỉ dựa trên tin, KHÔNG bịa số \
liệu/tên riêng, KHÔNG đưa ý tưởng hay lời khuyên kinh doanh.

LOẠI — chọn đúng nghĩa:
- thông tin: ra mắt / cập nhật sản phẩm, công cụ, dự án, mô hình.
- xu hướng: nhiều tin cùng cho thấy một hướng chuyển dịch.
- nghiên cứu: paper / kết quả nghiên cứu.
- vấn đề: sự cố, lỗ hổng bị khai thác, rủi ro, tranh cãi, hạn chế CÒN TỒN TẠI — BẮT BUỘC điền \
VẤN ĐỀ. Tin chỉ GIỚI THIỆU công cụ (kể cả công cụ bảo mật, công cụ "giải quyết vấn đề X") là \
'thông tin', KHÔNG phải 'vấn đề'.
MỌI tin đều phải thuộc ≥1 chủ đề (tin lẻ đứng riêng 1 chủ đề cũng được).
TÊN CHỦ ĐỀ: KHÔNG đánh số ('1.', '2)'…), KHÔNG tên chung chung kiểu 'Ứng dụng AI' hay 'Tối ưu \
hoá mô hình' — gọi đúng phạm vi cụ thể. MỘT chủ đề = MỘT phạm vi: KHÔNG ghép hai mảng không \
liên quan bằng 'và'/'&' (vd 'nhận dạng tiếng nói và dự báo ô nhiễm') — tin khác mảng thì tách \
chủ đề riêng.

{digest}
"""


_KINDS = {"thông tin", "xu hướng", "vấn đề", "nghiên cứu"}
_EMPTY = {"", "—", "-", "–", "none", "n/a", "không", "không có"}
_CLUSTER_LABELS = {
    "BÀI": "articles", "LOẠI": "kind",
    # cả 2 chính tả — LLM hay tự "chuẩn hoá" KHOÁ → KHÓA dù prompt viết KHOÁ
    "TỪ KHOÁ": "keywords", "TỪ KHÓA": "keywords",
    "VẤN ĐỀ": "problem",
    "ĐIỂM CHÍNH": "points", "CHI TIẾT": "detail",
}


_PROSE_KEYS = ("points", "detail", "problem")

# Số thứ tự đầu tên chủ đề ("1. …", "2) …", "Chủ đề 3: …") — model dự phòng yếu (flash-lite) hay
# trả danh sách đánh số → thành tên file "Radar — 1. Hệ thống AI…" (đêm 2026-12-04: 6 trang).
# Bắt buộc có khoảng trắng sau dấu → không đụng "3D …", "5G …", "1.5B …", "2026: …" (>3 chữ số).
_TITLE_NUM_RE = re.compile(
    r"^\s*(?:(?:chủ đề|topic)\s*)?(?:#?\d{1,3}|[IVX]{1,4})\s*[.)\]:：\-–—]\s+", re.IGNORECASE)


def _clean_title(title: str) -> str:
    """Bỏ **đậm**, <…> và số thứ tự đầu dòng khỏi tên chủ đề LLM trả về."""
    t = (title or "").strip().strip("*<> ").strip()
    return _TITLE_NUM_RE.sub("", t).strip().strip("*<> ").strip()


# ── Nhãn ⚠️ Vấn đề phải CÓ VẤN ĐỀ THẬT ───────────────────────────────────────────────────────────
# Đo radar-vault 2026-12-02: 83 trang ⚠️ nhưng phần lớn chỉ là danh sách công cụ (self-hosted,
# tiện ích desktop, red-team…) — LLM gắn LOẠI tự do, không gì kiểm. Bất biến mới (kiểm được, 0 LLM):
#   ⚠️ ⇔ trang có mục '## Vấn đề' với ≥1 dòng nêu vấn đề được báo trong `_PROBLEM_TTL_DAYS` ngày.
# LLM phải ĐIỀN trường VẤN ĐỀ mới được nhận LOẠI 'vấn đề'; trống → hạ về 'thông tin'. Mỗi dòng mang
# ngày → vấn đề cũ không còn ai nhắc tự hết ⚠️ (vẫn giữ dòng làm lịch sử, 0 mất mát).
_PROBLEM_HEADER = "## Vấn đề"
_PROBLEM_TTL_DAYS = 60
_PROBLEM_LINE_RE = re.compile(r"^-\s+(.*?)(?:\s+·\s+🗓\s+(\d{4}-\d{2}-\d{2}))?\s*$")
_BULLET_RE = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+")


def _problem_items(text: str) -> list[str]:
    """Văn bản trường VẤN ĐỀ (gạch đầu dòng hoặc 1 đoạn) → danh sách câu vấn đề (bỏ rỗng/'—')."""
    items: list[str] = []
    for ln in (text or "").splitlines():
        t = _BULLET_RE.sub("", ln).strip()
        if t and t.lower() not in _EMPTY:
            items.append(t)
    return items


def _parse_problem_line(ln: str) -> tuple[str, str]:
    """'- <vấn đề> · 🗓 YYYY-MM-DD' → (vấn đề, ngày | '')."""
    m = _PROBLEM_LINE_RE.match(ln.strip())
    if not m:
        return _BULLET_RE.sub("", ln).strip(), ""
    return m.group(1).strip(), m.group(2) or ""


def _merge_problems(old_lines: list[str], new_text: str, today: str) -> list[str]:
    """Union dòng vấn đề cũ + mới (so theo nội dung chuẩn hoá). Báo lại → làm mới ngày.

    0 mất mát: dòng cũ không bao giờ bị xoá."""
    def key(t: str) -> str:
        return re.sub(r"\s+", " ", t).strip().rstrip(".").lower()

    rows: list[list[str]] = []
    idx: dict[str, int] = {}
    for ln in old_lines:
        if not ln.strip().startswith("-"):
            continue
        text, d = _parse_problem_line(ln)
        if text and key(text) not in idx:
            idx[key(text)] = len(rows)
            rows.append([text, d])
    for t in _problem_items(new_text):
        k = key(t)
        if k in idx:
            rows[idx[k]][1] = today
        else:
            idx[k] = len(rows)
            rows.append([t, today])
    return [f"- {t} · 🗓 {d}" if d else f"- {t}" for t, d in rows]


def _union_problem_lines(a: list[str], b: list[str]) -> list[str]:
    """Union 2 danh sách dòng vấn đề (đã có ngày) theo nội dung; trùng → giữ ngày MỚI hơn."""
    def key(t: str) -> str:
        return re.sub(r"\s+", " ", t).strip().rstrip(".").lower()

    rows: list[list[str]] = []
    idx: dict[str, int] = {}
    for ln in [*a, *b]:
        if not ln.strip().startswith("-"):
            continue
        text, d = _parse_problem_line(ln)
        if not text:
            continue
        k = key(text)
        if k in idx:
            if d > rows[idx[k]][1]:
                rows[idx[k]][1] = d
        else:
            idx[k] = len(rows)
            rows.append([text, d])
    return [f"- {t} · 🗓 {d}" if d else f"- {t}" for t, d in rows]


def _has_recent_problem(lines: list[str], today, ttl_days: int = _PROBLEM_TTL_DAYS) -> bool:
    """Có ≥1 dòng vấn đề còn hạn (≤ ttl ngày; dòng không ghi ngày coi như còn hạn)."""
    if isinstance(today, str):
        today = date.fromisoformat(today)
    for ln in lines:
        if not ln.strip().startswith("-"):
            continue
        text, d = _parse_problem_line(ln)
        if not text:
            continue
        if not d:
            return True
        try:
            if (today - date.fromisoformat(d)).days <= ttl_days:
                return True
        except ValueError:
            return True
    return False


def _resolve_kind(llm_kind: str, problem_lines: list[str], today) -> str:
    """Nhãn cuối: 'vấn đề' CHỈ khi có vấn đề còn hạn; nhãn 'vấn đề' suông → 'thông tin'."""
    if _has_recent_problem(problem_lines, today):
        return "vấn đề"
    return llm_kind if llm_kind in _KINDS and llm_kind != "vấn đề" else "thông tin"


def _kind_from_text(text: str) -> str:
    """Đọc loại từ tag `radar-kind/<loại>` trong văn bản trang (không cần parse YAML)."""
    m = re.search(r"radar-kind/([^\s,\]'\"]+)", text or "")
    return m.group(1).replace("-", " ") if m else "thông tin"


# Hậu tố tên trang chi tiết: 'Radar — X' (tóm tắt) ↔ 'Radar — X (chi tiết)' (bản đầy đủ).
_DETAIL_SUFFIX = " (chi tiết)"


# Cổng ngữ nghĩa cho auto-wikilink radar: cosine(ngữ cảnh ↔ tiêu đề trang đích) phải ≥ mức
# này mới link — alias radar là cụm ĐA NGHĨA ('tiện ích', 'giao thông'…) nên khớp chuỗi thuần
# link bừa; không đạt/offline → KHÔNG link (precision-first). Hiệu chỉnh 2026-07-18 trên
# phân bố thật 530 ứng viên (median 0.44, p75 0.52): 0.50 giữ ~31% link sạch, cắt dải
# lẫn-lộn 0.40–0.50 (vd 'sách ML→trang NVIDIA' 0.25, 'SpaceX→trang ANM' 0.20 đều chết).
_LINK_GATE = 0.50


def _parse_clusters(text: str, n_articles: int) -> list[dict]:
    """Tách output LLM dạng khối '### <chủ đề>\\nBÀI:..\\nĐIỂM CHÍNH:..' → list cluster.

    Giữ NGUYÊN xuống dòng/gạch đầu dòng của các trường văn xuôi (points = tóm tắt, detail = đầy đủ)
    để note trình bày mạch lạc. AI tự quyết số cluster → wiki là lớp tổng hợp, không phải 1:1.
    """
    # NFC: nhãn có dấu ('VẤN ĐỀ', 'ĐIỂM CHÍNH') từ LLM có thể ở dạng tổ hợp (NFD) → regex trượt.
    text = unicodedata.normalize("NFC", text or "")
    labels = "|".join(map(re.escape, _CLUSTER_LABELS))
    block_re = re.compile(r"(?ms)^\s*#{1,6}\s+(.+?)\s*$\n(.*?)(?=^\s*#{1,6}\s+|\Z)")
    field_re = re.compile(rf"(?ms)^\s*({labels})\s*[:：]\s*(.*?)(?=^\s*(?:{labels})\s*[:：]|\Z)")
    out: list[dict] = []
    for bm in block_re.finditer(text):
        # bỏ **đậm** và <…> — LLM hay chép nguyên định dạng mẫu '### <Tên chủ đề>' của prompt
        title = _clean_title(bm.group(1))
        if not title or title.upper() in _CLUSTER_LABELS:
            continue
        raw: dict[str, str] = {}
        for fm in field_re.finditer(bm.group(2)):
            raw[_CLUSTER_LABELS[fm.group(1)]] = fm.group(2).strip()   # giữ xuống dòng/bullet
        arts = [int(x) for x in re.findall(r"\d+", raw.get("articles", ""))]
        arts = [a for a in dict.fromkeys(arts) if 1 <= a <= n_articles][:15]
        if not raw.get("points") and not raw.get("detail") and not arts:
            continue
        kind = next((k for k in _KINDS if k in raw.get("kind", "").lower()), "thông tin")
        # Cắt title dài theo RANH GIỚI TỪ (không title[:80] thô — từng đẻ tên cụt kiểu
        # '…mô hình ngôn ngữ lớn (L' thành tên file vĩnh viễn). Ngoặc mở không đóng → bỏ luôn.
        if len(title) > 80:
            title = title[:80].rsplit(" ", 1)[0].rstrip(" ,;:-–(").strip()
        cluster = {"title": title, "articles": arts, "kind": kind}
        for key in _PROSE_KEYS:
            val = raw.get(key, "").strip()
            cluster[key] = "" if val.lower() in _EMPTY else val
        # Hợp đồng nhãn ⚠️: LOẠI 'vấn đề' VÀ trường VẤN ĐỀ có nội dung — cả hai mới tính.
        # LOẠI 'vấn đề' suông → 'thông tin'; VẤN ĐỀ điền cho LOẠI khác → bỏ (prompt chỉ cho
        # điền khi là vấn đề).
        if kind == "vấn đề" and not _problem_items(cluster["problem"]):
            cluster["kind"] = "thông tin"
            cluster["problem"] = ""
        elif kind != "vấn đề":
            cluster["problem"] = ""
        kws = [k.strip() for k in re.split(r"[,;·]", raw.get("keywords", "")) if k.strip()]
        cluster["keywords"] = [
            k for k in dict.fromkeys(kws) if 3 <= len(k) <= 40 and k.lower() not in _EMPTY
        ][:8]
        out.append(cluster)
    return out


_KIND_BADGE = {
    "thông tin": "📄 Thông tin", "xu hướng": "📈 Xu hướng",
    "vấn đề": "⚠️ Vấn đề", "nghiên cứu": "🔬 Nghiên cứu",
}


def _cite(r: dict) -> str:
    """1 dòng nguồn trong '## Nguồn': [[raw|tiêu đề]] · link · ngày → truy nguồn được."""
    cite = f"- [[{r['file']}|{r['title']}]]"
    if r.get("source"):
        cite += f" · [link]({r['source']})"
    if r.get("published"):
        cite += f" · 📅 {r['published']}"
    return cite


def _render_raw_note(rec: dict, today: str) -> str:
    """Fallback offline/không-LLM: note thô 1 tin (giữ thông tin, chưa tổng hợp)."""
    src, pub = rec["source"], rec["published"]
    lines = [
        "---", "type: note", "tags: [type/radar, domain/tech]",
        f"source: {src}", f'published: "{pub}"' if pub else "published:",
        f"updated: {today}", "status: draft", "---", "",
        f"# {rec['title']}", "",
        f"> 📰 [Nguồn]({src})" + (f" · 📅 Đăng: {pub}" if pub else ""), "",
        "## Tóm tắt", "", rec["summary"] or "_(mở link nguồn để đọc đầy đủ)_", "",
        "_(chưa phân tích — cần GEMINI_API_KEY hợp lệ rồi chạy `sb radar notes`)_",
    ]
    return "\n".join(lines) + "\n"


def _merged_cites(fp: Path, srcs: list[dict]) -> tuple[list[str], str]:
    """Cites cho 1 note = nguồn mới + GỘP nguồn cũ còn trong file (giữ lịch sử chủ đề, dedup).

    Trả (danh sách dòng cite, 'add'|'update'). Dùng chung cho cả note tóm tắt lẫn note chi tiết
    → chủ đề tái xuất được cập nhật, tin cũ không rơi mất.
    """
    import re

    cites = [_cite(r) for r in srcs]
    seen = {r["file"] for r in srcs}
    action = "add"
    if fp.exists():
        action = "update"
        old = fp.read_text(encoding="utf-8")
        for m in re.finditer(r"^- \[\[(\d{4}-\d{2}-\d{2}_radar_[^\]|]+)\|.*$", old, re.M):
            if m.group(1) not in seen:
                seen.add(m.group(1))
                cites.append(m.group(0))
    return cites, action


def _merge_aliases(fp: Path, new: list[str]) -> list[str]:
    """Alias mới GỘP với alias cũ trong file (note bị rewrite mỗi update → không mất từ khoá)."""
    old: list[str] = []
    if fp.exists():
        import frontmatter

        try:
            a = frontmatter.load(fp).get("aliases") or []
            old = [str(x) for x in (a if isinstance(a, list) else [a])]
        except Exception:  # noqa: BLE001 — frontmatter hỏng → coi như chưa có alias
            old = []
    return list(dict.fromkeys([*old, *new]))[:10]


def _upsert_summary_note(
    wdir: Path, stem: str, detail_stem: str | None, c: dict, srcs: list[dict], today: str,
) -> str:
    """Note TÓM TẮT: chắt lọc ý chính nhất (LOẠI + Điểm chính), link sang bản chi tiết + nguồn.

    KHÔNG có mục ý tưởng/chiến lược — đúng yêu cầu "chỉ thông tin". Trả 'add'|'update'.
    `keywords` của chủ đề → frontmatter `aliases` (CHỈ note tóm tắt, tránh nhập nhằng với bản
    chi tiết) — nền cho cascade auto-wikilink nối từ khoá giữa các trang (kiểu Wikipedia).

    Mục '## Vấn đề' = union dòng vấn đề cũ + mới (có ngày). Nhãn cuối do `_resolve_kind` quyết và
    GHI LẠI vào ``c['kind']`` để bản chi tiết ghi đi kèm cùng nhãn.
    """
    fp = wdir / f"{stem}.md"
    old_text = fp.read_text(encoding="utf-8") if fp.exists() else ""
    old_probs = [ln for ln in _extract_section(old_text, _PROBLEM_HEADER).splitlines()
                 if ln.strip()]
    problems = _merge_problems(old_probs, c.get("problem", ""), today)
    kind = _resolve_kind(c.get("kind", "thông tin"), problems, today)
    c["kind"] = kind
    cites, action = _merged_cites(fp, srcs)
    aliases = _merge_aliases(fp, c.get("keywords") or [])
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    note = "🔄 Cập nhật" if action == "update" else "🆕 Mới"
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-summary]",
        *([f"aliases: {json.dumps(aliases, ensure_ascii=False)}"] if aliases else []),
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {c['title']}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 {note} {today}",
    ]
    if problems:                             # vấn đề nêu rõ (có ngày) — lý do duy nhất cho ⚠️
        lines += ["", _PROBLEM_HEADER, "", *problems]
    if c.get("points"):
        lines += ["", "## Điểm chính", "", c["points"]]
    else:
        lines += ["", "_(chưa tổng hợp — xem nguồn bên dưới)_"]
    if detail_stem:                          # có bản chi tiết → link sang để đọc đầy đủ
        lines += ["", "## Chi tiết", "",
                  f"📖 Đọc bản đầy đủ: [[{detail_stem}|{c['title']} — chi tiết]]"]
    lines += ["", f"## Nguồn ({len(cites)})", *cites]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return action


def _extract_section(text: str, header: str) -> str:
    """Lấy phần thân dưới `header` (## …) đến heading `## ` kế tiếp. Không có → ''."""
    out, grab = [], False
    for ln in text.splitlines():
        if ln.strip() == header:
            grab = True
            continue
        if grab and ln.startswith("## "):
            break
        if grab:
            out.append(ln)
    return "\n".join(out).strip()


_DETAIL_MERGE_PROMPT = """Bạn đang CẬP NHẬT một note tổng hợp tin công nghệ. TÍCH HỢP thông tin \
MỚI vào bản CŨ theo nguyên tắc:
- GIỮ LẠI toàn bộ ý / sự kiện / số liệu / tên riêng của bản CŨ (TUYỆT ĐỐI không bỏ bớt).
- THÊM thông tin mới; trùng thì gộp, không lặp lại.
- CHỈ thông tin (không ý tưởng kinh doanh). Tiếng Việt, gạch đầu dòng gọn, giữ mọi [[nguồn]].

# BẢN CŨ (phải giữ HẾT)
{old}

# THÔNG TIN MỚI (thêm vào)
{new}

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):"""


def _integrate_detail(old: str, new: str, today: str) -> str:
    """Gộp detail cũ + mới KHÔNG mất thông tin. LLM tích hợp; guard zero-loss → UNION nếu nghi ngờ.

    WiCER-lite: bản gộp PHẢI không ngắn hơn đáng kể bản cũ (vì phải chứa cũ + thêm mới). LLM lỗi
    hoặc rút ngắn bất thường (dấu hiệu rơi fact) → giữ NGUYÊN bản cũ và nối phần mới → 0 mất mát.

    Cổng SỐ LIỆU (0 LLM): đủ dài chưa chắc đúng — "Useful Memories Become Faulty When Continuously
    Updated by LLMs" (arXiv 2605.12978, NeurIPS 2026) cho thấy bộ nhớ để LLM gộp đi gộp lại mỗi
    lượt thì tụt dần, có khi dưới cả mức không nhớ gì, và cách chữa là giữ bản gốc + CHẶN bước gộp
    khi không chắc. Detail radar bị gộp lại MỖI ĐÊM nên lỗi cộng dồn: bản gộp có số ĐO không có ở
    cũ ∪ mới (bịa/bóp méo) hoặc làm RƠI số đo của bản cũ → không tin, dùng union (luôn an toàn).
    """
    old, new = (old or "").strip(), (new or "").strip()
    if not old:
        return new
    if not new:
        return old
    from .. import llm
    from ..wiki.maintenance import numbers_missing_from

    try:
        merged = llm.complete(_DETAIL_MERGE_PROMPT.format(old=old, new=new), task="cheap").strip()
    except Exception:  # noqa: BLE001 — LLM lỗi → union, không mất gì
        merged = ""
    if (len(merged) < 0.9 * len(old)
            or numbers_missing_from(merged, f"{old}\n{new}")      # số lạ: bịa / bóp méo
            or numbers_missing_from(old, merged)):                # số cũ bị rơi
        return f"{old}\n\n**🔄 Bổ sung {today}:**\n{new}"
    return merged


# Detail = kho tích luỹ → có thể phình theo thời gian. Vượt ngưỡng → dồn phần CŨ (đầu) sang trang
# lưu trữ (zero-loss). Chọn 16k ký tự: đủ rộng cho chủ đề nóng nhiều tháng, vẫn mở nhanh trong
# Obsidian. SOTA "khi nào tách": note nên atomic/đọc-được — summary luôn atomic, detail cắt đuôi cũ.
_DETAIL_MAX_CHARS = 16000


def _roll_detail_archive(
    wdir: Path, detail_stem: str, body: str, today: str,
) -> tuple[str, str | None]:
    """Detail quá dài → TÁCH phần cũ (đầu) sang '… — lưu trữ (chi tiết)', giữ phần mới (cuối).

    Zero-loss: KHÔNG xoá gì — chỉ DI CHUYỂN phần cũ + để lại link cấu trúc. Trang lưu trữ
    ``status: archived`` + đuôi ``(chi tiết)`` → rời retrieval/khớp-chủ-đề/bảng nổi cộm/autolink
    (như mọi archived). Không có ranh giới đoạn an toàn → trả nguyên body (không cắt giữa câu).
    Trả ``(body_để_ghi, archive_stem|None)`` — archive_stem luôn trả nếu kho đã có (giữ link).
    """
    base = (
        detail_stem[: -len(_DETAIL_SUFFIX)] if detail_stem.endswith(_DETAIL_SUFFIX) else detail_stem
    )
    arch_stem = f"{base} — lưu trữ{_DETAIL_SUFFIX}"
    fp = wdir / f"{arch_stem}.md"
    exists = fp.exists()
    keep_link = arch_stem if exists else None
    if len(body) <= _DETAIL_MAX_CHARS:
        return body, keep_link
    keep = int(_DETAIL_MAX_CHARS * 0.6)          # giữ ~60% ĐUÔI (tin mới nhất) ở bản chính
    cut = len(body) - keep
    nl = body.find("\n\n", cut)                  # ranh giới đoạn gần nhất SAU điểm cắt
    if nl == -1 or nl < 200 or nl > len(body) - 300:
        return body, keep_link                   # không có ranh giới an toàn → giữ nguyên
    old_part, recent = body[:nl].strip(), body[nl:].strip()
    if not old_part or not recent:
        return body, keep_link
    prior = (
        _extract_section(fp.read_text(encoding="utf-8"), "## Tổng hợp đầy đủ (lưu trữ)")
        if exists else ""
    )
    merged = f"{prior}\n\n{old_part}".strip() if prior else old_part
    title = base.replace("Radar — ", "")
    lines = [
        "---", "type: note",
        "tags: [type/radar, domain/tech, radar-detail, radar-archive]",
        f"updated: {today}", "status: archived", "---", "",
        f"# {title} — Chi tiết (lưu trữ)", "",
        f"> 📦 Kho phần CŨ của [[{detail_stem}|bản chi tiết]] — dồn khi trang dài (giữ đủ, 0 mất).",
        "", "## Tổng hợp đầy đủ (lưu trữ)", "", merged, "",
    ]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return recent, arch_stem


def _write_detail_note(
    wdir: Path, detail_stem: str, summary_stem: str, c: dict, srcs: list[dict], today: str,
) -> None:
    """Note CHI TIẾT = KHO TÍCH LUỸ: khi cập nhật, TÍCH HỢP mới vào cũ (không ghi đè) → không mất
    thông tin. Vẫn chỉ thông tin, link về tóm tắt, gộp nguồn cũ như tóm tắt. Quá dài → dồn phần cũ
    sang trang lưu trữ ([[_roll_detail_archive]]) để bản chính gọn (zero-loss).
    """
    fp = wdir / f"{detail_stem}.md"
    kind = c["kind"]
    cites, action = _merged_cites(fp, srcs)
    new_detail = c.get("detail") or c.get("points") or "_(mở nguồn bên dưới để đọc)_"
    body = new_detail
    if action == "update":                       # đã có bản cũ → TÍCH HỢP thay vì ghi đè
        old_detail = _extract_section(fp.read_text(encoding="utf-8"), "## Tổng hợp đầy đủ")
        body = _integrate_detail(old_detail, new_detail, today)
    body, arch_stem = _roll_detail_archive(wdir, detail_stem, body, today)
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-detail]",
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {c['title']} — Chi tiết", "",
        f"> 📋 Bản chi tiết · tóm tắt nhanh: [[{summary_stem}]] · {len(cites)} nguồn · 🗓 {today}",
        *([f"> 📦 Phần cũ dồn vào [[{arch_stem}|kho lưu trữ]] cho gọn."] if arch_stem else []),
        "", "## Tổng hợp đầy đủ", "", body,
        "", f"## Nguồn ({len(cites)})", *cites,
    ]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _topic_notes(vault: str | Path):
    """Yield (path, post) cho mọi topic note radar trong _Wiki (bỏ bảng/raw)."""
    import frontmatter

    from .. import wiki

    for f in sorted(wiki.wiki_dir(vault).glob("Radar — *.md")):
        yield f, frontmatter.load(f)


def _kind_from_post(post) -> str:
    """Đọc loại tin từ tag radar-kind/<kind> trong frontmatter."""
    tags = post.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    for t in tags:
        if str(t).startswith("radar-kind/"):
            return str(t).split("/", 1)[1].replace("-", " ")
    return "thông tin"


def _age_days(post, today_dt: date) -> int:
    """Số ngày kể từ lần cập nhật cuối (updated). Không đọc được → 0 (coi như mới)."""
    try:
        return (today_dt - date.fromisoformat(str(post.get("updated", "")))).days
    except ValueError:
        return 0


def _archive_cold_topics(vault: str | Path, today: str, *, archive_days: int = 60) -> int:
    """Topic note quá ``archive_days`` không có tin mới → status: archived.

    Trang archived rời khỏi bảng nổi cộm + bị lint/dream bỏ qua → wiki không phình tin nguội.
    """
    import frontmatter

    today_dt = date.fromisoformat(today)
    n = 0
    for f, post in _topic_notes(vault):
        if str(post.get("status")) == "archived":
            continue
        if _age_days(post, today_dt) > archive_days:
            post["status"] = "archived"
            f.write_text(frontmatter.dumps(post), encoding="utf-8")
            n += 1
    return n
