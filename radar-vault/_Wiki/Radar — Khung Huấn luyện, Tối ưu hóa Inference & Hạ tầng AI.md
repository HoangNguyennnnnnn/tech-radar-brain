---
type: note
aliases:
- OpenVINO
- torchtitan
- FreeToken
- vLLM Ascend
- nanochat
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-02'
---

# Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-11-29

## Điểm chính

- torchtitan cung cấp bộ công cụ PyTorch-native cho phép huấn luyện mô hình [[Công nghệ Tạo sinh|Generative AI]] quy mô lớn với các kỹ thuật phân mảnh song song N-D (FSDP2, TP, PP, CP, EP).
- FreeToken đưa khả năng thực thi các mô hình Mixture-of-Experts (MoE) quy mô 290B+ tham số xuống các dòng máy tính cá nhân nhờ quản lý bộ nhớ động và phân phối CPU-GPU.
- nanochat của Andrej Karpathy tái hiện quy trình huấn luyện LLM đạt năng lực tương đương GPT-2 trên một nút GPU đơn lẻ với chi phí dưới $50.
- Intel OpenVINO và vLLM Ascend Plugin tiếp tục mở rộng khả năng tối ưu hóa suy luận (inference) trên các nền tảng phần cứng Intel (CPU/GPU/NPU) và Huawei [[Radar — Tài nguyên Đào tạo và Phát triển Kỹ năng Kỹ nghệ AI (AI Engineering Education &|Ascend]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI (chi tiết)|Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI — chi tiết]]

## Nguồn (5)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)

## Liên quan
- [[Radar — Hạ tầng Phục vụ (Serving) và Huấn luyện mô hình AI]]
- [[Radar — Hạ tầng đào tạo, phục vụ và tối ưu hóa mô hình AI]]
- [[Radar — Hạ tầng Huấn luyện, Suy luận & Tối ưu hóa Mô hình AI]]
- [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]]