---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD]] · 6 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Sáu tin cho thấy chạy mô hình mạnh trên phần cứng cá nhân ngày càng khả thi.

- Fork llama.cpp riêng cho GPU [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AMD]] (llama-cpp-rdna-boosts): tốc độ sinh token tăng từ 35 lên 55 tok/s, prefill 700 lên 1.300 tok/s; bối cảnh bùng nổ engine suy luận tự chế. [[2026-11-27_radar_AMD-specific_fork_of_llamacpp|nguồn]]
- ggml-org ra dashboard benchmark llama.cpp cho [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AMD]] Ryzen và Radeon trên [[Hugging Face]] — theo dõi tốc độ xử lý prompt và sinh văn bản theo bản build, mô hình, phần cứng. [[2026-11-27_radar_Introducing_the_llamacpp_bench|nguồn]]
- [[Hugging Face]] tối ưu suy luận Inkling 2 Mini trên một RTX PRO 6000 — mô hình ~26B tham số (3B active), đa phương thức, ngữ cảnh 1M token, đang dẫn đầu nhóm kích thước cho [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AI cục bộ]]. [[2026-11-26_radar_Hill-climbing_Inkling_2_Mini_i|nguồn]]
- NariQ: lượng tử hoá Qwen3.8-27B xuống ≤3-bit (file ~10 GB) mà giữ chất lượng gần BF16 trên tác vụ agentic, toán, đa ngôn ngữ, hình ảnh; DeepSWE: BF16 39,8 · 3-bit 41,0 · 2,5-bit 41,9 · 2-bit 28,6. [[2026-11-24_radar_NariQ_BF16-level_Qwen38-27B_in|nguồn]]
- Hướng dẫn cho người mới chạy [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AI cục bộ]] với [[Radar — Tác nhân AI và Ứng dụng thực tế (AI Agents)|Inkling]], [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]] và Unsloth — 'ChatGPT riêng' miễn phí, [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]], cả nhà cùng dùng. [[2026-11-23_radar_A_Beginners_Guide_to_Local_AI_|nguồn]]
- Chạy MoE 180B tham số với 32 GB RAM bằng thư viện transformers, stream expert từ SSD — tốc độ sinh token chỉ kém Strata 6%. [[2026-11-21_radar_180B_Parameters_32GB_of_RAM_Pu|nguồn]]

## Nguồn (6)
- [[2026-11-27_radar_AMD-specific_fork_of_llamacpp|AMD-specific fork of llama.cpp]] · [link](https://devnull.land/amd-specific-llama-cpp) · 📅 Thu, 26 Nov 2026 17:11:29 +0000
- [[2026-11-27_radar_Introducing_the_llamacpp_bench|Introducing the llama.cpp benchmark dashboard for AMD Ryzen and Radeon]] · [link](https://huggingface.co/blog/ggml-org/llamacpp-amd-bench) · 📅 Thu, 26 Nov 2026 11:37:17 GMT
- [[2026-11-26_radar_Hill-climbing_Inkling_2_Mini_i|Hill-climbing Inkling 2 Mini inference on one RTX PRO 6000]] · [link](https://huggingface.co/blog/inkling-2-mini-inference-hillclimb) · 📅 Wed, 25 Nov 2026 00:00:00 GMT
- [[2026-11-24_radar_NariQ_BF16-level_Qwen38-27B_in|NariQ: BF16-level Qwen3.8-27B in a 10 GB file]] · [link](https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF) · 📅 Mon, 23 Nov 2026 13:42:38 +0000
- [[2026-11-23_radar_A_Beginners_Guide_to_Local_AI_|A Beginner's Guide to Local AI with Inkling, Qwen, and Unsloth]] · [link](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) · 📅 Sun, 22 Nov 2026 21:01:16 +0000
- [[2026-11-21_radar_180B_Parameters_32GB_of_RAM_Pu|180B Parameters, 32GB of RAM: Pushing MoE Inference to the Limit with Transformers]] · [link](https://huggingface.co/blog/moe-expert-streaming) · 📅 Wed, 18 Nov 2026 00:00:00 GMT