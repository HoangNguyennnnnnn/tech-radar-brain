"""Tests cho office.py (đọc .docx/.xlsx/.pptx/.pdf) + capture_from_file.

Dựng OOXML tối thiểu bằng zipfile (đúng cấu trúc extractor đọc) → không cần file mẫu nhị phân.
"""

from __future__ import annotations

import builtins
import zipfile
from pathlib import Path

import pytest
from secondbrain import office
from secondbrain.capture import capture_from_file
from secondbrain.mcp_server import MCPServer

_W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
_A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
_S_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def _zip(path: Path, members: dict[str, str]) -> Path:
    with zipfile.ZipFile(path, "w") as z:
        for name, data in members.items():
            z.writestr(name, data)
    return path


def _docx(path: Path) -> Path:
    doc = (
        f'<w:document xmlns:w="{_W_NS}"><w:body>'
        '<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Tiêu đề</w:t></w:r></w:p>'
        '<w:p><w:r><w:t>Đoạn </w:t></w:r><w:r><w:t>văn GraphRAG.</w:t></w:r></w:p>'
        "</w:body></w:document>"
    )
    return _zip(path, {"word/document.xml": doc})


def _pptx(path: Path) -> Path:
    s1 = f'<sld xmlns:a="{_A_NS}"><a:t>Tiêu đề slide</a:t><a:t>Nội dung A</a:t></sld>'
    s2 = f'<sld xmlns:a="{_A_NS}"><a:t>Slide hai</a:t></sld>'
    return _zip(path, {"ppt/slides/slide1.xml": s1, "ppt/slides/slide2.xml": s2})


def _xlsx(path: Path) -> Path:
    shared = (
        f'<sst xmlns="{_S_NS}">'
        "<si><t>Tên</t></si><si><t>Tuổi</t></si><si><t>An</t></si></sst>"
    )
    workbook = (
        f'<workbook xmlns="{_S_NS}">'
        '<sheets><sheet name="Data" sheetId="1"/></sheets></workbook>'
    )
    sheet = (
        f'<worksheet xmlns="{_S_NS}"><sheetData>'
        '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c></row>'
        '<row r="2"><c r="A2" t="s"><v>2</v></c><c r="B2"><v>17</v></c></row>'
        "</sheetData></worksheet>"
    )
    return _zip(path, {
        "xl/sharedStrings.xml": shared,
        "xl/workbook.xml": workbook,
        "xl/worksheets/sheet1.xml": sheet,
    })


# ── extract_text ──────────────────────────────────────────────────────────────

def test_docx_keeps_heading_and_merges_runs(tmp_path):
    text = office.extract_text(_docx(tmp_path / "a.docx"))
    assert "# Tiêu đề" in text
    assert "Đoạn văn GraphRAG." in text          # 2 run <w:t> gộp thành 1 đoạn


def test_pptx_groups_by_slide(tmp_path):
    text = office.extract_text(_pptx(tmp_path / "a.pptx"))
    assert "## Slide 1" in text and "## Slide 2" in text
    assert "Tiêu đề slide" in text and "Slide hai" in text


def test_xlsx_renders_markdown_table_with_shared_strings(tmp_path):
    text = office.extract_text(_xlsx(tmp_path / "a.xlsx"))
    assert "## Data" in text                       # tên sheet từ workbook.xml
    assert "| Tên | Tuổi |" in text                # shared string giải mã đúng
    assert "| --- | --- |" in text                 # header separator
    assert "| An | 17 |" in text                   # numeric cell giữ nguyên


