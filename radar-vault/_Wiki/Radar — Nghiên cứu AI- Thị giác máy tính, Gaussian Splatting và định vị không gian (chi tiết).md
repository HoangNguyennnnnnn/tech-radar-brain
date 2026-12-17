---
type: note
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-17'
---

# Nghiên cứu AI: Thị giác máy tính, Gaussian Splatting và định vị không gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian]] · 10 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Lĩnh vực [[Thị giác Máy tính]] chứng kiến nhiều đột phá trong việc xử lý không gian 3D, kết hợp đa phương thức và cải thiện khả năng tổng quát hóa của mô hình.

Mô hình Evita giải quyết thách thức đồng bộ hóa giữa lưới cường độ dày đặc của khung hình RGB và các xung động học thưa thớt của luồng sự kiện (event streams) bằng cách nhúng các mô-đun đồng học (co-learning) trực tiếp vào từng lớp mã hóa, giúp cải thiện khả năng nhận thức trong môi trường ánh sáng yếu hoặc bị suy giảm chất lượng.

Trong lĩnh vực thực tế ảo (VR) và tái tạo 3D, AnythingReality kết hợp định vị dựa trên ORB-SLAM3 với tái tạo [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian|Gaussian Splatting]] trực tuyến từ dữ liệu thực tế có nhiều nhiễu, đạt tỷ lệ nhận diện vật thể bằng mô hình VLM lên tới 88%. Để giải quyết hạn chế về góc nhìn của camera stereo trên các thiết bị di động hoặc robot, StereoSplat+ sử dụng một cơ chế suy luận lũy tiến được hỗ trợ bởi mô hình khuếch tán (diffusion) để tự động tạo và tinh chỉnh các góc nhìn mới từ một cặp ảnh stereo ban đầu.

Về mặt lý thuyết nhận thức thị giác, nghiên cứu về tính cục bộ chỉ ra rằng các mô hình [[Thị giác Máy tính]] hiện tại (thường xử lý toàn bộ ảnh trong một bước tính toán) dễ bị thất bại khi độ phức tạp của tác vụ tăng lên do lạm dụng các "lối tắt" toàn cục. Ngược lại, việc bắt chước cơ chế nhìn của con người (quét cục bộ tuần tự) thông qua các chính sách thị giác tuần hoàn giúp mô hình đạt khả năng tổng quát hóa mạnh mẽ hơn.

Các nghiên cứu khác bao gồm: REMIND (hệ thống theo dõi trực tuyến giúp robot tái định vị vật thể trong nhà sau khoảng thời gian dài dựa trên ngữ cảnh không gian); TSR-Ego (khung ước lượng tư thế người 3D góc nhìn thứ nhất từ camera stereo gắn trên đầu); SVF-CR (khung đồng tinh chỉnh thị giác-khuôn mặt để nhận diện trạng thái do dự, lưỡng lự); STEAM (khung tự huấn luyện không giám sát cho định vị địa lý xuyên góc nhìn drone-vệ tinh); D3CL (phương pháp thích ứng động học khử nhiễu của mô hình khuếch tán cho học biểu diễn tương phản); và REBASE (giúp phân vùng ảnh một shot bằng cách triệt tiêu các tương đồng nền gây nhiễu thông qua phép chiếu trực giao không gian con).

---

## Nguồn (10)
- [[2026-07-13_radar_Weaving_Light_and_Time_Unified|Weaving Light and Time: Unified Harmonic-Geometric Representation Learning for Dense RGB-Event Parsing]] · [link](https://arxiv.org/abs/2607.09143) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_On_Locality_and_Length_General|On Locality and Length Generalization in Visual Reasoning]] · [link](https://arxiv.org/abs/2607.09061) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_REMIND_RE-Identification_with_|REMIND: RE-Identification with Memory for INDoor Navigation]] · [link](https://arxiv.org/abs/2607.09267) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_TSR-Ego_Temporally_Guided_Ster|TSR-Ego: Temporally Guided Stereo Refinement Framework for Egocentric 3D Human Pose Estimation]] · [link](https://arxiv.org/abs/2607.09169) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_SVF-CR_Synchronized_Visual-Fac|SVF-CR: Synchronized Visual-Facial Cross-Refinement for Multimodal Ambivalence and Hesitancy Recognition]] · [link](https://arxiv.org/abs/2607.09417) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_AnythingReality_Robust_Online_|AnythingReality: Robust Online Gaussian Splatting SLAM for Open-Vocabulary VR Scene Exploration]] · [link](https://arxiv.org/abs/2607.09260) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_STEAM_Stable_Self-Training_wit|STEAM: Stable Self-Training with Elastic Matching and Adaptive Purification]] · [link](https://arxiv.org/abs/2607.09057) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Probing_Diffusion_Denoising_Dy|Probing Diffusion Denoising Dynamics for Contrastive Representation Learning]] · [link](https://arxiv.org/abs/2607.09067) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_StereoSplat_Feed-Forward_Stere|StereoSplat+: Feed-Forward Stereo Gaussian Splatting with Diffusion-Assisted Progressive Inference]] · [link](https://arxiv.org/abs/2607.08808) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_REBASE_Reference-Background_Su|REBASE: Reference-Background Subspace Elimination for Training-Free In-Context Segmentation]] · [link](https://arxiv.org/abs/2607.09082) · 📅 Mon, 13 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera]]