---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-25
---

# Tối ưu hoá Huấn luyện, Phục vụ Mô hình và Cổng Gateway AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá Huấn luyện, Phục vụ Mô hình và Cổng Gateway AI]] · 6 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Hạ tầng AI đang tiến triển mạnh theo cả hai hướng: mở rộng quy mô lớn trên đám mây và tối ưu hóa chạy tại phần cứng mạng biên/cá nhân:
- **Huấn luyện & Suy luận phần cứng chuyên dụng**: Dự án `vLLM Ascend` cung cấp plugin chính thức để triển khai vLLM trên phần cứng Huawei Ascend, hỗ trợ kỹ thuật Expert Parallelism (EP) quy mô lớn. Intel duy trì `OpenVINO` cho phép tối ưu hóa suy luận AI trên CPU (x86/ARM), GPU và NPU.
- **Nền tảng huấn luyện mã nguồn mở**: `TorchTitan` từ PyTorch hỗ trợ từ giai đoạn pretraining, SFT đến Reinforcement Learning (TitanRL), kết hợp FSDP2, Tensor, Pipeline và Expert Parallelism cho các mô hình như DeepSeek, Qwen, Llama. Dự án `nanochat` của Andrej Karpathy tập trung tối ưu chi phí huấn luyện LLM cấp độ GPT-2 chỉ với khoảng vài chục USD trên một GPU node.
- **Suy luận MoE trên phần cứng cá nhân**: `FreeToken` cho phép chạy các mô hình MoE biên giới lớn (như DeepSeek-V4-Flash, Qwen3.6 MoE) trên PC chơi game bằng cách kết hợp linh hoạt bộ nhớ GPU-CPU, cơ chế bộ nhớ đệm neo ngữ cảnh (semantic anchor caching) và định dạng trọng số nhanh FTW.
- **Quản lý luồng gọi AI**: `OmniRoute` đóng vai trò là một AI Gateway mã nguồn mở, hỗ trợ định tuyến đến 375 nhà cung cấp và 1.400 mô hình, tự động chuyển đổi khi chạm hạn ngạch (quota-aware fallback) và [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] từ 15-95%.

---

## Nguồn (6)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)