---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Học tăng cường ITG trong tạo văn bản cá nhân hóa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học tăng cường ITG trong tạo văn bản cá nhân hóa]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các phương pháp tạo văn bản cá nhân hóa thông thường dựa vào độ tương đồng ngữ nghĩa để truy xuất lịch sử người dùng. Phân tích thực nghiệm chỉ ra rằng các bản ghi khớp với câu truy vấn chưa chắc đã hữu ích (thậm chí làm giảm chất lượng văn bản), trong khi các bản ghi ít tương đồng lại có thể mang thông tin giá trị. Đồng thời, độ hữu dụng không có tính cộng dồn do rủi ro trùng lặp hoặc xung đột thông tin.

Khung Identify-Then-Generate (ITG) giải quyết vấn đề này bằng cách huấn luyện LLM trải qua hai giai đoạn: trước tiên học cách lọc ra các đơn vị sở thích có Preference Utility Gain cao nhất, sau đó mới tiến hành sinh văn bản điều kiện hóa trên các sở thích đó. Thử nghiệm trên benchmark LaMP cho thấy ITG cải thiện ổn định chất lượng văn bản cá nhân hóa so với các phương pháp khớp độ tương đồng truyền thống.

---

## Nguồn (1)
- [[2026-12-23_radar_Identify_Then_Generate_Curricu|Identify Then Generate: Curriculum Reinforcement Learning with Preference Utility Gain for Personalized Text Generation]] · [link](https://arxiv.org/abs/2612.31934) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
