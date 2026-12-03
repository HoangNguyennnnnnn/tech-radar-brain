---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 7
---

# Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]] · 7 nguồn · 🗓 2026-12-03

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
Hạ tầng AI đang tiến triển mạnh theo cả hai hướng: mở rộng quy mô lớn trên đám mây và tối ưu hóa chạy tại phần cứng mạng biên/cá nhân:
- **Huấn luyện & Suy luận phần cứng chuyên dụng**: Dự án `vLLM Ascend` cung cấp plugin chính thức để triển khai vLLM trên phần cứng Huawei Ascend, hỗ trợ kỹ thuật Expert Parallelism (EP) quy mô lớn. Intel duy trì `OpenVINO` cho phép tối ưu hóa suy luận AI trên CPU (x86/ARM), GPU và NPU.
- **Nền tảng huấn luyện mã nguồn mở**: `TorchTitan` từ PyTorch hỗ trợ từ giai đoạn pretraining, SFT đến Reinforcement Learning (TitanRL), kết hợp FSDP2, Tensor, Pipeline và Expert Parallelism cho các mô hình như DeepSeek, Qwen, Llama. Dự án `nanochat` của Andrej Karpathy tập trung tối ưu chi phí huấn luyện LLM cấp độ GPT-2 chỉ với khoảng vài chục USD trên một GPU node.
- **Suy luận MoE trên phần cứng cá nhân**: `FreeToken` cho phép chạy các mô hình MoE biên giới lớn (như DeepSeek-V4-Flash, Qwen3.6 MoE) trên PC chơi game bằng cách kết hợp linh hoạt bộ nhớ GPU-CPU, cơ chế bộ nhớ đệm neo ngữ cảnh (semantic anchor caching) và định dạng trọng số nhanh FTW.
- **Quản lý luồng gọi AI**: `OmniRoute` đóng vai trò là một AI Gateway mã nguồn mở, hỗ trợ định tuyến đến 375 nhà cung cấp và 1.400 mô hình, tự động chuyển đổi khi chạm hạn ngạch (quota-aware fallback) và [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] từ 15-95%.
Hạ tầng phục vụ cho AI bao gồm cả các giải pháp quy mô siêu máy tính lẫn thiết bị cá nhân. Ở mảng huấn luyện, dự án [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway|torchtitan]] của PyTorch cung cấp giải pháp thuần PyTorch hỗ trợ từ tiền huấn luyện, tinh chỉnh (SFT) đến học tăng cường (RL) với khả năng xếp chồng nhiều phương pháp song song hóa (N-D parallelism). Bên cạnh đó, dự án nanochat tối giản hóa quy trình huấn luyện LLM, cho phép tái tạo mô hình quy mô GPT-2 trên 1 node 8xH100 với chi phí khoảng 48 USD.
Ở mảng suy luận (inference) và tối ưu hóa phần cứng:
- **Tối ưu phần cứng doanh nghiệp:** vLLM Ascend ra mắt các bản cập nhật mới (đạt bản v0.30.0) tối ưu hóa chạy Expert Parallelism trên NPU Huawei Ascend. Bộ công cụ OpenVINO của Intel tiếp tục hỗ trợ tối ưu và triển khai mô hình Deep Learning trên CPU, GPU tích hợp/rời và NPU của Intel.
- **Suy luận trên thiết bị cá nhân:** FreeToken giải quyết bài toán phục vụ mô hình MoE kích thước lớn (như DeepSeek-V4-Flash, Qwen3.6-35B) trên PC bằng cách phối hợp tính toán giữa CPU-GPU, bộ đệm KV linh hoạt và định dạng trọng số nhanh FTW.
- **Quản lý API:** OmniRoute hoạt động như một cổng [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI|AI gateway]] mã nguồn mở, tích hợp 375 nhà cung cấp và hơn 1.400 mô hình. Cổng này tích hợp tính năng tự động chuyển đổi dự phòng (auto-fallback) nhận biết ngạch khả dụng và [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving &|nén token]] RTK+Caveman giúp tiết kiệm từ 15-95% dung lượng token.

## Nguồn (7)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
