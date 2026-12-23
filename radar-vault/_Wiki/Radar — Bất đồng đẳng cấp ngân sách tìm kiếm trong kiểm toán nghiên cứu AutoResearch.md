---
aliases:
- AutoResearch
- Recommender Systems
- Search-Budget Parity
- Tare Audit
- NDCG@10
- Placebo Gains
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: 2026-12-23
---

# Bất đồng đẳng cấp ngân sách tìm kiếm trong kiểm toán nghiên cứu AutoResearch

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-23

## Vấn đề

- Các [[AI Agent]] tự động nghiên cứu (AutoResearch) tạo ra kết quả báo cáo thiếu tin cậy do sự bất cân đối về ngân sách tìm kiếm: mô hình liên tục chỉnh sửa và đánh giá phương pháp mới hàng chục lần nhưng chỉ chạy mô hình cơ sở (baseline) một lần ở thông số mặc định. · 🗓 2026-12-23
- Các quy trình kiểm toán hiện tại (về rò rỉ dữ liệu, chỉ số, chọn lọc post-hoc) không thể phát hiện ra mức hiệu năng ảo (placebo gains) thu được thuần túy nhờ bất cân đối ngân sách thử nghiệm. · 🗓 2026-12-23
- Sự lệch pha ngân sách khiến các mô hình đề xuất yếu vẫn có thể dễ dàng đánh bại chính mô hình cơ sở của nó từ 2,48 đến 3,20 điểm NDCG@10 sau 20 lần thử nghiệm ngẫu nhiên. · 🗓 2026-12-23

## Điểm chính

- Công cụ kiểm toán Tare đo lường ngân sách tìm kiếm từ vết thực thi (trace) và đánh giá lại baseline ở cùng mức ngân sách của phương pháp đề xuất.
- Tare phân tách mức tăng hiệu năng được báo cáo thành 3 phần: Mức tăng thực tế đã kiểm toán (audited gain), Thâm hụt tinh chỉnh (tuning deficit), và Khoảng trống báo cáo (reporting gap).
- Thử nghiệm kiểm soát trên tập dữ liệu MovieLens-1M xác nhận bất cân đối ngân sách tìm kiếm là nguyên nhân chính tạo ra các kết quả vượt trội ảo trong các bài báo do agent tự tạo.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bất đồng đẳng cấp ngân sách tìm kiếm trong kiểm toán nghiên cứu AutoResearch (chi tiết)|Bất đồng đẳng cấp ngân sách tìm kiếm trong kiểm toán nghiên cứu AutoResearch — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Search-Budget_Parity_Auditing_|Search-Budget Parity Auditing for AutoResearch in Recommender Systems]] · [link](https://arxiv.org/abs/2612.31572) · 📅 Tue, 22 Dec 2026 00:00:00 -0500