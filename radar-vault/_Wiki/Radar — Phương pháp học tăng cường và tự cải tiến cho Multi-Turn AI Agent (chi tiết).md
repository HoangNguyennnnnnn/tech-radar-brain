---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-23
status: draft
source_count: 4
---

# Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent]] · 4 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các kỹ thuật Học tăng cường (RL) mới tập trung vào việc giúp các đại lý AI tự nâng cao năng lực trong môi trường tương tác nhiều bước mà không cần dữ liệu nhãn thủ công:
- **Tự học không giám sát RIPPLE (Bài 12):** Mô hình cơ sở đảm nhận 3 vai trò đồng tiến hóa: Proposer đề xuất bài tập ở ranh giới năng lực, Solver giải bài tập, và Judge xếp hạng tiến trình. Kỹ thuật này giúp mô hình tiệm cận hiệu năng của phương pháp huấn luyện có nhãn GRPO đầy đủ trên các bài kiểm tra như WebShop và ScienceWorld.
- **Hướng dẫn chiến lược PATH-GRPO (Bài 13):** Khi tất cả các thử nghiệm trong nhóm đều thất bại (không có tín hiệu thưởng tương đối), PATH-GRPO cho phép mô hình giáo viên đọc lời giải và chèn "nhận thức sâu" (insight) vào đúng lượt rẽ nhánh hỏng. Việc loại bỏ insight này trước khi update giúp chính sách hoạt động đúng với môi trường đánh giá thực tế, tăng tới +29,1 điểm trên TravelPlanner.
- **Đột biến trình kiểm định WitnessPlay (Bài 14):** Nghiên cứu chỉ ra các LLM Judge thương mại (GPT-5.1, Sonnet 4.6) giảm độ chính xác đánh giá lỗi từ 94% xuống 16%-57% khi quy tắc logic phức tạp hơn. WitnessPlay khắc phục bằng cách bật/tắt các công tắc ngữ nghĩa trong bộ kiểm tra mã (verifier) để phát hiện nguyên nhân lỗi, hỗ trợ RLVR ổn định trên 185 chính sách open-weight.
- **Tạo môi trường huấn luyện từ kỹ năng Skill2Env (Bài 29):** Tự động lọc và đóng gói kỹ năng thực tế từ web thành các môi trường thực thi dòng lệnh tích hợp tiêu chí đánh giá programmatic, cung cấp nguồn dữ liệu RL căn chỉnh hành vi mô hình theo nhu cầu thực tế của con người.

---

## Nguồn (4)
- [[2026-12-23_radar_RIPPLE_Recursive_Parametric_Im|RIPPLE: Recursive Parametric Improvement by Proposing, Learning and Judging without Supervision]] · [link](https://arxiv.org/abs/2612.31742) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_PATH-GRPO_Placement-Aware_Teac|PATH-GRPO: Placement-Aware Teacher Hinting for Data-Scarce Multi-Turn Agents]] · [link](https://arxiv.org/abs/2612.32529) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_WitnessPlay_Autonomous_Counter|WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR]] · [link](https://arxiv.org/abs/2612.32032) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Skill2Env_Reinforcing_Agents_w|Skill2Env: Reinforcing Agents with Collective Skills]] · [link](https://arxiv.org/abs/2612.31936) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
