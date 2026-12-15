---
type: note
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-15'
---

# Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual]] · 13 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một tin và 9 bài arXiv về kiến trúc mô hình ngôn ngữ.

- Stable [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|Gated DeltaNet]]-2: hiểu và giảm bất ổn của trạng thái hồi quy trong linear attention (GDN-2 hay hỏng khi huấn luyện). [[2026-11-28_radar_Stable_Gated_DeltaNet-2_Unders|nguồn]]
- 'Mô hình lớn hơn hay bảng lớn hơn?': module N-gram Chorus (bảng băm bigram/trigram) thay được bao nhiêu backbone — thử với mô hình 16M–349M tham số trên 1,34 tỷ token tiếng Ba Lan in trước 1918. [[2026-11-28_radar_Bigger_Model_or_Bigger_Table_H|nguồn]]
- State Space Attention: học giữ một tập KV có giới hạn tuỳ ngữ cảnh, thay cho KV cache tăng tuyến tính theo độ dài. [[2026-11-27_radar_State_Space_Attention_Learning|nguồn]]
- Đặt sliding-window attention bên trong Gated Delta Network (linear attention nhìn như hồi quy trực tuyến), để một token mang nhiều 'bài học'. [[2026-11-27_radar_One_Token_Many_Lessons_Sliding|nguồn]]
- Tasklets: benchmark kiểu 'unit test' cho lớp trộn chuỗi của các kiến trúc mô hình ngôn ngữ (nhớ lại, thao tác chuỗi, theo dõi trạng thái). [[2026-11-24_radar_Tasklets_A_Unit-Test_Benchmark|nguồn]]
- Kiến trúc liên phân số có cổng không giãn cho lớp feed-forward của mô hình ngôn ngữ (tiếp nối CoFrGeNets tiết kiệm tham số). [[2026-11-24_radar_Non-Expanding_Gated_Continued_|nguồn]]
- 'Physics of Language Models' phần 4.2 — Canon layers ở quy mô lớn: 64 lần pretrain từ đầu (Transformer và ba họ mô hình tuyến tính, 1,3–8B, 1–2T token Nemotron-CC, ~100k USD mỗi lần 8B) để xem benchmark chuẩn có thấy khác biệt kiến trúc quan trọng không. [[2026-11-21_radar_Physics_of_Language_Models_Par|nguồn]]
- [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|RoPE]] tuần hoàn và tuần hoàn điều hoà để ngoại suy độ dài — với [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|RoPE]] thường, ngữ cảnh dài khiến mô hình gặp góc quay chưa từng thấy khi huấn luyện. [[2026-11-21_radar_Periodic_and_Harmonic_Periodic|nguồn]]
- Chorus: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] N-gram dùng chung với thích ứng theo lớp — bảng n-gram tăng dung lượng mô hình với chi phí tính toán thấp. [[2026-11-21_radar_Chorus_Shared_N-gram_Embedding|nguồn]]
- Google Research [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|DeepCrossAttention]] (DCA): kết hợp đầu ra các lớp trước bằng trọng số học được và cross-attention theo chiều sâu, chống loãng thông tin ở residual; chất lượng tương đương, nhanh hơn tới 3 lần. [[2026-11-28_radar_Googles_DeepCrossAttention_ach|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về kiến trúc attention, MoE và bộ mã hoá đa phương thức.

- Attention theo quy tắc Born (xác suất đo lượng tử) là nhân hữu hạn chính xác, cho attention dưới bậc hai và suy luận với trạng thái cố định [[2026-12-03_radar_Born_Attention_is_Linear_Exact|nguồn]]
- MoE 'chuyên môn hoá trước định tuyến': cho các chuyên gia cạnh tranh không cần bộ định tuyến để đạt hiệu năng cao [[2026-12-03_radar_Specialization_Before_Routing_|nguồn]]
- Đưa ngôn ngữ thành trung tâm của học [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|biểu diễn đa phương thức]] để bộ mã hoá cảm nhận không bị trói vào một LLM cụ thể [[2026-12-03_radar_Language_as_a_First-Class_Citi|nguồn]]

## Nguồn (13)
- [[2026-12-03_radar_Born_Attention_is_Linear_Exact|Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement]] · [link](https://arxiv.org/abs/2612.02459) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Specialization_Before_Routing_|Specialization Before Routing: Router-Free Competition Unlocks High Hindsight Performance in Mixture-of-Experts]] · [link](https://arxiv.org/abs/2612.03136) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Language_as_a_First-Class_Citi|Language as a First-Class Citizen in Multimodal Representation Learning]] · [link](https://arxiv.org/abs/2612.02712) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Stable_Gated_DeltaNet-2_Unders|Stable Gated DeltaNet-2: Understanding and Mitigating Recurrent State Instability]] · [link](https://arxiv.org/abs/2611.34051) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Bigger_Model_or_Bigger_Table_H|Bigger Model or Bigger Table? How Much Backbone a Chorus N-gram Module Replaces]] · [link](https://arxiv.org/abs/2611.34725) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_State_Space_Attention_Learning|State Space Attention: Learning Context-Dependent Memory Retention]] · [link](https://arxiv.org/abs/2611.33625) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_One_Token_Many_Lessons_Sliding|One Token, Many Lessons: Sliding-Window Attention within Gated Delta Networks]] · [link](https://arxiv.org/abs/2611.33257) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Tasklets_A_Unit-Test_Benchmark|Tasklets: A Unit-Test Benchmark for Language Model Architectures]] · [link](https://arxiv.org/abs/2611.27607) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Non-Expanding_Gated_Continued_|Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models]] · [link](https://arxiv.org/abs/2611.26835) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Physics_of_Language_Models_Par|Physics of Language Models: Part 4.2, Canon Layers at Scale where Synthetic Pretraining Resonates in Reality]] · [link](https://arxiv.org/abs/2611.24963) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Periodic_and_Harmonic_Periodic|Periodic and Harmonic Periodic RoPE for Length Extrapolation in LLMs]] · [link](https://arxiv.org/abs/2605.27980) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Chorus_Shared_N-gram_Embedding|Chorus: Shared N-gram Embeddings with Layer-wise Adaptation]] · [link](https://arxiv.org/abs/2611.23386) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Googles_DeepCrossAttention_ach|Google's DeepCrossAttention achieves comparable model quality up to 3x faster]] · [link](https://research.google/blog/supercharging-transformer-residual-connections/) · 📅 Fri, 27 Nov 2026 23:06:29 +0000

## Liên quan
- [[Radar — Khả năng học cấu trúc điền ô trống của mô hình ngôn ngữ]]