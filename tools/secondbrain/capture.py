"""Passive Capture — thu nguồn raw vào 00_Inbox/ thay vì bắt user viết note thủ công.

  - capture_from_url(url)         : fetch web page → strip HTML → note (gist: raw + comment API)
  - capture_from_commit(message)  : git commit message → Decision note
  - capture_from_rss(feeds)       : RSS/Atom feed → note mỗi item
  - capture_from_transcript(text) : meeting transcript → Meeting note
  - capture_from_file(path)       : .docx/.xlsx/.pptx/.pdf → trích text → note

Core Python: dùng stdlib (urllib + html.parser + xml.etree), không dep nặng.
Guardrail: capture luôn lưu vào 00_Inbox/ (capture-first, immutable), ingest/xử lý sau.
"""

from __future__ import annotations

import json
import logging
import random
import re
import time
from dataclasses import dataclass
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

logger = logging.getLogger("secondbrain.capture")

# Mã lỗi TẠM THỜI → đáng retry (server quá tải / rate-limit). 403/404/401/410 là VĨNH VIỄN → bỏ.
_RETRY_CODES = {429, 500, 502, 503, 504}

_INBOX = "00_Inbox"
_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
# GitHub gist: trang HTML đầy chrome (Sign in/Star/Download) → strip ra rác.
# Bắt URL gist để lấy RAW (sạch, đủ) + comment qua API thay vì parse HTML.
_GIST_RE = re.compile(r"gist\.github\.com/([^/?#]+)/([0-9a-fA-F]{16,})")


@dataclass
class CaptureResult:
    title: str
    content: str           # full markdown (frontmatter + body)
    source: str            # url / commit / rss / transcript
    saved_path: str | None = None
    duplicate: bool = False    # nguồn đã capture trước đó → dùng lại note cũ, không tạo bản trùng
    upgraded: bool = False     # note cũ (arXiv chỉ abstract) được nâng cấp toàn văn tại chỗ


# ── HTML → text (stdlib) ───────────────────────────────────────────────────────

