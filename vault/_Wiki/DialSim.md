---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
aliases:
- DialSim dataset
- Tập dữ liệu DialSim
summary: Tập dữ liệu hội thoại dùng đánh giá năng lực bộ nhớ và xử lý ngữ cảnh dài
  qua nhiều phiên của agent LLM như A-MEM.
---

# DialSim

DialSim là một tập dữ liệu chuẩn đối thoại (conversational dataset) được sử dụng để đánh giá năng lực bộ nhớ và khả năng xử lý ngữ cảnh dài trong các hệ thống [[AI Agent]] và [[Large Language Model|mô hình ngôn ngữ lớn]] như [[A-MEM (Agentic Memory)]].

## Tổng quan và Cấu trúc Dữ liệu

DialSim được thiết kế chuyên biệt nhằm phục vụ các tác vụ phân tích, truy hồi và duy trì ngữ cảnh dài qua nhiều phiên giao tiếp tương tác. Cấu trúc chi tiết của tập dữ liệu bao gồm các thông số sau:

| Chỉ số | Giá trị |
| :--- | :--- |
| Số lượng phiên hội thoại | 1,300 phiên hội thoại |
| Quy mô độ dài ngữ cảnh | Khoảng 350,000 token |
| Số lượng câu hỏi đánh giá | Hơn 1,000 câu hỏi cho mỗi phiên |

Với mật độ câu hỏi dày đặc vượt mức 1,000 câu hỏi trên từng phiên làm việc, tập dữ liệu DialSim đóng vai trò quan trọng trong việc kiểm thử độ bền bỉ của bộ nhớ hội thoại, ngăn chặn hiện tượng suy giảm ngữ cảnh và đánh giá tính chính xác của các kiến trúc bộ nhớ tương tác.

## Liên quan
- [[LoCoMo]]