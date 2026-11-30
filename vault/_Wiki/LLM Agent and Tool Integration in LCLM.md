---
type: concept
aliases:
- LCLM Agent Integration
source_count: 1
sources:
- 2026-07-23_260609659_LCLM-ContextCompression
status: draft
summary: Cơ chế tích hợp Agent và công cụ EXPAND trong LCLM để truy xuất văn bản gốc,
  giúp cải thiện độ chính xác khi xử lý ngữ cảnh nén.
tags:
- type/concept
updated: '2026-11-30'
---

# LLM Agent and Tool Integration in LCLM

Khảo sát cơ chế tích hợp Agent và công cụ mở rộng (`EXPAND`) trong các mô hình nén ngữ cảnh như [[LCLM (Latent Context Language Models)]] để giải quyết các tác vụ tìm kiếm phức tạp.

## Cơ chế Hoạt động của LCLM Agent
Khi xử lý các chuỗi văn bản bị nén ở tỷ lệ cao ($16\times$), LCLM Agent chia nhỏ đầu vào thành các đoạn có kích thước cố định $512$ token, nén chúng và gán định danh dạng số nguyên. Mô hình nhận toàn bộ chuỗi đã nén trong một prompt duy nhất kèm theo công cụ `EXPAND`. 

Tại mỗi lượt suy luận, agent có thể gọi công cụ dạng `EXPAND(i)` để yêu cầu trả về văn bản gốc của phân đoạn thứ $i$. Cách tiếp cận này khắc phục triệt để hiện tượng mất thông tin chi tiết do nén mạnh, mang lại sự cải thiện hiệu suất vượt trội trên các bài toán kiểm tra độ nhạy thông tin như RULER Needle-in-a-Haystack (NIAH). Cụ thể, mô hình [[LCLM (Latent Context Language Models)|LCLM 0.6B-4B]] agent đạt các điểm số:
- Ngữ cảnh $4\text{k}$: Điểm trung bình RULER NIAH đạt $93.99$ với mức tăng delta agent là $+17.10$.
- Ngữ cảnh $8\text{k}$: Điểm trung bình đạt $92.46$ với mức tăng delta agent là $+19.95$.
- Ngữ cảnh $16\text{k}$: Điểm trung bình đạt $89.91$ với mức tăng delta agent là $+19.74$.

## Liên quan
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[Semantic Search]]
- [[Prompt engineering]]
- [[Large Language Model]]
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[Agentic System with Latent Context]]