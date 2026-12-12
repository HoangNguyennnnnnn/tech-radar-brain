---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-20'
---

# Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust]] · 10 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **Tái cấu trúc hạ tầng dữ liệu**: dbt v2.0 đánh dấu bước chuyển dịch lớn khi viết lại hoàn toàn bằng Rust từ phiên bản v1 bằng Python. Phiên bản mới cải thiện đáng kể thời gian parse/compile và xuất ra các artifact định dạng [[Radar — Bộ kiểm thử recall-eval cho công cụ bộ nhớ của Agent lập trình|Parquet]] dễ truy vấn. [[Radar — Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust|TiKV]] là cơ sở dữ liệu key-value phân tán, tuân thủ ACID, được viết bằng Rust dựa trên thuật toán đồng thuận Raft (dự án đã tốt nghiệp của CNCF).
- **Hạ tầng Robot & Truyền thông**: Dora-rs 1.0 sử dụng giao thức Zenoh SHM (Shared Memory) cho phép các node truyền dữ liệu trực tiếp qua bộ nhớ chia sẻ không cần sao chép (zero-copy), giảm thiểu độ trễ và tăng băng thông cho các payload lớn từ 4KB đến 4MB, tối ưu cho ứng dụng robot thời gian thực.
- **Công cụ Web & Hệ thống**: Rspack là bộ đóng gói (bundler) viết bằng Rust tương thích với hệ sinh thái webpack, mang lại tốc độ HMR cực nhanh cho các dự án lớn. uutils/[[Radar — Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust|coreutils]] là dự án tái triển khai GNU [[Radar — Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust|coreutils]] xuyên nền tảng bằng Rust, hướng tới việc thay thế hoàn toàn bản gốc với thông báo lỗi chi tiết hơn. Pangolin (SASE platform) sử dụng WireGuard để cung cấp giải pháp kết nối bảo mật mã nguồn mở.
- **Tiện ích dòng lệnh**: ripgrep (rg) và fd tiếp tục là những công cụ tìm kiếm tệp và nội dung siêu nhanh nhờ khả năng duyệt thư mục song song. OmnySSH cung cấp giao diện TUI viết bằng Rust để quản lý hàng loạt kết nối SSH, SFTP trực quan mà không cần telemetry hay tài khoản.

## Nguồn (10)
- [[2026-09-19_radar_fosrlpangolin|fosrl/pangolin]] · [link](https://github.com/fosrl/pangolin)
- [[2026-09-19_radar_tikvtikv|tikv/tikv]] · [link](https://github.com/tikv/tikv)
- [[2026-09-19_radar_BurntSushiripgrep|BurntSushi/ripgrep]] · [link](https://github.com/BurntSushi/ripgrep)
- [[2026-09-19_radar_eclipse-zenohzenoh|eclipse-zenoh/zenoh]] · [link](https://github.com/eclipse-zenoh/zenoh)
- [[2026-09-19_radar_web-infra-devrspack|web-infra-dev/rspack]] · [link](https://github.com/web-infra-dev/rspack)
- [[2026-09-18_radar_sharkdpfd|sharkdp/fd]] · [link](https://github.com/sharkdp/fd)
- [[2026-09-18_radar_uutilscoreutils|uutils/coreutils]] · [link](https://github.com/uutils/coreutils)
- [[2026-09-18_radar_timhartmann7omnyssh|timhartmann7/omnyssh]] · [link](https://github.com/timhartmann7/omnyssh)
- [[2026-09-18_radar_dbt-labsdbt|dbt-labs/dbt]] · [link](https://github.com/dbt-labs/dbt)
- [[2026-09-18_radar_dora-rsdora|dora-rs/dora]] · [link](https://github.com/dora-rs/dora)

## Liên quan
- [[Radar — Công cụ Lập trình & Hạ tầng hiệu năng cao bằng Rust]]