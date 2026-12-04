---
aliases:
- NexForge
- CoEvoT
- AGOPS
- Hierarchical Global Attention
- Introspection Fine-Tuning
- LongStraw
- GRPO
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-19'
---

# Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-07-19

## Điểm chính

- Khung [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|NexForge]] giúp tự động tổng hợp dữ liệu huấn luyện tác nhân (agent) chất lượng cao theo phương pháp "yêu cầu trước" (requirement-first).
- LongStraw cho phép huấn luyện [[Học tăng cường]] (RL) với ngữ cảnh siêu dài (hơn 2 triệu token) bằng thuật toán GRPO dưới ngân sách GPU cố định.
- Hierarchical Global Attention ([[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI|HGA]]) kết hợp lan truyền ngược phân đoạn giúp tinh chỉnh ngữ cảnh dài (lên tới 16k token) trên GPU VRAM thấp (16GB).
- Phương pháp Introspection Fine-Tuning (IFT) giúp các LLM nhỏ (như 1B, 2B) tự phát hiện và báo cáo về các nhiễu loạn trong kích hoạt nội bộ của chính chúng.
- CoEvoT cải thiện suy luận Graph-LLM bằng cách kết hợp viết lại token văn bản-đồ thị và hướng dẫn suy luận đồ thị-văn bản trong vòng lặp kín.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM (chi tiết)|Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM — chi tiết]]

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
- [[Radar — Các nghiên cứu tối ưu hóa, nén và kiến trúc kỹ thuật của mô hình ngôn ngữ lớn (L]]
- [[Radar — Nghiên cứu Mô hình Ngôn ngữ lớn (LLM) & Thị giác Máy tính (VLM)]]
- [[Radar — Tối ưu hóa Hệ thống và Học tăng cường (Reinforcement Learning)]]