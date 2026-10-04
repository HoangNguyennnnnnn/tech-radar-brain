"""Ghi trang AN TOÀN (đặt tên, sanitize link/LaTeX, write_page), index.md, alias & resolve link."""

from __future__ import annotations

import contextlib
import datetime
import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from pathlib import Path

from ..vault_io import Note, load_note, save_note
from .base import (
    _NAV_TYPES,
    _is_active,
    corpus_memo,
    index_path,
    iter_wiki_pages,
    locked_write,
    log_event,
    wiki_dir,
)
from .privacy import is_sensitive_note
from .text import _acronym, _first_prose, _norm_name, _sorted_norm, coverage_label

_DEFERRED: dict[str, list] = {}       # vault → [độ sâu lồng, có lần rebuild bị hoãn]


@contextlib.contextmanager
def defer_index(vault: str | Path):
    """Trong cửa sổ: mọi `rebuild_index(apply=True)` chỉ đánh dấu, dựng MỘT lần khi thoát.

    Vì sao: `write_page`/`merge_page`/`save_page` dựng lại index.md (đọc mọi trang) ở MỖI lần ghi
    → lô N trang là O(N²) (ingest thư mục, reground, repair…). Lồng nhau an toàn; lỗi giữa chừng
    vẫn dựng index cho phần đã ghi."""
    key = str(Path(vault).resolve())
    slot = _DEFERRED.setdefault(key, [0, False])
    slot[0] += 1
    try:
        yield
    finally:
        slot[0] -= 1
        if slot[0] == 0:
            pending = slot[1]
            _DEFERRED.pop(key, None)
            if pending:
                rebuild_index(vault)


def batch_index(fn):
    """Decorator: cả hàm ghi-theo-lô chạy trong `defer_index` (đối số đầu là vault)."""
    import functools

    @functools.wraps(fn)
    def wrapper(vault, *args, **kwargs):
        with defer_index(vault):
            return fn(vault, *args, **kwargs)
    return wrapper


def rebuild_index(vault: str | Path, *, apply: bool = True) -> str:
    """Sinh lại index.md từ frontmatter trang wiki CÒN HIỆU LỰC, gom theo `type` (bỏ archived)."""
    if apply and (slot := _DEFERRED.get(str(Path(vault).resolve()))) is not None:
        slot[1] = True                            # đang trong defer_index → dựng 1 lần khi thoát
        return ""
    pages = [p for p in iter_wiki_pages(vault) if _is_active(p)]
    by_type: dict[str, list[Note]] = {}
    for p in pages:
        by_type.setdefault(str(p.meta.get("type", "concept")), []).append(p)

    today = datetime.date.today().isoformat()
    lines = [
        "---",
        "type: moc",
        f"updated: {today}",
        "---",
        "",
        "# Index — Catalog wiki",
        "",
        f"> {len(pages)} trang. Đọc file này TRƯỚC khi query để tìm trang liên quan.",
        "",
    ]
    labels = {
        "concept": "Concepts", "entity": "Entities",
        "source": "Source summaries", "moc": "Maps", "guide": "Hướng dẫn",
    }
    for t in sorted(by_type):
        lines.append(f"## {labels.get(t, t.capitalize())}")
        lines.append("")
        for p in sorted(by_type[t], key=lambda x: x.title.lower()):
            # `summary` frontmatter (§2.4) trước; prose đầu chỉ là dự phòng (hay là dòng 'Type: …').
            summary = str(p.meta.get("summary") or "").strip() or _first_prose(p.body)[:90]
            # Coverage indicator (SOTA): báo độ tin cậy theo số nguồn. MOC không cần.
            cov = (
                "" if t in _NAV_TYPES
                else f" · coverage: {coverage_label(p.meta.get('source_count'))}"
            )
            lines.append(f"- [[{p.title}]] — {summary}{cov}")
        lines.append("")

    text = "\n".join(lines)
    if apply:
        ip = index_path(vault)
        ip.parent.mkdir(parents=True, exist_ok=True)
        ip.write_text(text, encoding="utf-8")
    return text


