"""Auto-grow concept pages (chạy đêm).

Concept/entity TÁI XUẤT trong tin radar mà CHƯA có trang → LLM chọn + nêu bài Wikipedia → capture
bài đó vào 00_Inbox → LLM viết CHỈ từ bài (``sources=[note thô]``, kiểm được; không có bài thì
không tạo) → TRANG KHÁI NIỆM vào vault CÁ NHÂN (bộ não chính) + tạo STUB trỏ trong kho
radar để link radar resolve được → autolink mọi lần nhắc về trang đó. Concept đã có trang → bỏ qua
(link thẳng qua autolink title-match). Đúng yêu cầu 'không biết thì tự xây, có rồi thì link tới'.

Trang tự-sinh mang ``status=draft`` (chờ duyệt) — không để LLM bịa trôi thẳng vào bộ nhớ thật.
"""

from __future__ import annotations

import logging
import re
from pathlib import Path

from .llm import parse_json

logger = logging.getLogger("secondbrain.concepts")


def _deferred_index(*arg_pos: int):
    """Decorator: chạy hàm trong `wiki.defer_index` cho các vault ở vị trí đối số `arg_pos` → mỗi
    vault dựng index.md MỘT lần cho cả lô thay vì sau từng trang (O(N²) → O(N))."""
    import contextlib
    import functools

    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            from .wiki import defer_index

            with contextlib.ExitStack() as stack:
                for i in (j for j in arg_pos if j < len(args)):
                    stack.enter_context(defer_index(args[i]))
                return fn(*args, **kwargs)
        return wrapper
    return deco

_CONCEPT_PROMPT = """Bạn xây trang KHÁI NIỆM cho một wiki tri thức cá nhân (LLM-Wiki). Dưới đây là
danh mục CHỦ ĐỀ TIN công nghệ/AI gần đây (mỗi dòng 1 chủ đề radar + tóm tắt):

{digest}

Các trang ĐÃ CÓ (TUYỆT ĐỐI đừng tạo lại): {existing}

Nhiệm vụ: chọn tối đa {cap} KHÁI NIỆM/THỰC THỂ đáng-tra-cứu-lại (công nghệ, mô hình, công ty, kỹ
thuật — vd 'AI Agent', 'RAG', 'Hugging Face', 'VLM', 'Anthropic') XUẤT HIỆN trong tin trên nhưng
CHƯA có trang, và CÓ bài Wikipedia tiếng Anh riêng. Với mỗi cái cho tên bài Wikipedia CHÍNH XÁC.
BỎ QUA: từ vựng chung ('an ninh mạng', 'y tế', 'chi phí'), tên quá hẹp/1-lần, và thứ đã có trang.

Trả về CHỈ JSON (KHÔNG kèm ```), một mảng:
[{{"title":"Tên khái niệm","aliases":["viết tắt","tên khác"],"wikipedia":"English article title"}}]
"""

# Bước 2 — viết từ NGUỒN. Trước đây 1 prompt vừa chọn vừa viết từ "kiến thức sẵn" → 14/15 trang
# auto-concept `sources: []`, không kiểm được câu nào (lint weak_support, đo 2026-10-03).
_WRITE_PROMPT = """Viết trang KHÁI NIỆM '{title}' cho wiki tri thức cá nhân, tiếng Việt (thuật ngữ
giữ tiếng Anh), 150–400 từ, CHỈ dựa trên NGUỒN dưới đây — câu nào nguồn không nói thì KHÔNG viết,
giữ nguyên số liệu/năm như nguồn.
- Mở đầu 1–2 câu ĐỊNH NGHĨA (nó là gì).
- Các mục ngắn (##) cho đặc điểm cốt lõi / lịch sử / ứng dụng / hạn chế — chỉ mục nào nguồn có.
Trả CHỈ markdown thân trang (không frontmatter, không tiêu đề H1).

NGUỒN ({url}):
{source}
"""
_SOURCE_CHARS = 14_000        # ponytail: phần đầu bài (lead + mục đầu); bài dài hơn → trích thêm


