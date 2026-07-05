---
source_count: 22
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-05'
---

# Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI]] · 22 nguồn · 🗓 2026-07-04

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, tích hợp đầy đủ thông tin mới vào bản cũ theo đúng các nguyên tắc yêu cầu:

# BẢN CẬP NHẬT MỚI NHẤT

- Các nghiên cứu mới tập trung vào việc tối ưu hóa hiệu năng tính toán, bảo vệ tri thức cũ và nâng cao năng lực suy luận của các mô hình ngôn ngữ lớn:
  - **Xử lý ngữ cảnh dài:** **HGA (Hierarchical Global Attention)** là giải pháp thay thế trực tiếp cho cơ chế chú ý nhân quả dày đặc (dense causal attention) trong các mô hình Transformer ngữ cảnh dài đã tiền huấn luyện. HGA thực hiện định tuyến hai cấp độ: truy xuất các phân đoạn liên quan bằng các bản tóm tắt nhận biết RoPE, sau đó chỉ chuyển tập hợp làm việc nhỏ đã định tuyến vào bộ nhớ GPU, trong khi toàn bộ lịch sử K/V được lưu trữ trên RAM máy chủ hoặc ổ NVMe. Thử nghiệm thực tế cho thấy mô hình Qwen3-30B-A3B-Instruct chạy mượt mà ở ngữ cảnh 64K trên một card đồ họa RTX 5090 (32GB) duy nhất.
  - **Bảo vệ năng lực khi tinh chỉnh:** Phương pháp **FORA (Function-space Orthogonal Residual Adaptation)** giải quyết hiện tượng suy giảm năng lực cũ khi tinh chỉnh LLM cho tác vụ mới. Thay vì dựa vào khoảng cách tham số vật lý, FORA ước tính các hướng chính của hiệp biến kích hoạt đầu vào để tạo ra bộ chiếu không gian chức năng, đảm bảo nhánh cập nhật dung lượng cao không can thiệp vào các hướng chức năng quan trọng của năng lực cần bảo tồn. Trong khi đó, nghiên cứu về **Process Sidecars** đề xuất một họ chỉnh sửa hai hệ số giúp thu hồi/xóa bỏ các ký ức cụ thể đã học sau giai đoạn huấn luyện an sau khi huấn luyện an toàn mà không làm ảnh hưởng đến các cập nhật an toàn khác của mô hình.
  - **Tối ưu hóa thuật toán:** **Gradient Smoothing** giới thiệu một mô hình tối ưu hóa mới bằng cách biến đổi tập hợp các cập nhật khối dọc theo chiều sâu của mạng nơ-ron thông qua một toán tử làm mịn cửa sổ cục bộ (Window Smoothing), giúp cải thiện hiệu suất tối ưu hóa mà không làm thay đổi kiến trúc mô hình. Khung **Mixture-of-Control (MoC)** cải tiến phương pháp tinh chỉnh dựa trên trạng thái bằng cách coi các trạng thái điều khiển theo khối như các chuyên gia trong quy trình Mixture-of-Experts thưa, cho phép giao tiếp xuyên khối hiệu quả với chi phí tính toán thấp. Ngoài ra, thuật toán **GoodQ** giải quyết bài toán lượng tử hóa không cần dữ liệu gốc (Zero-Shot Quantization) cho các mô hình phát hiện vật thể bằng cách sử dụng các mô hình tạo ảnh thương mại để tự tổng hợp tập dữ liệu huấn luyện chất lượng cao.
  - **Chưng cất tri thức suy luận:** Một nghiên cứu thực nghiệm đã thực hiện chưng cất tri thức từ mô hình lý luận lớn **DeepSeek-R1** sang mô hình nhỏ **Qwen2.5-7B** sử dụng tập dữ liệu cuộc thi toán John O'Bryan (2011-2025). Bằng cách tinh chỉnh LoRA trên phần cứng Apple Silicon (khung MLX) giới hạn ở 200 iteration để tránh quá khớp, mô hình học sinh đạt độ chính xác trung bình 69,43% (tăng 4,76% so với mô hình gốc) và tổng quát hóa đạt 73,1% trên benchmark MATH-500. Nghiên cứu cũng chỉ ra độ chính xác giảm mạnh khi độ dài phản hồi CoT bị rút ngắn. Để giải quyết bài toán học liên tục, hệ thống **ISM (Intelligent Schema Memory)** duy trì một ngân hàng lược đồ chiến thuật tự tinh chỉnh kết hợp công cụ ký hiệu để kiểm tra các bước trung gian, giúp LLM bị đóng băng vượt trội hơn các phương pháp phản hồi truyền thống trên MATH-Hard và OlympiadBench.
  - **Tự chạy LLM và tối ưu hóa phần cứng:** Hướng dẫn từ nhà phát triển **jamesob** chia sẻ cách tự xây dựng hệ thống chạy LLM SOTA cục bộ để tránh phụ thuộc vào các nhà cung cấp lớn. Với ngân sách $5.6k cho CPU EPYC thế hệ trước và RAM DDR4 cũ từ eBay, kết hợp với 4 card đồ họa RTX PRO 6000 (384GB VRAM) và switch PCIe tùy chỉnh, người dùng có thể chạy các mô hình cực mạnh với khả năng giao tiếp peer-to-peer giữa các GPU.
  - **Kiến trúc SLM mới - Wiola:** **Wiola** là một kiến trúc SLM nguyên bản được xây dựng từ các nguyên lý cơ bản, phát hành với 4 kích thước (120M, 360M, 700M, 1.5B tham số). Wiola giới thiệu 5 thành phần độc lập: 
    - Spiral Rotary Positional Encoding (SRPE) mã hóa vị trí trên đường xoắn ốc 3D.
    - Gated Cross-Layer Attention (GCLA) nén thông tin các lớp trước.
    - Adaptive Token Merging (ATM) giảm độ phức tạp chú ý.
    - Dual Stream Feed-Forward (DSFF) thay thế MLP truyền thống.
    - WiolaRMSNorm ngăn chặn sụp đổ biểu diễn.
  - **Độ bền vững và phục hồi trong huấn luyện:**
    - **DeadPool** giải quyết bài toán lỗi phần cứng khi huấn luyện LLM quy mô lớn (hàng chục nghìn GPU). Thay vì dừng toàn bộ tiến trình để khôi phục từ ổ cứng, DeadPool sử dụng cơ chế checkpoint trong bộ nhớ (in-memory checkpointing) chạy song song với tính toán và giao thức tái cấu trúc bộ truyền thông để thay thế nóng (hot-swap) các node bị lỗi vĩnh viễn bằng node dự phòng mà không làm gián đoạn công việc.
    - **WARP** giới thiệu khả năng khôi phục tỷ lệ dữ liệu huấn luyện (domain mixture weights) trực tiếp từ trọng số của mô hình đã fine-tune bằng cách nội suy không gian trọng số để tạo ra các checkpoint giả định.
  - **Học tăng cường (RL) và Hậu huấn luyện (Post-Training):**
    - **FADE** phân tích các hàm lợi thế (advantage functions) trong RL sau huấn luyện của LLM, tự động điều phối trọng số gradient dựa trên động lực huấn luyện, giúp đạt hiệu suất tối ưu sớm hơn đáng kể so với các phương pháp tĩnh.
    - Nghiên cứu về **SDPO (Self-Distillation Policy Optimization)** cảnh báo rằng việc tự chưng cất on-policy quá dày đặc (dense) có thể gây ra hiện tượng quên kiến thức cũ nghiêm trọng hơn và dễ bị sụp đổ mô hình do khuếch đại các lỗi định dạng (formatting artifacts) trong vòng lặp phản hồi giữa giáo viên và học sinh.
    - **C3RL** đề xuất thuật toán RL hiệu chỉnh độ tự tin của LLM, kết hợp với chiến lược **CAS** để phân bổ tài nguyên tính toán linh hoạt tại thời điểm suy luận dựa trên mức độ tự tin của câu trả lời.
    - **SOLiD** chứng minh xu hướng mở rộng quy mô thuận lợi trong việc phát hiện hành vi lừa dối của LLM khi tăng kích thước mô hình từ 1B lên 405B tham số.
    - **Epistemic Goggles** can thiệp vào gradient huấn luyện (thay vì dữ liệu) để áp đặt khung nhận thức (ví dụ: gắn nhãn tài liệu là hư cấu), giải quyết hiện tượng "Negation Neglect" (bỏ qua phủ định) với tỷ lệ thành công tăng từ 9% lên 91%.

