---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- gpucc
- devmp
- CUDA C Compiler
- VMProtect
- De-virtualization
updated: '2026-12-31'
status: draft
source_count: 2
---

# Công cụ biên dịch GPU và giải mã ngược mã nguồn

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-31

## Điểm chính

- **gpucc (Bài 34)**: Trình biên dịch C99/GNU-C thử nghiệm chạy toàn bộ pipeline (lexing, parsing, IR, codegen) trên GPU NVIDIA via CUDA.
- CPU host chỉ thực hiện nhiệm vụ copy dữ liệu nguồn vào VRAM và ghi file ELF64 ra đĩa.
- **devmp (Bài 50)**: Công cụ chuyển đổi các hàm bị ảo hóa bởi VMProtect trở lại mã máy x64 native ban đầu.
- devmp xuất ra file thực thi `.devirt.exe` mà không làm thay đổi file gốc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công cụ biên dịch GPU và giải mã ngược mã nguồn (chi tiết)|Công cụ biên dịch GPU và giải mã ngược mã nguồn — chi tiết]]

## Nguồn (2)
- [[2026-12-31_radar_kklemongpucc|kklemon/gpucc]] · [link](https://github.com/kklemon/gpucc) · 📅 2026-12-25T22:15:27Z
- [[2026-12-31_radar_w1lliam1338devmp|w1lliam1338/devmp]] · [link](https://github.com/w1lliam1338/devmp) · 📅 2026-12-29T01:38:31Z

## Liên quan
- [[Radar — Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm]]
- [[Radar — Thư viện Giả lập Độ chính xác Số thực Dấu chấm động CCCL]]