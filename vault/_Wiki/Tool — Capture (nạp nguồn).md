---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-07-24'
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

## Cập nhật [2026-07-24]

Bước **Capture / Ingest** trong [[LLM Wiki Pattern by Andrej Karpathy]] đóng vai trò là cửa ngõ đầu vào, chuyên chịu trách nhiệm thu thập và chuyển đổi các nguồn dữ liệu đa dạng (trang web, tệp PDF, tài liệu văn phòng, sách điện tử) thành định dạng Markdown sạch để chuẩn bị cho quá trình biên dịch tri thức.

Các công cụ phổ biến hỗ trợ quá trình này bao gồm:
- **Trình duyệt & Tiện ích trích xuất web**: [[Obsidian (software)|Obsidian]] Web Clipper, *Markdownload*, *Trafilatura*, *Firecrawl*, và *Crawl4AI* (tập trung cào dữ liệu web và chuyển đổi trực tiếp thành Markdown tối ưu cho LLM).
- **Công cụ xử lý tài liệu & OCR**: *Docling* (của IBM, phân tích PDF, DOCX, PPTX, HTML có trích xuất bảng và hình ảnh), *Marker* (chuyển đổi PDF, EPUB, MOBI có độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]]), *Pandoc* (chuyển đổi định dạng đa năng), *Unstructured*, *pdf2md*, *MarkItDown* (công cụ Python của Microsoft hỗ trợ đa định dạng từ PDF, audio đến hình ảnh), *Zerox* (OCR PDF zero-shot dùng mô hình thị giác), và *MinerU*.
- **API chuyển đổi nội dung**: *Jina Reader* (chuyển đổi bất kỳ URL nào thành Markdown thân thiện với LLM qua `r.jina.ai`, xử lý tốt trang render bằng JavaScript).

Dữ liệu sau khi capture sẽ được đưa vào các bước tiếp theo trong chu trình quản lý tri thức như [[Wiki Compiler]] hoặc các hệ thống lưu trữ như [[Obsidian (software)]].