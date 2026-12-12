---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-17
---

# Tiến bộ trong Mô hình ngôn ngữ lớn (LLM) và AI tạo sinh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiến bộ trong Mô hình ngôn ngữ lớn (LLM) và AI tạo sinh]] · 12 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **[[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI|Kimi K3]] phá vỡ giới hạn tham số**: Lab AI [[Radar — Nvidia — điều tra của SEC, chip lậu sang Trung Quốc và biến động lãnh đạo|Trung Quốc]] [[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI|Moonshot AI]] công bố mô hình Kimi K3 với 2,8 nghìn tỷ tham số, dự kiến mở trọng số (open weights) trước ngày 27/07/2026. Kimi K3 đạt điểm Elo 1547 trong đánh giá công việc tri thức dài hạn của Artificial Analysis, vượt qua Claude Opus 4.8 max và GPT-5.5 high, chỉ đứng sau Claude Fable 5. Chi phí cho mỗi tác vụ của K3 là 0,94 USD, sử dụng ít hơn 21% token đầu ra so với phiên bản K2.6 tiền nhiệm.
- **Hợp tác [[NVIDIA]] x [[Hugging Face]]**: Hai bên giới thiệu thư viện mã nguồn mở [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] [[Radar — Hạ tầng Huấn luyện, Suy luận & Mô hình AI Siêu nhỏ|NeMo Automodel]], cho phép huấn luyện và tinh chỉnh phân tán các mô hình khuếch tán (như [[Radar — Công cụ Tiện ích & Chuyển đổi dữ liệu hỗ trợ AI|FLUX]].1-dev, Wan 2.1, HunyuanVideo) trực tiếp từ [[Radar — Bộ nhớ bền vững cho AI|Hugging Face Hub]] mà không cần chuyển đổi checkpoint, [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|tối ưu hóa hiệu năng]] từ một đến hàng trăm GPU.
- **Tăng tốc DMLLM với Seer**: Khung công việc Seer tận dụng phát hiện sự thay đổi độ thưa kích hoạt MLP ở bước khử nhiễu đầu tiên để cắt bỏ các token đệm [EOS] dư thừa. Seer giúp tăng tốc độ xử lý lên tới 31 lần mà không cần huấn luyện lại, đồng thời giữ nguyên hoặc cải thiện độ chính xác trên các tác vụ thị giác phức tạp (như DocVQA).
- **Liên kết LLM với dữ liệu huấn luyện**: Nghiên cứu về Phân phối từ tiếp theo thực nghiệm (ENTD) chứng minh rằng phân phối đầu ra của LLM khớp gần như hoàn hảo với ENTD của dữ liệu huấn luyện đối với phần lớn đầu vào. Sự trùng khớp này tăng lên theo quy mô mô hình và tài nguyên tính toán, mở ra hướng đi mới cho "diễn giải học máy tập trung vào dữ liệu" (data-centric mechanistic [[Radar — Phân tích cơ chế Transformer, bài toán động lực học và chỉnh sửa chuyển động|interpretability]]).
- **Các nghiên cứu kiến trúc và kỹ thuật khác**:
  - *Depth-Recurrent Transformers*: Nghiên cứu chỉ ra trạng thái lặp hội tụ về một điểm cố định theo từng token, cho phép áp dụng quy tắc dừng sớm không cần huấn luyện để giảm 38% độ sâu trung bình mà vẫn giữ nguyên chất lượng.
  - *xHC (Expanded Hyper-Connections)*: Đề xuất mở rộng dòng residual của Transformer lên N=16 nhánh song song (thay vì giới hạn N=4 như trước), giúp cải thiện hiệu năng trên các mô hình MoE 18B và 28B với chi phí tính toán tăng không đáng kể.
  - *Uni-AdaVD*: Khung xóa bỏ khái niệm không mong muốn (concept erasure) trong các mô hình tạo hình ảnh/video (U-Net, DiT, autoregressive) ở thời điểm suy luận mà không cần cập nhật trọng số gốc.
  - *CI-Diff*: Phương pháp tạo khái niệm hiếm (rare concept generation) bằng cách sử dụng suy luận phản thực tế để tách biệt các thuộc tính bất thường khỏi định kiến kiến thức thông thường của mô hình khuếch tán.
  - *KeyFrame-Compass*: Bộ tiêu chuẩn đánh giá đầu tiên dành cho việc tạo video dựa trên khung hình khóa (keyframe-conditioned video generation), chỉ ra sự đánh đổi giữa độ trung thực của khung hình khóa và độ tự nhiên của video được tạo ra.
  - *Muse*: Nghiên cứu họ thuật toán tối ưu hóa kiểu Muon, khám phá hình học biểu diễn của các khối tham số trước khi trực giao hóa.
  - *Cân bằng cá nhân hóa LLM*: Phân tích lý thuyết trò chơi về việc người dùng lựa chọn giữa tinh chỉnh giám sát (SFT) đắt đỏ và học trong ngữ cảnh (ICL) gọn nhẹ dưới áp lực nghẽn tài nguyên hệ thống.
  - *Tuyên bố về AI mã nguồn mở*: CTO Raffi Krikorian nhấn mạnh tầm quan trọng của AI mã nguồn mở thông qua các ví dụ thực tế toàn cầu (phát thanh viên Māori, PwC, Hội Chữ thập đỏ, nông dân Đông Phi, liên minh công Thụy Sĩ) và kêu gọi thúc đẩy tính tương thích và cạnh tranh lành mạnh.

