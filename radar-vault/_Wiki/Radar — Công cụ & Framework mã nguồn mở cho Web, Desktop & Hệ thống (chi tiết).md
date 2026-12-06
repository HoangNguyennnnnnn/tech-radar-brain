---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-03
---

# Công cụ & Framework mã nguồn mở cho Web, Desktop & Hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ & Framework mã nguồn mở cho Web, Desktop & Hệ thống]] · 15 nguồn · 🗓 2026-08-03

## Tổng hợp đầy đủ

- **Framework & Công cụ Web**:
  - *[[Radar — Công cụ & Framework mã nguồn mở cho Web, Desktop & Hệ thống|Vue.js]] Core*: Framework [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]] lũy tiến do Evan You sáng lập tiếp tục nhận được sự đóng góp lớn từ cộng đồng mã nguồn mở dưới giấy phép MIT.
  - *styled-components*: Thư viện CSS-in-JS phổ biến cho React hỗ trợ Server Components, streaming SSR và React Native với kích thước nén dưới 13kB.
  - *Sätteri*: Công cụ xử lý Markdown và MDX hiệu năng cao viết bằng Rust và TypeScript, hỗ trợ biên dịch MDX sang JS thông qua trình biên dịch tối ưu hóa.
  - *FingerprintJS*: Thư viện tạo dấu vân tay trình duyệt (browser fingerprinting) phía máy khách giúp xác định định danh khách truy cập ngay cả trong chế độ ẩn danh.
- **Động cơ trình duyệt & Cơ sở dữ liệu**:
  - *Servo*: Dự án động cơ trình duyệt song song, gọn nhẹ viết bằng Rust, hiện hỗ trợ macOS, Linux, Windows, OpenHarmony và Android 64-bit.
  - *Turso*: Cơ sở dữ liệu SQL viết bằng Rust tương thích với SQLite, hoạt động như một máy ảo biên dịch SQL thành bytecode. Turso đang thử nghiệm tích hợp frontend [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] để hỗ trợ giao thức và phương ngữ của [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] trên cùng một lõi.
  - *Polkadot SDK*: Cung cấp các thành phần cần thiết (Substrate, FRAME, Cumulus, XCM) để xây dựng trên mạng lưới blockchain đa chuỗi Polkadot, hỗ trợ biên dịch WASM và PolkaVM.
- **Hạ tầng & Máy chủ**:
  - *Stalwart*: Máy chủ email và cộng tác viết bằng Rust hỗ trợ đầy đủ các giao thức hiện đại (JMAP, IMAP4, POP3, SMTP, CalDAV, CardDAV, WebDAV) tích hợp sẵn các cơ chế xác thực thư (DMARC, DKIMv2, SPF, ARC).
  - *Appwrite*: Nền tảng phát triển tất cả trong một (BaaS) cung cấp hạ tầng đám mây cho web, di động và ứng dụng AI bao gồm Auth, Databases, Storage, Functions, Messaging và Hosting.
- **Quản lý Container & IoT**:
  - *Podman Desktop*: Công cụ đồ họa miễn phí giúp nhà phát triển xây dựng, quản lý và triển khai container cũng như Kubernetes cục bộ.
  - *Portainer*: Nền tảng quản lý Docker, Swarm, Kubernetes và môi trường ACI thông qua giao diện đồ họa thông minh hoặc API.
  - *Zigbee2MQTT*: Cầu nối giúp loại bỏ các bộ điều khiển Zigbee độc quyền của nhà sản xuất, chuyển đổi các sự kiện thiết bị Zigbee sang giao thức MQTT để tích hợp vào hệ thống nhà thông minh (Home Assistant, Domoticz, v.v.).
- **Ứng dụng Desktop & Trình soạn thảo**:
  - *GPUI Component*: Bộ sưu tập hơn 60 thành phần giao diện người dùng (UI) đa nền tảng viết bằng Rust sử dụng thư viện GPUI của Zed, hỗ trợ kết xuất Markdown, HTML và tích hợp trình soạn thảo mã hiệu năng cao.
  - *MarkText*: Trình soạn thảo Markdown mã nguồn mở trực quan (WYSIWYG) tập trung vào tốc độ và khả năng sử dụng cho Linux, macOS và Windows.
  - *Fresh*: Trình soạn thảo văn bản và IDE chạy trên Terminal mang trải nghiệm của VS Code và Sublime Text vào dòng lệnh mà không cần cấu hình phức tạp.
  - *bat*: Công cụ thay thế lệnh `cat` truyền thức viết bằng Rust, bổ sung tính năng tô sáng cú pháp (syntax highlighting) và tích hợp Git.
  - *Invidious*: Giao diện front-end thay thế cho YouTube mã nguồn mở, không quảng cáo, không theo dõi và không yêu cầu JavaScript.
  - *GitHub Actions Starter Workflows*: Kho lưu trữ các luồng công việc mẫu giúp người dùng bắt đầu nhanh với GitHub Actions. GitHub thông báo tạm dừng nhận đóng góp từ cộng đồng cho kho lưu trữ này để tập trung nguồn lực vào các mảng chiến lược khác của Actions.

---

## Nguồn (15)
- [[2026-08-03_radar_marktextmarktext|marktext/marktext]] · [link](https://github.com/marktext/marktext)
- [[2026-08-03_radar_actionsstarter-workflows|actions/starter-workflows]] · [link](https://github.com/actions/starter-workflows)
- [[2026-08-03_radar_vuejscore|vuejs/core]] · [link](https://github.com/vuejs/core)
- [[2026-08-03_radar_servoservo|servo/servo]] · [link](https://github.com/servo/servo)
- [[2026-08-03_radar_sharkdpbat|sharkdp/bat]] · [link](https://github.com/sharkdp/bat)
- [[2026-08-03_radar_iv-orginvidious|iv-org/invidious]] · [link](https://github.com/iv-org/invidious)
- [[2026-08-02_radar_usekaneokaneo|usekaneo/kaneo]] · [link](https://github.com/usekaneo/kaneo)
- [[2026-08-02_radar_tursodatabaseturso|tursodatabase/turso]] · [link](https://github.com/tursodatabase/turso)
- [[2026-08-02_radar_stalwartlabsstalwart|stalwartlabs/stalwart]] · [link](https://github.com/stalwartlabs/stalwart)
- [[2026-08-02_radar_sinelawfresh|sinelaw/fresh]] · [link](https://github.com/sinelaw/fresh)
- [[2026-08-02_radar_paritytechpolkadot-sdk|paritytech/polkadot-sdk]] · [link](https://github.com/paritytech/polkadot-sdk)
- [[2026-08-02_radar_podman-desktoppodman-desktop|podman-desktop/podman-desktop]] · [link](https://github.com/podman-desktop/podman-desktop)
- [[2026-08-02_radar_portainerportainer|portainer/portainer]] · [link](https://github.com/portainer/portainer)
- [[2026-08-02_radar_longbridgegpui-component|longbridge/gpui-component]] · [link](https://github.com/longbridge/gpui-component)
- [[2026-08-02_radar_fingerprintjsfingerprintjs|fingerprintjs/fingerprintjs]] · [link](https://github.com/fingerprintjs/fingerprintjs)