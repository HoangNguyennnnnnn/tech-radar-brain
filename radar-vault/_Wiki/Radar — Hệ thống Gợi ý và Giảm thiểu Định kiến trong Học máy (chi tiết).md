---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-20'
---

# Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy]] · 2 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

Giải quyết các vấn đề về định kiến dữ liệu và hiện tượng bong bóng thông tin là mục tiêu của hai nghiên cứu mới:

- **Phá vỡ bong bóng bộ lọc bằng Semantic Pareto-DQN ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]]:2606.24042v1):** Các [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy|hệ thống gợi ý]] truyền thống thường tối ưu hóa một mục tiêu duy nhất là sự tương tác tức thời của người dùng, dẫn đến hiện tượng đồng nhất hóa ngữ nghĩa. Khung [[Học tăng cường]] đa mục tiêu này coi sự tương tác, tính đa dạng và tính công bằng của nhà cung cấp là các tín hiệu phần thưởng riêng biệt, không thể gộp chung. Bằng cách tích hợp các nhúng ngữ nghĩa độ trung thực cao với tác nhân Pareto-DQN, hệ thống lựa chọn hành động dựa trên thể tích vượt trội (hypervolume), giúp duy trì phương sai quỹ đạo trạng thái cao và lập bản đồ ranh giới Pareto hiệu quả mà chỉ ảnh hưởng tối thiểu đến mức độ tương tác của người dùng.

- **Giảm thiểu định kiến không giám sát với DCD (arXiv:2606.24161v1):** Các mô hình nền tảng huấn luyện trên dữ liệu định kiến thường dựa vào các mối tương quan giả mạo (spurious correlations). Khung DCD giải quyết hai thách thức: Thứ nhất, khi không có nhãn nhóm, phương pháp CBCM tận dụng các biểu diễn khái niệm được gỡ rối về mặt ngữ nghĩa từ mô hình khuếch tán để xác định các thuộc tính giả mạo đáng tin cậy. Thứ hai, khung tinh chỉnh câu lệnh DCD tách biệt các biểu diễn mục tiêu và biểu diễn giả mạo thành hai nhánh riêng biệt, sau đó loại bỏ thông tin giả mạo thông qua phép chiếu không gian rỗng chéo (cross null-space projection) trong khi vẫn bảo toàn ngữ nghĩa liên quan đến mục tiêu.

---

## Nguồn (2)
- [[2026-06-24_radar_Breaking_the_Filter_Bubble_A_S|Breaking the Filter Bubble: A Semantic Pareto-DQN Framework for Multi-Objective Recommendation]] · [link](https://arxiv.org/abs/2606.24042) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Dual-Branch_Cross-Projection_D|Dual-Branch Cross-Projection Debiasing through Diffusion-based Disentanglement]] · [link](https://arxiv.org/abs/2606.24161) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]]
- [[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery]]
- [[Radar — Thiết kế thương hiệu và định hướng hình ảnh]]
- [[Radar — Nghiên cứu AI- Học máy Lý thuyết & Thuật toán Tối ưu]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]]
- [[Radar — Ứng dụng AI trong Công nghiệp, Truyền thông và Phân tích Học thuật]]
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình]]
- [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]]
- [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính]]
- [[Radar — Đánh giá, Thử nghiệm Đỏ và Tính An toàn của Mô hình Lớn]]
- [[Radar — Tối ưu hóa Hệ thống và Học tăng cường (Reinforcement Learning)]]