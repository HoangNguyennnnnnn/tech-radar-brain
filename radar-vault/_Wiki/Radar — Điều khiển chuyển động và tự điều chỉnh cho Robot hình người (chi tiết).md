---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Điều khiển chuyển động và tự điều chỉnh cho Robot hình người — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người]] · 5 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Robot hình người đang tiến nhanh trong việc làm chủ các kỹ năng vận động phức tạp và khả năng tự thích ứng:
- [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người|EDIT]] mở ra hướng đi mới khi dùng System 2 (LLM) can thiệp trực tiếp vào trọng số của System 1 (điều khiển tần số cao). Khi robot gặp sự cố phần cứng, LLM tự suy luận lỗi dựa trên dữ liệu tương tác và sửa đổi trọng số mô hình ngay lập tức, điều mà các phương pháp fine-tuning dựa trên độ dốc không làm được trong thời gian ngắn.
- Dự án trượt ván trên Unitree G1 phát triển quy trình gồm hai giai đoạn: đầu tiên huấn luyện các chính sách RL chuyên biệt cho từng kỹ thuật thông qua sơ đồ trạng thái và phần thưởng tiếp xúc, sau đó chắt lọc (distillation) vào một chính sách cảm nhận bản thể (proprioceptive generalist) duy nhất bằng thuật toán DAgger.
- Bộ điều khiển SoLO đơn giản hóa giao tiếp giữa bộ lập kế hoạch và bộ điều khiển low-level: thay vì truyền chuỗi điểm dày đặc gây ra hiện tượng trượt chân, SoLO chỉ nhận một tọa độ mục tiêu phía trước. Khoảng cách điểm mục tiêu tự động quy đổi thành tốc độ di chuyển, giúp robot duy trì bước đi tự nhiên ngay cả khi rẽ gấp.
- Mô hình CPG ([[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người|Central Pattern Generators]]) phân cấp triển khai bộ phát xung $\alpha\beta$-CPG để điều tiết tần số và vận chuyển, cho phép áp dụng trên nhiều dòng robot như Unitree Go1 hay Gym Ant mà không cần huấn luyện lại từ đầu.
- Nghiên cứu lái xe điện một bánh áp dụng lý thuyết điều khiển ràng buộc, chuyển đổi chỉ dẫn ngôn ngữ thành các hàm chứng nhận an toàn, giúp robot vừa giữ thăng bằng vừa điều hướng thành công trong môi trường mê cung.

---

## Nguồn (5)
- [[2026-12-10_radar_Proprioceptive_Generalist_Huma|Proprioceptive Generalist Humanoid Skateboarding Trick Lines Distilled from Reference-Free Specialist RL Trick Policies]] · [link](https://arxiv.org/abs/2612.13867) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Hierarchical_Central_Pattern_G|Hierarchical Central Pattern Generators for Zero-Shot Multi-Task Transfer of Evolved Morphologies and Controllers]] · [link](https://arxiv.org/abs/2612.14470) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_From_a_Riders_Manual_to_Riding|From a Rider's Manual to Riding Like a Pro: Skill-Retaining Reinforcement Learning for a Humanoid on a Self-Balancing Wheel]] · [link](https://arxiv.org/abs/2612.14151) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SoLO_Single-lookahead_Latent_H|SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking]] · [link](https://arxiv.org/abs/2612.14127) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Large_Language_Models_Can_Edit|Large Language Models Can Edit Robot Policies in Weight Space]] · [link](https://arxiv.org/abs/2612.14417) · 📅 Thu, 10 Dec 2026 00:00:00 -0500