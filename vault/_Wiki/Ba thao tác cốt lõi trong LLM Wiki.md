---
source_count: 1
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
summary: Ba nhóm tác vụ chính gồm Ingest (nạp), Query (truy vấn) và Lint (kiểm tra
  sức khỏe) do LLM thực hiện trên kho tri thức.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Ba thao tác cốt lõi trong LLM Wiki

Ba nhóm tác vụ chính gồm Ingest (nạp), Query (truy vấn) và Lint (kiểm tra sức khỏe) do LLM thực hiện trên kho tri thức.

[[LLM Wiki Pattern by Andrej Karpathy]] vận hành dựa trên 3 thao tác chính được ví như chu trình biên dịch phần mềm:

1. **Ingest (Nạp dữ liệu)**: Khi người dùng thêm tài liệu mới vào thư mục `raw/`, LLM tiến hành phân tích nội dung, sinh tóm tắt nguồn, lan tỏa cập nhật sang các trang Khái niệm (Concept Pages) liên quan, cập nhật Index (wiki/[[Wiki Index|index.md]]) và ghi nhận vào Log vận hành (wiki/[[Wiki Log|log.md]]).
2. **Query (Truy vấn)**: Thay vì tải toàn bộ văn bản vào ngữ cảnh, LLM định hướng thông qua Index (wiki/index.md), đọc các trang markdown liên quan và trả về câu trả lời kèm trích dẫn wikilinks chuẩn xác.
3. **Lint (Kiểm tra sức khỏe)**: Tác vụ quét hệ thống định kỳ để phát hiện mâu thuẫn tri thức, trang mồ côi không có liên kết đến, hoặc các thông tin đã cũ cần được cập nhật.

## Liên quan
- [[Personal Knowledge Management]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[LLM Wiki Operations & System Tools]]
- [[Wiki Log]]
- [[Ingestion Process (LLM Wiki)]]
- [[Raw sources]]
- [[LLM Wiki App (nashsu)]]
- [[Wiki Compiler]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Index]]
- [[Kiến trúc ba lớp LLM Wiki]]