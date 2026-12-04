---
aliases:
- AI cục bộ
- llama.cpp
- lượng tử hoá
- Inkling 2 Mini
- AMD
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: 2026-12-03
---

# Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD

> 📈 Xu hướng · 6 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Lượng tử sâu giữ chất lượng: NariQ đưa Qwen3.8-27B xuống ≤3-bit (~10 GB) gần chất lượng BF16; DeepSWE BF16 39,8 · 3-bit 41,0 · 2,5-bit 41,9 · 2-bit 28,6 [[2026-11-24_radar_NariQ_BF16-level_Qwen38-27B_in|nguồn]].
- Mô hình lớn trên máy nhỏ: MoE 180B tham số chạy với 32 GB RAM bằng cách stream expert từ SSD, chỉ kém Strata 6% tốc độ sinh [[2026-11-21_radar_180B_Parameters_32GB_of_RAM_Pu|nguồn]]; tối ưu Inkling 2 Mini (~26B, 3B active, ngữ cảnh 1M) trên một RTX PRO 6000 [[2026-11-26_radar_Hill-climbing_Inkling_2_Mini_i|nguồn]].
- GPU AMD: fork llama.cpp riêng tăng sinh token 35→55 tok/s, prefill 700→1.300 tok/s [[2026-11-27_radar_AMD-specific_fork_of_llamacpp|nguồn]]; dashboard benchmark llama.cpp cho Ryzen/Radeon [[2026-11-27_radar_Introducing_the_llamacpp_bench|nguồn]].
- Hướng dẫn cho người mới dựng 'ChatGPT riêng' tại nhà với Inkling, [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]], Unsloth [[2026-11-23_radar_A_Beginners_Guide_to_Local_AI_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD (chi tiết)|Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD — chi tiết]]

## Nguồn (6)
- [[2026-11-27_radar_AMD-specific_fork_of_llamacpp|AMD-specific fork of llama.cpp]] · [link](https://devnull.land/amd-specific-llama-cpp) · 📅 Thu, 26 Nov 2026 17:11:29 +0000
- [[2026-11-27_radar_Introducing_the_llamacpp_bench|Introducing the llama.cpp benchmark dashboard for AMD Ryzen and Radeon]] · [link](https://huggingface.co/blog/ggml-org/llamacpp-amd-bench) · 📅 Thu, 26 Nov 2026 11:37:17 GMT
- [[2026-11-26_radar_Hill-climbing_Inkling_2_Mini_i|Hill-climbing Inkling 2 Mini inference on one RTX PRO 6000]] · [link](https://huggingface.co/blog/inkling-2-mini-inference-hillclimb) · 📅 Wed, 25 Nov 2026 00:00:00 GMT
- [[2026-11-24_radar_NariQ_BF16-level_Qwen38-27B_in|NariQ: BF16-level Qwen3.8-27B in a 10 GB file]] · [link](https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF) · 📅 Mon, 23 Nov 2026 13:42:38 +0000
- [[2026-11-23_radar_A_Beginners_Guide_to_Local_AI_|A Beginner's Guide to Local AI with Inkling, Qwen, and Unsloth]] · [link](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) · 📅 Sun, 22 Nov 2026 21:01:16 +0000
- [[2026-11-21_radar_180B_Parameters_32GB_of_RAM_Pu|180B Parameters, 32GB of RAM: Pushing MoE Inference to the Limit with Transformers]] · [link](https://huggingface.co/blog/moe-expert-streaming) · 📅 Wed, 18 Nov 2026 00:00:00 GMT