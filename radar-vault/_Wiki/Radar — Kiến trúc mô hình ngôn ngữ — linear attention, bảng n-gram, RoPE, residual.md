---
type: note
aliases:
- linear attention
- Gated DeltaNet
- n-gram embedding
- RoPE
- DeepCrossAttention
- Born attention
- MoE không định tuyến
- biểu diễn đa phương thức
source_count: 13
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual

> 🔬 Nghiên cứu · 13 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Google DeepCrossAttention kết hợp đầu ra các lớp trước, chất lượng tương đương mà nhanh hơn tới 3 lần [[2026-11-28_radar_Googles_DeepCrossAttention_ach|nguồn]].
- [[Radar — Nén mô hình — lượng tử hoá linh hoạt, tỉa expert và embedding|Linear attention]] và bộ nhớ có giới hạn: ổn định [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|Gated DeltaNet-2]] [[2026-11-28_radar_Stable_Gated_DeltaNet-2_Unders|nguồn]]; sliding-window bên trong Gated Delta Network [[2026-11-27_radar_One_Token_Many_Lessons_Sliding|nguồn]]; State Space Attention học giữ tập KV giới hạn [[2026-11-27_radar_State_Space_Attention_Learning|nguồn]].
- Bảng n-gram thay một phần backbone: Chorus đo bảng thay được bao nhiêu tham số [[2026-11-28_radar_Bigger_Model_or_Bigger_Table_H|nguồn]] [[2026-11-21_radar_Chorus_Shared_N-gram_Embedding|nguồn]].
- Ngữ cảnh dài: RoPE tuần hoàn để ngoại suy độ dài [[2026-11-21_radar_Periodic_and_Harmonic_Periodic|nguồn]].
- Đánh giá kiến trúc: 64 lần pretrain từ đầu (~100k USD mỗi lần 8B) để xem benchmark có thấy khác biệt kiến trúc (Physics of LM 4.2) [[2026-11-21_radar_Physics_of_Language_Models_Par|nguồn]]; Tasklets — 'unit test' cho lớp trộn chuỗi [[2026-11-24_radar_Tasklets_A_Unit-Test_Benchmark|nguồn]]; liên phân số cho feed-forward [[2026-11-24_radar_Non-Expanding_Gated_Continued_|nguồn]].
- Attention theo quy tắc Born là nhân hữu hạn chính xác, cho attention dưới bậc hai [[2026-12-03_radar_Born_Attention_is_Linear_Exact|nguồn]]; MoE chuyên môn hoá trước, cạnh tranh không cần bộ định tuyến [[2026-12-03_radar_Specialization_Before_Routing_|nguồn]].
- Đưa ngôn ngữ thành trung tâm của học biểu diễn đa phương thức để bộ mã hoá không bị trói vào một LLM [[2026-12-03_radar_Language_as_a_First-Class_Citi|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual (chi tiết)|Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual — chi tiết]]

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
- [[Radar — Mô hình ngôn ngữ khuếch tán liên tục vượt trội hơn GPT trong nhiệm vụ thông minh]]
- [[Radar — Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ]]