---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-20
---

# Phát triển Web, Cơ sở dữ liệu & Giám sát hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát triển Web, Cơ sở dữ liệu & Giám sát hệ thống]] · 9 nguồn · 🗓 2026-09-20

## Tổng hợp đầy đủ

- **OpenObserve (O2)**: Nền tảng quan sát đám mây hợp nhất cho log, metric, trace, RUM và [[Radar — Giám sát & Đánh giá LLM (LLM Observability)|LLM observability]]. Triển khai dưới dạng một file thực thi duy nhất (single binary), sử dụng lưu trữ cột Parquet giúp tối ưu hóa chi phí vượt trội so với Elasticsearch hay Splunk.
- **celld (Deno)**: Cho phép chạy các ứng dụng Wrangler hiện có trên máy cục bộ hoặc máy chủ riêng. Mỗi Durable Object hoạt động như một "cell" (máy chủ định danh với DB SQLite riêng). celld lưu trạng thái dài hạn trong các bucket S3/GCS/Azure mà không cần mặt phẳng điều khiển phức tạp hay dịch vụ đồng thuận.
- **Supabase**: Nền tảng phát triển dựa trên [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]], cung cấp đầy đủ các tính năng: Auth, Auto-generated APIs (REST/GraphQL), Realtime subscriptions, Database/Edge Functions, File Storage và bộ công cụ AI Vector.
- **Cube Core**: Lớp ngữ nghĩa độc lập giúp định nghĩa các chỉ số (metrics), chiều dữ liệu (dimensions) và quy tắc truy cập một lần trong mã nguồn, sau đó cung cấp qua [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]], REST và GraphQL API cho các công cụ BI hoặc AI Agent hạ nguồn. Tích hợp sẵn công cụ lưu trữ đệm quan hệ để đạt độ trễ dưới 1 giây.
- **Cilium**: Giải pháp bảo mật, quan sát và kết nối mạng dựa trên eBPF cho Kubernetes, có khả năng thay thế hoàn toàn kube-proxy nhờ bảng băm hiệu năng cao trong nhân Linux.
- **Công cụ hỗ trợ phát triển**:
  - **Vitest**: Khung kiểm thử thế hệ mới chạy trên Vite, hỗ trợ ESM, TS/JSX và chế độ watch thông minh.
  - **GitDiagram**: Dịch vụ trực quan hóa cấu trúc thư mục và mã nguồn của bất kỳ kho lưu trữ GitHub nào thành sơ đồ kiến trúc tương tác thời gian thực.
  - **[[Radar — Phát triển Web, Cơ sở dữ liệu & Giám sát hệ thống|Sentry]]**: Nền tảng theo dõi lỗi và giám sát hiệu năng ứng dụng hỗ trợ hầu hết các ngôn ngữ và SDK phổ biến.
  - **GitHub Desktop**: Ứng dụng khách Electron/React chính thức giúp đơn giản hóa các thao tác Git trực quan.

---

## Nguồn (9)
- [[2026-09-20_radar_getsentrysentry|getsentry/sentry]] · [link](https://github.com/getsentry/sentry)
- [[2026-09-20_radar_ahmedkhaleel2004gitdiagram|ahmedkhaleel2004/gitdiagram]] · [link](https://github.com/ahmedkhaleel2004/gitdiagram)
- [[2026-09-19_radar_vitest-devvitest|vitest-dev/vitest]] · [link](https://github.com/vitest-dev/vitest)
- [[2026-09-19_radar_denolandcelld|denoland/celld]] · [link](https://github.com/denoland/celld)
- [[2026-09-19_radar_ciliumcilium|cilium/cilium]] · [link](https://github.com/cilium/cilium)
- [[2026-09-19_radar_cube-jscube|cube-js/cube]] · [link](https://github.com/cube-js/cube)
- [[2026-09-18_radar_supabasesupabase|supabase/supabase]] · [link](https://github.com/supabase/supabase)
- [[2026-09-18_radar_openobserveopenobserve|openobserve/openobserve]] · [link](https://github.com/openobserve/openobserve)
- [[2026-09-18_radar_desktopdesktop|desktop/desktop]] · [link](https://github.com/desktop/desktop)