---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-11-27
---

# Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]] · 7 nguồn · 🗓 2026-11-27

## Tổng hợp đầy đủ

- **Framework huấn luyện mô hình:**
  - TorchTitan (Bài 7) từ PyTorch cung cấp nền tảng mã nguồn thuần PyTorch cho việc pretraining và post-training mô hình sinh quy mô lớn, kết hợp các kỹ thuật song song hóa FSDP2, TP, PP, CP, EP và TitanRL.
  - nanochat (Bài 20) của Andrej Karpathy là bộ khung thực nghiệm nhỏ gọn hỗ trợ huấn luyện toàn bộ các giai đoạn của LLM (tokenization, pretraining, finetuning, inference) với chi phí tối ưu trên 1 node GPU.
- **Tối ưu hóa suy luận (Inference Engine):**
  - `vllm-ascend` (Bài 6) phát hành bản v0.30.0 hỗ trợ triển khai Expert Parallelism (EP) quy mô lớn cho vLLM trên phần cứng Huawei Ascend.
  - OpenVINO (Bài 9) tiếp tục tối ưu hóa triển khai suy luận các mô hình deep learning/GenAI đa nền tảng từ Edge đến Cloud trên chip CPU, GPU và NPU của Intel.
  - FreeToken (Bài 35) là engine phục vụ mô hình MoE biên (Edge-native) chạy các mô hình lớn như DeepSeek-V4-Flash, Qwen3.6 trên phần cứng tiêu dùng nhờ thuật toán điều phối bộ nhớ GPU-CPU và semantic caching.
- **Cổng kết nối API & Ứng dụng cục bộ:**
  - OmniRoute (Bài 21) là cổng [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI|AI Gateway]] mã nguồn mở (giấy phép MIT), tích hợp 375 nhà cung cấp và 1.400+ mô hình, tự động gom hạn ngạch free-tier và hỗ trợ cơ chế [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] RTK+Caveman.
  - Jan (Bài 46) ứng dụng mã nguồn mở chạy LLM hoàn toàn offline trên máy tính cá nhân, hỗ trợ các mô hình mở (Llama, Gemma, Qwen) và giao thức MCP.

---

## Nguồn (7)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)