class _TextExtractor(HTMLParser):
    """Bóc text từ HTML. ƯU TIÊN nội dung trong <article>/<main> → bỏ nav/menu/quảng cáo.

    Nhiều trang tin (TechCrunch, HF blog) bọc bài trong <article>/<main>, còn menu/footer nằm
    ngoài. Nếu tìm thấy phần body chính (đủ dài) → chỉ lấy nó; không thì fallback toàn trang.
    """

    _SKIP = {
        "script", "style", "noscript", "nav", "footer", "header", "aside",
        "form", "button", "svg", "select", "menu", "dialog",
    }
    _MAIN = {"article", "main"}
    _BREAK = {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "section", "tr"}

    def __init__(self) -> None:
        super().__init__()
        self._all: list[str] = []
        self._main: list[str] = []
        self._skip_depth = 0
        self._main_depth = 0
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in self._SKIP:
            self._skip_depth += 1
        elif tag in self._MAIN:
            self._main_depth += 1
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag in self._SKIP and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag in self._MAIN and self._main_depth > 0:
            self._main_depth -= 1
        elif tag == "title":
            self._in_title = False
        elif tag in self._BREAK:
            self._all.append("\n")
            if self._main_depth > 0:
                self._main.append("\n")

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()
            return
        if self._skip_depth > 0:
            return
        text = data.strip()
        if not text:
            return
        self._all.append(text)
        if self._main_depth > 0:
            self._main.append(text)

    def get_text(self) -> str:
        # Body chính đủ dài → dùng (loại nav/menu); không thì lấy toàn trang.
        parts = self._main if len("".join(self._main)) > 200 else self._all
        raw = " ".join(parts)
        raw = re.sub(r"[ \t]+", " ", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        return raw.strip()


def _strip_html(html: str) -> tuple[str, str]:
    """Trả về (title, plain_text) từ HTML."""
    parser = _TextExtractor()
    try:
        parser.feed(html)
    except Exception as e:
        logger.warning(f"HTML parse error: {e}")
    return parser.title, parser.get_text()


def _fetch_url(url: str, timeout: int = 15, *, retries: int = 2, backoff: float = 0.6) -> str:
    """Tải HTML từ URL — giả trình duyệt + RETRY có backoff cho lỗi TẠM (timeout/5xx/429).

    Học cách crawl bền bỉ + lịch sự của MediaCrawler: thử lại lỗi tạm (lùi dần + jitter để không
    dồn dập), nhưng KHÔNG retry lỗi VĨNH VIỄN (403/404/401/410) — vô ích, chỉ tổ phiền server.
    Tách riêng để test mock được.
    """
    from urllib.parse import urlparse

    if urlparse(url).scheme not in ("http", "https"):
        raise ValueError(f"scheme không hỗ trợ (chỉ http/https): {url!r}")
    req = Request(url, headers={                  # giả trình duyệt → trang trả nội dung đầy đủ hơn
        "User-Agent": _UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,vi;q=0.8",
    })
    last_exc: Exception | None = None
    for attempt in range(retries + 1):
        try:
            with urlopen(req, timeout=timeout) as resp:  # noqa: S310 — URL do user cung cấp
                charset = resp.headers.get_content_charset() or "utf-8"
                return resp.read().decode(charset, errors="replace")
        except HTTPError as e:
            if e.code not in _RETRY_CODES:           # vĩnh viễn → khỏi thử lại, ném luôn
                raise
            last_exc = e
        except (URLError, TimeoutError, ConnectionError, OSError) as e:   # tạm → thử lại
            last_exc = e
        if attempt < retries:
            time.sleep(backoff * (2 ** attempt) + random.uniform(0, 0.3))
    assert last_exc is not None                      # luôn có lỗi nếu tới đây (đã thử hết)
    raise last_exc


# ── Note builder ────────────────────────────────────────────────────────────

def _slugify(text: str, maxlen: int = 40) -> str:
    s = re.sub(r"[^\w\s-]", "", text).strip()
    s = re.sub(r"[\s]+", "_", s)
    return s[:maxlen] or "capture"


def _build_note(
    title: str,
    body: str,
    source: str,
    tags: list[str],
    extra_meta: dict | None = None,
) -> str:
    """Tạo markdown note với frontmatter chuẩn schema.

    Field `type:` (chuẩn thống nhất toàn hệ — xem `_SCHEMA.md` §2) trích từ tag `type/<kind>`
    đầu tiên; GIỮ tags facet (Obsidian nav + mcp đọc `type/learning`). Note capture dùng
    `type: <capture-kind>` (web-capture/rss-capture/meeting…), khác enum wiki nhưng CÙNG field.
    """
    today = date.today().isoformat()
    tag_str = ", ".join(tags)
    note_type = next((t.split("/", 1)[1] for t in tags if t.startswith("type/")), "note")
    lines = [
        "---",
        f"type: {note_type}",
        f"created: {today}",
        f"tags: [{tag_str}]",
        "status: draft",
        "confidence: low",
        f"source: {source}",
    ]
    for k, v in (extra_meta or {}).items():
        lines.append(f"{k}: {v}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {title}")
    lines.append("")
    lines.append(body)
    lines.append("")
    return "\n".join(lines)


def _unique_path(path: Path) -> Path:
    """Tránh ghi đè im lặng: nếu trùng tên → thêm hậu tố _2, _3… (giữ nguồn raw an toàn).

    Trùng KHÔNG phân biệt hoa/thường: CI (Linux) từng lưu '…_Without_AI.md' cạnh '…_without_AI.md'
    → trên Windows 2 file chồng lên nhau, 1 tin mất và git báo sửa mãi không hết.
    """
    taken = {p.name.casefold() for p in path.parent.iterdir()} if path.parent.is_dir() else set()
    cand, i = path, 2
    while cand.name.casefold() in taken:
        cand = path.with_name(f"{path.stem}_{i}{path.suffix}")
        i += 1
    return cand


def _save(content: str, filename: str, vault: Path) -> str:
    """Lưu note vào 00_Inbox/ (không ghi đè bản trùng tên). Trả về relative path."""
    out = _unique_path(vault / _INBOX / filename)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    return str(out.relative_to(vault)).replace("\\", "/")


# ── Capture sources ───────────────────────────────────────────────────────────

def _capture_gist(url: str, user: str, gid: str, vault: Path, save: bool) -> CaptureResult:
    """GitHub gist → raw (sạch, không cắt) + comment qua API (thay vì strip HTML đầy chrome)."""
    raw = _fetch_url(f"https://gist.github.com/{user}/{gid}/raw").strip()
    title = next((ln.lstrip("# ").strip() for ln in raw.splitlines() if ln.strip()), gid)[:80]
    parts = [f"> Nguồn: {url}", "", raw]
    try:
        comments = json.loads(_fetch_url(f"https://api.github.com/gists/{gid}/comments"))
    except Exception as e:  # noqa: BLE001 — không có comment/API lỗi → vẫn lưu phần raw
        logger.warning(f"gist comments lỗi: {e}")
        comments = []
    if comments:
        parts += ["", f"## Comments ({len(comments)})", ""]
        for c in comments:
            who = (c.get("user") or {}).get("login", "?")
            when = (c.get("created_at") or "")[:10]
            parts.append(f"**{who}** ({when}):\n\n{(c.get('body') or '').strip()}\n")
    content = _build_note(title, "\n".join(parts), source=url,
                          tags=["type/web-capture", "type/gist"])
    saved = None
    if save:
        fname = f"{date.today().isoformat()}_gist_{_slugify(title, 30)}.md"
        saved = _save(content, fname, vault)
    return CaptureResult(title=title, content=content, source=url, saved_path=saved)


# arXiv: trang /abs/ chỉ có ABSTRACT (+ menu "NASA ADS", "Submission history") → ingest từ đó mất
# toàn bộ phương pháp/thí nghiệm (GPTQ 2026-09-19: 5.7k ký tự abs vs ~60k toàn văn). Lấy TOÀN VĂN:
# bản HTML (LaTeXML, giữ mục + công thức) → PDF (pypdf) → chỉ abstract kèm cảnh báo.
_ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
_LTX_HEADING = re.compile(r'<h([2-5])[^>]*class="ltx_title[^"]*"[^>]*>(.*?)</h\1>', re.S)
_HEADING_LEVEL = {"2": "##", "3": "###", "4": "####", "5": "####"}


def _meta_tags(html: str, name: str) -> list[str]:
    from html import unescape

    return [unescape(v).strip()
            for v in re.findall(rf'<meta name="{name}" content="([^"]*)"', html)]


def _arxiv_html_text(html: str) -> str:
    """HTML LaTeXML của arXiv → markdown thô: heading → ##/###, công thức → $alttext$, bỏ tài
    liệu tham khảo + tiêu đề/abstract (đã có ở phần đầu note)."""
    from html import unescape

    html = re.sub(r'<section[^>]*class="[^"]*ltx_bibliography.*?</section>', "", html, flags=re.S)
    html = re.sub(r'<div[^>]*class="[^"]*ltx_abstract.*?</div>', "", html, count=1, flags=re.S)
    html = re.sub(r'<math[^>]*?alttext="([^"]*)"[^>]*>.*?</math>',
                  lambda m: f" ${unescape(m.group(1))}$ ", html, flags=re.S)
    html = _LTX_HEADING.sub(
        lambda m: f"<p>{_HEADING_LEVEL[m.group(1)]} {_strip_html(m.group(2))[1]}</p>", html)
    text = _strip_html(html)[1]
    return re.sub(r"\n[ \t]+", "\n", text).strip()


def _fetch_bytes(url: str, timeout: int = 60) -> bytes:
    """Tải nhị phân (PDF). Tách riêng để test mock được."""
    req = Request(url, headers={"User-Agent": _UA})
    with urlopen(req, timeout=timeout) as resp:  # noqa: S310 — URL arXiv dựng từ ID đã kiểm
        return resp.read()


def _arxiv_pdf_text(arxiv_id: str) -> str:
    import tempfile

    from . import office

    with tempfile.TemporaryDirectory() as d:
        pdf = Path(d) / "paper.pdf"
        pdf.write_bytes(_fetch_bytes(f"https://arxiv.org/pdf/{arxiv_id}"))
        return office.extract_text(pdf)


def _capture_arxiv(arxiv_id: str, vault: Path, save: bool) -> CaptureResult:
    """Paper arXiv → metadata (tác giả, ngày, comment) + abstract + TOÀN VĂN (HTML → PDF)."""
    from html import unescape

    abs_url = f"https://arxiv.org/abs/{arxiv_id}"
    page = _fetch_url(abs_url)
    title = (_meta_tags(page, "citation_title") or [f"arXiv {arxiv_id}"])[0]
    authors = [" ".join(reversed(a.split(", ", 1))) for a in _meta_tags(page, "citation_author")]
    abstract = " ".join((_meta_tags(page, "citation_abstract") or [""])[0].split())
    date_ = (_meta_tags(page, "citation_date") or [""])[0].replace("/", "-")
    cm = re.search(r'<td class="tablecell comments[^"]*">(.*?)</td>', page, re.S)
    comments = unescape(re.sub(r"<[^>]+>", "", cm.group(1))).strip() if cm else ""

    full, via = "", ""
    for label, fetch in (
        ("HTML", lambda: _arxiv_html_text(_fetch_url(f"https://arxiv.org/html/{arxiv_id}", 30))),
        ("PDF", lambda: _arxiv_pdf_text(arxiv_id)),
    ):
        try:
            full = fetch()
        except Exception as e:  # noqa: BLE001 — chưa có HTML (404) / thiếu pypdf → thử cách sau
            logger.info(f"arXiv {arxiv_id} {label} lỗi: {e}")
            continue
        if len(full) > 2000:                      # toàn văn thật (không phải trang lỗi/rỗng)
            via = label
            break
        full = ""
    info = " · ".join(x for x in (", ".join(authors), date_, comments) if x)
    body = f"> Nguồn: {abs_url} · arXiv:{arxiv_id}" + (f"\n> {info}" if info else "")
    body += f"\n\n## Abstract\n\n{abstract}\n\n"
    body += (f"## Toàn văn (arXiv {via})\n\n{full}" if full else
             "> ⚠️ Chưa lấy được TOÀN VĂN (arXiv chưa có bản HTML, PDF lỗi/thiếu pypdf) — note chỉ "
             "có abstract. Tải PDF rồi `capture_file` để ingest đủ phương pháp/kết quả.")
    content = _build_note(title, body, source=abs_url, tags=["type/paper", "type/web-capture"],
                          extra_meta={"arxiv": f'"{arxiv_id}"',
                                      "authors": json.dumps(authors, ensure_ascii=False),
                                      "fulltext": "true" if full else "false"})
    saved = None
    if save:
        slug = f"arxiv_{arxiv_id.replace('.', '')}_{_slugify(title, 30)}"
        fname = f"{date.today().isoformat()}_{slug}.md"
        saved = _save(content, fname, vault)
    return CaptureResult(title=title, content=content, source=abs_url, saved_path=saved)


_SOURCE_LINE = re.compile(r"^source:[ \t]*['\"]?(\S+?)['\"]?[ \t]*$", re.M)


def _norm_source(url: str) -> str:
    """Khoá so trùng nguồn: bỏ scheme/www/#/'/' cuối, lowercase; arXiv → `arxiv:<id>` (abs/pdf/html
    và mọi phiên bản vN là CÙNG 1 paper)."""
    if m := _ARXIV_RE.search(url):
        return f"arxiv:{m.group(1)}"
    u = re.sub(r"^https?://(www\.)?", "", url.strip().split("#")[0], flags=re.I)
    return u.rstrip("/").lower()


def _find_captured(vault: Path, url: str) -> Path | None:
    """Note thô ĐÃ capture từ cùng nguồn (so `source:` frontmatter) trong 00_Inbox/Clippings."""
    from .vault_io import inbox_files

    key = _norm_source(url)
    for f in inbox_files(vault):
        head = f.read_text(encoding="utf-8", errors="replace")[:1500]
        if (m := _SOURCE_LINE.search(head)) and _norm_source(m.group(1)) == key:
            return f
    return None


def capture_from_url(
    url: str,
    vault: Path,
    save: bool = True,
) -> CaptureResult:
    """Fetch web page → strip HTML → note 00_Inbox. GitHub gist: dùng raw + comment API.
    arXiv (abs/pdf/html): lấy TOÀN VĂN + metadata thay vì chỉ trang abstract.

    CÙNG nguồn đã capture → KHÔNG tạo bản trùng (GPTQ 2026-09-19 từng có 2 note: abstract + toàn
    văn): trả note cũ (`duplicate=True`); riêng note arXiv cũ CHƯA có toàn văn → nâng cấp TẠI CHỖ
    (giữ tên file → mọi [[trích nguồn]] vẫn đúng).
    """
    if save and vault is not None and (dup := _find_captured(Path(vault), url)):
        rel = dup.relative_to(Path(vault)).as_posix()
        old = dup.read_text(encoding="utf-8")
        if (m := _ARXIV_RE.search(url)) and "fulltext: true" not in old:
            fresh = _capture_arxiv(m.group(1), Path(vault), save=False)
            if "fulltext: true" in fresh.content:
                dup.write_text(fresh.content, encoding="utf-8")
                return CaptureResult(fresh.title, fresh.content, fresh.source, rel, upgraded=True)
        h1 = re.search(r"(?m)^#\s+(.+)$", old)
        return CaptureResult(h1.group(1).strip() if h1 else dup.stem, old, url, rel, duplicate=True)
    m = _GIST_RE.search(url)
    if m:
        return _capture_gist(url, m.group(1), m.group(2), vault, save)
    if m := _ARXIV_RE.search(url):
        return _capture_arxiv(m.group(1), vault, save)

    html = _fetch_url(url)
    title, text = _strip_html(html)
    title = title or url

    body = f"> Nguồn: {url}\n\n{text}"   # KHÔNG cắt — lớp raw giữ đủ nội dung nguồn
    content = _build_note(title, body, source=url, tags=["type/web-capture"])

    saved = None
    if save:
        fname = f"{date.today().isoformat()}_{_slugify(title)}.md"
        saved = _save(content, fname, vault)

    return CaptureResult(title=title, content=content, source=url, saved_path=saved)


_FILE_TAG = {
    ".docx": "type/word", ".xlsx": "type/excel", ".pptx": "type/pptx", ".pdf": "type/pdf",
}


def capture_from_file(path: str | Path, vault: Path, save: bool = True) -> CaptureResult:
    """Office/PDF file (.docx/.xlsx/.pptx/.pdf) → trích text → note 00_Inbox (nguồn raw).

    .docx/.xlsx/.pptx: stdlib. .pdf: cần `uv sync --extra pdf`. .doc/.xls/.ppt cũ chưa hỗ trợ.
    """
    from . import office

    src = Path(path)
    if not src.exists():
        raise FileNotFoundError(f"không thấy file: {src}")
    ext = src.suffix.lower()
    if ext not in office.SUPPORTED:
        raise ValueError(
            f"định dạng {ext or '(không rõ)'} chưa hỗ trợ. Hỗ trợ: "
            f"{', '.join(sorted(office.SUPPORTED))}. "
            "(.pdf/.doc/.xls/.ppt cần dep riêng — hãy 'Save As' .docx/.xlsx/.pptx)"
        )
    text = office.extract_text(src).strip()
    if not text:
        text = "_(không trích được text — file rỗng hoặc chỉ chứa ảnh/đối tượng nhúng)_"
    title = src.stem
    body = f"> Nguồn (file): {src.name}\n\n{text}"
    content = _build_note(
        title, body, source=f"file:{src.name}", tags=["type/file-capture", _FILE_TAG[ext]]
    )
    saved = None
    if save:
        fname = f"{date.today().isoformat()}_{_slugify(title)}.md"
        saved = _save(content, fname, vault)
    return CaptureResult(title=title, content=content, source=f"file:{src.name}", saved_path=saved)


def capture_from_text(
    text: str, vault: Path, *, title: str | None = None, save: bool = True
) -> CaptureResult:
    """Nội dung NGƯỜI DÙNG DÁN (tài liệu, bản thảo, ghi chú dài) → note THÔ trong 00_Inbox.

    Vì sao cần: trước đây chỉ URL/file mới có đường vào 00_Inbox, nên văn bản dán thẳng vào chat
    bị agent ghi THẲNG vào wiki với `sources: []`. Ca thật 2026-10-03: Gemini nhận bản đặc tả ERCF
    (~45 KB) — không có nguồn để đối chiếu "đã bỏ sót gì chưa", nó chọn đường an toàn là dồn
    NGUYÊN VĂN vào 1 trang 36 KB rồi xoá 4 trang đã tách. Có nguồn thô thì `wiki_save` đo được độ
    phủ (`source_coverage`) cho từng trang tách → tách mà vẫn chứng minh được không mất thông tin.

    Lưu NGUYÊN VĂN (nguồn thô bất biến). Chống trùng theo hash nội dung: dán lại cùng văn bản →
    dùng lại note cũ (`duplicate=True`), không đẻ bản sao trong Inbox.
    """
    import hashlib

    body = (text or "").strip()
    if not body:
        raise ValueError("nội dung rỗng")
    source = "text:" + hashlib.sha1(" ".join(body.split()).encode("utf-8")).hexdigest()[:16]
    if save and (prev := _find_captured(vault, source)) is not None:
        rel = str(prev.relative_to(vault)).replace("\\", "/")
        return CaptureResult(title=prev.stem, content=prev.read_text(encoding="utf-8"),
                             source=source, saved_path=rel, duplicate=True)
    if not title:
        head, _, rest = body.partition("\n")
        title = head.strip("# ").strip()[:80] or "Văn bản dán"
        if head.lstrip().startswith("#"):
            body = rest.strip()          # dòng đầu là heading → thành H1 của note, khỏi lặp 2 lần
    content = _build_note(title, body, source=source, tags=["type/text-capture"])
    saved = None
    if save:
        saved = _save(content, f"{date.today().isoformat()}_{_slugify(title)}.md", vault)
    return CaptureResult(title=title, content=content, source=source, saved_path=saved)


def capture_from_commit(
    message: str,
    vault: Path,
    repo: str = "",
    save: bool = True,
) -> CaptureResult:
    """Git commit message → Decision note (link với Project trong graph sau)."""
    first_line = message.strip().splitlines()[0] if message.strip() else "commit"
    title = f"Commit: {first_line[:60]}"
    body_parts = [f"```\n{message.strip()}\n```"]
    if repo:
        body_parts.insert(0, f"> Repo: {repo}")
    content = _build_note(
        title,
        "\n\n".join(body_parts),
        source=f"git:{repo}" if repo else "git",
        tags=["type/decision", "type/commit"],
    )

    saved = None
    if save:
        fname = f"{date.today().isoformat()}_commit_{_slugify(first_line, 30)}.md"
        saved = _save(content, fname, vault)

    return CaptureResult(title=title, content=content, source="git", saved_path=saved)


def _parse_feed(xml_text: str) -> list[dict]:
    """Parse RSS hoặc Atom feed → list[{title, link, summary}]. Stdlib xml.etree."""
    import xml.etree.ElementTree as ET

    items: list[dict] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        logger.warning(f"feed parse error: {e}")
        return items

    # RSS: channel/item; Atom: entry (namespaced)
    def _tag(el: object) -> str:
        return el.tag.split("}")[-1] if isinstance(el.tag, str) else ""

    for el in root.iter():
        name = _tag(el)
        if name in ("item", "entry"):
            entry = {"title": "", "link": "", "summary": "", "published": ""}
            for child in el:
                cname = _tag(child)
                if cname == "title":
                    entry["title"] = (child.text or "").strip()
                elif cname == "link":
                    href = (child.text or child.get("href", "") or "").strip()
                    rel = (child.get("rel") or "").strip().lower()
                    # Atom cho phép NHIỀU <link>/entry: ưu tiên rel='alternate'/không-rel (trang
                    # bài); đừng để rel='self'/'related'(pdf)/'enclosure' ĐÈ link tốt đã lấy.
                    if href and (not entry["link"] or rel in ("", "alternate")):
                        entry["link"] = href
                elif cname in ("description", "summary", "content", "encoded"):
                    txt = (child.text or "").strip()
                    if len(txt) > len(entry["summary"]):   # giữ bản DÀI nhất (encoded > teaser)
                        entry["summary"] = txt
                elif cname in ("pubDate", "published", "updated", "date"):
                    if not entry["published"]:
                        entry["published"] = (child.text or "").strip()  # ngày đăng RSS/Atom/dc
            if entry["title"]:
                items.append(entry)
    return items


def capture_from_rss(
    feed_urls: list[str],
    vault: Path,
    save: bool = True,
    max_items: int = 10,
) -> list[CaptureResult]:
    """Fetch RSS/Atom feeds → note mỗi item (đã strip HTML trong summary)."""
    results: list[CaptureResult] = []
    for feed_url in feed_urls:
        try:
            xml_text = _fetch_url(feed_url)
        except Exception as e:
            logger.warning(f"fetch feed failed {feed_url}: {e}")
            continue

        for item in _parse_feed(xml_text)[:max_items]:
            _, summary = _strip_html(item.get("summary", ""))
            link = item.get("link", feed_url)
            body = f"> Nguồn: {link}\n\n{summary}"
            content = _build_note(
                item["title"],
                body,
                source=link,
                tags=["type/rss-capture"],
            )
            saved = None
            if save:
                fname = f"{date.today().isoformat()}_rss_{_slugify(item['title'], 30)}.md"
                saved = _save(content, fname, vault)
            results.append(CaptureResult(
                title=item["title"], content=content, source=link, saved_path=saved
            ))
    return results


def capture_from_transcript(
    text: str,
    vault: Path,
    title: str = "",
    save: bool = True,
) -> CaptureResult:
    """Meeting transcript → Meeting note trong 00_Inbox (nguồn raw để ingest sau).

    Whisper transcription nằm ngoài scope — user cung cấp transcript text sẵn.
    """
    title = title or f"Meeting {date.today().isoformat()}"
    body = f"## Transcript\n\n{text}"
    content = _build_note(
        title,
        body,
        source="transcript",
        tags=["type/meeting"],
    )

    saved = None
    if save:
        fname = f"{date.today().isoformat()}_meeting_{_slugify(title, 30)}.md"
        saved = _save(content, fname, vault)

    return CaptureResult(title=title, content=content, source="transcript", saved_path=saved)
