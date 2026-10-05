---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-05
---

# Tối ưu hóa & Chạy suy luận LLM cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa & Chạy suy luận LLM cục bộ]] · 2 nguồn · 🗓 2026-08-05

## Tổng hợp đầy đủ

- **AirLLM**: Đạt được hiệu quả sử dụng bộ nhớ cực thấp bằng cách tải và thực thi từng lớp hoặc từng chuyên gia (trong mô hình MoE) một cách tuần tự. Phiên bản mới nhất hỗ trợ mô hình Kimi K3 (2.8T) chạy trên một card đồ họa đơn lẻ với chỉ 3.72GB VRAM (đo trên RTX 6000 Ada) nhờ cơ chế chỉ tải các chuyên gia mà token thực tế định tuyến đến. Yêu cầu cài đặt bao gồm `compressed-tensors`, `flash-attn`, CUDA 12 và `transformers` phiên bản 4.56.x.
- **DwarfStar (ds4)**: Được phát triển bởi tác giả antirez, tập trung vào việc chạy cục bộ DeepSeek V4 Flash và PRO trên các phần cứng tiêu dùng như MacBook (96GB RAM trở lên hoặc dùng SSD streaming), hệ thống NVIDIA CUDA đa GPU, và hệ thống ROCm (như Strix Halo). Dự án tự đóng gói toàn bộ từ tải mô hình, kết xuất prompt, gọi công cụ đến HTTP server mà không phụ thuộc vào các trình chạy [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]] đa dụng.

## Nguồn (2)
- [[2026-08-04_radar_lyogavinairllm|lyogavin/airllm]] · [link](https://github.com/lyogavin/airllm)
- [[2026-08-04_radar_antirezds4|antirez/ds4]] · [link](https://github.com/antirez/ds4)