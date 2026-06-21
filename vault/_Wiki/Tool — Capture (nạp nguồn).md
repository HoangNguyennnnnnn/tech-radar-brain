---
type: guide
tags: [type/guide, domain/dev]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Tool — Capture (nạp nguồn)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `capture.py`, `office.py`.

## Nhiệm vụ
Đưa MỌI nguồn về `00_Inbox/` dạng markdown chuẩn (lớp thô, **bất biến**). Không cắt nội dung.

## Khung chung
- `_build_note()` — bọc frontmatter (`created/tags/status/confidence/source`).
- `_unique_path()` — trùng tên → thêm `_2`, `_3`… (chống ghi đè im lặng).
- `_save()` — ghi vào `00_Inbox/`, trả path tương đối.
- `_fetch_url()` — chỉ cho `http/https` (chặn `file://`…).

## Xử lý từng loại nguồn
| Nguồn | Hàm | Cách xử lý |
|---|---|---|
| Web thường | `capture_from_url` | `_TextExtractor` (HTMLParser) bỏ `script/style/nav/footer` |
| **GitHub gist** | `_capture_gist` | Bắt qua `_GIST_RE` → lấy `/raw` (sạch, đủ) + comment qua `api.github.com/gists/{id}/comments` thay vì strip HTML đầy "chrome" |
| RSS/Atom | `capture_from_rss` | `_parse_feed` (stdlib `xml.etree`), strip HTML trong summary |
| Commit | `capture_from_commit` | Wrap message thành Decision note |
| Meeting | `capture_from_transcript` | Transcript → Meeting note |
| **File Office/PDF** | `capture_from_file` | Gọi `office.extract_text` |

## Office/PDF (`office.py`) — vì sao "0 dep"
`.docx/.xlsx/.pptx` thực chất là **ZIP chứa XML** → đọc thẳng bằng `zipfile` + `xml.etree` (stdlib):
- `_docx` — `word/document.xml`: mỗi `<w:p>` 1 đoạn, `<w:t>` chứa text, `<w:pStyle>` Heading → `#`.
- `_pptx` — `ppt/slides/slideN.xml`: text trong `<a:t>`, gom theo "## Slide N".
- `_xlsx` — sheet → **bảng markdown**, giải mã `sharedStrings.xml`, tên sheet từ `workbook.xml`, cắt 1000 hàng.
- `_pdf` — KHÔNG phải zip → `pypdf` (lazy import). Thiếu dep → báo `uv sync --extra pdf`.
- `.doc/.xls/.ppt` cũ (OLE) → báo lỗi, gợi ý "Save As" bản mới.

## Dùng
- Agent: `capture_from_url` / `capture_file`.
- CLI: `sb capture url|file|commit|rss|meeting <...>`.

Sau khi capture → [[Tool — Ingest & WiCER]] để tổng hợp vào wiki.
