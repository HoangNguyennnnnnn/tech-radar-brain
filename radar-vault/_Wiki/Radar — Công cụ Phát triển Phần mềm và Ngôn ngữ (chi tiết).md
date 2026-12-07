---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-01'
---

# Công cụ Phát triển Phần mềm và Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Phát triển Phần mềm và Ngôn ngữ]] · 7 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

[[Radar — Công cụ Lập trình & Hệ sinh thái Phát triển Phần mềm|Hệ sinh thái phát triển phần mềm]] tiếp tục chứng kiến sự ra đời của nhiều công cụ và framework mới, với ngôn ngữ Rust đóng vai trò quan trọng trong việc xây dựng các giải pháp hiệu suất cao.

**Dioxus** (19) là một framework ứng dụng fullstack cho phép phát triển ứng dụng web, desktop và mobile từ một codebase duy nhất. Với thiết lập không cần cấu hình, hot-reloading tích hợp và quản lý trạng thái dựa trên tín hiệu, Dioxus tận dụng Rust để cung cấp hiệu suất và độ tin cậy cao, tích hợp sâu với [[Radar — Công cụ Phát triển Phần mềm, Lưu trữ & Giám sát Hệ thống|axum]] cho các khả năng fullstack mạnh mẽ.

**[[Radar — Công cụ Phát triển Phần mềm và Ngôn ngữ|Oxc]]** (16) (Oxidation [[Radar — Ngôn ngữ Lập trình và Biên dịch|Compiler]]) là một bộ sưu tập các công cụ [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]] và [[Radar — Công cụ Lập trình, Tối ưu hóa và Đóng gói Ứng dụng|TypeScript]] hiệu suất cao được viết bằng Rust. Nó là một phần trong tầm nhìn của [[Radar — Công cụ phát triển Web hiệu năng cao dựa trên Rust|VoidZero]] về một chuỗi công cụ thống nhất, siêu nhanh cho [[Radar — Thách thức nguồn lực trong việc chuyển đổi mã nguồn ESLint sang Rust|JavaScript]]. Oxc cung cấp các công cụ như Parser, Transformer, Minifier, Resolver và Oxlint (linter), được sử dụng bởi các dự án lớn như [[Radar — Công cụ phát triển Web hiệu năng cao dựa trên Rust|Rolldown]] (bundler của [[Radar — Hệ sinh thái công cụ hiệu năng cao bằng ngôn ngữ Rust|Vite]]), Nuxt, Shopify và ByteDance.

**Verus** (11) là một công cụ để xác minh tính đúng đắn của code Rust. Các nhà phát triển có thể viết các đặc tả về những gì code của họ nên làm, và Verus sẽ kiểm tra tĩnh để đảm bảo code Rust luôn thỏa mãn các đặc tả đó. Verus đặc biệt hữu ích cho code cấp thấp, cho phép kiểm tra tính đúng đắn của code thao tác con trỏ thô.

**Quiche** (15) của Cloudflare là một triển khai của giao thức truyền tải QUIC và HTTP/3, được viết bằng Rust. Nó cung cấp API cấp thấp để xử lý các gói QUIC và trạng thái kết nối, được sử dụng rộng rãi trong mạng biên của Cloudflare, Android (cho DNS over HTTP/3) và có thể tích hợp vào curl.

Trong lĩnh vực công cụ hỗ trợ, **Harper** (32) của Automattic là một công cụ kiểm tra ngữ pháp tiếng Anh ngoại tuyến, riêng tư và nhanh chóng, được xây dựng bằng Rust. [[Radar — Công cụ hiệu năng cao bằng ngôn ngữ Rust|Harper]] giải quyết các vấn đề về chi phí, quyền riêng tư và hiệu suất của các công cụ kiểm tra ngữ pháp hiện có, có thể lint một tài liệu trong mili giây và tiêu thụ ít bộ nhớ.

**LikeC4** (33) là một ngôn ngữ mô hình hóa và bộ công cụ để mô tả kiến trúc phần mềm, tạo ra các sơ đồ trực tiếp từ code. Lấy cảm hứng từ C4 Model và Structurizr DSL, LikeC4 cho phép tùy chỉnh ký hiệu, loại phần tử và số lượng cấp độ lồng nhau trong mô hình kiến trúc.

Cuối cùng, **Trippy** (13) là một công cụ chẩn đoán mạng kết hợp chức năng của traceroute và ping, được thiết kế để hỗ trợ phân tích các vấn đề mạng. Trippy chạy trên nhiều hệ điều hành (Linux, BSD, macOS, Windows) và có thể được cài đặt từ hầu hết các trình quản lý gói hoặc từ mã nguồn.

## Nguồn (7)
- [[2026-07-24_radar_verus-langverus|verus-lang/verus]] · [link](https://github.com/verus-lang/verus)
- [[2026-07-24_radar_fujiapple852trippy|fujiapple852/trippy]] · [link](https://github.com/fujiapple852/trippy)
- [[2026-07-24_radar_cloudflarequiche|cloudflare/quiche]] · [link](https://github.com/cloudflare/quiche)
- [[2026-07-24_radar_oxc-projectoxc|oxc-project/oxc]] · [link](https://github.com/oxc-project/oxc)
- [[2026-07-24_radar_DioxusLabsdioxus|DioxusLabs/dioxus]] · [link](https://github.com/DioxusLabs/dioxus)
- [[2026-07-24_radar_Automatticharper|Automattic/harper]] · [link](https://github.com/Automattic/harper)
- [[2026-07-24_radar_likec4likec4|likec4/likec4]] · [link](https://github.com/likec4/likec4)

## Liên quan
- [[Radar — Framework & Công cụ phát triển phần mềm]]
- [[Radar — Công cụ hiệu năng cao bằng ngôn ngữ Rust]]