---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Dexterous Manipulation
- TACT
- DexCoRe
- Dataset as Policy
- Tactile Sensing
- Unified Grasp Planning
updated: '2026-12-30'
status: draft
source_count: 7
---

# Điều khiển bàn tay robot khéo léo và tương tác vật thể

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- TACT điều chỉnh lực kẹp của chính sách Flow-Matching thông qua việc căn chỉnh nhiễu ban đầu với phản hồi xúc giác thời gian thực, đạt 85.7% tỷ lệ gắp ổn định khi tải trọng thay đổi.
- DexCoRe hỗ trợ điều khiển từ xa (teleoperation) bàn tay khéo léo chạy trên CPU chỉ mất 0.99ms mà không cần nhận diện vật thể thời gian thực, nâng tỷ lệ thành công thực tế lên 88.3%.
- Dataset as Policy (DaP) sử dụng LLM coding agent ghép nối các phân đoạn tiếp xúc (contact snippets) từ tập dữ liệu 300 giờ thành chương trình điều khiển cho vật thể mới.
- UGP (Unified Grasp Planning) tinh chỉnh cấu hình bàn tay và tay máy dưới các ràng buộc toàn cục, nâng tỷ lệ nâng vật thể thành công lên 54.43% so với 42.96% của DexGraspNet.
- Phương pháp xác định tham số vật lý cho vật thể mềm dạng tuyến tính (DLOs) giúp khôi phục độ cứng và phân bố khối lượng thay đổi theo chiều dài với sai số dưới 4.5% trong mô phỏng.
- Nghiên cứu về độ dư thừa bậc tự do (DoR) chỉ ra rằng việc khóa bớt khớp của robot 7-DoF làm thay đổi đáng kể tải trọng trí óc và thời gian thực hiện của người thao tác trực tiếp (kinesthetic teaching).
- Bài tổng quan về Contact-Centric Intelligence hệ thống hóa vai trò của xúc giác như một bằng chứng sinh ra từ hành động thay vì chỉ là đầu vào độc lập.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể (chi tiết)|Điều khiển bàn tay robot khéo léo và tương tác vật thể — chi tiết]]

## Nguồn (7)
- [[2026-12-10_radar_Targeted_Identification_of_Spa|Targeted Identification of Spatially Varying Mechanical Parameters in Deformable Linear Objects]] · [link](https://arxiv.org/abs/2612.14008) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_TACT_Tactile_Adaptive_Control_|TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands]] · [link](https://arxiv.org/abs/2612.14276) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Investigating_the_Impact_of_Ro|Investigating the Impact of Robot Degree of Redundancy on Learning from Demonstration]] · [link](https://arxiv.org/abs/2612.14345) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_DexCoRe_Hand-Only_Dexterous_Re|DexCoRe: Hand-Only Dexterous Retargeting from Offline Hand--Object Interactions]] · [link](https://arxiv.org/abs/2612.14623) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dataset_as_Policy_Generalizing|Dataset as Policy: Generalizing Dexterity through Agentic Composition]] · [link](https://arxiv.org/abs/2612.14378) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Contact-Centric_Intelligence_f|Contact-Centric Intelligence for Physical AI: Action-Dependent Perception, Embodied Learning, and Predictive Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.13773) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Unified_Grasp_Planning_Feasibi|Unified Grasp Planning: Feasibility-Aware Refinement for Dexterous Grasping]] · [link](https://arxiv.org/abs/2612.14616) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung hạ tầng cảm giác xúc giác thống nhất Tacinf cho robot]]
- [[Radar — Thu thập Dữ liệu và Chuyển giao Động học Robot]]
- [[Radar — Robot học và Điều khiển Embodiment]]
- [[Radar — Phân rã tác vụ thao tác hai tay theo độ kết nối thời gian]]
- [[Radar — Thao tác khéo léo với sự hỗ trợ từ tiếp xúc môi trường]]
- [[Radar — Robot Manipulation & World Models]]
- [[Radar — Học kỹ năng thao tác khéo léo và tự thích ứng cho robot]]
- [[Radar — Thiết bị và giải pháp điều khiển robot chuyên dụng]]
- [[Radar — Tương tác người - robot và tạo chính sách hành động liên tục]]