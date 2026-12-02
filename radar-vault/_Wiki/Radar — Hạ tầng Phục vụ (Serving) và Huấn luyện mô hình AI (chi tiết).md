---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-02
status: draft
source_count: 5
---

# Hạ tầng Phục vụ (Serving) và Huấn luyện mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Phục vụ (Serving) và Huấn luyện mô hình AI]] · 5 nguồn · 🗓 2026-12-02

## Tổng hợp đầy đủ

Sự tiến bộ trong công nghệ phục vụ mô hình AI tập trung vào việc giảm chi phí phần cứng và tối ưu năng suất:
- **pytorch/torchtitan**: Framework nguyên bản trên PyTorch hỗ trợ tiền huấn luyện (pretraining) và sau huấn luyện (post-training/RL) cho các mô hình lớn (DeepSeek, Qwen, Llama...). Tích hợp cơ chế phân tách song song song (FSDP2, TP, PP, CP, EP) thông qua DeviceMesh và DTensor.
- **FreeToken**: Engine phục vụ kiến trúc MoE dành cho thiết bị biên/PC người dùng. Cho phép chạy các mô hình MoE biên giới (như DeepSeek-V4-Flash, Qwen3.6-35B-A3B) nhờ kỹ thuật phối hợp CPU-GPU ($q^\star$ policy), bộ nhớ đệm KV ngữ cảnh thông minh và quản lý VRAM động.
- **vLLM Ascend**: Plugin duy trì bởi cộng đồng giúp chạy vLLM trên dòng chip AI Huawei Ascend, ra mắt bản v0.30.0 (tháng 10/2026), nâng cao khả năng xử lý Expert Parallelism (EP).
- **nanochat (Andrej Karpathy)**: Mã nguồn thử nghiệm tối giản cho phép huấn luyện mô hình năng lực tương đương GPT-2 trên 1 node GPU (8xH100 trong ~2 giờ, chi phí ~$48) bao gồm đầy đủ các bước Tokenization, Pretraining, Finetuning và Inference.
- **Jan**: Ứng dụng máy tính mã nguồn mở cho phép tải và chạy trực tiếp các LLM (Llama, Gemma, Qwen, GPT-oss) hoàn toàn offline, tích hợp API chuẩn OpenAI và giao thức MCP.

---

## Nguồn (5)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