def _wikipedia_url(title: str) -> str:
    from urllib.parse import quote

    return "https://en.wikipedia.org/wiki/" + quote(title.strip().replace(" ", "_"))


def _about(names: list[str], text: str) -> bool:
    """Bài có ĐÚNG chủ đề: mọi từ của tên trang HOẶC của 1 alias đều có trong phần đầu bài.
    LLM rẻ hay chọn bài 'na ná' (đo 2026-10-03: Enterprise AI → 'Enterprise software',
    Tấn công mạng dùng AI → 'Cybersecurity', World-Action Models → 'World model'); cổng này chặn
    đúng 3 ca đó và để qua cả 10 ca đúng."""
    # Chỉ dòng VĂN XUÔI: hộp điều hướng đầu bài Wikipedia ('Part of a series on AI' — AI safety,
    # Intelligent agent, Generative AI…) toàn dòng ngắn, để vào thì bài nào cũng 'đúng chủ đề'.
    prose = " ".join(ln for ln in text.splitlines() if len(ln.strip()) >= 50)
    words = set(re.findall(r"\w+", prose[:4000].casefold()))
    return any(n.strip() and all(w in words for w in re.findall(r"\w+", n.casefold()))
               for n in names)


def _article_text(body: str) -> str:
    """Bỏ phần trước đoạn văn đầu (hộp điều hướng 'Part of a series on AI': Applications → Art,
    Music, Bioinformatics, Deepfake…). Ca thật 2026-10-04: LLM chép hộp đó thành 'ứng dụng của
    Computer vision'. ponytail: hộp điều hướng CUỐI bài nằm ngoài _SOURCE_CHARS nên không cắt."""
    lines = body.splitlines()
    start = next((i for i, ln in enumerate(lines) if len(ln.strip()) >= 100), 0)
    return "\n".join(lines[start:])


def _grounded_page(vault: str | Path, title: str, wikipedia: str,
                   aliases: list[str] | None = None) -> tuple[str, str] | None:
    """Capture bài Wikipedia → 00_Inbox (chống trùng theo nguồn) → LLM viết thân CHỈ từ bài đó.
    Trả (slug nguồn, thân) — hoặc None khi không lấy được bài / bài lệch chủ đề (KHÔNG tạo trang
    không nguồn). ponytail: bài đã tải mà lệch chủ đề vẫn nằm lại 00_Inbox (nguồn thô bất biến)."""
    from . import capture, llm, vault_io

    url = _wikipedia_url(wikipedia)
    try:
        cap = capture.capture_from_url(url, Path(vault))
    except Exception as e:  # noqa: BLE001 — 404/mạng: bỏ khái niệm này, không bịa
        logger.warning(f"không lấy được {url}: {e}")
        return None
    if not cap.saved_path:
        return None
    path = Path(cap.saved_path)                   # bản trùng trả đường dẫn TƯƠNG ĐỐI vault
    src = vault_io.load_note(path if path.is_absolute() else Path(vault) / path)
    text = _article_text(src.body)
    if len(text) < 800 or not _about([title, *(aliases or [])], text):
        return None                               # trống/định hướng, hoặc bài lệch chủ đề
    body = llm.complete(_WRITE_PROMPT.format(
        title=title, url=url, source=text[:_SOURCE_CHARS]), task="cheap").strip()
    return (path.stem, body) if body else None


_MAP_PROMPT = """Cho mỗi khái niệm dưới đây, nêu tên bài Wikipedia tiếng Anh CHÍNH XÁC nói về nó
(không có bài riêng thì bỏ qua). Trả CHỈ JSON object {{"tên khái niệm": "English article title"}}.

{items}
"""


