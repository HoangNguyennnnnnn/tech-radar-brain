---
type: note
aliases:
- SCOUT
- sigma-Shift
- LAXE
- Kin-Pi
- starRoboEval
- iKUN
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-18'
---

# Triển khai và tối ưu hóa mô hình Robot học (Embodied AI)

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Khung triển khai SCOUT chỉ ra mô hình transformer nén như OWLv2 chỉ đạt 0.32–0.39 Hz trên Jetson Orin Nano, trong khi YOLO-World-S FP16 đạt 6.67 Hz và khoảng cách nhận thức chỉ 3.0 cm.
- $\sigma$-Shift giúp suy luận 1 bước (one-step prediction) trong mô hình World-Action ([[World-Action Models|WAM]]) bằng cách dịch chuyển điểm dự đoán vào mức nhiễu nội bộ, giảm độ trễ mà không cần huấn luyện lại.
- LAXE xây dựng không gian hành động ẩn cross-embodiment chung cho nhiều loại robot và video người, vượt trội hơn các đầu hành động riêng lẻ trên RoboLab-120.
- Kin-$\Pi$ áp dụng chuẩn hóa vật lý Buckingham-$\Pi$ và chú ý cây động học, giúp điều khiển chuyển động zero-shot tới 28 dạng cơ thể robot khác nhau (16.1–171.7 kg).
- starRoboEval đánh giá GPT-6-Astra trên 14 benchmark tiêu chuẩn; kết quả cho thấy mô hình không qua tinh chỉnh đạt điểm thấp hơn tham chiếu ở 11/12 benchmark thao tác nhưng đạt 84.2% ở bài toán VLN-CE.
- Nghiên cứu từ Bài 40 chỉ ra các mô hình LLM điều khiển robot dễ làm mất khả năng tiếp cận mục tiêu (reachable goals) ngay từ câu lệnh đầu tiên do khoảng thời gian chờ giữa các lần đọc trạng thái.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Triển khai và tối ưu hóa mô hình Robot học (Embodied AI) (chi tiết)|Triển khai và tối ưu hóa mô hình Robot học (Embodied AI) — chi tiết]]

## Nguồn (6)
- [[2026-12-15_radar_SCOUT_A_Robot-Aware_Deployment|SCOUT: A Robot-Aware Deployment Framework for Open-Vocabulary Detection on Resource-Constrained Mobile Robots]] · [link](https://arxiv.org/abs/2612.18078) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_sigma-Shift_Rethinking_Flow_In|{\sigma}-Shift: Rethinking Flow Initialization for One-Step Action Generation in World-Action Models]] · [link](https://arxiv.org/abs/2612.18007) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_LAXE_Learning_a_Unified_Latent|LAXE: Learning a Unified Latent Action Space across Embodiments]] · [link](https://arxiv.org/abs/2612.17745) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Kin-Pi_Physics-Normalized_Poli|Kin-$\Pi$: Physics-Normalized Policies for Zero-Shot Humanoid Control]] · [link](https://arxiv.org/abs/2612.18220) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_What_Does_GPT-6-Astra_Score_Wh|What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?]] · [link](https://arxiv.org/abs/2612.17522) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_One_More_Look_and_Itll_Explode|One More Look and It'll Explode: LLM-Controlled Robots Lose Reachable Goals Before They Look Again]] · [link](https://arxiv.org/abs/2612.18240) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung Điều hướng Thị giác Hai Chế độ LARO]]