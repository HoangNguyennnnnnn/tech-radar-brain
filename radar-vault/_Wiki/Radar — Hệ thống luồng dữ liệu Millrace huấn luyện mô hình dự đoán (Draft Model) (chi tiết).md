---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Giải mã suy đoán giúp tăng tốc LLM bằng cách dùng [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] sinh từ và mô hình lớn xác thực. Tuy nhiên, huấn luyện mô hình draft đòi hỏi truy cập vào các [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] trung gian của mô hình lớn, tạo ra gánh nặng lưu trữ khổng lồ (ví dụ 250 tỷ token cần 7.68 PB bộ nhớ). [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)|Millrace]] giải quyết bằng cơ chế lập lịch song song thông minh, dự đoán trước [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] mà trình lấy mẫu (sampler) sẽ yêu cầu để nạp sẵn vào bộ nhớ [[Radar — Hạ tầng dữ liệu và phần cứng AI|HBM]], giúp quá trình huấn luyện mô hình draft diễn ra liên tục không bị gián đoạn.

---

## Nguồn (1)
- [[2026-12-15_radar_Millrace_Efficient_Pipelined_T|Millrace: Efficient Pipelined Training for Speculative Decoding]] · [link](https://arxiv.org/abs/2612.17468) · 📅 Mon, 14 Dec 2026 00:00:00 -0500