@_deferred_index(0)
def reground_concepts(vault: str | Path, *, cap: int = 5, apply: bool = False) -> dict:
    """Nợ cũ của `grow_concepts`: trang auto-concept KHÔNG nguồn → capture Wikipedia + viết lại
    CHỈ từ bài đó (DRY-RUN mặc định). Giữ alias/tag/'## Liên quan'; không lấy được bài → để
    nguyên (lint weak_support vẫn báo, lần sau thử lại)."""
    from . import llm, vault_io, wiki
    from .wiki.base import _is_active
    from .wiki.ledger import _resolve_source_cite

    todo = [p for p in wiki.iter_wiki_pages(vault)
            if _is_active(p) and "auto-concept" in (p.meta.get("tags") or [])
            and not any(_resolve_source_cite(vault, str(s)) for s in p.meta.get("sources") or [])]
    rep: dict = {"pending": [p.title for p in todo], "regrounded": [], "skipped": [],
                 "apply": apply}
    if not apply or not todo:
        return rep
    batch = todo[:cap]
    items = "\n".join(
        f"- {p.title} (alias: {', '.join(map(str, p.meta.get('aliases') or []))})" for p in batch)
    mapping = parse_json(llm.complete(_MAP_PROMPT.format(items=items), task="cheap"), dict) or {}
    for p in batch:
        aliases = [str(a) for a in p.meta.get("aliases") or []]
        grounded = (art := mapping.get(p.title)) and _grounded_page(
            vault, p.title, str(art), aliases)
        if not grounded:
            rep["skipped"].append(p.title)
            continue
        slug, body = grounded
        related = re.search(r"(?ms)^## Liên quan\n.*", p.body)
        res = wiki.write_page(
            vault, p.title, body.rstrip() + (f"\n\n{related.group(0)}" if related else ""),
            page_type=str(p.meta.get("type") or "concept"), status="draft", sources=[slug],
            aliases=aliases, tags=[str(t) for t in p.meta.get("tags") or []])
        if summary := _summary(body):
            vault_io.patch_frontmatter(res["page"], {"summary": summary})
        rep["regrounded"].append(p.title)
    return rep


def _parse_json_array(text: str) -> list[dict]:
    """Trang {title, body} từ JSON array trong output LLM; hỏng/thiếu → []."""
    data = parse_json(text, list) or []
    return [d for d in data if isinstance(d, dict) and d.get("title") and d.get("wikipedia")]


def _radar_topics(radar_vault: str | Path) -> list[tuple[str, str]]:
    """[(title, tóm tắt)] cho mọi chủ đề radar (bỏ trang chi tiết + stub concept)."""
    from . import wiki

    out = []
    for p in wiki.iter_wiki_pages(radar_vault):
        if not p.title.startswith("Radar — ") or p.title.endswith(" (chi tiết)"):
            continue
        out.append((p.title, wiki._first_prose(p.body)))
    return out


def _existing_names(vault: str | Path) -> set[str]:
    """Tên + alias mọi trang (lower) → danh sách 'đã có' để LLM khỏi tạo trùng."""
    from . import wiki

    names: set[str] = set()
    for p in wiki.iter_wiki_pages(vault):
        names.add(p.title.lower())
        for a in (p.meta.get("aliases") or []):
            names.add(str(a).strip().lower())
    return names


def _strip_wikilinks(body: str) -> str:
    """[[a|b]]→b, [[a]]→a. Trang concept ở vault cá nhân KHÔNG nên giữ [[raw-slug radar]] (dangling
    vì nguồn ở kho khác); autolink chạy lại sau sẽ nối [[concept]] đúng trong vault cá nhân."""
    body = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", body)
    return re.sub(r"\[\[([^\]]+)\]\]", r"\1", body)


