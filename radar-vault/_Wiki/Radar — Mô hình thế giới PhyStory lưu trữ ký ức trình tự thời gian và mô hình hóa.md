---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- PhyStory
- Egocentric World Model
- FlowDelta
- CausalStream
- Nhớ theo trình tự thời gian
- WMData
updated: '2026-12-30'
status: draft
source_count: 1
---

# Mô hình thế giới PhyStory lưu trữ ký ức trình tự thời gian và mô hình hóa

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Ra mắt PhyStory, mô hình thế giới egocentric mã nguồn mở 5B tham số giữ nguyên lịch sử trình tự thời gian trong ngữ cảnh.
- Xử lý các đoạn video 30 fps với khả năng truy xuất lên tới 2.048 khung hình quá khứ (khoảng 17 phút) kèm thông tin góc quay, khung xương bàn tay và mốc thời gian.
- Kiến trúc kết hợp: lớp chú ý tuyến tính FlowDelta giữ trạng thái và các lớp sparse-block truy xuất chi tiết.
- Sử dụng phương pháp CausalStream để cất nén thành mô hình 3 bước (3-step) chạy nhanh hơn thời gian thực ở độ phân giải 480p trên GPU NVIDIA B300 và Moore Threads S5000.
- Vượt mặt Seedance 2.0 19 điểm trên LotusTea-Bench và xếp hạng 1 trên WorldOracle Human Hand và WorldMemBench.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình thế giới PhyStory lưu trữ ký ức trình tự thời gian và mô hình hóa (chi tiết)|Mô hình thế giới PhyStory lưu trữ ký ức trình tự thời gian và mô hình hóa — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_PhyStory_Technical_Report_Pers|PhyStory Technical Report: Persistent Chronological Memory and Real-Time Egocentric World Modeling]] · [link](https://arxiv.org/abs/2612.42818) · 📅 Tue, 29 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — StateFlow- Mô hình hóa trạng thái ngoài tầm nhìn trong Video World Model (chi tiết)]]
- [[Radar — StateFlow- Mô hình hóa trạng thái ngoài tầm nhìn trong Video World Model]]