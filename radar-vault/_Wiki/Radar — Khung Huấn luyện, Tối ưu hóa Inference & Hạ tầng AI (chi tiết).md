---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-11-29
status: draft
source_count: 5
---

# Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI]] · 5 nguồn · 🗓 2026-11-29

## Tổng hợp đầy đủ

Lĩnh vực hạ tầng và tối ưu hóa mô hình AI ghi nhận nhiều cải tiến quan trọng từ khâu huấn luyện đến suy luận thực tế. PyTorch phát triển torchtitan - nền tảng mã nguồn thuần PyTorch hỗ trợ từ giai đoạn tiền huấn luyện (pretraining), tinh chỉnh (SFT) đến học tăng cường (RL) cho các mô hình lớn như DeepSeek, Qwen, Kimi, Llama và FLUX. Nền tảng này tích hợp các kỹ thuật song song hoá tiên tiến như FSDP2, Tensor/Pipeline/Context/Expert Parallelism, hỗ trợ định dạng số nguyên thấp MXFP8/NVFP4 và tính năng elastic determinism giúp cố định thứ tự batch dữ liệu ngay cả khi thay đổi số lượng GPU.

Ở mảng chạy mô hình cục bộ (local inference), FreeToken giới thiệu engine phục vụ các mô hình Mixture-of-Experts (MoE) cỡ lớn (như DeepSeek-V4-Flash, Qwen3.6-35B) ngay trên phần cứng cấp tiêu dùng. Bằng cách kết hợp linh hoạt bộ nhớ VRAM, RAM hệ thống, luồng prefill bộ đệm kép và định dạng trọng số nhanh FTW, FreeToken cho phép máy tính cá nhân chạy các mô hình frontier MoE với tốc độ tương tác cao. Cùng lúc đó, Andrej Karpathy phát hành nanochat - bộ khung tối giản hướng dẫn toàn bộ quy trình từ tokenization, pretraining đến finetuning để tạo ra mô hình tầm GPT-2 chỉ với khoảng $48 chi phí GPU (hoặc $15 trên instance spot).

Về mặt hỗ trợ phần cứng chuyên dụng, Intel duy trì cập nhật bộ công cụ OpenVINO hỗ trợ tối ưu hóa mô hình AI đa nền tảng trên CPU, GPU tích hợp/rời và NPU Intel. Trong khi đó, cộng đồng vLLM phát hành bản cập nhật vLLM Ascend Plugin (phiên bản v0.30.0), tối ưu hóa khả năng chạy phân tách Expert Parallelism (EP) quy mô lớn cho các dòng chip xử lý AI Huawei Ascend.

---

## Nguồn (5)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
