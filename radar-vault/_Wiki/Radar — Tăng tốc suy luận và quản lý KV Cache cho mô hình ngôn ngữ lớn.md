---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- KV Cache
- Speculative Decoding
- Reprise
- TideCache
- SinkLoop
- ReTree
- Ocyroe
updated: '2026-12-23'
status: draft
source_count: 5
---

# Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Reprise khôi phục KV Cache của công cụ (Tool Cache) từ ngữ cảnh bị thay đổi bằng kỹ thuật nắn hướng dòng chiếu (projection steering), giúp tái sử dụng nhanh hơn 1,46 lần.
- TideCache là kiến trúc KV Cache đầu tiên hỗ trợ chèn/xóa token động trên Diffusion Language Model mà không cần huấn luyện lại, giảm tới 8,5 lần FLOPs.
- SinkLoop cắt giảm 63-68% FLOPs prefill và bộ nhớ KV trong các mô hình lặp độ sâu (recurrent-depth LM) bằng cách ghim cố định vị trí attention sink và nâng cấp độ sâu linh hoạt.
- ReTree và Ocyroe tối ưu hóa Speculative Decoding theo nhánh cây, đạt tốc độ suy luận nhanh hơn đến 4,19 lần trên các tác vụ suy luận dài.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn (chi tiết)|Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn — chi tiết]]

## Nguồn (5)
- [[2026-12-18_radar_Recovering_Tool_Caches_from_Mu|Recovering Tool Caches from Mutable Contexts via Projection Steering]] · [link](https://arxiv.org/abs/2612.25827) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_TideCache_Training-free_KV_Cac|TideCache: Training-free KV Caching for Insertion-Deletion Editing in Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.26137) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SinkLoop_Aligned_Shallow-Prefi|SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language ModelsZuowei Zhang, Xiaotian Li, Siyuan Li, Te Sun, Shipeng Luo, Chenghao Sun, Hanbo Song]] · [link](https://arxiv.org/abs/2612.26528) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_ReTree_Reusing_Target-Scored_B|ReTree: Reusing Target-Scored Branches for Training-Free Speculative Decoding to Accelerate LLM Inference]] · [link](https://arxiv.org/abs/2612.26034) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Ocyroe_Learning_and_Verifying_|Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding]] · [link](https://arxiv.org/abs/2612.26162) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM]]
- [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn (chi tiết)]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn]]