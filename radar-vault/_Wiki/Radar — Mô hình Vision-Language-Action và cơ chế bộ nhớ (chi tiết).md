---
type: note
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-20'
---

# Mô hình Vision-Language-Action và cơ chế bộ nhớ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ]] · 5 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các mô hình [[Radar — AI trong Robot Tự chủ (Physical AI) và Giao diện Người dùng (GUI Agents)|Vision-Language-Action]] (VLA) đang trải qua nhiều cải tiến lớn về khả năng thích ứng không gian, quản lý bộ nhớ và chắt lọc tri thức:
- Gaia-VLA giải quyết sự sụt giảm hiệu năng khi góc quay camera hoặc tư thế vật thể vượt ngoài tập dữ liệu huấn luyện bằng cách chuyển đổi tọa độ hình học từ quan sát bên ngoài về hệ tọa độ của đầu gắp robot, kết hợp chú ý hình học theo ngữ nghĩa tác vụ. Mô hình đạt tỷ lệ thành công cao nhất trên các bộ benchmark robosuite, ManiSkill và [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA|LIBERO]]-Spatial.
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ|GPS-VLA]] xử lý các bài toán dài hạn bằng bộ nhớ kép: bộ nhớ thị giác cung cấp lịch sử hình ảnh nén trực tiếp điều tiết hành động, trong khi bộ nhớ ký hiệu theo dõi tiến trình và trạng thái ngữ nghĩa.
- BRIDGE giới thiệu công thức post-training giúp mô hình VLA tận dụng tối đa dữ liệu minh họa thông qua hai bước liên kết token quan sát - chỉ thị và khôi phục hành động mẫu, vượt qua các phương pháp ICL VLA hiện có.
- PAD loại bỏ rào cản truy cập nội bộ (white-box) khi chắt lọc chính sách robot. Bằng cách coi mô hình giáo viên như nguồn tạo hành động vật lý thuần túy và chuẩn hóa lại theo thống kê của mô hình học sinh, PAD giúp mô hình $\pi_{0.5}$ tăng tỷ lệ thành công trên LIBERO-Long từ 0.2% lên 91.9%.
- RoboMemo giải quyết tính chất phi-Markov của nhiệm vụ dài hạn bằng cách phát hiện các thời điểm thay đổi trạng thái quan trọng, lưu trữ vào bộ nhớ trực tuyến và chuyển thành mục tiêu phụ (subgoal) kèm khung hình chìa khóa conditioned cho VLA.

---

## Nguồn (5)
- [[2026-12-10_radar_Gaia-VLA_A_Geometric_Spatial-A|Gaia-VLA: A Geometric Spatial-Adaptive Vision-Language-Action Model]] · [link](https://arxiv.org/abs/2612.14139) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_GPS-VLA_Grounded_Perceptual_an|GPS-VLA: Grounded Perceptual and Symbolic Memory for Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.14078) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Bind-and-Reconstruct_Post-Trai|Bind-and-Reconstruct Post-Training for VLA In-Context Learning]] · [link](https://arxiv.org/abs/2612.14355) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Physical-Action_Distillation_L|Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers]] · [link](https://arxiv.org/abs/2612.14407) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_RoboMemo_Semantic-Guided_Onlin|RoboMemo: Semantic-Guided Online Memory for Long-Horizon Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.14388) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]
- [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA]]
- [[Radar — Khung điều khiển camera ViewLA cho mô hình Vision-Language-Action]]