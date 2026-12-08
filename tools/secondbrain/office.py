"""Trích text từ Office Open XML (.docx / .xlsx / .pptx) bằng stdlib zipfile + xml.etree.

Triết lý 'không dep nặng' (xem `capture.py`): .docx/.xlsx/.pptx thực chất là ZIP chứa XML →
đọc thẳng bằng stdlib, đủ tốt để feed LLM tổng hợp (lớp raw cần *nội dung*, không cần
fidelity hoàn hảo). Trả markdown để giữ chút cấu trúc (heading Word, slide PPTX, bảng Excel).

.pdf KHÔNG phải zip → cần parser riêng: dùng `pypdf` (pure-Python) qua `--extra pdf`. Thiếu
thì báo lỗi rõ. Ngoài scope: .doc/.xls/.ppt cũ (OLE compound) — gợi ý 'Save As' bản mới.
"""

from __future__ import annotations

import logging
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

logger = logging.getLogger("secondbrain.office")

# Namespace OOXML
_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"      # Word
_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"            # DrawingML (PPTX text)
_S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"        # Excel
_R_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"  # <sheet r:id>
_PKG_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"        # .rels file

SUPPORTED = {".docx", ".xlsx", ".pptx", ".pdf"}

_MAX_XLSX_ROWS = 1000   # chặn file Excel khổng lồ thổi tung note raw


def extract_text(path: str | Path) -> str:
    """Trích text (markdown) từ .docx/.xlsx/.pptx/.pdf. ValueError nếu định dạng không hỗ trợ."""
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".docx":
        return _docx(p)
    if ext == ".xlsx":
        return _xlsx(p)
    if ext == ".pptx":
        return _pptx(p)
    if ext == ".pdf":
        return _pdf(p)
    raise ValueError(f"office.extract_text không hỗ trợ {ext!r} (chỉ {sorted(SUPPORTED)})")


# ── PDF (.pdf) ────────────────────────────────────────────────────────────────

_MINERU_IMG = re.compile(r"!\[[^\]]*\]\((?:images|imgs?)/[^)]*\)\n?")


def _pdf_engine() -> str:
    """Chọn bộ đọc PDF theo biến môi trường SB_PDF_ENGINE: 'pypdf' (mặc định) | 'mineru' | 'auto'.

    'auto' = dùng MinerU nếu lệnh có trên PATH, không thì pypdf. pypdf chỉ bóc chữ theo trang →
    bảng dẹt thành chuỗi số, công thức vỡ; MinerU (VLM phân tích tài liệu) trả markdown có bảng +
    LaTeX. Chỉ ảnh hưởng nguồn đi đường PDF (arXiv chưa có HTML, PDF publisher/open access,
    capture_file .pdf) — arXiv có bản HTML vẫn đi đường HTML như cũ."""
    import os
    import shutil

    mode = os.environ.get("SB_PDF_ENGINE", "pypdf").strip().lower()
    cmd = os.environ.get("SB_MINERU_CMD", "mineru")
    if mode == "mineru" or (mode == "auto" and shutil.which(cmd)):
        return "mineru"
    return "pypdf"


def _pdf_mineru(path: Path) -> str:
    """PDF → markdown qua MinerU 4.x CLI:
    `mineru parse <pdf> --pages all -o <file.md> --wait N --no-marker [--tier T]`.

    Chạy LOCAL — KHÔNG bao giờ truyền `--remote` (dịch vụ mineru.net) để PDF không rời máy.
    SB_MINERU_TIER: flash|basic|standard|advanced (rỗng = MinerU tự chọn).
    SB_MINERU_TIMEOUT: giây chờ parse (mặc định 1800). Mặc định MinerU chỉ đọc 10 trang đầu →
    luôn truyền `--pages all`. Lỗi / không ra markdown → ValueError để `_pdf` lùi về pypdf."""
    import os
    import subprocess
    import tempfile

    cmd = os.environ.get("SB_MINERU_CMD", "mineru")
    tier = os.environ.get("SB_MINERU_TIER", "").strip()
    timeout = int(os.environ.get("SB_MINERU_TIMEOUT", "1800"))

    def run(args: list[str], limit: int) -> subprocess.CompletedProcess:
        try:
            return subprocess.run(  # noqa: S603 — lệnh do người dùng cấu hình, không qua shell
                args, capture_output=True, text=True, timeout=limit,
            )
        except (OSError, subprocess.TimeoutExpired) as e:
            raise ValueError(f"MinerU không chạy được: {e}") from e

    with tempfile.TemporaryDirectory() as out:
        out_md = Path(out) / "out.md"
        args = [cmd, "parse", str(path), "--pages", "all", "-o", str(out_md),
                "--wait", str(timeout), "--no-marker"]
        if tier:
            args += ["--tier", tier]
        proc = run(args, timeout + 60)
        # Server Doclib tắt sau mỗi lần khởi động lại máy/WSL → bật 1 lần rồi chạy lại.
        if proc.returncode != 0 and "server is not running" in (proc.stderr + proc.stdout):
            logger.info("MinerU server chưa chạy — mineru server start")
            run([cmd, "server", "start"], 120)
            proc = run(args, timeout + 60)
        if proc.returncode != 0:
            tail = (proc.stderr or proc.stdout)[-400:]
            raise ValueError(f"MinerU lỗi (exit {proc.returncode}): {tail}")
        # Chỉ tin file -o: stdout có thể chỉ là thông báo trạng thái, không phải nội dung.
        if not out_md.is_file():
            tail = (proc.stderr or proc.stdout)[-300:]
            raise ValueError(f"MinerU không ghi file output: {tail}")
        text = _MINERU_IMG.sub("", out_md.read_text(encoding="utf-8", errors="replace")).strip()
    if not text:
        raise ValueError("MinerU xuất markdown rỗng")
    return text


