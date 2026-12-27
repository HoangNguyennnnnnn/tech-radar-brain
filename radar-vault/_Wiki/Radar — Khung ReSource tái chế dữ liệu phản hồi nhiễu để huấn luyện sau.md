---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- ReSource
- Preference Data Recycling
- Post-Training
- Instruction Generation
updated: '2026-12-27'
status: draft
source_count: 1
---

# Khung ReSource tái chế dữ liệu phản hồi nhiễu để huấn luyện sau

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất khung ReSource nhằm "tái chế" các dữ liệu phản hồi (preference data) bị loại bỏ do chứa nhiễu thay vì vứt bỏ hoàn toàn.
- Sử dụng các truy vấn nhiễu làm nguồn để tạo ra các tác vụ huấn luyện mới, giữ lại mối liên hệ ngữ cảnh cốt lõi.
- Bộ tạo chỉ dẫn (instruction generator) được tối ưu hóa dựa trên chất lượng phản hồi sinh ra để làm tiêu chuẩn chọn lựa.
- Tái chế dữ liệu giúp cải thiện liên tục hiệu suất hạ nguồn trên 3 bộ benchmark so với việc chỉ dùng dữ liệu gốc chưa qua xử lý.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung ReSource tái chế dữ liệu phản hồi nhiễu để huấn luyện sau (chi tiết)|Khung ReSource tái chế dữ liệu phản hồi nhiễu để huấn luyện sau — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Beyond_Selection_Recycling_Noi|Beyond Selection: Recycling Noisy Real-World Preference Data for Post-Training]] · [link](https://arxiv.org/abs/2612.31639) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT)]]
- [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện]]
- [[Radar — Cơ chế tiền huấn luyện dữ liệu AI viết lại (Synthetic Rewriting)]]