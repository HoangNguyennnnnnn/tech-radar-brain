---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-19
---

# Công nghệ Blockchain và Cầu nối phi tập trung — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung]] · 3 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Hợp đồng thông minh tích hợp AI**: Dự án mẫu của `GenLayer` triển khai một trò chơi cá cược bóng đá sử dụng hợp đồng thông minh có khả năng kết nối web và tích hợp LLM. Dự án bao gồm các bài kiểm tra in-memory nhanh (direct mode), kiểm tra tích hợp với GenLayer Studio và giao diện Next.js 15 hoàn chỉnh.
- **Cầu nối bảo mật cao**: `Union` là lớp hạ tầng zero-knowledge hiệu năng cao phục vụ truyền thông điệp chung, chuyển tài sản và DeFi. Giao thức dựa trên xác minh đồng thuận (Consensus Verification), không phụ thuộc vào bên thứ ba, oracle hay multi-sig. Union triển khai IBC để tương thích với các chuỗi Cosmos và kết nối với các chuỗi EVM như Ethereum, Berachain, Arbitrum. Các thành phần chính bao gồm node uniond (Go), prover galoisd (Go Gnark) và relayer voyager (Rust).
- **Hạ tầng Layer 2**: `Base` là nền tảng [[Radar — Hạ tầng Blockchain và Giao thức Cầu nối Web3|rollup]] phi tập trung được xây dựng trên [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung|Ethereum]]. Dự án cung cấp các công cụ và tài liệu hướng dẫn chạy node, triển khai ứng dụng và gói Base Anvil phục vụ kiểm thử downstream. Base cam kết hỗ trợ các nhà phát triển thông qua các chương trình tài trợ (grants) cho hơn 1.000 nhà xây dựng.

## Nguồn (3)
- [[2026-08-19_radar_genlayerlabsgenlayer-project-b|genlayerlabs/genlayer-project-boilerplate]] · [link](https://github.com/genlayerlabs/genlayer-project-boilerplate)
- [[2026-08-16_radar_unionlabsunion|unionlabs/union]] · [link](https://github.com/unionlabs/union)
- [[2026-08-16_radar_basebase|base/base]] · [link](https://github.com/base/base)