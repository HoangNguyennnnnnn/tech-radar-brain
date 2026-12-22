---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu chỉ ra lỗ hổng nghiêm trọng trong tính khách quan của LLM khi được dùng làm giám khảo (LLM-as-a-judge). Khi giữ nguyên nội dung một kịch bản nhưng viết lại câu hỏi hỏi ý kiến dưới dạng ẩn dụ hoặc mỉa mai, tất cả 9 mô hình thử nghiệm đều cho ra kết quả đánh giá khắt khe hơn. Nguy hiểm hơn, thay vì chỉ giảm điểm nhẹ như con người, các LLM (đặc biệt là mô hình nguồn mở) bị lật ngược hoàn toàn kết luận đúng/sai hoặc đạt/hỏng với tỷ lệ lên tới 11.1%. Hiện tượng này gây rủi ro lớn nếu ứng dụng LLM vào các quy trình tự động hóa nhân sự hay duyệt hồ sơ khoa học.

---

## Nguồn (1)
- [[2026-12-22_radar_LLMs_Judge_You_Harshly_When_Yo|LLMs Judge You Harshly When You Speak Figuratively]] · [link](https://arxiv.org/abs/2612.29571) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
