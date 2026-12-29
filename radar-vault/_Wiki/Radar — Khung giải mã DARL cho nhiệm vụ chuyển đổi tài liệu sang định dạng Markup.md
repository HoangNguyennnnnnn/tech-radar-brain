---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- DARL
- Document-to-Markup
- Sliding Diffusion Block
- Look-Ahead Diffusion
- MLLM
updated: '2026-12-29'
status: draft
source_count: 1
---

# Khung giải mã DARL cho nhiệm vụ chuyển đổi tài liệu sang định dạng Markup

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- DARL kết hợp giải mã tự phản hồi (AR) và giải mã khuếch tán (Diffusion) để tăng tốc chuyển đổi tài liệu sang markup.
- Tích hợp Khối Khuếch tán Trượt (SDB) nhằm duy trì tiền tố AR chuẩn xác kết hợp đoán nhận song song các token tương lai.
- Sử dụng thuật toán OMTG và DTPO để tối ưu hóa quỹ đạo khuếch tán rời rạc dựa trên trạng thái thời gian thực.
- Giúp tăng tốc độ xử lý lên đến 2,3 lần trong khi vẫn duy trì hoặc vượt độ chính xác của các mô hình AR tiên tiến trên OmniDocBench-1.5.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung giải mã DARL cho nhiệm vụ chuyển đổi tài liệu sang định dạng Markup (chi tiết)|Khung giải mã DARL cho nhiệm vụ chuyển đổi tài liệu sang định dạng Markup — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_DARL_Efficient_Document-to-Mar|DARL: Efficient Document-to-Markup Generation via Look-Ahead Diffusion Trajectory Sampling]] · [link](https://arxiv.org/abs/2612.30164) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung SafeDarwin tiến hóa bộ nhớ an toàn ngữ cảnh cho VLM (chi tiết)]]
- [[Radar — Chuỗi Thời gian & Phát hiện Bất thường]]