# ── write / ingest / save ─────────────────────────────────────────────────────

_ILLEGAL_FS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_WIN_RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])$", re.IGNORECASE)


def safe_title(title: str) -> str:
    """Title trang wiki ĐỒNG THỜI là filename VÀ đích `[[wikilink]]` → phải hợp lệ mọi OS.

    Thay ký tự cấm Windows (`< > : " / \\ | ? *`) bằng '-', gộp khoảng trắng, bỏ đuôi
    './space'. Giữ Unicode (tiếng Việt) — NTFS + Obsidian chấp nhận. Idempotent.

    LLM đôi khi BỌC tên trang trong `[[...]]` (sai format `=== PAGE: X ===`) → nếu không bóc,
    file sẽ tên `[[X]].md` và mọi link tới nó thành `[[[[X]]]]` (treo). Bóc lặp phòng bọc kép,
    và lấy phần slug nếu là dạng `[[slug|nhãn]]`. Cũng bỏ đuôi ``.md`` (LLM hay đặt tên
    ``index.md``/``log.md`` → file ``index.md.md``).
    """
    t = (title or "").strip()
    was_wikilink = False
    while t.startswith("[[") and t.endswith("]]"):
        t = t[2:-2].strip()
        was_wikilink = True
    if was_wikilink:
        t = t.split("|", 1)[0].strip()            # CHỈ [[slug|nhãn]] → giữ slug
    while t.lower().endswith(".md"):
        t = t[:-3].rstrip()
    t = re.sub(r"\s+", " ", _ILLEGAL_FS.sub("-", t)).strip().rstrip(". ")
    if _WIN_RESERVED.match(t):
        t = f"_{t}"
    return t or "untitled"


def _normalize_wikilinks(body: str) -> str:
    """Gộp ngoặc vuông kép LỒNG do LLM tự bọc thừa: `[[[[X]]]]` → `[[X]]`. Idempotent."""
    prev = None
    while prev != body:
        prev = body
        body = body.replace("[[[[", "[[").replace("]]]]", "]]")
        body = body.replace("[[[", "[[").replace("]]]", "]]")
    return body


# [[target]] / [[target|label]] / [[target#heading|label]] — group1=target(+#?), group2=label?
_SANITIZE_LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")


@dataclass(frozen=True)
class LinkSanitizeCtx:
    """Vũ trụ đích [[link]] hợp lệ khi ghi trang (wiki + raw + batch peers)."""

    allowed: set[str]
    alias_map: dict[str, str]  # _norm_name / acronym → title
    raw_urls: dict[str, str] = field(default_factory=dict)      # note thô (casefold) → URL nguồn
    wiki_titles: frozenset[str] = frozenset()                   # chỉ trang _Wiki (kể cả peer batch)


def build_link_sanitize_ctx(
    vault: str | Path, *, extra_titles: Iterable[str] = (),
) -> LinkSanitizeCtx:
    """allowed = trang wiki + note raw + tiêu đề batch (peer cùng lần ingest)."""
    from .rawindex import raw_entries

    pages = list(iter_wiki_pages(vault))
    raws = raw_entries(vault)      # bền: không parse lại note thô không đổi (7,75 s ở 18,5k note)
    allowed = {p.title for p in pages} | {n.title for n in raws}
    wiki_titles = {p.title for p in pages}
    for t in extra_titles:
        if t := safe_title(str(t)):
            allowed.add(t)
            wiki_titles.add(t)
    return LinkSanitizeCtx(
        allowed=allowed, alias_map=_alias_map(pages),
        raw_urls={n.title.casefold(): n.source for n in raws},
        wiki_titles=frozenset(wiki_titles),
    )


