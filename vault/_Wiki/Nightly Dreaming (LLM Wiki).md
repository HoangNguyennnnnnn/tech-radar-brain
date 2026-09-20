---
source_count: 1
sources: ["2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Nightly Dreaming là cơ chế tự động hóa trong LLM Wiki cho phép AI thực hiện quét dữ liệu, tìm liên kết yếu và sinh tri thức mới khi hệ thống rảnh rỗi."
aliases: ["Ngủ mơ hàng đêm"]
---

# Nightly Dreaming (LLM Wiki)

**Nightly Dreaming** (Ngủ mơ hàng đêm) là một cơ chế tự động hóa bậc cao trong kiến trúc [[LLM Wiki Pattern by Andrej Karpathy]], đặc biệt được hiện thực hóa trong dự án [[Wiki Compiler App (zhangpelf)]] ([[Wiki Compiler]] V3).

## Khái niệm
Tương tự như cách não bộ con người củng cố ký ức và tìm ra các mối liên kết mới trong lúc ngủ, cơ chế "Nightly Dreaming" cho phép AI (Agent) thực hiện các tác vụ tổng hợp sâu vào ban đêm (hoặc khi hệ thống đang rảnh rỗi).

## Các hoạt động trong lúc "Mơ"
Khi kích hoạt lệnh `/wiki-dream`, Agent sẽ đi vào trạng thái "trầm tư" (contemplation) và thực hiện các việc sau:
1. **Chủ động tuần tra (Active Patrolling):** Quét qua thư mục `raw/` để tìm kiếm những mảnh dữ liệu thô bị bỏ quên hoặc chưa được xử lý triệt để.
2. **Khám phá các liên kết yếu (Weak-tie Discovery):** Trong lúc rảnh rỗi, AI sẽ đối chiếu chéo các trang Wiki thuộc các chủ đề hoàn toàn khác nhau để tìm ra các điểm tương đồng hoặc sự liên quan ẩn giấu.
3. **Sinh ra Tri thức mới (Insight Generation):** Dựa trên sự va chạm ý tưởng (Serendipity) từ bước 2, AI tự động kết tinh và viết ra các trang `Insight.md` mới chứa những góc nhìn độc đáo mà trước đó con người chưa từng nghĩ tới.

Cơ chế này biến hệ thống [[Personal Knowledge Management]] từ một công cụ "ghi nhớ thụ động" thành một người cộng sự thực thụ có khả năng tự sản sinh ra tri thức.

## Liên quan
- [[Kiến trúc ba lớp LLM Wiki]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki App (nashsu)]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]