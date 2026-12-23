---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-23
status: draft
source_count: 1
---

# Bất đồng đẳng cấp ngân sách tìm kiếm trong kiểm toán nghiên cứu AutoResearch — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bất đồng đẳng cấp ngân sách tìm kiếm trong kiểm toán nghiên cứu AutoResearch]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các đại lý AI tự động nghiên cứu (AutoResearch) đang ngày càng được sử dụng rộng rãi để tự viết mã, tinh chỉnh tham số và báo cáo kết quả thực nghiệm. Bài báo vạch trần một lỗ hổng nghiêm trọng trong tính tin cậy của các báo cáo này: **Sự bất cân đối ngân sách tìm kiếm (Search Asymmetry)**.

Trong một chu trình thực nghiệm, agent liên tục thử nghiệm hàng chục biến thể cho phương pháp mới nhưng lại so sánh với baseline chỉ được chạy duy nhất một lần ở tham số mặc định. Thử nghiệm trên hệ thống đề nghị (Recommender Systems) cho thấy chỉ nhờ việc thử ngẫu nhiên 20 lần, một thuật toán có thể tăng giả tạo từ 2,48 đến 3,20 điểm NDCG@10 so với chính nó. Khung kiểm toán Tare giải quyết triệt để vấn đề này bằng cách đọc ngân sách thực tế từ log trace, vẽ đường cong tham chiếu và re-score baseline ở đúng mức chi phí tính toán mà agent đã bỏ ra cho phương pháp mới, đưa các chỉ số ảo về đúng giá trị thực.

---

## Nguồn (1)
- [[2026-12-23_radar_Search-Budget_Parity_Auditing_|Search-Budget Parity Auditing for AutoResearch in Recommender Systems]] · [link](https://arxiv.org/abs/2612.31572) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
