---
aliases:
- Dual-loop Agent
- Function Block Diagram
- FBD
- PLC Programming
- CODESYS
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-27
---

# Khung Agent vòng lặp kép tự động tạo chương trình FBD trong công nghiệp

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt khung agent vòng lặp kép tự động sinh chương trình Sơ đồ khối chức năng (FBD) cho bộ điều khiển [[Radar — LLM cho tác vụ kỹ nghệ phần mềm — PLC công nghiệp, refactor, di chuyển API|PLC]] trong công nghiệp.
- Vòng lặp trong (Inner loop): Agent truy xuất định nghĩa khối và dựng đồ thị FBD có kiểu dữ liệu dưới sự bảo vệ của các quy tắc topology; biên dịch sang PLCopen XML.
- Vòng lặp ngoài (Outer loop): Phần mềm CODESYS nạp, biên dịch và chạy thực thi trên Soft PLC để test với các test-case; phản hồi lỗi cho agent tự sửa.
- Thử nghiệm thành công trên 294 tác vụ FBD công nghiệp mà không cần con người can thiệp.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung Agent vòng lặp kép tự động tạo chương trình FBD trong công nghiệp (chi tiết)|Khung Agent vòng lặp kép tự động tạo chương trình FBD trong công nghiệp — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_A_Dual-loop_Agentic_Framework_|A Dual-loop Agentic Framework for Automated Generation of Industrial FBD Programs]] · [link](https://arxiv.org/abs/2612.34216) · 📅 Tue, 22 Dec 2026 00:00:00 -0500