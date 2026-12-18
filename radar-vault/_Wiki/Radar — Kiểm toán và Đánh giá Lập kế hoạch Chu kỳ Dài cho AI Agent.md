---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- LifeArcBench
- C-Bench
- PACE
- Long-Horizon Planning
- Agent Trajectory Auditing
- Dynamic Rubrics
updated: '2026-12-18'
status: draft
source_count: 3
---

# Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Các bộ thẩm định LLM Judge hiện tại áp dụng tiêu chí đánh giá tĩnh (static rubrics), thất bại trong việc nhận biết trạng thái động của hệ thống (ví dụ: quyền hạn hết hạn, đơn hàng đã giao), dẫn đến việc đánh giá sai lệch hành vi an toàn của agent. · 🗓 2026-12-18
- Các agent xử lý tác vụ cá nhân chu kỳ dài (hàng tháng/năm) gặp khó khăn lớn trong việc tự chủ lập kế hoạch truy vấn chéo miền và kế toán đa ràng buộc, đạt tỷ lệ thành công rất thấp khi không có sự can thiệp từ người dùng. · 🗓 2026-12-18
- Kỹ thuật dự đoán token tiếp theo (next-token prediction) không tối ưu cho việc lập kế hoạch dài hạn, dễ làm đứt gãy tính nhất quán của chuỗi hành động khi mô hình phải liên tục thay đổi kế hoạch. · 🗓 2026-12-18

## Điểm chính

- LifeArcBench đánh giá agent cá nhân trên 600 kịch bản đời sống thực tế tại Trung Quốc kéo dài 825 ngày, tỷ lệ thành công cao nhất của 12 mô hình chỉ đạt 78%.
- Khung C-Bench chỉ ra rằng LLM Judge hàng đầu chỉ đạt 18.6% độ đồng thuận cặp chính xác (pair-exact agreement) khi đánh giá các hành vi phụ thuộc vào trạng thái động.
- Phương pháp PACE cải thiện tỷ lệ thành công lập kế hoạch lên trung bình 60.00% trên tập kiểm thử DeepPlanning bằng cách phạt độ cong biểu diễn hành động và áp dụng ngoại lệ linh hoạt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent (chi tiết)|Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent — chi tiết]]

## Nguồn (3)
- [[2026-12-18_radar_LifeArcBench_Benchmarking_Pers|LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation]] · [link](https://arxiv.org/abs/2612.26010) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_C-Bench_State-Conditional_Rubr|C-Bench: State-Conditional Rubric Compliance for Agent Trajectory Auditing]] · [link](https://arxiv.org/abs/2612.25888) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_PACE_Planning-aware_curvature_|PACE: Planning-aware curvature regularization with exemptions for long-horizon planning]] · [link](https://arxiv.org/abs/2612.25724) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]]
- [[Radar — Benchmark mới cho AI agent — điều khiển dài hạn, khoa học, 3D, doanh nghiệp]]
- [[Radar — Benchmark mới cho AI agent — điều khiển dài hạn, khoa học, 3D, doanh nghiệp (chi tiết)]]