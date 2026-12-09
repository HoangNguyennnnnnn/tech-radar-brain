---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-04'
---

# Thư viện lập trình và hạ tầng phần mềm mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thư viện lập trình và hạ tầng phần mềm mã nguồn mở]] · 8 nguồn · 🗓 2026-09-03

## Tổng hợp đầy đủ

- **[[Radar — Hạ tầng Triển khai và Giám sát Sức khỏe GPU trên Đám mây|Hạ tầng triển khai]] và lưu trữ**: `Dokploy` (1) là giải pháp PaaS (Platform as a Service) mã nguồn mở, miễn phí và tự lưu trữ (self-hostable) thay thế cho Vercel, Netlify và Heroku. Hỗ trợ triển khai ứng dụng (Node.js, PHP, Python, Go, v.v.), quản lý cơ sở dữ liệu (MySQL, PostgreSQL, MongoDB, Redis, v.v.), sao lưu tự động, Docker Compose, Docker Swarm (Multi Node) và tích hợp sẵn Traefik để định tuyến và cân bằng tải. `Stalwart` (6) là máy chủ email và cộng tác tất cả trong một viết bằng Rust, hỗ trợ đầy đủ các giao thức IMAP, JMAP, SMTP, CalDAV, CardDAV, WebDAV và các tiêu chuẩn bảo mật như DMARC, DKIM, SPF, DANE, MTA-STS.
- **Truyền phát tin nhắn và tìm kiếm hiệu năng cao**: `Apache Iggy` (38) là nền tảng truyền phát tin nhắn (message streaming) lưu trữ bền vững viết bằng Rust. Đạt hiệu năng cực cao (hàng triệu tin nhắn/giây) nhờ kiến trúc thread-per-core shared-nothing, sử dụng io_uring và compio cho các tác vụ I/O cấp thấp mà không cần bộ thu gom rác (GC). Hỗ trợ các giao thức QUIC, WebSocket, TCP và HTTP. `Meilisearch` (39) là công cụ tìm kiếm tốc độ cao hỗ trợ tìm kiếm lai (hybrid search - kết hợp tìm kiếm ngữ nghĩa và toàn văn) với thời gian phản hồi dưới 50ms.
- **Thư viện lập trình hiện đại**:
  - `Rig` (12): Thư viện Rust giúp xây dựng các ứng dụng LLM mô-đun hóa và có khả năng mở rộng. Hỗ trợ quy trình agentic (multi-turn streaming, prompting), tích hợp thống nhất hơn 20 nhà cung cấp mô hình và hơn 10 kho lưu trữ vector, hỗ trợ WebAssembly (wasm32).
  - `vgpu` (57): Thư viện TypeScript WebGPU đa môi trường từ Vercel Labs. Cho phép nhập trực tiếp tệp `.wgsl` như mô-đun TypeScript, chạy cùng một mã shader trên trình duyệt, Node.js không đầu (Dawn-backed) và môi trường kiểm thử giả lập (mock).
  - `Servo` (10): Công cụ trình duyệt web song song (browser engine) dạng nguyên mẫu viết bằng Rust, hướng tới mục tiêu nhẹ và hiệu năng cao để nhúng vào các ứng dụng khác.
  - `Zod` (40): Thư viện xác thực lược đồ (schema validation) ưu tiên TypeScript với khả năng suy luận kiểu tĩnh, không có phụ thuộc bên ngoài và dung lượng siêu nhẹ (2kb gzipped).

---

## Nguồn (8)
- [[2026-09-03_radar_Dokploydokploy|Dokploy/dokploy]] · [link](https://github.com/Dokploy/dokploy)
- [[2026-09-03_radar_stalwartlabsstalwart|stalwartlabs/stalwart]] · [link](https://github.com/stalwartlabs/stalwart)
- [[2026-09-03_radar_servoservo|servo/servo]] · [link](https://github.com/servo/servo)
- [[2026-09-03_radar_0xPlaygroundsrig|0xPlaygrounds/rig]] · [link](https://github.com/0xPlaygrounds/rig)
- [[2026-09-01_radar_apacheiggy|apache/iggy]] · [link](https://github.com/apache/iggy)
- [[2026-09-01_radar_meilisearchmeilisearch|meilisearch/meilisearch]] · [link](https://github.com/meilisearch/meilisearch)
- [[2026-09-01_radar_colinhackszod|colinhacks/zod]] · [link](https://github.com/colinhacks/zod)
- [[2026-08-31_radar_vercel-labsvgpu|vercel-labs/vgpu]] · [link](https://github.com/vercel-labs/vgpu)

## Liên quan
- [[Radar — Công cụ Lập trình và Hạ tầng Hệ thống]]