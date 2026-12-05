---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-05
---

# Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM]] · 7 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Các nghiên cứu thuật toán chuyên sâu đóng góp nhiều công cụ quan trọng giúp tối ưu hiệu suất và kiểm soát mô hình. Trong bài toán học tăng cường theo lớp không lưu trữ dữ liệu cũ (rehearsal-free CIL), bài báo số 16 giới thiệu Router Views, tận dụng lại các module task đã đóng đông làm bộ định tuyến để xử lý lỗi gán sai lớp, giúp tăng độ chính xác lên đến 2,16 điểm phần trăm mà không tốn chi phí hiệu chỉnh điểm số. Trong giải toán tối ưu MaxSAT, bài báo số 17 kết hợp xây dựng tập hợp cấu hình giải thuật và chọn thuật toán trực tuyến nhận biết quỹ đạo (trajectory-aware OAS), giúp đạt điểm trung bình cao hơn các thuật toán đơn lẻ trên 7/8 kịch bản kiểm thử. Đối với [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] có tiết kiệm ngân sách, CAIR (bài 35) biểu diễn bài toán dưới dạng đồ thị mệnh đề và tạo câu hỏi phản ví dụ (counterexample probe) để định vị lỗi, giúp Qwen2.5-14B-Instruct đạt 76,4% độ chính xác và tiết kiệm 14% số token so với Graph of Verification.

Ở khía cạnh hợp nhất mô hình, bài báo 20 chỉ ra tính đối xứng phân rã hạng thấp (LRD symmetry) trong LoRA và đề xuất khung GRA để đưa các adapter độc lập về cùng một không gian ẩn trước khi hợp nhất, loại bỏ lỗi lệch thông số. Đối với mô hình sinh dạng dòng (flow/diffusion models), phương pháp CCFO (bài 38) giải bài toán tối ưu hóa có ràng buộc xác suất thông qua ước lượng biến kép đóng, giúp tối đa hóa phần thưởng đồng thời kiểm soát chính xác tỷ lệ thỏa mãn điều kiện thực tế trong sinh ảnh và chuỗi protein. Trong các nhiệm vụ mở không có bộ xác thực tự động, BISCUIT (bài 42) giới thiệu cơ chế co-evolution đồng thời phát triển giải pháp và tinh chỉnh rubric đánh giá, vượt qua rào cản "trần rubric" và nâng điểm trung bình thêm 3,4 điểm. Cuối cùng, T3-Unlearning (bài 54) tiếp cận bài toán xóa tri thức (LLM unlearning) dưới góc nhìn "dựng hình token" (token rendering), đóng băng LLM gốc và tinh chỉnh độ truyền tải giữa các cụm token ngữ nghĩa, đạt sự cân bằng tối ưu giữa xóa tri thức mục tiêu và duy trì năng lực chung.

---

## Nguồn (7)
- [[2026-12-05_radar_Frozen_Task_Modules_as_Router_|Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning]] · [link](https://arxiv.org/abs/2612.05306) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_From_Static_Portfolios_to_Onli|From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection]] · [link](https://arxiv.org/abs/2612.05946) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Exploiting_Symmetry_in_Low-Ran|Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion]] · [link](https://arxiv.org/abs/2612.05001) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Counterexample-Aware_Influence|Counterexample-Aware Influence Routing for Budgeted LLM Reasoning]] · [link](https://arxiv.org/abs/2612.05356) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Chance-Constrained_Flow_Optimi|Chance-Constrained Flow Optimization]] · [link](https://arxiv.org/abs/2612.05770) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Breaking_the_Rubric_Ceiling_Bi|Breaking the Rubric Ceiling: BiLevel Solution-Rubric Co-Evolution for Non-Verifiable Tasks]] · [link](https://arxiv.org/abs/2612.05418) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Token_Rendering_Perspective_|A Token Rendering Perspective on Large Language Model Unlearning]] · [link](https://arxiv.org/abs/2612.04837) · 📅 Fri, 04 Dec 2026 00:00:00 -0500