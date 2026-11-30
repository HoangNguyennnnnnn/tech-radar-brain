"""Chủ đề 2 lớp: parse output LLM → note TÓM TẮT ↔ note CHI TIẾT (zero-loss), decay."""

from __future__ import annotations

import json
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
ĐIỂM CHÍNH:
- <3–6 gạch đầu dòng CÔ ĐỌNG NHẤT: ý cốt lõi, số liệu, tên công ty/sản phẩm — đủ để nắm tin ngay \
mà chưa cần đọc thêm>
CHI TIẾT:
<bản tổng hợp ĐẦY ĐỦ, mạch lạc (nhiều đoạn / gạch đầu dòng) cho người muốn hiểu sâu: bối cảnh, \
diễn biến, số liệu, các bên liên quan, công nghệ/sản phẩm cụ thể, điều đáng theo dõi tiếp>

ĐIỂM CHÍNH = bản RÚT GỌN; CHI TIẾT = bản ĐẦY ĐỦ của cùng chủ đề. Chỉ dựa trên tin, KHÔNG bịa số \
liệu/tên riêng, KHÔNG đưa ý tưởng hay lời khuyên kinh doanh.

{digest}
"""


_KINDS = {"thông tin", "xu hướng", "vấn đề", "nghiên cứu"}
_EMPTY = {"", "—", "-", "–", "none", "n/a", "không", "không có"}
_CLUSTER_LABELS = {
    "BÀI": "articles", "LOẠI": "kind",
    # cả 2 chính tả — LLM hay tự "chuẩn hoá" KHOÁ → KHÓA dù prompt viết KHOÁ
    "TỪ KHOÁ": "keywords", "TỪ KHÓA": "keywords",
    "ĐIỂM CHÍNH": "points", "CHI TIẾT": "detail",
}


_PROSE_KEYS = ("points", "detail")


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
    import re

    labels = "|".join(map(re.escape, _CLUSTER_LABELS))
    block_re = re.compile(r"(?ms)^\s*#{1,6}\s+(.+?)\s*$\n(.*?)(?=^\s*#{1,6}\s+|\Z)")
    field_re = re.compile(rf"(?ms)^\s*({labels})\s*[:：]\s*(.*?)(?=^\s*(?:{labels})\s*[:：]|\Z)")
    out: list[dict] = []
    for bm in block_re.finditer(text):
        # bỏ **đậm** và <…> — LLM hay chép nguyên định dạng mẫu '### <Tên chủ đề>' của prompt
        title = bm.group(1).strip().strip("*<> ").strip()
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
    """
    fp = wdir / f"{stem}.md"
    kind = c["kind"]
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