def _pdf(path: Path) -> str:
    """PDF → text. MinerU (nếu bật qua SB_PDF_ENGINE) → markdown giữ bảng/công thức; lỗi thì lùi
    về pypdf (lazy import) — mỗi trang 1 mục. Thiếu pypdf → ValueError hướng dẫn cài."""
    if _pdf_engine() == "mineru":
        try:
            return _pdf_mineru(path)
        except ValueError as e:
            logger.warning(f"{e} — dùng pypdf thay thế")
    try:
        from pypdf import PdfReader
    except ModuleNotFoundError as e:
        raise ValueError(
            "đọc .pdf cần pypdf — chạy: uv sync --extra pdf  (rồi capture lại)"
        ) from e
    reader = PdfReader(str(path))
    out: list[str] = []
    for i, page in enumerate(reader.pages, 1):
        try:
            text = (page.extract_text() or "").strip()
        except Exception as exc:  # noqa: BLE001 — 1 trang lỗi không nên hỏng cả file
            logger.warning(f"pypdf trang {i} lỗi: {exc}")
            text = ""
        if text:
            out.append(f"## Trang {i}\n\n{text}")
    return "\n\n".join(out)


# ── Word (.docx) ──────────────────────────────────────────────────────────────

def _docx(path: Path) -> str:
    """word/document.xml: mỗi <w:p> 1 đoạn; <w:t> chứa text; <w:pStyle> Heading → '#'."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out: list[str] = []
    for para in root.iter(f"{_W}p"):
        text = "".join(t.text for t in para.iter(f"{_W}t") if t.text).strip()
        if not text:
            continue
        style = para.find(f"{_W}pPr/{_W}pStyle")
        val = style.get(f"{_W}val", "") if style is not None else ""
        if val.lower().startswith("heading"):
            level = next((c for c in val if c.isdigit()), "2")
            out.append(f"{'#' * min(int(level), 6)} {text}")
        else:
            out.append(text)
    return "\n\n".join(out)


# ── PowerPoint (.pptx) ────────────────────────────────────────────────────────

def _pptx(path: Path) -> str:
    """ppt/slides/slideN.xml: text nằm trong <a:t>. Gom theo từng slide, đúng thứ tự."""
    out: list[str] = []
    with zipfile.ZipFile(path) as z:
        slides = sorted(
            (n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=lambda n: int(re.search(r"(\d+)", n).group(1)),
        )
        for i, name in enumerate(slides, 1):
            root = ET.fromstring(z.read(name))
            texts = [t.text.strip() for t in root.iter(f"{_A}t") if t.text and t.text.strip()]
            if texts:
                out.append(f"## Slide {i}\n\n" + "\n".join(texts))
    return "\n\n".join(out)


# ── Excel (.xlsx) ─────────────────────────────────────────────────────────────

def _col_index(ref: str) -> int:
    """'B3' → 1 (cột B, 0-based). Giữ đúng vị trí cột kể cả ô trống ở giữa."""
    letters = "".join(ch for ch in ref if ch.isalpha())
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1 if letters else 0


def _shared_strings(z: zipfile.ZipFile) -> list[str]:
    root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    return ["".join(t.text or "" for t in si.iter(f"{_S}t")) for si in root.findall(f"{_S}si")]


def _sheet_names(z: zipfile.ZipFile) -> list[str]:
    try:
        root = ET.fromstring(z.read("xl/workbook.xml"))
    except KeyError:
        return []
    return [s.get("name", "") for s in root.iter(f"{_S}sheet")]


def _workbook_rels(z: zipfile.ZipFile) -> dict[str, str]:
    """r:id → tên file worksheet (từ xl/_rels/workbook.xml.rels). Thiếu → {}."""
    try:
        root = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    except KeyError:
        return {}
    out: dict[str, str] = {}
    for rel in root.iter(f"{_PKG_REL}Relationship"):
        rid, target = rel.get("Id", ""), rel.get("Target", "")
        if rid and target:
            out[rid] = target.rsplit("/", 1)[-1]      # 'worksheets/sheet3.xml' → 'sheet3.xml'
    return out


def _sheets_in_order(z: zipfile.ZipFile) -> list[tuple[str, str]]:
    """[(tên sheet, đường dẫn worksheet)] theo ĐÚNG thứ tự tab (workbook.xml + rels).

    Ánh xạ tên→file qua r:id — KHÔNG giả định sheet1.xml là tab đầu (SAI khi sheet bị đổi
    thứ tự/xoá → tên lệch nội dung). Thiếu rels/r:id → [] để caller fallback ghép theo số file.
    """
    try:
        root = ET.fromstring(z.read("xl/workbook.xml"))
    except KeyError:
        return []
    rels = _workbook_rels(z)
    out: list[tuple[str, str]] = []
    for s in root.iter(f"{_S}sheet"):
        fn = rels.get(s.get(_R_ID, ""))
        if fn:
            out.append((s.get("name", ""), f"xl/worksheets/{fn}"))
    return out


def _cell_value(cell: ET.Element, shared: list[str]) -> str:
    t = cell.get("t", "")
    if t == "s":                                   # shared string: <v> là index
        v = cell.find(f"{_S}v")
        if v is not None and v.text and v.text.isdigit():
            i = int(v.text)
            return shared[i] if 0 <= i < len(shared) else ""
        return ""
    if t == "inlineStr":
        return "".join(x.text or "" for x in cell.iter(f"{_S}t"))
    v = cell.find(f"{_S}v")
    return (v.text or "") if v is not None else ""


def _sheet_to_md(xml_bytes: bytes, shared: list[str]) -> str:
    """1 worksheet → bảng markdown. Hàng đầu làm header. Cắt ở _MAX_XLSX_ROWS."""
    root = ET.fromstring(xml_bytes)
    rows: list[list[str]] = []
    for row in root.iter(f"{_S}row"):
        cells: dict[int, str] = {}
        for c in row.findall(f"{_S}c"):
            cells[_col_index(c.get("r", ""))] = _cell_value(c, shared)
        if not cells:
            continue
        line = [cells.get(i, "") for i in range(max(cells) + 1)]
        if any(v.strip() for v in line):
            rows.append(line)
        if len(rows) >= _MAX_XLSX_ROWS:
            rows.append([f"… (cắt bớt — vượt quá {_MAX_XLSX_ROWS} hàng)"])
            break
    if not rows:
        return ""
    width = max(len(r) for r in rows)

    def _fmt(r: list[str]) -> str:
        padded = r + [""] * (width - len(r))
        return "| " + " | ".join(s.replace("|", r"\|").strip() for s in padded) + " |"

    md = [_fmt(rows[0])]
    md.append("| " + " | ".join(["---"] * width) + " |")
    md.extend(_fmt(r) for r in rows[1:])
    return "\n".join(md)


def _xlsx(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        shared = _shared_strings(z) if "xl/sharedStrings.xml" in names else []
        sheets = _sheets_in_order(z)          # (tên, file) theo tab order, ánh xạ đúng qua r:id
        if not sheets:                        # rels/r:id thiếu → ghép theo SỐ file (bản cũ)
            labels = _sheet_names(z)
            files = sorted(
                (n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)),
                key=lambda n: int(re.search(r"(\d+)", n).group(1)),
            )
            sheets = [
                (labels[i] if i < len(labels) else f"Sheet{i + 1}", f)
                for i, f in enumerate(files)
            ]
        out: list[str] = []
        for i, (label, sf) in enumerate(sheets):
            if sf not in names:
                continue
            table = _sheet_to_md(z.read(sf), shared)
            if table:
                out.append(f"## {label or f'Sheet{i + 1}'}\n\n{table}")
    return "\n\n".join(out)
