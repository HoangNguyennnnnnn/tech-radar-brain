---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
summary: Chỉ số cân bằng giữa độ chính xác (precision) và độ bao phủ (recall), dùng
  đo mức khớp giữa câu trả lời dự đoán và câu trả lời tham chiếu trong QA.
aliases:
- F1-score
- F-score
- F-measure
- Điểm F1
---

# F1 Score

**Loại thực thể:** Đánh giá / Metric (Evaluation Metric)  
**Tóm tắt:** F1 Score là chỉ số đo lường sự cân bằng hài hòa giữa độ chính xác và độ bao phủ, giữ vai trò then chốt trong việc đánh giá mức độ khớp chính xác giữa câu trả lời dự đoán và câu trả lời tham chiếu trong các hệ thống QA.  
**Tên gọi khác (Aliases):** F1-score, F-score, F-measure, Điểm F1.

## Định nghĩa và Công thức Tính toán

Trong lĩnh vực đánh giá mô hình, F1 Score được sử dụng để phản ánh sự cân bằng giữa độ chính xác ($\text{precision}$) và độ bao phủ ($\text{recall}$). 

Công thức toán học của F1 Score được xác định như sau:

\[
\text{F1} = 2 \cdot \frac{\text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}
\]

Trong đó:
- $\text{precision}$ (độ chính xác): Tỷ lệ các thành phần dự đoán đúng trên tổng số thành phần được dự đoán.
- $\text{recall}$ (độ bao phủ): Tỷ lệ các thành phần dự đoán đúng trên tổng số thành phần thuộc dữ liệu tham chiếu.

## Vai trò trong Hệ thống Hỏi Đáp (QA)

Trong các hệ thống QA (Question Answering), điểm F1 đóng vai trò đặc biệt quan trọng:
- Đánh giá mức độ khớp chính xác giữa câu trả lời do mô hình dự đoán và câu trả lời tham chiếu chuẩn (ground-truth reference).
- Đảm bảo câu trả lời không chỉ bao quát đủ thông tin của câu trả lời mẫu ($\text{recall}$) mà còn hạn chế tối đa việc sinh ra các thông tin thừa hoặc sai lệch ($\text{precision}$).