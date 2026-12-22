---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- DiffPrompt
- Diffusion Model
- Continual TTA
- Lifelong Adaptation
- Generative Prompting
- Out-of-Distribution
updated: '2026-12-22'
status: draft
source_count: 1
---

# Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Đặt ra bài toán "Thích ứng liên tục suốt đời" (Lifelong Continual Adaptation) xử lý luồng dữ liệu có các miền (domains) thay đổi liên tục và lặp đi lặp lại.
- Các phương pháp tinh chỉnh tham số truyền thống bị kém hiệu quả do tích tụ sai số từ các đợt cập nhật không giám sát và chi phí tính toán cao trên thiết bị biên.
- DiffPrompt sử dụng mô hình khuếch tán điều kiện (conditional diffusion) để học phân phối không gian prompt cho từng miền dữ liệu khác nhau.
- Giữ cố định (frozen) toàn bộ trọng số của mô hình nền tảng, chỉ dùng mô hình khuếch tán để sinh prompt thích ứng tương ứng với lô dữ liệu đầu vào (batch data).
- Duy trì tính ổn định cao, không bị trôi bộ nhớ khi hoạt động lâu dài và tối ưu chi phí cho các thiết bị phần cứng hạn chế.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA) (chi tiết)|Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Generative_Prompting_with_Diff|Generative Prompting with Diffusion for Recurring-Domain Continual Adaptation]] · [link](https://arxiv.org/abs/2612.29596) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive]]
- [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling (chi tiết)]]
- [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling]]
- [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI]]