def _radar_stub_body(title: str, full_body: str, personal_vault: str | Path) -> str:
    """Thân STUB trong radar: định nghĩa ngắn + trỏ sang trang đầy đủ ở bộ não cá nhân (obsidian://
    mở đúng vault+trang; cross-vault [[link]] không resolve nên dùng deep-link)."""
    from . import wiki

    first = wiki._first_prose(full_body) or f"Khái niệm **{title}** (xuất hiện trong tin radar)."
    uri = wiki.deeplink(Path(personal_vault).name, title)
    return (f"{first}\n\n> 📖 Trang đầy đủ trong **bộ não cá nhân**: [{title}]({uri})\n\n"
            f"*(Stub tự-sinh — khái niệm nổi trong tin radar, nối tới bộ não chính.)*")


def _summary(body: str, limit: int = 200) -> str:
    """Câu ĐẦU của định nghĩa (0 LLM) → frontmatter `summary` (dòng catalog index + profile T1)."""
    from . import wiki

    first = _strip_wikilinks(wiki._first_prose(body))
    sent = re.split(r"(?<=[.!?])\s", first, maxsplit=1)[0]
    return sent if len(sent) <= limit else sent[:limit].rsplit(" ", 1)[0] + "…"


HUB_TITLE = "Bản đồ — Khái niệm nền"
AUTO_HUB_TITLE = "Bản đồ — Khái niệm tự xây từ radar"
_RADAR_MOC = "Bản đồ — Tech Radar"
# tag trang máy sinh → (MOC liệt kê chúng, lời dẫn, tag domain). Vault có loại nào dựng MOC đó:
# radar có stub, vault cá nhân có trang đầy đủ (tin radar chỉ trỏ qua deep-link → mồ côi).
_HUBS = {
    "concept-stub": (HUB_TITLE, "Khái niệm/thực thể hay xuất hiện trong tin radar. Mỗi trang là "
                     "STUB ngắn trỏ sang trang đầy đủ trong **bộ não cá nhân**. Tự sinh bởi "
                     "`sb radar concepts` — đừng sửa tay.", "domain/radar"),
    "auto-concept": (AUTO_HUB_TITLE, "Trang khái niệm `sb radar concepts` TỰ VIẾT từ tin radar + "
                     "kiến thức model (chưa có nguồn riêng) → NGƯỜI duyệt: nạp nguồn thật, đổi "
                     "`status`. Tự sinh bởi `sb wiki repair` — đừng sửa tay.", "domain/ai"),
}


def refresh_concept_hub(vault: str | Path, *, apply: bool = True) -> dict:
    """MOC liệt kê MỌI trang khái niệm máy sinh của vault (0 LLM, xem `_HUBS`) — lối vào cho trang
    mà không trang nào khác link tới (cascade không nối được) → không mồ côi. IDEMPOTENT: danh mục
    không đổi thì không ghi (job đêm không tạo diff/`updated` mới mỗi ngày). `changed` báo có cần
    ghi."""
    from . import wiki

    pages = wiki.iter_wiki_pages(vault)
    out = {"pages": [], "stubs": 0, "changed": False}
    for tag, (title, intro, domain) in _HUBS.items():
        members = [p for p in pages if tag in (p.meta.get("tags") or []) and wiki._is_active(p)]
        if not members:
            continue
        rows = "\n".join(
            f"- [[{p.title}]] — {str(p.meta.get('summary') or '').strip() or _summary(p.body)}"
            for p in sorted(members, key=lambda p: p.title.casefold()))
        body = f"> {intro}\n\n## Danh mục ({len(members)})\n\n{rows}"
        if tag == "concept-stub" and (wiki.wiki_dir(vault) / f"{_RADAR_MOC}.md").exists():
            body += f"\n\nXem thêm: [[{_RADAR_MOC}]]"            # link gãy sẽ bị gỡ khi ghi
        page = wiki.wiki_dir(vault) / f"{title}.md"
        old = wiki.load_note(page).body.strip() if page.exists() else ""
        changed = old != f"# {title}\n\n{body}".strip()
        if changed and apply:
            wiki.write_page(vault, title, body, page_type="moc", status="evergreen",
                            tags=["type/moc", domain])
        out["pages"].append(str(page))
        out["stubs"] += len(members)
        out["changed"] |= changed
    return out


