---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-29'
---

# Cơ sở dữ liệu và Quản lý dữ liệu thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu và Quản lý dữ liệu thế hệ mới]] · 4 nguồn · 🗓 2026-09-27

## Tổng hợp đầy đủ

- **Cơ sở dữ liệu Đồ thị trên Object Storage**: `HydraDB` (tin 41) là cơ sở dữ liệu đồ thị phân tán viết bằng Rust, sử dụng SlateDB để lưu trữ bền vững trên S3, hỗ trợ truy vấn OpenCypher và GraphBLAS. `HelixDB` (tin 57) là cơ sở dữ liệu đồ thị-vector OLTP viết bằng Rust, tích hợp tìm kiếm vector và toàn văn (full-text search) trực tiếp trên [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|Object Storage]], giúp loại bỏ sự phức tạp khi phải sử dụng nhiều loại DB khác nhau cho ứng dụng AI.
- **Quản lý Tri thức và Bảo mật**: `llm-wiki-compiler` (tin 25) lấy cảm hứng từ mô hình LLM Wiki của Andrej Karpathy, giúp biên dịch các thư mục tài liệu thô thành wiki markdown có cấu trúc, hỗ trợ các gate vòng đời và workflow được định nghĩa sẵn. `OpenBao` (tin 11) là dự án được quản lý dưới nguyên tắc mã nguồn mở của OpenSSF, giúp mã hóa và lưu trữ an toàn các thông tin nhạy cảm (secrets) trước khi ghi xuống bộ nhớ bền vững.

## Nguồn (4)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
- [[2026-09-26_radar_atomicstratallm-wiki-compiler|atomicstrata/llm-wiki-compiler]] · [link](https://github.com/atomicstrata/llm-wiki-compiler)
- [[2026-09-24_radar_hydra-dbhydradb|hydra-db/hydradb]] · [link](https://github.com/hydra-db/hydradb)
- [[2026-09-22_radar_HelixDBhelix-db|HelixDB/helix-db]] · [link](https://github.com/HelixDB/helix-db)

## Liên quan
- [[Radar — Cơ sở dữ liệu, giao thức, bảo mật và hạ tầng mạng]]