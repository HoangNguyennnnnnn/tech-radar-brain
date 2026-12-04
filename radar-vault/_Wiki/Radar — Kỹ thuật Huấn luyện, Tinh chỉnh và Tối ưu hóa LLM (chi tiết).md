---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-19'
---

# Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM]] · 8 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **[[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|NexForge]] và dữ liệu huấn luyện tác nhân**: Khác với các phương pháp truyền thống bị giới hạn bởi công cụ có sẵn (substrate-first), NexForge biên dịch các yêu cầu năng lực tự do thành dữ liệu huấn luyện có thể thực thi. Phương pháp này giúp nâng cao hiệu suất của Qwen3.5-35B-A3B Base trên Terminal-Bench 2.0 từ 22.5% lên 52.0%, và dòng mô hình Nex-N2 đạt tới 75.3%.
- **Tối ưu hóa tài nguyên cho ngữ cảnh dài**:
  - *[[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|LongStraw]]*: Giải quyết khoảng cách giữa chiều dài ngữ cảnh suy luận và huấn luyện RL sau khi huấn luyện ([[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]]). Bằng cách đánh giá prompt không dùng autograd và phát lại từng nhánh phản hồi ngắn, [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|LongStraw]] chạy thành công [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] ở mức 2.1 triệu vị trí trên 8 GPU H20 cho [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].6-27B và GLM-5.2.
  - *[[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI|HGA]]*: Giúp vượt qua giới hạn bộ nhớ [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] của cơ chế attention dày đặc. Trên GPU Quadro RTX 5000 16GB, HGA giúp Qwen3-8B đạt chiều dài huấn luyện 16,384 token (so với mức tối đa 2,048 token của phương pháp thông thường) và có thể suy luận tới 131,072 token.
- **Khả năng tự nhận thức của mô hình nhỏ (IFT)**: Nghiên cứu chứng minh các mô hình nhỏ (từ 2B trở lên) có thể tự phát hiện các vector khái niệm được tiêm vào residual stream của chúng. Phương pháp IFT (huấn luyện trên các ví dụ định vị câu được xây dựng từ chính các lượt truyền thẳng bị nhiễu loạn của mô hình) giúp tăng độ chính xác định vị câu của Llama-1B từ 9.6% lên 60.6%.
- **Các [[Radar — Kỹ thuật Tối ưu hóa, Huấn luyện và Tinh chỉnh Mô hình AI|kỹ thuật tối ưu hóa]] khác**:
  - *Perception-RFT*: Áp dụng [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] cho tác vụ hỏi đáp tài liệu đa phương thức, bỏ qua các token suy luận trung gian để căn chỉnh trực tiếp tính năng hình ảnh với đầu ra cấu trúc, giảm hơn 60% token suy luận.
  - *[[Radar — AI trong Khoa học, Y tế và Đời sống|DynaBase]]*: Rút gọn mô hình DynaMix thành dạng tối giản chỉ có 2 tham số để tái tạo hệ động lực zero-shot, đạt hiệu suất cạnh tranh với các mô hình nền tảng lớn nhưng tải tham số cực nhỏ.
  - *CoEvoT*: Cập nhật trạng thái minh chứng token đồ thị thông qua một mạng điều kiện nhẹ dựa trên suy nghĩ văn bản trung gian, giúp cải thiện suy luận trên các đồ thị có sự dịch chuyển phân phối.
  - *AGOPS*: Tự động phát triển các hướng dẫn prompt cụ thể cho từng tác vụ bằng cách khai thác thông tin ẩn trong các câu trả lời tham chiếu.

---

## Nguồn (8)
- [[2026-07-18_radar_Stop_Thinking_Start_Looking_Ef|Stop Thinking, Start Looking: Efficient Post-Training for Multimodal Document Question Answering via Reasoning-Free Alignment]] · [link](https://arxiv.org/abs/2607.14682) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_A_Minimal_Interpretable_Archit|A Minimal Interpretable Architecture for Zero-Shot Reconstruction of Dynamical Systems]] · [link](https://arxiv.org/abs/2607.14937) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_NexForge_Scaling_Executable_Ag|NexForge: Scaling Executable Agent Tasks via Requirement-First Synthesis]] · [link](https://arxiv.org/abs/2607.14186) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_CoEvoT_Co-Evolving_Chain-of-Th|CoEvoT: Co-Evolving Chain-of-Thought Prompting for Graph-LLM Reasoning]] · [link](https://arxiv.org/abs/2607.14114) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Automatically_Evolving_Prompt_|Automatically Evolving Prompt Guidelines for Task-Specific Optimization]] · [link](https://arxiv.org/abs/2607.14105) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Long-Context_Fine-Tuning_with_|Long-Context Fine-Tuning with Limited VRAM]] · [link](https://arxiv.org/abs/2607.15105) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Introspection_Fine-Tuning_IFT_|Introspection Fine-Tuning (IFT): Training Small LLMs to Introspect]] · [link](https://arxiv.org/abs/2607.14111) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_LongStraw_Long-Context_RL_Beyo|LongStraw: Long-Context RL Beyond 2M Tokens under a Fixed GPU Budget]] · [link](https://arxiv.org/abs/2607.14952) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM]]