---
source_count: 1
sources: ["2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T"]
status: review
tags:
- type/note
type: note
updated: '2026-07-26'
summary: "Wiki Compiler App (atomicstrata) là trình biên dịch Wiki tập trung vào tính minh bạch, khả năng trích dẫn nguồn và quy trình duyệt để tránh ảo giác AI."
aliases: []
---

# Wiki Compiler App (atomicstrata)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T.md`

Dự án của **atomicstrata** (`atomicmemory`) là một trình [[Wiki Compiler]] tập trung cực kỳ mạnh vào **tính minh bạch, khả năng kiểm toán (auditability) và chất lượng** của kiến thức được tạo ra, nhằm tránh hiện tượng ảo giác (hallucination) của AI.

## Các tính năng đột phá
- **Trích dẫn cấp độ đoạn văn (Citation-traceable output):** Mọi tuyên bố hoặc đoạn văn mà AI sinh ra trong Wiki đều phải được gắn kèm nguồn trích dẫn chính xác đến từng file và từng dòng của file gốc.
- **Review Policy (Quy trình duyệt):** Các trang được sinh ra có thể được đưa vào hàng đợi chờ duyệt (auto-held) nếu AI phát hiện có sự mâu thuẫn, độ tự tin thấp, hoặc vi phạm cấu trúc (schema). Tránh việc AI làm bẩn kho tri thức.
- **[[Open Knowledge Format (OKF)]]:** Hỗ trợ chuẩn đóng gói tri thức mở của Google Cloud. Cho phép đóng gói toàn bộ Wiki thành một file nén để xuất/nhập sang các hệ thống AI khác một cách an toàn.
- **Hybrid Retrieval:** Dù đây là một hệ thống [[Wiki Compiler]], nó vẫn kết hợp với [[Semantic Search]] (Vector chunk search) và [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Thuật toán — BM25|BM25]] để tối ưu hóa việc lấy ngữ cảnh cho các truy vấn phức tạp.
- **Lint & Eval Harness:** Đi kèm với công cụ `wiki_lint` để dọn dẹp link hỏng, và `wiki_eval` để tự động chấm điểm "sức khỏe" của toàn bộ kho tri thức.

## Liên quan
- [[Antigravity]]
- [[LLM Wiki App (lucasastorian)]]
- [[atomicstrata-llm-wiki-compiler]]
- [[Wiki Compiler App (ussumant)]]