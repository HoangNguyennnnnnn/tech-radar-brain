---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]] · 9 nguồn · 🗓 2026-12-04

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
Xu hướng đưa mô hình AI dung lượng lớn về chạy trực tiếp trên thiết bị đầu cuối (Edge/Local Inference) đạt nhiều tiến triển hạ tầng:
- **FreeToken**: Engine phục vụ mô hình MoE dành cho phần cứng tiêu dùng. Công cụ sử dụng chính sách co-execution CPU-GPU ($q^\star$), bộ đệm kép layer streaming, lưu trữ expert cache toàn cục theo LRU và quản lý VRAM động giữa expert cache và bộ nhớ KV cache. Hỗ trợ các mô hình như DeepSeek-V4-Flash, Qwen3.6-35B-A3B.
- **OpenVINO Toolkit**: Bộ công cụ mã nguồn mở của Intel tối ưu hóa mô hình học sâu từ PyTorch, TensorFlow, ONNX để chạy trên x86, ARM, Intel GPU và NPU với hiệu năng cao.
- **vLLM Ascend Plugin**: Bản phát hành cộng đồng hỗ trợ triển khai vLLM trên dòng chip AI Huawei Ascend, tương thích với các framework LLaMA-Factory, verl, TRL và GPUStack.
- **nanochat**: Khung mã nguồn tối giản của Andrej Karpathy giúp tìm hiểu và thực hiện toàn bộ quy trình của LLM ([[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization|tokenization]], [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI|pretraining]], finetuning, eval, [[Radar — Chip AI Jalapeño của OpenAI|inference]]). Thiết lập tự động tính toán các siêu tham số tối ưu dựa trên độ sâu layer (`--depth`).
Sự tiến bộ trong công nghệ phục vụ mô hình AI tập trung vào việc giảm chi phí phần cứng và tối ưu năng suất:
- **pytorch/torchtitan**: Framework nguyên bản trên PyTorch hỗ trợ tiền huấn luyện (pretraining) và sau huấn luyện (post-training/RL) cho các mô hình lớn (DeepSeek, Qwen, Llama...). Tích hợp cơ chế phân tách song song song (FSDP2, TP, PP, CP, EP) thông qua DeviceMesh và DTensor.
- **FreeToken**: Engine phục vụ kiến trúc MoE dành cho thiết bị biên/PC người dùng. Cho phép chạy các mô hình MoE biên giới (như DeepSeek-V4-Flash, Qwen3.6-35B-A3B) nhờ kỹ thuật phối hợp CPU-GPU ($q^\star$ policy), bộ nhớ đệm KV ngữ cảnh thông minh và quản lý VRAM động.
- **vLLM Ascend**: Plugin duy trì bởi cộng đồng giúp chạy vLLM trên dòng chip AI Huawei Ascend, ra mắt bản v0.30.0 (tháng 10/2026), nâng cao khả năng xử lý Expert Parallelism (EP).
- **nanochat (Andrej Karpathy)**: Mã nguồn thử nghiệm tối giản cho phép huấn luyện mô hình năng lực tương đương GPT-2 trên 1 node GPU (8xH100 trong ~2 giờ, chi phí ~$48) bao gồm đầy đủ các bước [[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization|Tokenization]], Pretraining, Finetuning và [[Radar — Chip AI Jalapeño của OpenAI|Inference]].
- **Jan**: Ứng dụng máy tính mã nguồn mở cho phép tải và chạy trực tiếp các LLM (Llama, [[Radar — Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces)|Gemma]], Qwen, GPT-oss) hoàn toàn offline, tích hợp API chuẩn OpenAI và giao thức MCP.
Những cải tiến về hạ tầng giúp việc huấn luyện và triển khai mô hình AI trở nên hiệu quả và tiết kiệm chi phí hơn:
- **Huấn luyện mô hình:** *nanochat* (tác giả Andrej Karpathy) là mã nguồn thực nghiệm nhỏ gọn cho phép huấn luyện mô hình năng lực ngang GPT-2 trên 1 node GPU 8xH100 trong 2 giờ với chi phí khoảng 48 USD (hoặc ~15 USD trên spot instance); *TorchTitan* của PyTorch cung cấp nền tảng mã nguồn sạch hỗ trợ huấn luyện tiền kỳ, fine-tuning và học tăng cường (TitanRL) cho các mô hình thế hệ mới (DeepSeek, Qwen, Llama, FLUX) thông qua kết hợp FSDP2, TP, PP, CP và EP.
- **Suy luận trên phần cứng tiêu dùng & Edge:** *FreeToken* cho phép chạy các mô hình Mixture-of-Experts (MoE) quy mô 290B+ trên PC chơi game nhờ cơ chế điều phối linh hoạt tài nguyên CPU-GPU, bộ nhớ đệm ngữ cảnh Anchor Checkpoints và bộ nhớ VRAM động; *AI Engineering Hub* cung cấp hơn 93 dự án mẫu thực tế về RAG, LLM và Agent cho các cấp độ.
- **Tối ưu phần cứng doanh nghiệp:** *OpenVINO* của Intel cập nhật khả năng tối ưu hóa suy luận deep learning trên nhiều phần cứng (CPU x86/ARM, GPU, NPU) cho các mô hình PyTorch, ONNX, Hugging Face; *vLLM Ascend Plugin* phát hành các phiên bản mới (v0.30.0) hỗ trợ chạy suy luận vLLM trên phần cứng NPU Huawei Ascend với kỹ thuật Expert Parallelism (EP) quy mô lớn.
Các công cụ hạ tầng tính toán AI tập trung giải quyết bài toán đào tạo quy mô lớn và tối ưu suy luận hiệu quả trên phần cứng đa dạng. PyTorch phát triển TorchTitan (Bài 10), một framework thuần PyTorch hỗ trợ từ tiền đào tạo, tinh chỉnh (SFT) đến học tăng cường (RL/TitanRL) với khả năng song song hóa đa chiều (FSDP2, Tensor, Pipeline, Expert Parallelism) và tích hợp trình tải dữ liệu Zephon của DatologyAI.
Ở mảng suy luận (inference), Intel OpenVINO (Bài 6) duy trì vị thế bộ công cụ tối ưu cho máy tính thị giác, NLP và GenAI trên CPU (x86, ARM), GPU và NPU. Đối với phần cứng chuyên biệt, hệ sinh thái vLLM Ascend Plugin (Bài 7) phát hành các phiên bản mới (v0.13.0 đến v0.30.0) tối ưu cho vi xử lý Huawei Ascend, hỗ trợ Expert Parallelism (EP) quy mô lớn và kết nối với LLaMA-Factory hay TRL.
Trên thiết bị cá nhân, FreeToken (Bài 35) đưa công nghệ phục vụ mô hình MoE cấp trung tâm dữ liệu lên máy tính cá nhân, cho phép chạy mô hình 290B+ (như DeepSeek-V4-Flash, Qwen3.6) nhờ cơ chế bộ nhớ đệm ngữ cảnh và điều phối linh hoạt giữa CPU-GPU. Ngoài ra, Andrej Karpathy ra mắt nanochat (Bài 20), bộ khung thử nghiệm tối giản cho phép đào tạo mô hình quy mô GPT-2 chỉ trong 2 giờ trên 8 GPU H100 với chi phí khoảng 48 USD (hoặc 15 USD trên máy chủ spot).
Lĩnh vực hạ tầng và tối ưu hóa mô hình AI ghi nhận nhiều cải tiến quan trọng từ khâu huấn luyện đến suy luận thực tế. PyTorch phát triển torchtitan - nền tảng mã nguồn thuần PyTorch hỗ trợ từ giai đoạn tiền huấn luyện (pretraining), tinh chỉnh (SFT) đến học tăng cường (RL) cho các mô hình lớn như DeepSeek, Qwen, Kimi, Llama và FLUX. Nền tảng này tích hợp các kỹ thuật song song hoá tiên tiến như FSDP2, Tensor/Pipeline/Context/Expert Parallelism, hỗ trợ định dạng số nguyên thấp MXFP8/NVFP4 và tính năng elastic determinism giúp cố định thứ tự batch dữ liệu ngay cả khi thay đổi số lượng GPU.
Ở mảng chạy mô hình cục bộ (local inference), FreeToken giới thiệu engine phục vụ các mô hình Mixture-of-Experts (MoE) cỡ lớn (như DeepSeek-V4-Flash, Qwen3.6-35B) ngay trên phần cứng cấp tiêu dùng. Bằng cách kết hợp linh hoạt bộ nhớ VRAM, RAM hệ thống, luồng prefill bộ đệm kép và định dạng trọng số nhanh FTW, FreeToken cho phép máy tính cá nhân chạy các mô hình frontier MoE với tốc độ tương tác cao. Cùng lúc đó, Andrej Karpathy phát hành nanochat - bộ khung tối giản hướng dẫn toàn bộ quy trình từ tokenization, pretraining đến finetuning để tạo ra mô hình tầm GPT-2 chỉ với khoảng $48 chi phí GPU (hoặc $15 trên instance spot).
Về mặt hỗ trợ phần cứng chuyên dụng, Intel duy trì cập nhật bộ công cụ OpenVINO hỗ trợ tối ưu hóa mô hình AI đa nền tảng trên CPU, GPU tích hợp/rời và NPU Intel. Trong khi đó, cộng đồng vLLM phát hành bản cập nhật vLLM Ascend Plugin (phiên bản v0.30.0), tối ưu hóa khả năng chạy phân tách Expert Parallelism (EP) quy mô lớn cho các dòng chip xử lý AI Huawei Ascend.
- **OpenVINO** tiếp tục là công cụ chủ chốt để tối ưu hóa và triển khai các mô hình deep learning trên nhiều nền tảng phần cứng khác nhau.
- **vLLM Ascend Plugin** mở rộng khả năng hỗ trợ cho phần cứng Huawei Ascend, giúp triển khai các mô hình ngôn ngữ lớn (LLM) hiệu quả hơn.
- **FreeToken** và **nanochat** hướng tới việc dân chủ hóa khả năng huấn luyện và phục vụ (serving) các mô hình frontier-scale trên phần cứng tiêu dùng, giảm thiểu chi phí và sự phụ thuộc vào hạ tầng đám mây.
Các dự án này tập trung vào việc dân chủ hóa khả năng huấn luyện và chạy mô hình AI. Việc tối ưu hóa để chạy các mô hình "frontier" (như DeepSeek, Qwen) trên phần cứng cá nhân (gaming PC) đang trở thành xu hướng chủ đạo, giúp giảm phụ thuộc vào hạ tầng đám mây đắt đỏ.

**🔄 Bổ sung 2026-12-04:**
1 bài blog [[NVIDIA]] (3/12) về kiểm tra hạ tầng AI trước khi có phần cứng.

- [[NVIDIA]] Mokka cho kiểm tra phần mềm GPU khi chưa có phần cứng, rồi chạy trên nền mô phỏng DSX Air, để nghiệm thu 'nhà máy AI' trước khi giao máy [[2026-12-03_radar_How_to_Validate_an_AI_Factory_|nguồn]]

## Nguồn (9)
- [[2026-12-03_radar_How_to_Validate_an_AI_Factory_|How to Validate an AI Factory Software Stack Ahead of Hardware Delivery]] · [link](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery/) · 📅 2026-12-03T17:56:52Z
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)