---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe]] · 16 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Ba tin của NVIDIA và 7 bài arXiv về lái tự động và physical AI.

- Nhận dạng chi tiết hành động của chính xe từ video lái xe — biến kho video lớn thành kịch bản lái có cấu trúc, tìm kiếm được. [[2026-11-27_radar_Fine-Grained_Ego-Vehicle_Actio|nguồn]]
- CriticalScenes: sinh kịch bản lái nguy hiểm chân thực quy mô lớn để thích ứng bộ lập kế hoạch lái vòng kín — tình huống nguy hiểm hiếm trong dữ liệu ghi. [[2026-11-27_radar_CriticalScenes_Scalable_Photor|nguồn]]
- Agent AI sinh tạo mô phỏng xe do người lái có tương tác để kiểm thử an toàn lái tự động trong đô thị, tái hiện các tương tác nguy cơ va chạm cao. [[2026-11-27_radar_A_Generative_AI_Agent_to_Emula|nguồn]]
- Khảo sát an ninh của học tăng cường sâu cho lái tự động — RL trong ứng dụng an toàn tới hạn dễ bị tấn công. [[2026-11-21_radar_Security_of_Deep_Reinforcement|nguồn]]
- Từ RL tự chơi tới điều khiển có ràng buộc: chưng cất học trò DiffMPC bằng [[Radar — Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training|DAgger]] cho lái xe — chính sách RL mạnh nhưng khó kiểm chứng và diễn giải. [[2026-11-21_radar_From_Self-Play_RL_to_Constrain|nguồn]]
- BEVPredFormer: attention không–thời gian cho dự đoán thực thể dạng bird's-eye-view trong lái tự động. [[2026-11-21_radar_BEVPredFormer_Spatio-temporal_|nguồn]]
- 'Attention không phải là mức liên quan': thách thức việc dùng attention để giải thích quyết định của xe tự hành, vì nó không nắm tác động nhân quả của từng đầu vào. [[2026-11-21_radar_Attention_Is_Not_Relevance_Cha|nguồn]]
- NVIDIA hướng dẫn chạy [[Radar — Giải pháp AI biên trên nền tảng phần cứng NVIDIA Jetson|Cosmos 3]] Nano — world foundation model sinh video cho physical AI — trên thiết bị cục bộ bằng Hugging Face Diffusers khi VRAM không đủ. [[2026-11-25_radar_How_to_Run_NVIDIA_Cosmos_3_on_|nguồn]]
- NVIDIA Cosmos: tạo bộ dữ liệu physical AI sẵn sàng huấn luyện chỉ với hai prompt, gồm cả cảnh hiếm (lỗi, sự cố ban đêm) vốn tốn kém để thu thập. [[2026-11-21_radar_Build_Training-Ready_Physical_|nguồn]]
- [[NVIDIA]] [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|Alpamayo 2]]: đưa mô hình suy luận cho xe tự hành vào giới hạn tính toán và độ trễ trên xe — thu nhỏ, giữ khả năng suy luận, kiểm chứng trên phần cứng đích. [[2026-11-21_radar_Running_AV_Reasoning_Models_Wi|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv và 1 bài blog NVIDIA (3/12) về xe tự hành và physical AI.

- Sinh cảnh nguy hiểm cho xe tự hành bằng suy luận ngược từ tai nạn thật thay vì nhiễu tổng hợp, để học lái phòng thủ [[2026-12-03_radar_Abductive_Real-Crash_Elicitati|nguồn]]
- VLA lái xe mã nguồn mở mắc lỗi có hệ thống ở cảnh khó, và huấn luyện có giám sát thêm có thể làm lỗi nặng hơn; bài dùng tự chưng cất với thông tin đặc quyền lúc huấn luyện để cải thiện chính sách khi chạy thật [[2026-12-03_radar_Learning_from_Failures_via_Pri|nguồn]]
- Loop2Scenic: agent tự sửa nhờ phản hồi hình ảnh vòng kín để sinh kịch bản thử nghiệm nguy hiểm cho xe tự hành bằng ngôn ngữ [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|Scenic]] [[2026-12-03_radar_Loop2Scenic_A_Self-Refining_Ag|nguồn]]
- CuLaG-Net: một mạng phát hiện cùng lúc lề đường, vạch kẻ và mặt đường đi được từ một lần quét [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]], chạy rất nhanh [[2026-12-03_radar_CuLaG-Net_An_Ultra_Fast_Physic|nguồn]]
- Dựng lại cảnh lái xe 4D tự giám sát, khái quát và tách được thành phần, thay cho tối ưu từng cảnh chậm, nhiều lỗi ở góc nhìn mới và cần [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] tay [[2026-12-03_radar_Towards_Self-Supervised_Genera|nguồn]]
- [[NVIDIA]] mở rộng Alpamayo (mô hình suy luận cho xe tự hành) sang robot hình người, xe công nghiệp và robot di động tự hành (AMR) [[2026-12-03_radar_Enable_Reasoning-Based_Robotic|nguồn]]

