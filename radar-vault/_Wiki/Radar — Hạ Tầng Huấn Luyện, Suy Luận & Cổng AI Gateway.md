---
type: note
aliases:
- vLLM Ascend
- torchtitan
- OpenVINO
- FreeToken
- OmniRoute
- Jan AI
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-02'
---

# Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-11-27

## Điểm chính

- PyTorch ra mắt TorchTitan hỗ trợ huấn luyện mô hình sinh (Generative AI) quy mô lớn mã nguồn mở; Karpathy giới thiệu framework tối giản nanochat.
- Công cụ tối ưu suy luận mở rộng trên nhiều phần cứng: vLLM Ascend cho chip Huawei, OpenVINO cho phần cứng Intel (CPU, GPU, NPU).
- FreeToken mang khả năng phục vụ mô hình MoE kích thước lớn (>290B) lên máy tính cá nhân nhờ cơ chế quản lý bộ nhớ lai GPU-CPU.
- OmniRoute cung cấp hạ tầng [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI|AI Gateway]] miễn phí điều phối 375 nhà cung cấp và hơn 1.400 mô hình LLM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway (chi tiết)|Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway — chi tiết]]

## Nguồn (7)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)

## Liên quan
- [[Radar — Hạ tầng Phục vụ (Serving) và Huấn luyện mô hình AI]]
- [[Radar — Khung Huấn luyện, Tối ưu hóa Inference & Hạ tầng AI]]
- [[Radar — Hạ tầng đào tạo, phục vụ và tối ưu hóa mô hình AI]]
- [[Radar — Hạ tầng Huấn luyện, Suy luận & Tối ưu hóa Mô hình AI]]
- [[Radar — Hạ tầng huấn luyện, phục vụ mô hình cục bộ và cổng điều hướng AI API]]
- [[Radar — Tối ưu hoá Huấn luyện, Phục vụ Mô hình và Cổng Gateway AI]]