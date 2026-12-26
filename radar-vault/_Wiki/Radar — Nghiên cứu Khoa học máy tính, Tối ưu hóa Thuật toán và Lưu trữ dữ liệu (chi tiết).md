---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-27'
---

# Nghiên cứu Khoa học máy tính, Tối ưu hóa Thuật toán và Lưu trữ dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Khoa học máy tính, Tối ưu hóa Thuật toán và Lưu trữ dữ liệu]] · 15 nguồn · 🗓 2026-07-09

## Tổng hợp đầy đủ

- **Thách thức lưu trữ của AI**: Nicolas Frapard từ Western Digital chỉ ra rằng sự phát triển của các hệ thống [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|AI Agent]] tự vận hành và mô hình suy luận đa bước đang tạo ra lượng dữ liệu khổng lồ theo cấp số nhân. Các trung tâm dữ liệu AI hiện nay không chỉ là hệ thống tính toán mà thực chất là các hệ thống lưu trữ khổng lồ, biến lớp lưu trữ thành chiến trường cạnh tranh công nghệ mới bên cạnh chip xử lý.
- **Giao thức Media Over [[Radar — Công cụ Phát triển Phần mềm và Ngôn ngữ|QUIC]] (MoQ)**: Đây là giao thức truyền tải đa phương tiện mới chạy trên nền QUIC (HTTP/3), lấp đầy khoảng trống giữa WebRTC (độ trễ cực thấp nhưng khó mở rộng quy mô lớn như Google Meet) và DASH (truyền tải video giải trí chất lượng cao nhưng độ trễ lớn). MoQ hứa hẹn khả năng truyền tải video thời gian thực với khả năng mở rộng quy mô cực lớn.
- **Hệ sinh thái [[NVIDIA]] Nemotron & Presto**: [[NVIDIA]] giới thiệu các sản phẩm dữ liệu mở Nemotron-CC (tối ưu hóa tập dữ liệu Common Crawl bằng [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]]) và [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]]-CC-MATH để giải quyết bài toán thiếu hụt dữ liệu huấn luyện cho Agent. Đồng thời, hãng tối ưu hóa công cụ truy vấn [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] phân tán Presto trên hệ thống GPU [[Radar — Hệ sinh thái Phần cứng & Tính toán hiệu năng cao của NVIDIA|GB200 NVL72]] để giảm độ trễ cho các tác vụ phân tích dữ liệu của con người và Agent. [[Radar — Khung tối ưu chi phí trợ lý bán lẻ NVIDIA Nemotron|LangChain]] cũng ra mắt cấu hình Deep Agents [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] cho [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]] 3 Ultra để cân bằng giữa độ chính xác và chi phí thông qua tinh chỉnh (fine-tuning).
- **Các đột phá thuật toán nổi bật**:
  - *EISAM (Extragradient-Inspired Sharpness-Aware Minimization)*: Trình tối ưu hóa mới giúp thắt chặt biên tổng quát hóa bằng cách dẫn dắt các tham số mô hình hướng tới các điểm cực tiểu phẳng hơn (flatter minima), giảm thiểu tình trạng quá khớp (overfitting) so với SGD hay Adam.
  - *FourTune*: Khung làm việc hỗ trợ huấn luyện sau đào tạo (post-training) hiệu quả cho các mô hình khuếch tán lớn (như FLUX.1-dev 12B) dựa trên kiến trúc W4A4G4 (4-bit hoàn toàn), giúp giảm 2.25 lần dung lượng bộ nhớ và tăng 2.27 lần hiệu suất truyền tải.
  - *NegROI*: Khung làm việc tương tác phân tách vật thể 3D dựa trên Transformer, kết hợp tinh chỉnh đa độ phân giải cục bộ quanh điểm nhấp chuột của người dùng và các gợi ý phủ định (negative prompts) để loại bỏ các cấu trúc nền gây nhiễu.
  - *KOAL (Knowledge-Driven Ordinal-Aware Learning)*: Khung học máy dự đoán phân loại ung thư tuyến tiền liệt (Gleason Grade Group) không xâm lấn bằng cách kết hợp ảnh mpMRI với các biến lâm sàng (tuổi, chỉ số PSA) và tri thức chuyên gia được trích xuất từ báo cáo y khoa thông qua LLM.
  - *nMAS (Nimblemind [[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Multi-Agent]] System)*: Hệ thống đa tác vụ dựa trên bằng chứng giúp trích xuất thông tin nhiễm khuẩn Helicobacter pylori từ các báo cáo sinh thiết dạ dày với độ chính xác 98.61%.
  - *SCISE*: Khung phân cụm đồ thị không giám sát quy mô lớn giúp bảo toàn tính toàn vẹn cấu trúc thông qua lấy mẫu nhận diện cộng đồng và tối ưu hóa entropy cấu trúc.
  - *PRPC*: Khung suy luận lũy tiến kết hợp sửa lỗi nguyên mẫu cho bài toán học không mẫu kết hợp (CZSL), ứng dụng [[Học tăng cường]] dựa trên mục tiêu [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] để tăng tính nhất quán logic.
  - *[[Radar — Điều hướng và điều khiển robot tự hành|UAV]] Fog Tracking*: Khung đánh giá liên kết giữa tạo sương mù nhân tạo dựa trên độ sâu, khôi phục hình ảnh và phát hiện/theo dõi thiết bị bay không người lái (UAV) tầm xa.
  - *Battery Management RL*: Hệ thống điều khiển tối ưu hóa đa mục tiêu dựa trên học tăng cường sâu đa tác vụ ([[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Multi-Agent]] DRL) để quản lý [[Radar — Ứng dụng AI trong thiết kế và phát minh vật liệu mới|pin]] lưu trữ tại các trang trại bò sữa ở Ireland, giúp tăng lợi nhuận [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] chênh lệch giá điện lên tới 18%.

