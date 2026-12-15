---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Triển khai và tối ưu hóa mô hình Robot học (Embodied AI) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Triển khai và tối ưu hóa mô hình Robot học (Embodied AI)]] · 6 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Các công trình tập trung giải quyết các thách thức từ phần cứng giới hạn cho tới khả năng tổng quát hóa của Embodied AI:
- [[Radar — Triển khai và tối ưu hóa mô hình Robot học (Embodied AI)|SCOUT]] (Bài 5) đưa ra bộ 3 cổng đánh giá (benchmark ngữ nghĩa, khả năng phần cứng nhúng, hành vi khép kín) trên robot AgileX LIMO và Jetson Orin Nano. Nghiên cứu chứng minh độ chính xác benchmark cao không đồng nghĩa với khả năng triển khai thực tế; YOLO-World-S đạt tần số 6.67 Hz và latency p95 136.9 ms, đáp ứng ngưỡng 5 Hz/200 ms của robot.
- $\sigma$-Shift (Bài 9) khắc phục hiện tượng "Terminal Singularity" ở các mô hình WAM dạng flow matching khi sinh hành động 1 bước. Bằng cách chọn mức nhiễu nội bộ có căn cứ tin cậy, phương pháp này làm giảm đáng kể độ trễ tính toán.
- LAXE (Bài 22) giải quyết mâu thuẫn giữa các không gian hành động khác nhau của robot và video con người bằng cách mã hóa video thành không gian hành động ẩn (latent action space) chung, giúp decoder [[World-Action Models|WAM]] giải mã ra hành động cụ thể cho từng loại robot.
- Kin-$\Pi$ (Bài 23) loại bỏ sự phụ thuộc vào cấu hình file robot bằng 4 bước chuẩn hóa vật lý (tái định vị gốc khung chậu, tỷ lệ Buckingham-$\Pi$, đối xứng trục khớp và chú ý cây động học). Mô hình Transformer 3.25M tham số huấn luyện trong chưa đầy 6 giờ trên 1 GPU RTX 4070 có thể điều khiển zero-shot robot Unitree G1 và 8 robot chưa từng gặp khác với tỷ lệ giữ thăng bằng 89.6%.
- starRoboEval (Bài 26) cung cấp đánh giá khách quan về mô hình GPT-6-Astra nguyên bản khi chạy dưới dạng dịch vụ tách biệt với môi trường giả lập. Điểm số cho thấy sự sụt giảm mạnh trên LIBERO (34.5% vs 99.9%) và RoboDojo (20.0% vs 68.9%), chỉ ra vai trò cực kỳ lớn của giao diện harness và khả năng truy cập trạng thái ngầm định trong các nghiên cứu trước.
- Nghiên cứu kiểm soát vòng kín LLM (Bài 40) đo lường độ suy giảm không gian trạng thái khả thi khi mô hình LLM phải tốn thời gian suy luận (9.7-293.6 giây mỗi bước). Nghiên cứu đề xuất nguyên lý iKUN để chỉ thay thế câu lệnh của LLM khi câu lệnh mới duy trì được nhiều trạng thái đạt mục tiêu nhất.

---

## Nguồn (6)
- [[2026-12-15_radar_SCOUT_A_Robot-Aware_Deployment|SCOUT: A Robot-Aware Deployment Framework for Open-Vocabulary Detection on Resource-Constrained Mobile Robots]] · [link](https://arxiv.org/abs/2612.18078) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_sigma-Shift_Rethinking_Flow_In|{\sigma}-Shift: Rethinking Flow Initialization for One-Step Action Generation in World-Action Models]] · [link](https://arxiv.org/abs/2612.18007) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_LAXE_Learning_a_Unified_Latent|LAXE: Learning a Unified Latent Action Space across Embodiments]] · [link](https://arxiv.org/abs/2612.17745) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Kin-Pi_Physics-Normalized_Poli|Kin-$\Pi$: Physics-Normalized Policies for Zero-Shot Humanoid Control]] · [link](https://arxiv.org/abs/2612.18220) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_What_Does_GPT-6-Astra_Score_Wh|What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?]] · [link](https://arxiv.org/abs/2612.17522) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_One_More_Look_and_Itll_Explode|One More Look and It'll Explode: LLM-Controlled Robots Lose Reachable Goals Before They Look Again]] · [link](https://arxiv.org/abs/2612.18240) · 📅 Mon, 14 Dec 2026 00:00:00 -0500