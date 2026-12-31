---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- AMDA
- AMD GPU
- CUDA
- Rust
- GPU Runtime
updated: '2026-12-31'
status: draft
source_count: 1
---

# Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- AMDA là trình thực thi và biên dịch GPU viết bằng Rust thuần, cho phép chạy tệp thực thi NVIDIA CUDA trên GPU AMD mà không cần bộ cài ROCm hay nvcc.
- Dung lượng bộ cài siêu nhẹ: 12,25 MiB (tar.gz) hoặc 7,02 MiB (gói .deb), thay vì bộ cài 10–25 GB của ROCm.
- Hỗ trợ các định dạng binary CUDA từ sm_61 đến sm_90 (như llama.cpp, các tệp .cu/PTX) thông qua cơ chế chèn `LD_LIBRARY_PATH`.
- Giao tiếp trực tiếp với Linux kernel qua `/dev/kfd`, hàng đợi HSA AQL 64-byte và PCIe/xGMI P2P.
- Đã tích hợp sẵn 42 module HSACO đa dạng cho các kiến trúc AMDGPU.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm (chi tiết)|Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_Show_HN_AMDA_Run_CUDA_Binaries|Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)]] · [link](https://github.com/cleett/amda) · 📅 Tue, 15 Dec 2026 15:21:50 +0000

## Liên quan
- [[Radar — Công cụ biên dịch GPU và giải mã ngược mã nguồn]]
- [[Radar — Tối ưu hóa kiến trúc ứng dụng OpenCode với ngôn ngữ Rust]]