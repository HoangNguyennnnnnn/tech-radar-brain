---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Router Views
- MaxSAT
- LoRA Fusion
- CAIR
- CCFO
- BISCUIT
- T3-Unlearning
updated: '2026-12-05'
status: draft
source_count: 7
---

# Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- Phương pháp Router Views biến các task module bị đóng đông thành bộ định tuyến, tăng 2,16 điểm độ chính xác cho học tăng cường theo lớp (Class-Incremental Learning).
- Thuật toán CAIR định tuyến ngân sách xác thực dựa trên đồ thị mệnh đề (claim graph), giúp Qwen2.5-14B đạt 76,4% độ chính xác suy luận trong khi giảm 14% lượng token sinh ra.
- Khung GRA căn chỉnh đối xứng không gian thông số trước khi hợp nhất các adapter LoRA, khắc phục hiện tượng suy giảm biểu diễn.
- CCFO đề xuất tối ưu hóa dòng chảy (flow optimization) dưới ràng buộc xác suất, giúp kiểm soát chính xác tỷ lệ thỏa mãn ràng buộc khi sinh ảnh và thiết kế protein.
- BISCUIT đồng tiến hóa giải pháp và biểu mẫu đánh giá (rubric) bằng ngôn ngữ tự nhiên, vượt qua các phương pháp tìm kiếm tiến hóa từ 3,1 đến 3,4 điểm.
- T3-Unlearning thực hiện xóa tri thức mục tiêu bằng cách điều chỉnh độ truyền tải của các mối quan hệ giữa token mà không cần sửa mô hình gốc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM (chi tiết)|Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM — chi tiết]]

## Nguồn (7)
- [[2026-12-05_radar_Frozen_Task_Modules_as_Router_|Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning]] · [link](https://arxiv.org/abs/2612.05306) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_From_Static_Portfolios_to_Onli|From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection]] · [link](https://arxiv.org/abs/2612.05946) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Exploiting_Symmetry_in_Low-Ran|Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion]] · [link](https://arxiv.org/abs/2612.05001) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Counterexample-Aware_Influence|Counterexample-Aware Influence Routing for Budgeted LLM Reasoning]] · [link](https://arxiv.org/abs/2612.05356) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Chance-Constrained_Flow_Optimi|Chance-Constrained Flow Optimization]] · [link](https://arxiv.org/abs/2612.05770) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Breaking_the_Rubric_Ceiling_Bi|Breaking the Rubric Ceiling: BiLevel Solution-Rubric Co-Evolution for Non-Verifiable Tasks]] · [link](https://arxiv.org/abs/2612.05418) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Token_Rendering_Perspective_|A Token Rendering Perspective on Large Language Model Unlearning]] · [link](https://arxiv.org/abs/2612.04837) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học Tăng cường Thuận-Nghịch & Phân bổ Tài nguyên]]
- [[Radar — Mở rộng Hệ sinh thái Mô hình Nguồn mở Qwen4]]
- [[Radar — Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]