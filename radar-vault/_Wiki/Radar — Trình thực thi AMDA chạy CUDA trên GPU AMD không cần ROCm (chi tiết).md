---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-18'
---

# Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Radar — Trình thực thi AMDA chạy CUDA trên GPU AMD không cần ROCm|AMDA]] giới thiệu giải pháp chạy trực tiếp các tệp nhị phân CUDA, cuBLAS, cuBLASLt, NCCL, NVML chưa qua sửa đổi trên phần cứng GPU AMD. Khác với giải pháp chính thức từ nhà sản xuất đòi hỏi cài đặt bộ phần mềm ROCm dung lượng lớn (10–25 GB), AMDA được viết hoàn toàn bằng Rust (chỉ dùng thư viện chuẩn `std`), đóng gói toàn bộ runtime trong một tệp nhị phân duy nhất chỉ khoảng 7–12 MiB.

Công cụ này hoạt động bằng cách chèn thư viện tương thích qua `LD_LIBRARY_PATH` và tương tác trực tiếp với giao diện kernel Linux (driver `/dev/kfd`). AMDA đã nhúng sẵn 42 module HSACO tương thích với nhiều dòng GPU AMD, hỗ trợ chạy ngay các mô hình LLM phổ biến như llama.cpp hay các chương trình biên dịch từ CUDA sm_61 đến sm_90 mà không cần biên dịch lại mã nguồn.

---

## Nguồn (1)
- [[2026-12-17_radar_Show_HN_AMDA_Run_CUDA_Binaries|Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)]] · [link](https://github.com/cleett/amda) · 📅 Tue, 15 Dec 2026 15:21:50 +0000

## Liên quan
- [[Radar — Tối ưu hóa kiến trúc ứng dụng OpenCode với ngôn ngữ Rust]]