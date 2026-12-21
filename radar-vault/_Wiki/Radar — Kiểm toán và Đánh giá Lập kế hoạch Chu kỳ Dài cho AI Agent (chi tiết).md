---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Việc triển khai các [[AI Agent]] cho tác vụ dài hạn và phức tạp đang bộc lộ nhiều rào cản nghiêm trọng về cả khả năng thực thi lẫn công cụ kiểm [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]]:
- **Thử nghiệm thực tế cá nhân ([[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent|LifeArcBench]]):** Khi agent phải xử lý các yêu cầu đời sống kéo dài hàng tháng dựa trên lịch sử tin nhắn và hóa đơn (lên tới 166.8K tokens), điểm nghẽn lớn nhất là khả năng tự chủ lập kế hoạch truy vấn và ghi nhớ đa ràng buộc. Việc cung cấp chính xác 1-2 hồ sơ gốc giúp nâng tỷ lệ thành công từ 13.3–35.0% lên 61.7–86.7%, chứng tỏ mô hình hiện tại rất yếu trong việc chủ động trích xuất ngữ cảnh dài hạn.
- **Lỗi kiểm toán hành vi (C-Bench):** Các bộ giám sát LLM hiện nay thường xem tiêu chí đánh giá là cố định. C-Bench chứng minh rằng khi một quy định thay đổi hiệu lực theo trạng thái thực tế (ví dụ: mã xác thực hết hạn), các LLM Judge đánh giá sai nghiêm trọng. Dù đạt 80% độ chính xác ở cấp độ mục lẻ, độ chính xác theo cặp tương phản của các mô hình đánh giá tốt nhất giảm xuống chỉ còn 18.6%.
- **Giải pháp tối ưu kế hoạch (PACE):** Nhằm khắc phục hạn chế của cơ chế dự đoán token tiếp theo trong các chuỗi quyết định phụ thuộc lẫn nhau, PACE kiểm soát sự thay đổi hướng của các trạng thái ẩn (hidden states) qua 3 bước liên tiếp. Bằng cách kết hợp mô hình thưởng tiến trình (PRM), PACE miễn phạt độ cong cho các thay đổi hướng mang tính điều chỉnh kế hoạch chất lượng cao, giúp mô hình 27B vượt qua các mô hình thương mại đóng lớn hơn trên bài toán lập kế hoạch phức tạp.

---

## Nguồn (3)
- [[2026-12-18_radar_LifeArcBench_Benchmarking_Pers|LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation]] · [link](https://arxiv.org/abs/2612.26010) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_C-Bench_State-Conditional_Rubr|C-Bench: State-Conditional Rubric Compliance for Agent Trajectory Auditing]] · [link](https://arxiv.org/abs/2612.25888) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_PACE_Planning-aware_curvature_|PACE: Planning-aware curvature regularization with exemptions for long-horizon planning]] · [link](https://arxiv.org/abs/2612.25724) · 📅 Thu, 17 Dec 2026 00:00:00 -0500