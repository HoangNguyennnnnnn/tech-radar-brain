---
source_count: 1
sources:
- 00_Inbox/2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub.md
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
---

# Wiki Compiler App (zhangpelf)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub.md`

**[[Wiki Compiler]] V3** của zhangpelf tự định vị mình là một "Động cơ biên dịch tri thức Agent cấp độ Học thuật" (Academic-grade Agent knowledge orchestration engine). Nó đẩy mô hình [[LLM Wiki Pattern by Andrej Karpathy]] lên một mức độ nghiêm ngặt mới.

## Đặc điểm nhận diện
- **Giao thức VK Spec 1.0:** Dự án định nghĩa hẳn một chuẩn quy tắc (Specification) ép buộc cấu trúc thư mục phải có 3 tầng: `raw/` (dữ liệu thô), `wiki/` (kiến thức đã biên dịch), và `.meta/` (siêu dữ liệu). Định nghĩa rõ vòng đời của một ghi chú từ lúc mới tạo (stub) đến lúc trưởng thành (authoritative).
- **Cơ chế Weaver (Map-Reduce):** Không biên dịch ngẫu nhiên, hệ thống sử dụng quy trình Map-Reduce để thực hiện các bài đánh giá học thuật chéo giữa các văn bản cụ thể. Mọi câu văn sinh ra đều bị ép buộc phải có trích dẫn cấp độ câu (LSC - sentence-level citation).
- **[[Nightly Dreaming (LLM Wiki)|Nightly Dreaming]]:** Một chức năng vô cùng thú vị mô phỏng giấc ngủ của con người. Vào ban đêm, Agent tự động chạy lệnh `/wiki-dream` để tìm kiếm sự kết nối giữa các mảng kiến thức tưởng chừng không liên quan (weak-tie discovery) và tự động sinh ra các trang "Insight" mới.
- **Idempotent Sync (Biên dịch lũy đẳng):** Hệ thống có bộ đệm băm (Hash engine) để chỉ xử lý các file bị thay đổi, giúp quá trình biên dịch lại không bị nhân đôi dữ liệu.

## Liên quan
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Information Loss (Compilation)]]
- [[Compilation Gap]]