---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- MINT
- Online Monitoring
- Distributed Training
- Model Internals
- Zero-Overhead
- MoE Training
updated: '2026-12-22'
status: draft
source_count: 1
---

# Hệ thống MINT giám sát nội tại mô hình trong huấn luyện phân tán

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- MINT là hệ thống giám sát trực tiếp các trạng thái nội tại của mô hình trong quá trình huấn luyện LLM phân tán quy mô lớn.
- Khai thác tính tuần hoàn của quá trình huấn luyện: tự động tìm kiếm các cửa sổ thời gian mà việc sao chép dữ liệu từ GPU sang RAM máy chủ không làm gián đoạn tính toán.
- Thử nghiệm trên 3 mô hình MoE sử dụng tối đa 32 GPU H100: MINT chỉ gây độ trễ từ 0.002-1.94%, so với 7.53-71.42% của các công cụ dạng hook truyền thống.
- Tín hiệu nội tại thu được phản ánh hiệu suất hạ nguồn chính xác hơn nhiều so với biểu đồ mất mát validation loss (độ tương quan Pearson 0.809-0.861 so với 0.670).
- Phát hiện lập tức các sự cố rò rỉ dữ liệu hoặc lỗi nhân bản chuyên gia (expert-duplication bug) ngay tại vòng lặp đầu tiên bị ảnh hưởng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống MINT giám sát nội tại mô hình trong huấn luyện phân tán (chi tiết)|Hệ thống MINT giám sát nội tại mô hình trong huấn luyện phân tán — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_MINT_Online_Monitoring_of_Mode|MINT: Online Monitoring of Model Internals During Distributed LLM Training]] · [link](https://arxiv.org/abs/2612.29748) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL]]
- [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)]]