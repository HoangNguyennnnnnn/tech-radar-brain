---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-30'
---

# Công cụ Lập trình & Phát triển Phần mềm bằng Rust — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Lập trình & Phát triển Phần mềm bằng Rust]] · 11 nguồn · 🗓 2026-08-29

## Tổng hợp đầy đủ

- **[[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ|dbt Core]] v2.0 (beta)**: Được viết lại hoàn toàn bằng Rust, đóng vai trò là nền tảng của Fusion engine. Cải thiện đáng kể tốc độ phân tích và biên dịch dự án, đồng thời tạo ra các artifact định dạng Parquet dễ dàng truy vấn.
- **Apache DataFusion**: Công cụ truy vấn SQL mở rộng viết bằng Rust, sử dụng Apache Arrow làm định dạng bộ nhớ trong, hỗ trợ xử lý dữ liệu dạng cột, đa luồng và vector hóa.
- **Iroh**: Thư viện mạng cho phép kết nối trực tiếp giữa các thiết bị bằng khóa công khai (public key) thay vì IP, tích hợp sẵn QUIC, NAT traversal và truyền dữ liệu blob BLAKE3.
- **Tailcat**: Công cụ dòng lệnh và thư viện Go do Tailscale phát triển, hoạt động tương tự netcat nhưng chạy trên lớp dữ liệu mã hóa WireGuard của Tailscale mà không cần lớp điều khiển (control plane) hay tài khoản Tailscale.
- **Helix**: Trình soạn thảo văn bản lấy cảm hứng từ Kakoune và Neovim, hỗ trợ đa con trỏ (multiple selections), phân tích cú pháp thông minh qua tree-sitter và đang thử nghiệm bộ dựng hình tùy chỉnh qua wgpu.
- **Apache OpenDAL**: Lớp truy cập dữ liệu mở (Open Data Access Layer) giúp các ngôn ngữ lập trình truy cập thống nhất vào các dịch vụ lưu trữ đám mây, tệp tin và cơ sở dữ liệu với chi phí tối thiểu (zero-cost core).
- **Deno**: Runtime hiện đại cho JavaScript, TypeScript và WebAssembly viết bằng Rust, V8 và Tokio, tích hợp sẵn các thiết lập bảo mật mặc định.
- **Bore**: Công cụ CLI đơn giản bằng Rust giúp tạo tunnel TCP từ localhost ra ngoài internet công cộng, vượt qua tường lửa NAT.
- **Zoxide**: Lệnh `cd` thông minh viết bằng Rust, tự động ghi nhớ các thư mục thường xuyên truy cập để hỗ trợ di chuyển nhanh.
- **[[Radar — Hệ sinh thái lập trình Rust & Công cụ hệ thống|Sniffnet]]**: Ứng dụng giám sát lưu lượng mạng đa nền tảng viết bằng Rust với giao diện trực quan, hỗ trợ xuất báo cáo PCAP và theo dõi thời gian thực.
- **Bevy**: Game engine hướng dữ liệu đơn giản viết bằng Rust, sử dụng mô hình Entity Component System (ECS).

## Nguồn (11)
- [[2026-08-29_radar_bevyenginebevy|bevyengine/bevy]] · [link](https://github.com/bevyengine/bevy)
- [[2026-08-29_radar_apachedatafusion|apache/datafusion]] · [link](https://github.com/apache/datafusion)
- [[2026-08-29_radar_dbt-labsdbt-core|dbt-labs/dbt-core]] · [link](https://github.com/dbt-labs/dbt-core)
- [[2026-08-29_radar_ekzhangbore|ekzhang/bore]] · [link](https://github.com/ekzhang/bore)
- [[2026-08-29_radar_helix-editorhelix|helix-editor/helix]] · [link](https://github.com/helix-editor/helix)
- [[2026-08-29_radar_tailscaletailcat|tailscale/tailcat]] · [link](https://github.com/tailscale/tailcat)
- [[2026-08-28_radar_n0-computeriroh|n0-computer/iroh]] · [link](https://github.com/n0-computer/iroh)
- [[2026-08-28_radar_apacheopendal|apache/opendal]] · [link](https://github.com/apache/opendal)
- [[2026-08-28_radar_denolanddeno|denoland/deno]] · [link](https://github.com/denoland/deno)
- [[2026-08-28_radar_ajeetdsouzazoxide|ajeetdsouza/zoxide]] · [link](https://github.com/ajeetdsouza/zoxide)
- [[2026-08-28_radar_GyulyVGCsniffnet|GyulyVGC/sniffnet]] · [link](https://github.com/GyulyVGC/sniffnet)

## Liên quan
- [[Radar — Cơ sở dữ liệu, Xử lý dữ liệu & Hạ tầng lưu trữ]]