def raw_cites_to_urls(body: str, ctx: LinkSanitizeCtx) -> str:
    """`[[note-thô|nhãn]]` trong thân trang wiki → `[nhãn](URL nguồn)`, hoặc nhãn trơn nếu nguồn
    không có URL. Idempotent.

    Quy ước (2026-09-20): **trang wiki chỉ [[link]] trang wiki**. Link tới `00_Inbox` làm bẩn đồ
    thị Obsidian (bấm khái niệm ra bản thô) và điều hướng sai tầng; provenance vẫn đủ: `sources`
    frontmatter giữ slug note thô, thân trích URL GỐC đọc được. Không đụng link trang wiki.
    """
    def _repl(m: re.Match[str]) -> str:
        target, label = m.group(1).strip(), m.group(2)
        base = target.split("#", 1)[0].strip()
        display = (label if label is not None else base).strip()
        if not base or base in ctx.wiki_titles or base.casefold() not in ctx.raw_urls:
            return m.group(0)                      # trang wiki / đích lạ → để sanitize lo
        url = ctx.raw_urls[base.casefold()]
        return f"[{display}]({url})" if url.startswith(("http://", "https://")) else display

    return _SANITIZE_LINK_RE.sub(_repl, body)


def sanitize_wikilinks(
    body: str,
    *,
    page_title: str,
    allowed: set[str],
    alias_map: dict[str, str] | None = None,
) -> str:
    """Gỡ self-link + dangling → chữ thường (0 LLM). Giữ link resolve được tới trang/raw khác.

    Root-cause: LLM hay (1) bọc tên trang đang viết thành ``[[Trang này]]``, (2) ``[[Local SSDs]]``
    cho cụm từ chung chưa có trang. Web/Obsidian rồi bấm vào trang ma / tự vòng. Idempotent.
    """
    amap = alias_map or {}
    page_cf = (page_title or "").casefold()
    allowed_cf = {a.casefold(): a for a in allowed}

    def _resolve(raw: str) -> str | None:
        t = raw.split("#", 1)[0].strip()
        if not t:
            return None
        if t in allowed:
            return t
        if (hit := allowed_cf.get(t.casefold())):
            return hit
        if (n := _norm_name(t)) and (canon := amap.get(n)) and canon in allowed:
            return canon
        if (canon := _acro_lookup(amap, t)) and canon in allowed:
            return canon
        return None

    def _repl(m: re.Match[str]) -> str:
        target, label = m.group(1).strip(), m.group(2)
        display = (label if label is not None else target).strip()
        canon = _resolve(target)
        if canon is None or canon.casefold() == page_cf:
            return display
        return m.group(0)

    return _SANITIZE_LINK_RE.sub(_repl, _normalize_wikilinks(body))


def _strip_leading_frontmatter(text: str) -> str:
    """LLM đôi khi trả kèm khối '---...---' dù bị cấm → bỏ, tránh write_page tạo frontmatter kép."""
    m = re.match(r"^---\s*\n.*?\n---\s*\n?", text, re.DOTALL)
    return text[m.end():].lstrip() if m else text


_EMBEDDED_FM = re.compile(
    r"\A(?P<h1>#[^\n]*\n\s*)?---\n(?P<yaml>(?:[A-Za-z_][\w-]*:[^\n]*\n)+)---\n\s*(?P<h1b>#[^\n]*\n)?")