## Nguồn (22)
- [[2026-07-04_radar_Jamesobs_guide_to_running_SOTA|Jamesob's guide to running SOTA LLMs locally]] · [link](https://github.com/jamesob/local-llm) · 📅 Fri, 03 Jul 2026 15:03:43 +0000
- [[2026-07-04_radar_Procedural_Memory_Distillation|Procedural Memory Distillation: Online Reflection for Self-Improving Language Models]] · [link](https://arxiv.org/abs/2607.01480) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_with_Confidence_Calibr|Scaling with Confidence: Calibrating Confidence of LLMs for Adaptive Test Time Scaling]] · [link](https://arxiv.org/abs/2607.01612) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Black-Box_Inference_of_LLM_Arc|Black-Box Inference of LLM Architectural Properties with Restrictive API Access]] · [link](https://arxiv.org/abs/2607.01313) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_WARP_Weight-Space_Analysis_for|WARP: Weight-Space Analysis for Recovering Training Data Portfolios]] · [link](https://arxiv.org/abs/2607.01686) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_DeadPool_Resilient_LLM_Trainin|DeadPool: Resilient LLM Training with Hot-Swapping via Zero-Overhead Checkpoint]] · [link](https://arxiv.org/abs/2607.01646) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_How_to_Allocate_Your_Tokens_Sc|How to Allocate Your Tokens? Scaling Laws with Training Steps and Batch Size]] · [link](https://arxiv.org/abs/2607.01487) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Scaling_Trends_for_Lie_Detecto|Scaling Trends for Lie Detector Oversight in Preference Learning]] · [link](https://arxiv.org/abs/2607.01567) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Wiola_Architecture_for_Eff|The Wiola Architecture for Efficient Small Language Models]] · [link](https://arxiv.org/abs/2607.01394) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Epistemic_Goggles_A_Pretrained|Epistemic Goggles: A Pretrained Module that Induces an Epistemic Frame via Gradient Editing]] · [link](https://arxiv.org/abs/2607.01690) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Rethinking_Complexity_Metrics_|Rethinking Complexity Metrics for LLM-Integrated Applications: Beyond Source Code]] · [link](https://arxiv.org/abs/2607.01903) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Revisiting_Chain-of-Thought_Re|Revisiting Chain-of-Thought Reasoning under Limited Supervision: Semi-supervised Chain-of-Thought Learning]] · [link](https://arxiv.org/abs/2607.01511) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Dont_Let_Gains_FADE_Breaking_D|Don't Let Gains FADE: Breaking Down Policy Gradient Weights in RL]] · [link](https://arxiv.org/abs/2607.01490) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Denser_neq_Better_Limits_of_On|Denser $\neq$ Better: Limits of On-Policy Self-Distillation for Continual Post-Training]] · [link](https://arxiv.org/abs/2607.01763) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Revocable_Learned_State_via_Pr|Revocable Learned State via Process Sidecars]] · [link](https://arxiv.org/abs/2606.30788) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Hierarchical_Global_Attention_|Hierarchical Global Attention (HGA)]] · [link](https://arxiv.org/abs/2606.30709) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Fora_From_Weight-Space_to_Func|Fora: From Weight-Space to Function-Space Protection in Capability-Preserving Fine-Tuning]] · [link](https://arxiv.org/abs/2606.31092) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Gradient_Smoothing_Coupling_La|Gradient Smoothing: Coupling Layer-wise Updates for Improved Optimization]] · [link](https://arxiv.org/abs/2606.30813) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Zero-Shot_Quantization_for_Obj|Zero-Shot Quantization for Object Detectors using Off-the-Shelf Generative Models]] · [link](https://arxiv.org/abs/2606.31456) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Knowledge_Distillation_from_La|Knowledge Distillation from Large Reasoning Models to Compact Student Models: A Case Study on the John O Bryan Mathematics Competition]] · [link](https://arxiv.org/abs/2606.31048) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Mixture-of-Control_State-Aware|Mixture-of-Control: State-Aware Fine-Tuning for Transformer-based Models]] · [link](https://arxiv.org/abs/2606.31397) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ISMSelf-Improving_Strategy_Mem|ISM:Self-Improving Strategy Memory for Continual Mathematical Reasoning]] · [link](https://arxiv.org/abs/2606.31191) · 📅 Wed, 01 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình]]
- [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn]]