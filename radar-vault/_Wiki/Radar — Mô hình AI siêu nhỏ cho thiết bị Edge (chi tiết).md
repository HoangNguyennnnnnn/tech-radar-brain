---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-13
---

# Mô hình AI siêu nhỏ cho thiết bị Edge — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình AI siêu nhỏ cho thiết bị Edge]] · 1 nguồn · 🗓 2026-08-13

## Tổng hợp đầy đủ

- **Needle 2 (Bài 35)**: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình nền]] tảng 45 triệu tham số (45M) có kích thước chỉ 14MB dưới dạng một file nhị phân duy nhất. Mô hình chạy toàn bộ phiên làm việc trong khoảng 28MB RAM, được xây dựng trên kiến trúc Simple Attention Network và nén bằng công nghệ Cactus Quants xuống mức 2-bit.
- **Hiệu năng**: Needle 2 đạt kết quả tương đương hoặc vượt trội hơn các mô hình lớn hơn từ 5 đến 70 lần như FunctionGemma 270M hay LFM2.5 230M trên các tác vụ gọi công cụ, sử dụng thiết bị và trích xuất cấu trúc JSON.
- **Tính năng tích hợp**: Hỗ trợ cơ chế lọc công cụ (tool retrieval) tự động giới hạn 5 công cụ hàng đầu mỗi lượt, kiểm soát đầu ra bằng ngữ pháp cấp byte (byte-level grammar) và có đầu học riêng để chấm điểm độ tin cậy (confidence score) của phản hồi.

## Nguồn (1)
- [[2026-08-11_radar_cactus-computeneedle|cactus-compute/needle]] · [link](https://github.com/cactus-compute/needle)