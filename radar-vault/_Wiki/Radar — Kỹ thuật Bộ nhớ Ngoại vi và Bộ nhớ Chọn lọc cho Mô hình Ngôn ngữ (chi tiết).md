---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ]] · 2 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Khả năng ghi nhớ và duy trì ngữ cảnh dài hạn mà không làm tăng chi phí tính toán là mục tiêu cốt lõi của các kiến trúc LLM thế hệ mới:
- **Bộ nhớ ngoại vi trọng số nhanh (FWEM):** Phương pháp FWEM tích hợp bộ nhớ thần kinh bên ngoài vào các LLM đã tiền huấn luyện thông qua lập trình trọng số nhanh (fast weight programming). Thử nghiệm trên các bài test ngữ cảnh dài chứng minh mô hình cửa sổ cố định có thể gọi lại các thông tin đã bị đẩy khỏi bộ nhớ tạm mà không cần tính toán độ dốc (gradient) tại thời điểm kiểm thử, đảm bảo chi phí bộ nhớ duy trì ở mức hằng số khi suy luận.
- **Cơ chế bộ nhớ chọn lọc ([[Radar — Kỹ thuật Bộ nhớ Ngoại vi và Bộ nhớ Chọn lọc cho Mô hình Ngôn ngữ|Selective Memory]]):** Các mô hình chú ý tuyến tính [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|nén ngữ cảnh]] vào một trạng thái kích thước cố định. Nghiên cứu phát hiện ra một hiện tượng nghịch lý: khi đưa câu hỏi gợi ý lên trước tài liệu, cả RWKV-7 (7.2B) và Qwen3.5 (0.8B) đều suy giảm khả năng nhớ chi tiết. Tuy nhiên, bằng cách áp dụng LoRA trên dữ liệu xếp theo thứ tự này, mô hình đã học được cách điều khiển các thao tác ghi/xóa/suy giảm trạng thái dựa trên mức độ liên quan của câu hỏi. Mức độ tin cậy của câu hỏi trong quá trình huấn luyện có thể được điều chỉnh để cân bằng giữa độ chọn lọc chi tiết và độ rộng thông tin lưu trữ.

---

## Nguồn (2)
- [[2026-12-18_radar_Knowing_the_Questions_before_t|Knowing the Questions before the Exam: Enabling Selective Memory in Linear Attention Layers]] · [link](https://arxiv.org/abs/2612.25687) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Fast_Weight_External_Memory|Fast Weight External Memory]] · [link](https://arxiv.org/abs/2612.27029) · 📅 Thu, 17 Dec 2026 00:00:00 -0500