@_deferred_index(0, 1)
def grow_concepts(
    radar_vault: str | Path, personal_vault: str | Path, *, cap: int = 10, dry_run: bool = True,
    autolink: bool = False,
) -> dict:
    """DRY-RUN mặc định. Chủ đề radar → LLM đề xuất + viết ≤`cap` concept CHƯA có → trang đầy đủ ở
    vault cá nhân + stub ở radar. Trả thống kê + danh sách trang tạo.

    ``autolink=False`` mặc định: quét-nối TOÀN vault (441+ trang, cosine gate từng chỗ nhắc) mất
    NHIỀU phút CPU — từng làm lệnh tương tác timeout 6m40 (trang đã tạo xong, chỉ treo ở autolink).
    Nightly bật ``autolink=True`` (không ai chờ); CLI tương tác để nightly nối sau.
    """
    from . import wiki

    topics = _radar_topics(radar_vault)
    if not topics:
        return {"error": "chưa có chủ đề radar — chạy `sb radar notes` trước", "created": []}
    existing = _existing_names(personal_vault) | _existing_names(radar_vault)
    digest = "\n".join(f"- {t}: {s[:110]}" for t, s in topics[:120])
    rep = {"topics": len(topics), "existing": len(existing), "cap": cap,
           "created": [], "dry_run": dry_run}
    if dry_run:
        rep["digest_preview"] = digest[:1600]
        return rep

    from . import llm, vault_io, wikilink

    prompt = _CONCEPT_PROMPT.format(
        digest=digest, existing=", ".join(sorted(existing))[:2500], cap=cap)
    try:
        raw = llm.complete(prompt, task="cheap")
    except Exception as e:  # noqa: BLE001 — không LLM → báo lỗi, không sập nightly
        return {"error": f"LLM lỗi: {e}", "created": []}

    for c in _parse_json_array(raw)[:cap]:
        title = wiki.safe_title(str(c["title"]).strip())
        if not title or title.lower() in existing:
            continue
        aliases = [str(a).strip() for a in (c.get("aliases") or []) if str(a).strip()]
        if not (grounded := _grounded_page(personal_vault, title, str(c["wikipedia"]), aliases)):
            continue                                # không có nguồn → KHÔNG tạo trang
        slug, body = grounded
        # 1) Vault CÁ NHÂN: trang khái niệm ĐẦY ĐỦ (draft, bỏ [[link]] radar tránh dangling).
        # 2) Kho RADAR: STUB trỏ về (để [[title]] trong radar resolve; title luôn qua df-filter).
        # Cả hai có `summary` ngay (lint _SCHEMA §2.4 không báo thiếu, index có dòng catalog).
        for vault, text, tag, srcs in (
            (personal_vault, _strip_wikilinks(body), "auto-concept", [slug]),
            (radar_vault, _radar_stub_body(title, body, personal_vault), "concept-stub", None),
        ):
            res = wiki.write_page(vault, title, text, page_type="concept", status="draft",
                                  aliases=aliases, tags=["type/concept", tag], sources=srcs)
            if summary := _summary(body):
                vault_io.patch_frontmatter(res["page"], {"summary": summary})
        rep["created"].append(title)
        existing.add(title.lower())
    if rep["created"]:                              # index đọc `summary` vừa patch
        wiki.rebuild_index(personal_vault)
        refresh_concept_hub(radar_vault)            # write_page → rebuild index radar

    if rep["created"] and autolink:                # nối mọi lần nhắc → trang concept/stub vừa tạo
        try:
            wikilink.run(radar_vault, apply=True, review=False, gate=0.50)
            wikilink.run(personal_vault, apply=True, review=False)
        except Exception as e:  # noqa: BLE001 — autolink lỗi không hủy trang đã tạo
            logger.warning(f"autolink sau grow-concepts lỗi: {e}")
    rep["autolinked"] = bool(rep["created"] and autolink)
    return rep