def split_embedded_frontmatter(body: str) -> tuple[str, list[str]]:
    """Gỡ khối YAML `---…---` ở ĐẦU thân hoặc NGAY SAU H1 đầu → (thân sạch, aliases trong khối).

    Ca 2026-10-01: Gemini dán nguyên note Obsidian (kèm frontmatter riêng) vào `body` của
    wiki_save → 10/10 trang gaze-estimation có khối `tags/aliases/date` lồng sau H1 và H1 lặp 2 lần.
    Alias khai trong khối đó KHÔNG có hiệu lực (Obsidian và search chỉ đọc frontmatter đầu file) →
    hỏi 'GazeTR' không khớp alias. Nên gỡ khối + MANG alias sang frontmatter thật, không vứt đi.
    """
    import yaml

    m = _EMBEDDED_FM.match(body.lstrip())
    if not m:
        return body, []
    try:
        meta = yaml.safe_load(m.group("yaml")) or {}
    except yaml.YAMLError:
        return body, []
    al = meta.get("aliases") or [] if isinstance(meta, dict) else []
    aliases = [str(a).strip() for a in ([al] if isinstance(al, str) else al) if str(a).strip()]
    head = m.group("h1") or m.group("h1b") or ""
    return (head.strip() + "\n\n" if head else "") + body.lstrip()[m.end():].lstrip(), aliases


_HDR2 = re.compile(r"^##\s+", re.MULTILINE)
_PAGE_DELIM = re.compile(r"^=== ?PAGE:.*$\n?", re.MULTILINE)       # vạch tách trang của compile
_MEDIAWIKI_H2 = re.compile(r"^==\s*([^=\n].*?)\s*==\s*$", re.MULTILINE)


def strip_ingest_artifacts(body: str) -> str:
    """Gỡ artifact pipeline: ``## Facts`` dump tiếng Anh, wrapper ``## Narrative``, vạch
    ``=== PAGE: X ===`` lọt vào thân, heading kiểu MediaWiki ``== X ==`` (→ ``## X``).

    Dùng sau compile LLM, khi gộp trang và khi dọn vault hàng loạt (0 LLM).
    """
    if body:
        body = _MEDIAWIKI_H2.sub(r"## \1", _PAGE_DELIM.sub("", body))
    if not body or "## Facts" not in body and "## Narrative" not in body:
        return body
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^##\s+Facts\s*$", line, re.I):
            i += 1
            while i < len(lines) and not _HDR2.match(lines[i]):
                i += 1
            continue
        if re.match(r"^##\s+Narrative\s*$", line, re.I):
            i += 1
            continue
        out.append(line)
        i += 1
    text = "\n".join(out)
    # Bỏ khối ## Cập nhật [date] rỗng (chỉ còn heading trước Facts đã gỡ)
    text = re.sub(
        r"(?:^## Cập nhật \[[^\]]+\]\s*\n)+(?=\s*$|\Z)",
        "",
        text,
        flags=re.MULTILINE,
    )
    return text.strip()


def clean_wiki_artifacts(vault: str | Path) -> dict:
    """Dọn ``## Facts`` / ``## Narrative`` trên mọi trang wiki (0 LLM)."""
    cleaned, skipped = 0, 0
    for note in iter_wiki_pages(vault):
        new_body = strip_ingest_artifacts(sanitize_latex_math(note.body))
        if new_body == note.body:
            skipped += 1
            continue
        note.body = new_body
        save_note(note)
        cleaned += 1
    if cleaned:
        rebuild_index(vault)
        log_event(vault, "clean", "artifacts", f"{cleaned} trang dọn, {skipped} giữ nguyên")
    return {"cleaned": cleaned, "skipped": skipped}


def pages_with_facts_dump(vault: str | Path) -> list[str]:
    """Liệt kê trang còn ``## Facts`` (cần recompile hoặc clean)."""
    return [
        n.title for n in iter_wiki_pages(vault)
        if re.search(r"^##\s+Facts\s*$", n.body, re.I | re.MULTILINE)
    ]


def canonical_title(vault: str | Path, title: str) -> str:
    """NGĂN case-collision tại nguồn: nếu đã có trang `_Wiki` cùng tên KHÁC hoa/thường, trả về
    case CANONICAL (bản cũ) thay vì tạo tên lệch.

    Vì sao: Windows case-insensitive → 'X' và 'x' là CÙNG file vật lý, nhưng git (case-sensitive)
    thấy 2 entry → dirty ping-pong (đã dính bug thật ở radar-vault: 'Sức khỏe' ↔ 'sức khỏe').
    LLM tạo trang lệch case giữa các lần → guard này khiến lần sau tái dùng đúng bản đầu.
    """
    wd = wiki_dir(vault)
    if not wd.exists():
        return title
    low = title.casefold()
    for p in wd.glob("*.md"):
        if p.stem.casefold() == low:
            return p.stem                    # đã có bản cùng tên → dùng case cũ (canonical)
    return title


