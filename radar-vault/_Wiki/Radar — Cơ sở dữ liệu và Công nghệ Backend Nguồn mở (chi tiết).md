---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-02
---

# Cơ sở dữ liệu và Công nghệ Backend Nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu và Công nghệ Backend Nguồn mở]] · 8 nguồn · 🗓 2026-08-02

## Tổng hợp đầy đủ

- **Đột phá trong kiến trúc cơ sở dữ liệu**:
  - **[[Radar — Cơ sở dữ liệu và Công nghệ Backend Nguồn mở|Turso]]** (bài 17) hướng tới mục tiêu trở thành "[[Radar — Hạ tầng & Framework phát triển phần mềm|LLVM]] của thế giới cơ sở dữ liệu" bằng cách sử dụng một lõi ảo hóa duy nhất (VDBE) nhưng hỗ trợ nhiều ngôn ngữ truy vấn. Hiện tại, ngoài SQLite, Turso đã thử nghiệm thành công frontend [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]].
  - **SpacetimeDB** (bài 57) giới thiệu kiến trúc độc đáo: nhà phát triển viết schema và logic bằng Rust, C#, TS hoặc C++, sau đó biên dịch và chạy trực tiếp bên trong DB. Trình khách (client) kết nối thẳng tới DB, loại bỏ hoàn toàn nhu cầu về web server, container hay Kubernetes trung gian.
- **Hạ tầng Backend và CMS thế hệ mới**:
  - **Appwrite** (bài 2) tích hợp sẵn xác thực (Auth), cơ sở dữ liệu, lưu trữ, hàm đám mây (Functions) và hosting trong một nền tảng duy nhất, hỗ trợ cả bản tự vận hành ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]).
  - **[[Radar — Cơ sở dữ liệu và Công nghệ Backend Nguồn mở|Strapi]]** (bài 47) tích hợp lớp [[Radar — Cơ sở dữ liệu và Công nghệ Backend Nguồn mở|Strapi]] AI để tự động hóa việc mô hình hóa nội dung, dịch thuật và tạo văn bản thay thế cho ảnh (alt text).
  - **Directus** (bài 49) cung cấp Studio quản lý trực quan và trợ lý AI Assistant hỗ trợ thao tác trực tiếp trên nội dung.
  - **Hasura V3** (bài 50) hỗ trợ kết nối PostgreSQL, MongoDB, ClickHouse, MS SQL Server và cho phép viết logic tùy biến qua các bộ SDK kết nối bằng TypeScript, Python, Go.
  - **Cube Core** (bài 12) là lớp ngữ nghĩa headless, định nghĩa các chỉ số (metrics) và quy tắc truy cập một lần bằng code, sau đó cung cấp qua SQL, REST và GraphQL cho các công cụ BI hoặc [[AI Agent]] tiêu thụ mà không cần định nghĩa lại.
  - **Stalwart** (bài 21) cung cấp giải pháp máy chủ email và cộng tác toàn diện viết bằng Rust, hỗ trợ đầy đủ các giao thức hiện đại như JMAP, IMAP4, SMTP, CalDAV, CardDAV và WebDAV.

---

## Nguồn (8)
- [[2026-08-02_radar_appwriteappwrite|appwrite/appwrite]] · [link](https://github.com/appwrite/appwrite)
- [[2026-08-02_radar_cube-jscube|cube-js/cube]] · [link](https://github.com/cube-js/cube)
- [[2026-08-02_radar_tursodatabaseturso|tursodatabase/turso]] · [link](https://github.com/tursodatabase/turso)
- [[2026-08-02_radar_stalwartlabsstalwart|stalwartlabs/stalwart]] · [link](https://github.com/stalwartlabs/stalwart)
- [[2026-08-01_radar_strapistrapi|strapi/strapi]] · [link](https://github.com/strapi/strapi)
- [[2026-08-01_radar_directusdirectus|directus/directus]] · [link](https://github.com/directus/directus)
- [[2026-08-01_radar_hasuragraphql-engine|hasura/graphql-engine]] · [link](https://github.com/hasura/graphql-engine)
- [[2026-08-01_radar_clockworklabsSpacetimeDB|clockworklabs/SpacetimeDB]] · [link](https://github.com/clockworklabs/SpacetimeDB)