---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- vLLM Ascend
- OpenVINO
- nanochat
- FreeToken
- Jan
updated: '2026-11-30'
status: draft
source_count: 5
---

# Giải pháp Thực thi & Phục vụ Mô hình AI Cục bộ trên Phần cứng Cá nhân

> 📄 Thông tin · 5 nguồn · 🗓 🆕 Mới 2026-11-30

## Điểm chính

- FreeToken cho phép chạy các mô hình Mixture-of-Experts (MoE) cỡ lớn 290B+ trên máy tính cá nhân nhờ cơ chế điều phối băng thông CPU-GPU.
- vLLM Ascend và OpenVINO (Intel) mở rộng khả năng tối ưu hóa thực thi suy luận (inference) trên phần cứng chuyên dụng Huawei Ascend và chip Intel (CPU, GPU, NPU).
- Jan cung cấp ứng dụng chạy mô hình ngôn ngữ lớn (LLM) ngoại tuyến 100%, hỗ trợ MCP và giao diện tương thích OpenAI API cục bộ ở cổng 1337.
- nanochat (Andrej Karpathy) là bộ khung tối giản huấn luyện mô hình quy mô GPT-2 trên 1 node GPU với chi phí chỉ khoảng $48 (hoặc $15 trên máy spot).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giải pháp Thực thi & Phục vụ Mô hình AI Cục bộ trên Phần cứng Cá nhân (chi tiết)|Giải pháp Thực thi & Phục vụ Mô hình AI Cục bộ trên Phần cứng Cá nhân — chi tiết]]

## Nguồn (5)
- [[2026-11-21_radar_vllm-projectvllm-ascend|vllm-project/vllm-ascend]] · [link](https://github.com/vllm-project/vllm-ascend)
- [[2026-11-21_radar_openvinotoolkitopenvino|openvinotoolkit/openvino]] · [link](https://github.com/openvinotoolkit/openvino)
- [[2026-11-04_radar_karpathynanochat|karpathy/nanochat]] · [link](https://github.com/karpathy/nanochat)
- [[2026-11-03_radar_FlashML-orgFreeToken|FlashML-org/FreeToken]] · [link](https://github.com/FlashML-org/FreeToken)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)

## Liên quan
- [[Radar — Hạ Tầng Huấn Luyện, Suy Luận & Cổng AI Gateway]]
- [[Radar — Hạ tầng Huấn luyện, Suy luận & Tối ưu hóa Mô hình AI]]
- [[Radar — Hạ tầng Huấn luyện, Suy luận & Tối ưu hóa Mô hình AI]]