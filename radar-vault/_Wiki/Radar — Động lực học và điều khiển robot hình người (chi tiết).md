---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-22'
status: draft
source_count: 7
---

# Động lực học và điều khiển robot hình người — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Động lực học và điều khiển robot hình người]] · 7 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Lĩnh vực robot hình người (humanoid) chứng kiến bước tiến lớn về khả năng di chuyển linh hoạt, nhận thức thị giác độc lập và quy trình huấn luyện học máy tốc độ cao. Hệ thống SMASH của Đại học Hồng Kông phối hợp với Kinetix đánh dấu mốc lần đầu tiên một robot hình người có thể chơi bóng bàn ở môi trường ngoài trời mà không cần hệ thống bắt điểm chuyển động (motion capture) đắt tiền bên ngoài, hoàn toàn nhờ vào khả năng tính toán luồng camera góc nhìn robot.

Về mặt học máy và mô phỏng, phương pháp Super Visual Mimic rút ngắn thời gian huấn luyện bộ điều khiển di chuyển toàn thân trên địa hình nhấp nhô xuống còn 7 giờ GPU (nhanh gấp nhiều lần so với các phương pháp tốn hàng chục giờ trước đây). Nghiên cứu PaiByTwo cho phép nạp trực tiếp thiết kế CAD (file STL) để tự động trích xuất trục khớp, chạy mô phỏng PPO 8192 robot song song trên GPU H100 để tạo bộ điều khiển đi lại trong 10,4 phút. Nhằm xử lý bài toán thao tác vật thể, kiến trúc $\Sigma_0$ kết hợp các tri thức học từ video con người (khéo léo ở bàn tay và tọa độ chuyển động khung xương), giúp robot học thao tác phức tạp chỉ với 10 mẫu biểu diễn. Để lọc nhiễu camera khi robot di chuyển, PRED tận dụng dữ liệu khớp và gia tốc kế của chính robot để loại bỏ hiệu ứng tự chuyển động, tăng độ chuẩn xác khi theo dõi vật thể xung quanh.

---

## Nguồn (7)
- [[2026-12-17_radar_Learning_to_Walk_from_CAD_PPO-|Learning to Walk from CAD: PPO-Based Locomotion Control for the PaiByTwo Biped]] · [link](https://arxiv.org/abs/2612.23809) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_XRetarget_Cross-Robot_Humanoid|XRetarget: Cross-Robot Humanoid Motion Retargeting via Transfer of Link Orientations and Foot-Contact Timing]] · [link](https://arxiv.org/abs/2612.23821) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Super_Visual_Mimic_Learning_Pe|Super Visual Mimic: Learning Perceptive Humanoid Control in Hours]] · [link](https://arxiv.org/abs/2612.23596) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Sigma_0_From_Human_Interaction|$\Sigma_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.23701) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Ping-Pong_Robot_Is_a_Breakthro|Ping-Pong Robot Is a Breakthrough for Humanoids]] · [link](https://spectrum.ieee.org/ping-pong-humanoid-robot) · 📅 Wed, 16 Dec 2026 15:00:02 +0000
- [[2026-12-17_radar_PRED_Proprioception-Aware_Even|PRED: Proprioception-Aware Event-Stream Decomposition for Independently Moving Objects Segmentation and Forecasting on Humanoids]] · [link](https://arxiv.org/abs/2612.23708) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Human_Meta-Human_Humanoid_One_|Human, Meta-Human, Humanoid: One Small Step Toward Scaling Whole-Body Dexterous Humanoid Data from Third-Person Videos]] · [link](https://arxiv.org/abs/2612.23185) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot hình người (Humanoid) và Loco-manipulation]]