---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-30'
status: draft
source_count: 5
---

# Hạ tầng đào tạo, phục vụ và tối ưu hóa mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng đào tạo, phục vụ và tối ưu hóa mô hình AI]] · 5 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Các công cụ hạ tầng tính toán AI tập trung giải quyết bài toán đào tạo quy mô lớn và tối ưu suy luận hiệu quả trên phần cứng đa dạng. PyTorch phát triển TorchTitan (Bài 10), một framework thuần PyTorch hỗ trợ từ tiền đào tạo, tinh chỉnh (SFT) đến học tăng cường (RL/TitanRL) với khả năng song song hóa đa chiều (FSDP2, Tensor, Pipeline, Expert Parallelism) và tích hợp trình tải dữ liệu Zephon của DatologyAI.

Ở mảng suy luận (inference), Intel OpenVINO (Bài 6) duy trì vị thế bộ công cụ tối ưu cho máy tính thị giác, NLP và GenAI trên CPU (x86, ARM), GPU và NPU. Đối với phần cứng chuyên biệt, hệ sinh thái vLLM Ascend Plugin (Bài 7) phát hành các phiên bản mới (v0.13.0 đến v0.30.0) tối ưu cho vi xử lý Huawei Ascend, hỗ trợ Expert Parallelism (EP) quy mô lớn và kết nối với LLaMA-Factory hay TRL.

Trên thiết bị cá nhân, FreeToken (Bài 35) đưa công nghệ phục vụ mô hình MoE cấp trung tâm dữ liệu lên máy tính cá nhân, cho phép chạy mô hình 290B+ (như DeepSeek-V4-Flash, Qwen3.6) nhờ cơ chế bộ nhớ đệm ngữ cảnh và điều phối linh hoạt giữa CPU-GPU. Ngoài ra, Andrej Karpathy ra mắt nanochat (Bài 20), bộ khung thử nghiệm tối giản cho phép đào tạo mô hình quy mô GPT-2 chỉ trong 2 giờ trên 8 GPU H100 với chi phí khoảng 48 USD (hoặc 15 USD trên máy chủ spot).

---

## Nguồn (5)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)

## Liên quan
- [[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học]]