## Nguồn (12)
- [[2026-07-17_radar_Fine-tune_video_and_image_mode|Fine-tune video and image models at scale with NVIDIA NeMo Automodel and 🤗 Diffusers]] · [link](https://huggingface.co/blog/nvidia/scale-diffusers-finetuning-nemo-automodel) · 📅 Fri, 17 Jul 2026 15:57:54 GMT
- [[2026-07-17_radar_The_state_of_open_source_AI|The state of open source AI]] · [link](https://stateofopensource.ai/) · 📅 Fri, 17 Jul 2026 14:31:10 +0000
- [[2026-07-17_radar_Kimi_K3_and_what_we_can_still_|Kimi K3, and what we can still learn from the pelican benchmark]] · [link](https://simonwillison.net/2026/Jul/16/kimi-k3/) · 📅 Fri, 17 Jul 2026 14:21:51 +0000
- [[2026-07-17_radar_Per-Token_Fixed-Point_Converge|Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers]] · [link](https://arxiv.org/abs/2607.14427) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_xHC_Expanded_Hyper-Connections|xHC: Expanded Hyper-Connections]] · [link](https://arxiv.org/abs/2607.14530) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Uni-AdaVD_Universal_Concept_Er|Uni-AdaVD: Universal Concept Erasure for Visual Generation via Orthogonal Value Decomposition]] · [link](https://arxiv.org/abs/2607.14521) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Rare_Concept_Generation_via_Co|Rare Concept Generation via Counterfactual Inference in Diffusion Models]] · [link](https://arxiv.org/abs/2607.14765) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Seeing_the_End_at_Step_Zero_Ac|Seeing the End at Step Zero: Accelerating Diffusion MLLMs via MLP Sparsity-Aware Truncation]] · [link](https://arxiv.org/abs/2607.14557) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_KeyFrame-Compass_Towards_Compr|KeyFrame-Compass: Towards Comprehensive Evaluation of Keyframe-Conditioned Video Generation]] · [link](https://arxiv.org/abs/2607.14202) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Muse_Representation_Geometry_o|Muse: Representation Geometry of Muon Beyond Normalized Momentum]] · [link](https://arxiv.org/abs/2607.14536) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Supervised_Fine-Tuning_vs_In-C|Supervised Fine-Tuning vs. In-Context Learning: An Equilibrium Analysis of LLM Personalization under Congestion]] · [link](https://arxiv.org/abs/2607.14371) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Tracing_LLM_Behavior_to_the_Tr|Tracing LLM Behavior to the Training Data with Empirical Next-Token Distributions]] · [link](https://arxiv.org/abs/2607.14306) · 📅 Fri, 17 Jul 2026 00:00:00 -0400