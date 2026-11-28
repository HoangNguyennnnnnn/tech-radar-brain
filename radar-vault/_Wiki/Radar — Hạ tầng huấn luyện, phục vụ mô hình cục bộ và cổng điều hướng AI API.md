---
type: note
aliases:
- torchtitan
- vLLM Ascend
- OpenVINO
- FreeToken
- OmniRoute
- nanochat
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-11-28'
---

# Hạ tầng huấn luyện, phục vụ mô hình cục bộ và cổng điều hướng AI API

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-11-21

## Điểm chính

- Các nền tảng tối ưu hóa huấn luyện và suy luận AI mở rộng hỗ trợ trên nhiều phần cứng phần cứng khác nhau.
- [[Radar — Hạ tầng AI & Tối ưu hóa hiệu năng|torchtitan]] là nền tảng PyTorch-native hỗ trợ huấn luyện quy mô lớn tích hợp FSDP, Tensor, Pipeline và Expert Parallelism trong một mã nguồn duy nhất.
- vLLM Ascend Plugin mang lại khả năng phục vụ mô hình quy mô lớn trên phần cứng Huawei Ascend NPU; OpenVINO tiếp tục tối ưu hóa suy luận trên hạ tầng Intel (CPU, GPU, NPU).
- FreeToken cho phép chạy các mô hình Mixture-of-Experts (MoE) lớn (290B+) trực tiếp trên máy tính cá nhân nhờ cơ chế quản lý bộ nhớ linh hoạt và bộ đệm expert.
- OmniRoute cung cấp cổng kết nối AI miễn phí hỗ trợ kết nối hơn 375 nhà cung cấp API và 1.400 mô hình, tự động chuyển đổi khi chạm giới hạn ngạch.
- nanochat của Andrej Karpathy thử nghiệm bộ khung tối giản để huấn luyện mô hình năng lực tương đương GPT-2 trên một node GPU với chi phí dưới 50 USD.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng huấn luyện, phục vụ mô hình cục bộ và cổng điều hướng AI API (chi tiết)|Hạ tầng huấn luyện, phục vụ mô hình cục bộ và cổng điều hướng AI API — chi tiết]]

## Nguồn (6)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_pytorchtorchtitan|pytorch/torchtitan]] · [link](https://github.com/pytorch/torchtitan)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)

## Liên quan
- [[Radar — Hạ tầng đào tạo, phục vụ và tối ưu hóa mô hình AI]]
- [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]]
- [[Radar — Tối ưu hoá Huấn luyện, Phục vụ Mô hình và Cổng Gateway AI]]
- [[Radar — Công cụ phát triển & Tối ưu hóa AI]]
- [[Radar — Hạ tầng Huấn luyện, Suy luận & Tối ưu hóa Mô hình AI]]
- [[Radar — Hạ tầng AI & Tối ưu hóa hiệu năng]]
- [[Radar — Khung phát triển và tối ưu hóa hiệu năng Học máy (Machine Learning & Inference]]
- [[Radar — Hạ tầng AI, Phục vụ Mô hình (Serving) & Tối ưu hóa Phần cứng]]
- [[Radar — Tối ưu hóa hạ tầng, Huấn luyện & Phục vụ Mô hình AI]]