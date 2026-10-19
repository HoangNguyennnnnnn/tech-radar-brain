---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-19'
---

# Hạ tầng Blockchain và Giao thức Cầu nối Web3 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Blockchain và Giao thức Cầu nối Web3]] · 2 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Mở rộng [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung|Ethereum]]**: `Base` cam kết hỗ trợ các nhà phát triển thông qua các chương trình tài trợ (đã trao cho hơn 1.000 nhà xây dựng). Dự án cung cấp công cụ `baseup` để cài đặt các tệp thực thi nhị phân và phát hành các bản vá lỗi anvil/forge lên GHCR (`base-anvil`) để phục vụ kiểm thử hạ nguồn.
- **Cầu nối bảo mật ZK**: `Union` triển khai giao thức IBC (Inter-Blockchain Communication) để tương thích với hệ sinh thái Cosmos và kết nối với các chuỗi EVM như Ethereum, Berachain, Arbitrum. Các thành phần cốt lõi bao gồm: `uniond` (nút mạng bằng Go), `galoisd` (bộ chứng minh ZK bằng Go Gnark), `voyager` (bộ chuyển tiếp đa hệ sinh thái bằng Rust), và bộ SDK TypeScript để tương tác với giao thức. Toàn bộ cấu hình và nâng cấp hợp đồng sẽ được kiểm soát bởi quản trị phi tập trung (decentralized governance).

## Nguồn (2)
- [[2026-08-16_radar_basebase|base/base]] · [link](https://github.com/base/base)
- [[2026-08-16_radar_unionlabsunion|unionlabs/union]] · [link](https://github.com/unionlabs/union)

## Liên quan
- [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung]]