def sanitize_latex_math(body: str) -> str:
    """Sửa lỗi LaTeX phổ biến do LLM (Obsidian/MathJax không render được)."""
    if not body or ("$" not in body and "\\[" not in body):
        return body

    def _fix(seg: str) -> str:
        seg = re.sub(r"\\mathrm\{JVP\}\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"JVP\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"\\mathrm\{JVP\}_\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"([uv])\\theta\b", r"\1_\\theta", seg)
        seg = re.sub(r"([uv])_\\_theta", r"\1_\\theta", seg)
        return seg

    parts = re.split(r"(\$\$[\s\S]*?\$\$|\$[^$\n]+\$|\\\[[\s\S]*?\\\])", body)
    return "".join(_fix(p) if i % 2 else p for i, p in enumerate(parts))


@locked_write
def write_page(
    vault: str | Path,
    title: str,
    body: str,
    *,
    sources: list[str] | None = None,
    page_type: str = "concept",
    tags: list[str] | None = None,
    status: str = "draft",
    aliases: list[str] | None = None,
    link_ctx: LinkSanitizeCtx | None = None,
) -> dict:
    """Ghi/cập nhật 1 trang wiki + rebuild index. Dùng chung cho ingest & save_page.

    KHÔNG gọi LLM. Trả {page, action}. ``aliases`` (chuẩn Obsidian) → khớp link viết tắt/đồng nghĩa.
    Mọi body qua ``sanitize_wikilinks``: gỡ self-link + dangling (chỉ giữ link trang/raw thật).
    ``link_ctx``: truyền từ batch ingest để peer cùng lần vẫn link được trước khi ghi xong.
    """
    title = canonical_title(vault, safe_title(title))   # ngăn case-collision (tái dùng bản cũ)
    page_file = wiki_dir(vault) / f"{title}.md"
    action = "updated" if page_file.exists() else "created"
    ctx = link_ctx or build_link_sanitize_ctx(vault, extra_titles=[title])
    body, embedded_aliases = split_embedded_frontmatter(body)
    if embedded_aliases:
        aliases = [*(aliases or []), *(a for a in embedded_aliases if safe_title(a) != title)]
    body = strip_ingest_artifacts(sanitize_latex_math(body))
    body = raw_cites_to_urls(body, ctx)          # wiki chỉ link wiki: trích nguồn thô → URL gốc
    body = sanitize_wikilinks(
        body, page_title=title, allowed=ctx.allowed | {title}, alias_map=ctx.alias_map,
    )
    meta = {
        "type": page_type,
        "tags": tags or [f"type/{page_type}"],
        "sources": sources or [],
        "updated": datetime.date.today().isoformat(),
        "status": status,
        "source_count": len(sources or []),
    }
    # Cập nhật: giữ field ngoài quyền write_page (summary/review_by/created…) + gộp alias cũ.
    if action == "updated":
        try:
            old = load_note(page_file).meta
        except Exception:  # noqa: BLE001 — YAML hỏng: ghi mới như trước
            old = {}
        meta = {**{k: v for k, v in old.items() if k not in meta}, **meta}
        old_aliases = old.get("aliases") or []
        if isinstance(old_aliases, str):
            old_aliases = [old_aliases]
        aliases = [*old_aliases, *(aliases or [])]
    if aliases:
        meta["aliases"] = list(dict.fromkeys(aliases))
    note = Note(
        path=page_file,
        meta=meta,
        body=body if body.lstrip().startswith("#") else f"# {title}\n\n{body}",
    )
    save_note(note)
    rebuild_index(vault)
    return {"page": str(page_file), "action": action, "title": title}


def page_digest(
    vault: str | Path, *, limit: int = 120, summary_len: int = 110,
    exclude_sensitive: bool = True,
) -> list[dict]:
    """Bản đồ trang ĐÃ CÓ: ``[{title, type, summary}]`` — để agent ĐỐI CHIẾU & ground ``[[link]]``.

    Khác list tên trơ: kèm summary 1 dòng (``_first_prose``) nên agent semantic-match được
    khái niệm đang viết ↔ trang sẵn có, link đúng tên thay vì đoán mò ra broken link. MOC lên
    đầu (đó là bản đồ cụm). Cắt ``limit`` để không thổi context khi vault lớn.
    """
    out = [
        {
            "title": p.title,
            "type": str(p.meta.get("type", "concept")),
            "summary": _first_prose(p.body)[:summary_len],
        }
        for p in iter_wiki_pages(vault)
        if not exclude_sensitive or not is_sensitive_note(p)
    ]
    out.sort(key=lambda d: (d["type"] not in _NAV_TYPES, d["title"].lower()))
    return out[:limit]


def check_links(vault: str | Path, body: str) -> dict:
    """Soi ``[[link]]`` trong ``body`` → target CHƯA có trang + gợi ý tên gần đúng.

    Dùng làm feedback sau ``wiki_save``: agent thấy link 'lửng' thì sửa trỏ trang đã có (ground)
    hoặc tạo trang mới. 'Hợp lệ' = trang wiki HOẶC note raw (giống định nghĩa broken ở ``lint``).
    """
    import difflib

    pages = list(iter_wiki_pages(vault))
    wiki_titles = sorted(p.title for p in pages)
    from .rawindex import raw_entries

    valid = set(wiki_titles) | {n.title for n in raw_entries(vault)}
    amap = _alias_map(pages)        # alias/acronym/ký-hiệu → title: [[AI]] không bị tính broken

    def _resolvable(t: str) -> bool:
        return t in valid or _norm_name(t) in amap or _acro_lookup(amap, t) is not None

    targets = {m.split("|")[0].strip() for m in re.findall(r"\[\[([^\]]+)\]\]", body)}
    broken = sorted(t for t in targets if t and not _resolvable(t))
    suggestions = {
        t: near
        for t in broken
        if (near := difflib.get_close_matches(t, wiki_titles, n=2, cutoff=0.6))
    }
    return {"broken_links": broken, "suggestions": suggestions}


def _page_aliases(meta: dict) -> list[str]:
    """Đọc `aliases:`/`alias:` (chuẩn Obsidian) từ frontmatter — list hoặc chuỗi đơn."""
    a = meta.get("aliases", meta.get("alias")) or []
    if isinstance(a, str):
        a = [a]
    return [str(x).strip() for x in a if str(x).strip()]


def _name_variants(title: str, aliases: list[str]) -> set[str]:
    """Tập 'tên chuẩn hoá' khớp 1 trang: norm(title)+norm(alias) + acronym của chúng."""
    out: set[str] = set()
    for n in (title, *aliases):
        if nn := _norm_name(n):
            out.add(nn)
        if ac := _acronym(n):
            out.add(ac)
    return out


class AliasMap(dict):
    """norm-variant (title/alias + viết tắt của tên nhiều từ) → title. `.names`: CHỈ tên thật
    (title/alias chuẩn hoá) — tra VIẾT TẮT CỦA LINK phải đi qua đây (`_acro_lookup`)."""

    names: dict[str, str]


@corpus_memo
def _alias_map(pages: list[Note]) -> AliasMap:
    """norm-variant (title/alias/acronym) → title trang. Khớp link/alias O(1), 0 LLM.

    Trang đầu tiên chiếm 1 variant (setdefault) → ổn định khi acronym trùng (vd 2 trang cùng 'ai').
    """
    m = AliasMap()
    m.names = {}
    for p in pages:
        for v in _name_variants(p.title, _page_aliases(p.meta)):
            m.setdefault(v, p.title)
        for n in (p.title, *_page_aliases(p.meta)):
            if nn := _norm_name(n):
                m.names.setdefault(nn, p.title)
    return m


def _acro_lookup(amap: dict[str, str], name: str) -> str | None:
    """Link nhiều từ → trang có TÊN THẬT bằng viết tắt của nó ('Retrieval Augmented Generation' →
    trang 'RAG'). KHÔNG so viết tắt với viết tắt: 'CoQA dataset' ('cd') từng khớp 'Community
    detection' ('cd') → lint giấu link gãy, wiki_save UPDATE nhầm trang, multihop đi sai."""
    ac = _acronym(name)
    return getattr(amap, "names", amap).get(ac) if ac else None


def title_resolver(pages: dict[str, Note]) -> Callable[[str], str | None]:
    """Hàm `[[X|nhãn]]` → tiêu đề trang CÓ THẬT trong `pages`: khớp tên, rồi alias (tên chuẩn hoá
    / viết tắt). Dùng chung cho query_context, wiki_read, _traverse."""
    amap = _alias_map(list(pages.values()))

    def resolve(target: str) -> str | None:
        t = target.split("|")[0].strip()
        return t if t in pages else (amap.get(_norm_name(t)) or _acro_lookup(amap, t))

    return resolve


def resolve_link_target(
    vault: str | Path, name: str, *, pages: list[Note] | None = None, fuzzy: float = 0.9
) -> str | None:
    """Tên bất kỳ (title/alias/viết tắt/ký hiệu) → title trang ĐÃ CÓ, hoặc None. 0 LLM.

    Thứ tự: (1) trùng title chính xác → (2) khớp alias/acronym/ký-hiệu đã chuẩn hoá →
    (3) fuzzy difflib trên title chuẩn hoá (≥ ``fuzzy``). Nền cho dedup + link alias kiểu Obsidian.
    """
    import difflib

    pages = list(iter_wiki_pages(vault)) if pages is None else pages
    by_title = {p.title for p in pages}
    name_s = safe_title(name)
    if name_s in by_title:
        return name_s
    amap = _alias_map(pages)
    if hit := (amap.get(_norm_name(name)) if _norm_name(name) else None) or _acro_lookup(
            amap, name):
        return hit
    norm_to_title = {_norm_name(p.title): p.title for p in pages}
    near = difflib.get_close_matches(_norm_name(name), list(norm_to_title), n=1, cutoff=fuzzy)
    if near:
        return norm_to_title[near[0]]
    # (4) Đảo THỨ TỰ từ: 'ImageNet Benchmark and Datasets' ↔ '… Datasets and Benchmarks'.
    # So trên tập-từ-đã-sort (cutoff cao + ≥3 token) → bắt near-dup pipeline đặt tên đảo, KHÔNG
    # gộp nhầm khái niệm khác (differ bởi TỪ chứ không phải thứ tự — vd Generation vs Training).
    qs = _sorted_norm(name)
    if len(qs.split()) >= 3:
        sorted_to_title = {_sorted_norm(p.title): p.title for p in pages}
        near2 = difflib.get_close_matches(qs, list(sorted_to_title), n=1, cutoff=0.9)
        if near2:
            return sorted_to_title[near2[0]]
    return None


def pages_referencing(vault: str | Path, title: str) -> list[str]:
    """Propagation (A-MEM 'cập nhật bộ nhớ sau update'): trang nào [[link]] tới `title`.

    Sau khi đổi trang X → các trang trỏ tới X có thể đang nhắc thông tin cũ → nên rà lại.
    """
    title = safe_title(title)
    return sorted(
        p.title for p in iter_wiki_pages(vault)
        if p.title != title and title in {t.split("|")[0].strip() for t in p.wikilinks}
    )