## Nguồn (15)
- [[2026-07-09_radar_Data_for_Agents|Data for Agents]] · [link](https://huggingface.co/blog/nvidia/open-data-for-agents) · 📅 Wed, 08 Jul 2026 17:16:05 GMT
- [[2026-07-09_radar_Running_Low-Latency_Analytical|Running Low-Latency Analytical Workloads with GPU-Accelerated Presto on NVIDIA GB200 NVL72]] · [link](https://developer.nvidia.com/blog/running-low-latency-analytical-workloads-with-gpu-accelerated-presto-on-nvidia-gb200-nvl72/feed/) · 📅 2026-07-08T16:05:41Z
- [[2026-07-09_radar_Create_a_LangChain_Deep_Agents|Create a LangChain Deep Agents Harness Profile for NVIDIA Nemotron 3 Ultra to Improve Performance]] · [link](https://developer.nvidia.com/blog/create-a-langchain-deep-agents-harness-profile-for-nvidia-nemotron-3-ultra-to-improve-performance/feed/) · 📅 2026-07-08T15:23:47Z
- [[2026-07-09_radar_AIs_biggest_challenge_is_not_c|AI's biggest challenge is not compute - it's data storage]] · [link](https://www.theregister.com/storage/2026/07/08/ais-biggest-challenge-is-not-compute-its-data-storage/5267453) · 📅 Wed, 08 Jul 2026 10:00:00 +0200
- [[2026-07-09_radar_Media_Over_QUIC_can_scale_real|Media Over QUIC can scale real-time streaming and carry the world's vids]] · [link](https://www.theregister.com/networks/2026/07/08/media-over-quic-can-scale-real-time-streaming-and-carry-the-worlds-vids/5268101) · 📅 Wed, 08 Jul 2026 08:01:00 +0200
- [[2026-07-09_radar_KOAL_Knowledge-Driven_Prostate|KOAL: Knowledge-Driven Prostate Cancer Grading with Ordinal-Aware Learning]] · [link](https://arxiv.org/abs/2607.06019) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Realistic_Compound-Lens_Defocu|Realistic Compound-Lens Defocus Blur Synthesis]] · [link](https://arxiv.org/abs/2607.05837) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_A_Task-Driven_Evaluation_of_UA|A Task-Driven Evaluation of UAV Detection and Tracking under Synthetic Fog]] · [link](https://arxiv.org/abs/2607.05467) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_FourTune_Towards_Fully_4-Bit_E|FourTune: Towards Fully 4-Bit Efficient Post-Training for Diffusion Models]] · [link](https://arxiv.org/abs/2607.05711) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Finding_H_pylori_in_the_Fine_P|Finding H. pylori in the Fine Print: Evidence-Linked Multi-Agent Case Finding from Gastric Biopsy Reports]] · [link](https://arxiv.org/abs/2607.06435) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_NegROI_Click-Centric_Uncertain|NegROI: Click-Centric Uncertainty-Guided Refinement with Scene-Conditioned Negative Prompts for Robust Interactive 3D Segmentation]] · [link](https://arxiv.org/abs/2607.05955) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Breaking_Structural_Isolation_|Breaking Structural Isolation: Scalable Graph Clustering via Community-Aware Sampling and Structural Entropy]] · [link](https://arxiv.org/abs/2607.05469) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Progressive_Reasoning_with_Pri|Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning]] · [link](https://arxiv.org/abs/2607.05911) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Multi-Agent_Deep_Reinforcement|Multi-Agent Deep Reinforcement Learning for Multi Objective Battery Management in Dairy Farms]] · [link](https://arxiv.org/abs/2607.06489) · 📅 Wed, 08 Jul 2026 00:00:00 -0400
- [[2026-07-09_radar_Leveraging_Extragradient_for_E|Leveraging Extragradient for Effective Sharpness-Aware Minimization in Deep Learning]] · [link](https://arxiv.org/abs/2607.06151) · 📅 Wed, 08 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Giải pháp lưu trữ, Quản lý siêu dữ liệu và RAG thế hệ mới]]