## Nguồn (16)
- [[2026-12-03_radar_Abductive_Real-Crash_Elicitati|Abductive Real-Crash Elicitation for Egocentric Safe Planning]] · [link](https://arxiv.org/abs/2612.03231) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Learning_from_Failures_via_Pri|Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving]] · [link](https://arxiv.org/abs/2612.02720) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Loop2Scenic_A_Self-Refining_Ag|Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation]] · [link](https://arxiv.org/abs/2612.02878) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_CuLaG-Net_An_Ultra_Fast_Physic|CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR]] · [link](https://arxiv.org/abs/2612.02816) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Towards_Self-Supervised_Genera|Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction]] · [link](https://arxiv.org/abs/2612.02742) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Enable_Reasoning-Based_Robotic|Enable Reasoning-Based Robotic Navigation with NVIDIA Alpamayo]] · [link](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/) · 📅 2026-12-03T16:07:19Z
- [[2026-11-27_radar_Fine-Grained_Ego-Vehicle_Actio|Fine-Grained Ego-Vehicle Action Recognition from Driving Video]] · [link](https://arxiv.org/abs/2611.33654) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CriticalScenes_Scalable_Photor|CriticalScenes: Scalable Photorealistic Critical-Scenario Generation for Closed-Loop Driving Adaptation]] · [link](https://arxiv.org/abs/2611.33255) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Generative_AI_Agent_to_Emula|A Generative AI Agent to Emulate Interactive Human-driven Vehicles for Automated Driving Testing in Urban Areas]] · [link](https://arxiv.org/abs/2611.31797) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Security_of_Deep_Reinforcement|Security of Deep Reinforcement Learning for Autonomous Driving: A Survey]] · [link](https://arxiv.org/abs/2212.06123) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_From_Self-Play_RL_to_Constrain|From Self-Play RL to Constrained Control: Distilling DiffMPC Students with DAgger]] · [link](https://arxiv.org/abs/2611.25197) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_BEVPredFormer_Spatio-temporal_|BEVPredFormer: Spatio-temporal Attention for BEV Instance Prediction in Autonomous Driving]] · [link](https://arxiv.org/abs/2604.02930) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Attention_Is_Not_Relevance_Cha|Attention Is Not Relevance: Challenging the Causality of Attention in Autonomous Driving]] · [link](https://arxiv.org/abs/2611.24051) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-25_radar_How_to_Run_NVIDIA_Cosmos_3_on_|How to Run NVIDIA Cosmos 3 on Local AI Devices Using Hugging Face Diffusers]] · [link](https://developer.nvidia.com/blog/how-to-run-nvidia-cosmos-3-on-local-ai-devices-using-hugging-face-diffusers/) · 📅 2026-11-24T18:44:13Z
- [[2026-11-21_radar_Build_Training-Ready_Physical_|Build Training-Ready Physical AI Datasets with Two Prompts in NVIDIA Cosmos]] · [link](https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos/) · 📅 2026-11-18T20:02:38Z
- [[2026-11-21_radar_Running_AV_Reasoning_Models_Wi|Running AV Reasoning Models Within Onboard Compute and Latency Limits]] · [link](https://developer.nvidia.com/blog/running-av-reasoning-models-within-onboard-compute-and-latency-limits/) · 📅 2026-11-16T16:47:18Z