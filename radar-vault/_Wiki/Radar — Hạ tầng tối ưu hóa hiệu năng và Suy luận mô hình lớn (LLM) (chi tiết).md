---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-20'
---

# Hạ tầng tối ưu hóa hiệu năng và Suy luận mô hình lớn (LLM) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng tối ưu hóa hiệu năng và Suy luận mô hình lớn (LLM)]] · 5 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Mô hình Grok-1**: xAI mở mã nguồn mô hình Grok-1 (314B tham số, kiến trúc Mixture of 8 Experts - kích hoạt 2 expert mỗi token, 64 lớp, context 8.192 token). Dự án cung cấp mã nguồn JAX để tải và chạy mô hình, yêu cầu phần cứng có dung lượng bộ nhớ GPU rất lớn.
- **Tính toán phân tán và suy luận cục bộ**: `exo` liên kết các thiết bị (như Mac Studio) thành một cụm AI thông qua tính năng tự động phát hiện thiết bị và phân tách mô hình tự động (Topology-Aware Auto Parallel). Việc hỗ trợ RDMA qua Thunderbolt 5 giúp giảm 99% độ trễ kết nối. Trên Apple Silicon, `oMLX` là máy chủ suy luận LLM quản lý từ thanh menu bar macOS, sử dụng bộ nhớ đệm KV phân tầng (hot in-memory và cold SSD) giúp duy trì ngữ cảnh hội thoại dài mà không cần tải lại.
- **Hậu huấn luyện và Đánh giá phần cứng**: `slime` (phát triển bởi THUDM) là khung hậu huấn luyện LLM phục vụ RL scaling, kết nối Megatron với SGLang để tối ưu hóa luồng dữ liệu huấn luyện và tạo dữ liệu linh hoạt. Đây là khung đứng sau các mô hình dòng GLM-5 và GLM-4. `llmfit` là công cụ TUI/CLI giúp phát hiện phần cứng (RAM, CPU, GPU), ước tính tốc độ (tok/s) và đề xuất phiên bản định lượng ([[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|quantization]]) phù hợp nhất cho hệ thống của người dùng.

## Nguồn (5)
- [[2026-08-17_radar_jundotomlx|jundot/omlx]] · [link](https://github.com/jundot/omlx)
- [[2026-08-17_radar_xai-orggrok-1|xai-org/grok-1]] · [link](https://github.com/xai-org/grok-1)
- [[2026-08-17_radar_THUDMslime|THUDM/slime]] · [link](https://github.com/THUDM/slime)
- [[2026-08-17_radar_AlexsJonesllmfit|AlexsJones/llmfit]] · [link](https://github.com/AlexsJones/llmfit)
- [[2026-08-15_radar_exo-exploreexo|exo-explore/exo]] · [link](https://github.com/exo-explore/exo)

## Liên quan
- [[Radar — Mô hình nền tảng, Học tăng cường & Huấn luyện LLM]]