def test_xlsx_sheet_name_matches_content_via_rels(tmp_path):
    # Sheet đổi thứ tự: tab order [First, Second] nhưng r:id trỏ First→sheet2.xml, Second→sheet1.xml
    # (KHÔNG theo số file). Bản cũ ghép tên theo số file → gắn tên NHẦM sang nội dung sheet khác.
    _R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    _PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
    shared = f'<sst xmlns="{_S_NS}"><si><t>FirstData</t></si><si><t>SecondData</t></si></sst>'
    workbook = (
        f'<workbook xmlns="{_S_NS}" xmlns:r="{_R}"><sheets>'
        '<sheet name="First" sheetId="1" r:id="rId1"/>'
        '<sheet name="Second" sheetId="2" r:id="rId2"/>'
        "</sheets></workbook>"
    )
    rels = (
        f'<Relationships xmlns="{_PKG}">'
        '<Relationship Id="rId1" Target="worksheets/sheet2.xml"/>'
        '<Relationship Id="rId2" Target="worksheets/sheet1.xml"/>'
        "</Relationships>"
    )

    def _ws(idx: int) -> str:                  # worksheet 1 ô = shared-string index idx
        return (f'<worksheet xmlns="{_S_NS}"><sheetData>'
                f'<row r="1"><c r="A1" t="s"><v>{idx}</v></c></row></sheetData></worksheet>')

    path = _zip(tmp_path / "reorder.xlsx", {
        "xl/sharedStrings.xml": shared,
        "xl/workbook.xml": workbook,
        "xl/_rels/workbook.xml.rels": rels,
        "xl/worksheets/sheet1.xml": _ws(1),    # SecondData
        "xl/worksheets/sheet2.xml": _ws(0),    # FirstData
    })
    text = office.extract_text(path)
    assert "## First\n\n| FirstData |" in text      # tên sheet khớp ĐÚNG nội dung của nó
    assert "## Second\n\n| SecondData |" in text
    assert text.index("## First") < text.index("## Second")   # giữ đúng thứ tự tab


def test_unsupported_extension_raises(tmp_path):
    with pytest.raises(ValueError, match="không hỗ trợ"):
        office.extract_text(tmp_path / "x.rtf")


def test_pdf_without_pypdf_gives_install_hint(tmp_path, monkeypatch):
    # Ép pypdf 'chưa cài' → thông điệp phải chỉ đúng lệnh cài (không sập mơ hồ).
    real_import = builtins.__import__

    def fake(name, *a, **k):
        if name == "pypdf":
            raise ModuleNotFoundError("no pypdf")
        return real_import(name, *a, **k)

    monkeypatch.setattr(builtins, "__import__", fake)
    pdf = tmp_path / "x.pdf"
    pdf.write_bytes(b"%PDF-1.4\n")
    with pytest.raises(ValueError, match="extra pdf"):
        office.extract_text(pdf)


# ── capture_from_file ─────────────────────────────────────────────────────────

def test_capture_from_file_writes_raw_note(tmp_path):
    vault = tmp_path / "vault"
    (vault / "00_Inbox").mkdir(parents=True)
    src = _docx(tmp_path / "Báo cáo.docx")
    res = capture_from_file(src, vault, save=True)
    assert res.saved_path.startswith("00_Inbox/")
    content = (vault / res.saved_path).read_text(encoding="utf-8")
    assert "type/word" in content and "type/file-capture" in content
    assert "# Tiêu đề" in content                  # nội dung trích nằm trong note raw


def test_capture_from_file_rejects_old_format(tmp_path):
    vault = tmp_path / "vault"
    (vault / "00_Inbox").mkdir(parents=True)
    old = tmp_path / "legacy.doc"
    old.write_bytes(b"\xd0\xcf\x11\xe0")           # OLE magic — định dạng cũ
    with pytest.raises(ValueError, match="chưa hỗ trợ"):
        capture_from_file(old, vault)


def test_capture_from_file_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        capture_from_file(tmp_path / "nope.docx", tmp_path)


# ── MCP tool ──────────────────────────────────────────────────────────────────

def test_mcp_capture_file_captures(tmp_path):
    server = MCPServer(vault_path=tmp_path)
    (tmp_path / "00_Inbox").mkdir(parents=True, exist_ok=True)
    src = _xlsx(tmp_path / "bang.xlsx")
    res = server.capture_file(str(src))
    assert res["status"] == "captured"
    assert res["saved_path"].startswith("00_Inbox/")


def test_mcp_capture_file_unsupported_fails_gracefully(tmp_path):
    server = MCPServer(vault_path=tmp_path)
    bad = tmp_path / "x.rtf"
    bad.write_text("hi", encoding="utf-8")
    res = server.capture_file(str(bad))
    assert res["status"] == "failed" and "reason" in res
