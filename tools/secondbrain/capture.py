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
        raw = re.sub(r"\n[ \t]+", "\n", raw)             # dòng bảng markdown phải sát lề
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        return raw.strip()


_TABLE = re.compile(r"<table\b([^>]*)>((?:(?!<table\b).)*?)</table>", re.S | re.I)
_ROW = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.I)
_CELL = re.compile(r"<t([dh])\b([^>]*)>(.*?)</t[dh]>", re.S | re.I)


def _span(attrs: str, name: str) -> int:
    m = re.search(rf'{name}\s*=\s*["\']?(\d+)', attrs, re.I)
    return max(1, min(int(m.group(1)), 50)) if m else 1


def _table_md(inner: str) -> str:
    """1 bảng HTML → bảng markdown, GIỮ hàng/cột (colspan lặp ô, rowspan mang ô xuống hàng dưới).

    Bóc tag phẳng làm bảng thành chuỗi số không nhãn ('p50 p95 p50 p95 / 512 0.247 0.746…') →
    LLM trích fact bỏ gần hết: Mem0 chỉ 22%, A-MEM 7% số đo của nguồn vào được fact (2026-12-05).
    Bảng nhiều hàng phải giữ CẤU TRÚC để trích bằng chương trình (WASP 2026)."""
    from html import unescape

    rows: list[list[str]] = []
    carry: dict[int, tuple[int, str]] = {}            # cột → (số hàng còn mang, chữ)
    for rm in _ROW.finditer(inner):
        row: list[str] = []
        cells = iter(_CELL.finditer(rm.group(1)))
        col = 0
        while True:
            if col in carry:
                left, txt = carry[col]
                row.append(txt)
                carry = {**carry, col: (left - 1, txt)} if left > 1 else {
                    k: v for k, v in carry.items() if k != col}
                col += 1
                continue
            c = next(cells, None)
            if c is None:
                break
            txt = " ".join(unescape(re.sub(r"<[^>]+>", " ", c.group(3))).split())
            txt = txt.replace("|", "\\|")
            for _ in range(_span(c.group(2), "colspan")):
                if (rs := _span(c.group(2), "rowspan")) > 1:
                    carry[col] = (rs - 1, txt)
                row.append(txt)
                col += 1
        if any(row):
            rows.append(row)
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    lines = ["| " + " | ".join(r) + " |" for r in rows]
    lines.insert(1, "|" + "---|" * width)
    return "\n" + "\n".join(lines) + "\n"


def _tables_to_md(html: str) -> str:
    """Thay mọi `<table>` (trong cùng trước) bằng bảng markdown; giữ nguyên phần còn lại."""
    def repl(m: re.Match) -> str:
        attrs, inner = m.group(1), m.group(2)
        if "ltx_eq" in attrs:                     # LaTeXML căn CÔNG THỨC bằng <table> → 1 dòng chữ
            return "<p></p><p>" + " ".join(re.sub(r"<[^>]+>", " ", inner).split()) + "</p>"
        before = m.string[:m.start()].lower()
        if before.count("<table") > before.count("</table"):   # bảng LỒNG trong ô → chữ phẳng
            return " / ".join(" ".join(re.sub(r"<[^>]+>", " ", c.group(3)).split())
                              for c in _CELL.finditer(inner))
        return f"<p></p><p>{_table_md(inner)}</p>"

    for _ in range(3):                                  # bảng lồng: thay lớp trong trước
        new = _TABLE.sub(repl, html)
        if new == html:
            break
        html = new
    return html


