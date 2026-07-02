---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-02
status: draft
source_count: 8
---

# Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI]] · 8 nguồn · 🗓 2026-07-02

## Tổng hợp đầy đủ

- Các nghiên cứu mới tập trung vào việc tối ưu hóa hiệu năng tính toán, bảo vệ tri thức cũ và nâng cao năng lực suy luận của các mô hình ngôn ngữ lớn:
  - **Xử lý ngữ cảnh dài:** **HGA (Hierarchical Global Attention)** là giải pháp thay thế trực tiếp cho cơ chế chú ý nhân quả dày đặc (dense causal attention) trong các mô hình Transformer ngữ cảnh dài đã tiền huấn luyện. HGA thực hiện định tuyến hai cấp độ: truy xuất các phân đoạn liên quan bằng các bản tóm tắt nhận biết RoPE, sau đó chỉ chuyển tập hợp làm việc nhỏ đã định tuyến vào bộ nhớ GPU, trong khi toàn bộ lịch sử K/V được lưu trữ trên RAM máy chủ hoặc ổ NVMe. Thử nghiệm thực tế cho thấy mô hình Qwen3-30B-A3B-Instruct chạy mượt mà ở ngữ cảnh 64K trên một card đồ họa RTX 5090 (32GB) duy nhất.
  - **Bảo vệ năng lực khi tinh chỉnh:** Phương pháp **FORA (Function-space Orthogonal Residual Adaptation)** giải quyết hiện tượng suy giảm năng lực cũ khi tinh chỉnh LLM cho tác vụ mới. Thay vì dựa vào khoảng cách tham số vật lý, FORA ước tính các hướng chính của hiệp biến kích hoạt đầu vào để tạo ra bộ chiếu không gian chức năng, đảm bảo nhánh cập nhật dung lượng cao không can thiệp vào các hướng chức năng quan trọng của năng lực cần bảo tồn. Trong khi đó, nghiên cứu về **Process Sidecars** đề xuất một họ chỉnh sửa hai hệ số giúp thu hồi/xóa bỏ các ký ức cụ thể đã học sau giai đoạn huấn luyện an toàn mà không làm ảnh hưởng đến các cập nhật an toàn khác của mô hình.
  - **Tối ưu hóa thuật toán:** **Gradient Smoothing** giới thiệu một mô hình tối ưu hóa mới bằng cách biến đổi tập hợp các cập nhật khối dọc theo chiều sâu của mạng nơ-ron thông qua một toán tử làm mịn cửa sổ cục bộ (Window Smoothing), giúp cải thiện hiệu suất tối ưu hóa mà không làm thay đổi kiến trúc mô hình. Khung **Mixture-of-Control (MoC)** cải tiến phương pháp tinh chỉnh dựa trên trạng thái bằng cách coi các trạng thái điều khiển theo khối như các chuyên gia trong quy trình Mixture-of-Experts thưa, cho phép giao tiếp xuyên khối hiệu quả với chi phí tính toán thấp. Ngoài ra, thuật toán **GoodQ** giải quyết bài toán lượng tử hóa không cần dữ liệu gốc (Zero-Shot Quantization) cho các mô hình phát hiện vật thể bằng cách sử dụng các mô hình tạo ảnh thương mại để tự tổng hợp tập dữ liệu huấn luyện chất lượng cao.
  - **Chưng cất tri thức suy luận:** Một nghiên cứu thực nghiệm đã thực hiện chưng cất tri thức từ mô hình lý luận lớn **DeepSeek-R1** sang mô hình nhỏ **Qwen2.5-7B** sử dụng tập dữ liệu cuộc thi toán John O'Bryan (2011-2025). Bằng cách tinh chỉnh LoRA trên phần cứng Apple Silicon (khung MLX) giới hạn ở 200 iteration để tránh quá khớp, mô hình học sinh đạt độ chính xác trung bình 69,43% (tăng 4,76% so với mô hình gốc) và tổng quát hóa đạt 73,1% trên benchmark MATH-500. Nghiên cứu cũng chỉ ra độ chính xác giảm mạnh khi độ dài phản hồi CoT bị rút ngắn. Để giải quyết bài toán học liên tục, hệ thống **ISM (Intelligent Schema Memory)** duy trì một ngân hàng lược đồ chiến thuật tự tinh chỉnh kết hợp công cụ ký hiệu để kiểm tra các bước trung gian, giúp LLM bị đóng băng vượt trội hơn các phương pháp phản hồi truyền thống trên MATH-Hard và OlympiadBench.

## Nguồn (8)
- [[2026-07-02_radar_Revocable_Learned_State_via_Pr|Revocable Learned State via Process Sidecars]] · [link](https://arxiv.org/abs/2606.30788) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Hierarchical_Global_Attention_|Hierarchical Global Attention (HGA)]] · [link](https://arxiv.org/abs/2606.30709) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Fora_From_Weight-Space_to_Func|Fora: From Weight-Space to Function-Space Protection in Capability-Preserving Fine-Tuning]] · [link](https://arxiv.org/abs/2606.31092) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Gradient_Smoothing_Coupling_La|Gradient Smoothing: Coupling Layer-wise Updates for Improved Optimization]] · [link](https://arxiv.org/abs/2606.30813) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Zero-Shot_Quantization_for_Obj|Zero-Shot Quantization for Object Detectors using Off-the-Shelf Generative Models]] · [link](https://arxiv.org/abs/2606.31456) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Knowledge_Distillation_from_La|Knowledge Distillation from Large Reasoning Models to Compact Student Models: A Case Study on the John O Bryan Mathematics Competition]] · [link](https://arxiv.org/abs/2606.31048) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Mixture-of-Control_State-Aware|Mixture-of-Control: State-Aware Fine-Tuning for Transformer-based Models]] · [link](https://arxiv.org/abs/2606.31397) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_ISMSelf-Improving_Strategy_Mem|ISM:Self-Improving Strategy Memory for Continual Mathematical Reasoning]] · [link](https://arxiv.org/abs/2606.31191) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