def _strip_html(html: str) -> tuple[str, str]:
    """Trả về (title, plain_text) từ HTML. Bảng → bảng markdown (không dẹt thành chuỗi số)."""
    html = _tables_to_md(html)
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
# Mirror của arXiv (alphaXiv, Hugging Face Papers) = CÙNG paper → lấy toàn văn từ arXiv + chung
# khoá chống trùng (vault từng có link alphaxiv.org/abs/… chỉ lưu được trang tóm tắt).
_ARXIV_RE = re.compile(
    r"(?:arxiv\.org/(?:abs|pdf|html)|alphaxiv\.org/(?:abs|overview|pdf)|huggingface\.co/papers)"
    r"/(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
_LTX_HEADING = re.compile(r'<h([2-5])[^>]*class="ltx_title[^"]*"[^>]*>(.*?)</h\1>', re.S)
_HEADING_LEVEL = {"2": "##", "3": "###", "4": "####", "5": "####"}


def _meta_tags(html: str, name: str) -> list[str]:
    """Giá trị mọi `<meta name|property="name" content=…>` — thứ tự thuộc tính / kiểu nháy tuỳ ý
    (publisher viết `content` trước `name`, dùng nháy đơn; regex cũ chỉ khớp đúng dạng arXiv)."""
    from html import unescape

    out = []
    for tag in re.findall(r"<meta\b[^>]*>", html, re.I):   # ACL Anthology: name=citation_title
        if re.search(rf"""\b(?:name|property)\s*=\s*["']?{re.escape(name)}["']?(?=[\s/>])""",
                     tag, re.I) and (m := re.search(
                         r"""\bcontent\s*=\s*(?:(["'])(.*?)\1|([^\s"'>]+))""", tag, re.S | re.I)):
            out.append(unescape(m.group(2) if m.group(1) else m.group(3)).strip())
    return out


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


def _pdf_text_from_url(url: str) -> str:
    """Tải PDF → text (pypdf qua `office`). Không phải PDF (trang đăng nhập / paywall trả HTML)
    → ValueError, để caller thử đường khác thay vì lưu rác nhị phân."""
    import tempfile

    from . import office

    data = _fetch_bytes(url)
    if not data.lstrip()[:5].startswith(b"%PDF"):
        raise ValueError(f"không phải PDF (trang đăng nhập/trả phí?): {url}")
    with tempfile.TemporaryDirectory() as d:
        pdf = Path(d) / "paper.pdf"
        pdf.write_bytes(data)
        return office.extract_text(pdf)


def _arxiv_pdf_text(arxiv_id: str) -> str:
    return _pdf_text_from_url(f"https://arxiv.org/pdf/{arxiv_id}")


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


# ── Paper NGOÀI arXiv + PDF + paywall ─────────────────────────────────────────────────────────
# Trang landing của publisher (ACM, IEEE, Springer, OpenReview, ACL, NeurIPS/PMLR, bioRxiv, PMC…)
# thường chỉ có ABSTRACT → ingest ra trang wiki thiếu phương pháp/kết quả. Publisher nào cũng khai
# thẻ Highwire `citation_*` cho Google Scholar — đó là bản đồ tới toàn văn: arXiv id, HTML toàn văn,
# PDF. Không có bản mở trên trang → tra Semantic Scholar (DOI/tiêu đề → arXiv / PDF open access) rồi
# arXiv theo tiêu đề. Vẫn không có (trả phí thật) → note abstract + `fulltext: false` để AGENT tìm
# bản mở / kiểm chứng bằng nguồn khác trước khi ghi vault (MCP `_after_capture`).
_FULLTEXT_MIN = 2000          # dưới ngưỡng = trang lỗi/đăng nhập, không phải toàn văn (như arXiv)
_PAYWALL_RE = re.compile(
    r"subscribe to (?:continue|read)|member[- ]only story|for (?:paid )?subscribers only|"
    r"(?:article|content) is (?:only )?available to subscribers|purchase (?:this article|access)|"
    r"buy (?:this )?article|access through your institution|get full access to this article|"
    r"rent this article|sign in to (?:read|continue reading)|log in to read the full|"
    r"đăng ký để đọc|dành cho thành viên trả phí", re.I)


def _same_title(a: str, b: str) -> bool:
    """Hai tiêu đề paper là một (bỏ dấu câu/hoa-thường, ≥0.9 giống) — chặn tra nhầm paper khác."""
    from difflib import SequenceMatcher

    def _n(s: str) -> str:
        return re.sub(r"[\W_]+", " ", s.casefold()).strip()

    return bool(_n(a)) and SequenceMatcher(None, _n(a), _n(b)).ratio() >= 0.9


def _open_access_lookup(title: str, doi: str = "") -> tuple[str, str, str]:
    """Tìm bản MỞ của paper → (arxiv_id, pdf_url, tiêu đề), rỗng nếu không có. Semantic Scholar
    (DOI, rồi khớp tiêu đề) → arXiv API theo tiêu đề. Chỉ gửi tiêu đề/DOI — metadata công khai.
    Chỉ có DOI (publisher chặn bot) → tiêu đề lấy từ Semantic Scholar để tra tiếp arXiv."""
    from urllib.parse import quote

    fields = "title,externalIds,openAccessPdf"
    s2 = "https://api.semanticscholar.org/graph/v1/paper"
    for u in ([f"{s2}/DOI:{quote(doi)}?fields={fields}"] if doi else []) + (
            [f"{s2}/search/match?query={quote(title)}&fields={fields}"] if title else []):
        try:
            d = json.loads(_fetch_url(u, 20, retries=1))
        except Exception as e:  # noqa: BLE001 — 404/429/offline → thử đường sau
            logger.info(f"Semantic Scholar lỗi: {e}")
            continue
        d = (d.get("data") or [{}])[0] if "data" in d else d
        found = str(d.get("title") or "")
        if title and not _same_title(title, found):
            continue
        title = title or found
        ax = str((d.get("externalIds") or {}).get("ArXiv") or "")
        pdf = str((d.get("openAccessPdf") or {}).get("url") or "")
        if ax or pdf:
            return ax, pdf, title
    if title:
        try:
            xml = _fetch_url("https://export.arxiv.org/api/query?max_results=3&search_query="
                             + quote(f'ti:"{title}"'), 20, retries=1)
        except Exception as e:  # noqa: BLE001
            logger.info(f"arXiv API lỗi: {e}")
            return "", "", title
        for entry in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
            t = re.search(r"<title>(.*?)</title>", entry, re.S)
            i = re.search(r"<id>https?://arxiv\.org/abs/(\d{4}\.\d{4,5})", entry)
            if t and i and _same_title(title, " ".join(t.group(1).split())):
                return i.group(1), "", title
    return "", "", title


def _with_meta(content: str, extra: dict[str, str]) -> str:
    """Chèn thêm dòng frontmatter (vd `landing:` = URL người dùng đưa) vào note đã dựng."""
    lines = "".join(f"{k}: {v}\n" for k, v in extra.items())
    return content.replace("\n---\n", f"\n{lines}---\n", 1)


def _capture_paper_page(url: str, html: str, vault: Path, save: bool) -> CaptureResult | None:
    """Trang landing có `citation_title` → paper TOÀN VĂN. None nếu không phải trang paper."""
    title = (_meta_tags(html, "citation_title") or [""])[0]
    if not title:
        return None
    doi = (_meta_tags(html, "citation_doi") or [""])[0].removeprefix("doi:")
    arxiv_id = (_meta_tags(html, "citation_arxiv_id") or [""])[0]
    pdf_urls = _meta_tags(html, "citation_pdf_url")
    full, via = "", ""
    html_url = (_meta_tags(html, "citation_fulltext_html_url") or [""])[0]
    if not arxiv_id:
        for label, fetch in (
            ("HTML", lambda: _strip_html(_fetch_url(html_url, 30))[1] if html_url else ""),
            *[("PDF", lambda u=u: _pdf_text_from_url(u)) for u in pdf_urls[:2]],
        ):
            try:
                full = fetch()
            except Exception as e:  # noqa: BLE001 — 403/paywall/không phải PDF → đường sau
                logger.info(f"paper {url} {label} lỗi: {e}")
                full = ""
            if len(full) > _FULLTEXT_MIN and not (
                    len(full) < 3 * _FULLTEXT_MIN and _PAYWALL_RE.search(full)):
                via = f"{label} publisher"
                break
            full = ""
    oa_pdf = ""
    if not full and not arxiv_id:
        arxiv_id, oa_pdf, _ = _open_access_lookup(title, doi)
    if arxiv_id:                     # có bản arXiv → toàn văn arXiv (HTML/PDF, giữ công thức)
        dup = _find_captured(vault, f"https://arxiv.org/abs/{arxiv_id}") if save else None
        if dup and not _abstract_only(old := dup.read_text(encoding="utf-8")):
            return _existing(dup, vault, old, url)
        r = _capture_arxiv(arxiv_id, vault, save=False)
        r.content = _with_meta(r.content, {"landing": url, **({"doi": doi} if doi else {})})
        if dup:                                   # note arXiv cũ chỉ abstract → nâng cấp tại chỗ
            return _upgrade_in_place(dup, vault, r) or _existing(dup, vault, old, url)
        if save:
            fname = f"{date.today().isoformat()}_arxiv_{arxiv_id.replace('.', '')}_" \
                    f"{_slugify(r.title, 30)}.md"
            r.saved_path = _save(r.content, fname, vault)
        return r
    if oa_pdf:
        try:
            full, via = _pdf_text_from_url(oa_pdf), "PDF open access (Semantic Scholar)"
        except Exception as e:  # noqa: BLE001
            logger.info(f"PDF mở {oa_pdf} lỗi: {e}")
            full = ""
    authors = _meta_tags(html, "citation_author")
    venue = (_meta_tags(html, "citation_conference_title")
             or _meta_tags(html, "citation_journal_title") or [""])[0]
    date_ = (_meta_tags(html, "citation_publication_date")
             or _meta_tags(html, "citation_date") or [""])[0].replace("/", "-")
    abstract = " ".join((_meta_tags(html, "citation_abstract")
                         or _meta_tags(html, "description")
                         or _meta_tags(html, "og:description") or [""])[0].split())
    info = " · ".join(x for x in (", ".join(authors), date_, venue, f"DOI {doi}" if doi else "")
                      if x)
    body = f"> Nguồn: {url}" + (f"\n> {info}" if info else "")
    body += f"\n\n## Abstract\n\n{abstract or _strip_html(html)[1][:4000]}\n\n"
    body += (f"## Toàn văn ({via})\n\n{full}" if full else
             "> ⚠️ CHỈ có trang tóm tắt — không tìm được toàn văn MỞ (trang publisher không có PDF/"
             "HTML công khai, Semantic Scholar & arXiv không có bản mở → nhiều khả năng TRẢ PHÍ). "
             "Agent: tìm bản mở (arXiv / OpenReview / trang tác giả) rồi capture_from_url bản đó; "
             "không có thì KIỂM CHỨNG từng claim bằng nguồn khác trước khi ghi vault.")
    meta = {"authors": json.dumps(authors, ensure_ascii=False),
            "fulltext": "true" if full else "false"}
    if doi:
        meta["doi"] = doi
    if not full:
        meta["access"] = "abstract-only"
    content = _build_note(title, body, source=url, tags=["type/paper", "type/web-capture"],
                          extra_meta=meta)
    saved = None
    if save:
        saved = _save(content, f"{date.today().isoformat()}_paper_{_slugify(title, 40)}.md", vault)
    return CaptureResult(title=title, content=content, source=url, saved_path=saved)


def _capture_pdf_url(url: str, vault: Path, save: bool) -> CaptureResult:
    """Link PDF trực tiếp → text (trước đây PDF bị decode như HTML → note toàn ký tự rác)."""
    from urllib.parse import unquote, urlparse

    text = _pdf_text_from_url(url)
    name = unquote(Path(urlparse(url).path).stem) or "pdf"
    title = next((ln.strip() for ln in text.splitlines() if len(ln.strip()) > 8), name)[:150]
    content = _build_note(title, f"> Nguồn: {url}\n\n{text}", source=url,
                          tags=["type/pdf", "type/web-capture"],
                          extra_meta={"fulltext": "true" if len(text) > _FULLTEXT_MIN else "false"})
    saved = None
    if save:
        saved = _save(content, f"{date.today().isoformat()}_pdf_{_slugify(name, 40)}.md", vault)
    return CaptureResult(title=title, content=content, source=url, saved_path=saved)


_SOURCE_LINE = re.compile(r"^(?:source|landing):[ \t]*['\"]?(\S+?)['\"]?[ \t]*$", re.M)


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
        if any(_norm_source(m.group(1)) == key for m in _SOURCE_LINE.finditer(head)):
            return f
    return None


_ABSTRACT_ONLY_MAX = 20_000   # note arXiv kiểu cũ (trang /abs/) ~6 KB; toàn văn thường ≥18 KB


def _abstract_only(note: str) -> bool:
    """Note thô CHƯA có toàn văn: khai `fulltext: false`, hoặc note arXiv kiểu cũ (trước khi có
    cờ fulltext) còn ngắn — vd 2 paper A-MEM/Mem0 lưu từ trang /abs/ chỉ ~6 KB."""
    head = note[:1500]
    if re.search(r"(?m)^fulltext:\s*false", head):
        return True
    src = _SOURCE_LINE.search(head)
    return bool(src and _ARXIV_RE.search(src.group(1)) and "fulltext: true" not in head
                and len(note) < _ABSTRACT_ONLY_MAX)


def _existing(dup: Path, vault: Path, old: str, url: str) -> CaptureResult:
    h1 = re.search(r"(?m)^#\s+(.+)$", old)
    return CaptureResult(h1.group(1).strip() if h1 else dup.stem, old, url,
                         dup.relative_to(vault).as_posix(), duplicate=True)


def _upgrade_in_place(
    dup: Path, vault: Path, fresh: CaptureResult, tag: str = "abstract-only",
) -> CaptureResult | None:
    """Bản mới CÓ toàn văn → ghi đè note cũ TẠI CHỖ (giữ tên file → mọi trích nguồn trong wiki
    vẫn đúng; giữ `created:` cũ = ngày nguồn vào vault). Bản mới vẫn thiếu → None, giữ note cũ.
    Note thô là dữ liệu của người dùng → bản cũ chép vào `.trash/` (thùng rác Obsidian, vault_io bỏ
    qua, gitignore) trước khi ghi đè: không mất chữ."""
    if "fulltext: true" not in fresh.content:
        return None
    old = dup.read_text(encoding="utf-8")
    content = fresh.content
    if c := re.search(r"(?m)^created:.*$", old[:1500]):
        content = re.sub(r"(?m)^created:.*$", lambda _: c.group(0), content, count=1)
    trash = Path(vault) / ".trash"
    trash.mkdir(exist_ok=True)
    (trash / f"{dup.stem}.{tag}{dup.suffix}").write_text(old, encoding="utf-8")
    dup.write_text(content, encoding="utf-8")
    return CaptureResult(fresh.title, content, fresh.source, dup.relative_to(vault).as_posix(),
                         upgraded=True)


def _capture_new(url: str, vault: Path, save: bool) -> CaptureResult:
    """Capture KHÔNG qua chống trùng: gist → arXiv (+mirror) → PDF → trang paper → trang web."""
    from urllib.parse import urlparse

    if m := _GIST_RE.search(url):
        return _capture_gist(url, m.group(1), m.group(2), vault, save)
    if m := _ARXIV_RE.search(url):
        return _capture_arxiv(m.group(1), vault, save)
    if urlparse(url).path.lower().endswith(".pdf"):
        return _capture_pdf_url(url, vault, save)
    try:
        html = _fetch_url(url)
    except HTTPError as e:
        if e.code not in (401, 403, 451) or not (d := _DOI_RE.search(url)):
            raise
        html = _doi_stub(d.group(0).rstrip(".,;)"), e)
    if html.lstrip().startswith("%PDF"):          # PDF không đuôi .pdf (vd /doi/pdf/…)
        return _capture_pdf_url(url, vault, save)
    if paper := _capture_paper_page(url, html, vault, save):
        return paper
    return _capture_web_page(url, html, vault, save)


_DOI_RE = re.compile(r"10\.\d{4,9}/[^\s?#&]+")


def _doi_stub(doi: str, err: HTTPError) -> str:
    """Publisher CHẶN BOT (ACM/IEEE/Elsevier trả 403 cho mọi trình tải tự động) nhưng URL mang DOI
    → tra bản mở theo DOI rồi dựng thẻ `citation_*` tối thiểu cho `_capture_paper_page` đi tiếp.
    Không có bản mở → báo rõ cho agent (tìm bằng web search / tải PDF rồi capture_file)."""
    from html import escape

    ax, pdf, title = _open_access_lookup("", doi)
    if not (ax or pdf):
        raise ValueError(
            f"{err} — publisher chặn tải tự động và không có bản mở (DOI {doi}). Tìm bản mở bằng "
            "web search (arXiv/trang tác giả) rồi capture_from_url, hoặc tải PDF rồi capture_file."
        ) from err
    return (f'<meta name="citation_title" content="{escape(title or doi)}">'
            f'<meta name="citation_doi" content="{escape(doi)}">'
            + (f'<meta name="citation_arxiv_id" content="{ax}">' if ax else "")
            + (f'<meta name="citation_pdf_url" content="{escape(pdf)}">' if pdf else ""))


def capture_from_url(
    url: str,
    vault: Path,
    save: bool = True,
) -> CaptureResult:
    """Fetch web page → strip HTML → note 00_Inbox. GitHub gist: dùng raw + comment API.
    arXiv (abs/pdf/html, mirror alphaXiv/HF Papers): TOÀN VĂN + metadata. Trang paper publisher
    (thẻ `citation_*`): toàn văn qua arXiv / HTML / PDF / bản mở; không có → `fulltext: false`.
    Link PDF: trích text. Trang web có dấu hiệu paywall: `fulltext: false` + `access: paywalled`.

    CÙNG nguồn đã capture → KHÔNG tạo bản trùng (GPTQ 2026-09-19 từng có 2 note: abstract + toàn
    văn): trả note cũ (`duplicate=True`); note cũ CHƯA có toàn văn → thử lại, có thì nâng cấp TẠI
    CHỖ (giữ tên file → mọi [[trích nguồn]] vẫn đúng).
    """
    if save and vault is not None and (dup := _find_captured(Path(vault), url)):
        old = dup.read_text(encoding="utf-8")
        if _abstract_only(old):
            try:
                fresh = _capture_new(url, Path(vault), save=False)
            except Exception as e:  # noqa: BLE001 — vẫn không tải được → dùng note cũ
                logger.info(f"nâng cấp {url} lỗi: {e}")
            else:
                if up := _upgrade_in_place(dup, Path(vault), fresh):
                    return up
        return _existing(dup, Path(vault), old, url)
    return _capture_new(url, vault, save)


def upgrade_abstract_only(
    vault: Path, *, apply: bool = False, limit: int = 0, refresh: bool = False,
) -> list[dict]:
    """Quét 00_Inbox: note thô CHỈ có tóm tắt (`_abstract_only`) → thử lấy lại TOÀN VĂN (arXiv /
    publisher / bản mở). DRY-RUN mặc định; `apply=True` ghi đè TẠI CHỖ (giữ tên file + `created`).
    Paper trả phí thật vẫn `fulltext: false` → chạy lại định kỳ (bản arXiv hay xuất hiện sau).
    BỎ QUA tin RSS của crawler (`type/rss-capture`): chỉ-tóm-tắt là CỐ Ý (radar gom tin từ abstract)
    và radar-vault có ~19.600 tin như vậy — quét hết = 19.600 lượt tải. Cần toàn văn 1 paper radar
    → `capture_from_url` paper đó (chống trùng sẽ nâng cấp note tại chỗ).

    ``refresh=True``: xét cả note paper ĐÃ toàn văn (arXiv / type/paper) — capture lại, chỉ ghi khi
    bản mới giữ NHIỀU dòng bảng hơn (note trước 2026-12-05 bị dẹt bảng thành chuỗi số). Bản cũ →
    `.trash/*.pre-tables.md`."""
    from .vault_io import inbox_files

    def table_rows(text: str) -> int:
        return sum(1 for ln in text.splitlines() if ln.startswith("|"))

    rows: list[dict] = []
    for f in inbox_files(Path(vault)):
        note = f.read_text(encoding="utf-8", errors="replace")
        src = _SOURCE_LINE.search(note[:1500])
        if "type/rss-capture" in note[:1500]:
            continue
        if not (src and src.group(1).startswith("http")):
            continue
        thin = _abstract_only(note)
        paper = bool(_ARXIV_RE.search(src.group(1)) or "type/paper" in note[:1500])
        if not (thin or (refresh and paper and "fulltext: true" in note[:1500])):
            continue
        if limit and len(rows) >= limit:
            break
        row = {"path": f.relative_to(vault).as_posix(), "source": src.group(1)}
        try:
            fresh = _capture_new(src.group(1), Path(vault), save=False)
        except Exception as e:  # noqa: BLE001
            rows.append({**row, "action": "failed", "reason": str(e)[:160]})
            continue
        if "fulltext: true" not in fresh.content:
            rows.append({**row, "action": "still_abstract"})
        elif not thin and table_rows(fresh.content) <= table_rows(note):
            rows.append({**row, "action": "unchanged"})          # refresh không thêm được gì
        elif apply:
            _upgrade_in_place(f, Path(vault), fresh, "abstract-only" if thin else "pre-tables")
            rows.append({**row, "action": "upgraded", "chars": (len(note), len(fresh.content))})
        else:
            rows.append({**row, "action": "would_upgrade",
                         "chars": (len(note), len(fresh.content))})
    return rows


def _capture_web_page(url: str, html: str, vault: Path, save: bool) -> CaptureResult:
    """Trang web thường → strip HTML. Bài ngắn có dấu hiệu paywall (chỉ có phần đầu) → đánh dấu
    `fulltext: false` + `access: paywalled` để agent tìm bản đầy đủ / kiểm chứng trước khi ghi."""
    title, text = _strip_html(html)
    title = title or url
    # Chỉ xét bài NGẮN: bài dài đủ nội dung mà footer có 'subscribe to read…' không phải paywall.
    paywalled = len(text) < 12_000 and bool(_PAYWALL_RE.search(text))

    body = f"> Nguồn: {url}\n\n{text}"   # KHÔNG cắt — lớp raw giữ đủ nội dung nguồn
    if paywalled:
        body += ("\n\n> ⚠️ Bài có dấu hiệu TRẢ PHÍ — đây có thể chỉ là PHẦN ĐẦU. Agent: tìm bản "
                 "đầy đủ / nguồn khác đưa cùng tin rồi kiểm chứng trước khi ghi vault.")
    content = _build_note(title, body, source=url, tags=["type/web-capture"],
                          extra_meta={"fulltext": "false", "access": "paywalled"}
                          if paywalled else None)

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
