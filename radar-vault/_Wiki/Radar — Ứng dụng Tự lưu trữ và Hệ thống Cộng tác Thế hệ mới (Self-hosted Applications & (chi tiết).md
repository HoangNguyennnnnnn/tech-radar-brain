---
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-28'
---

# Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &]] · 14 nguồn · 🗓 2026-07-26

## Tổng hợp đầy đủ

Quyền riêng tư dữ liệu và khả năng tự vận hành (sovereignty) đang thúc đẩy sự phát triển của các ứng dụng tự lưu trữ ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]), cho phép chạy trực tiếp trên hạ tầng riêng hoặc thậm chí ngoại tuyến (offline).
- **Dify (bài 9) & Windmill (bài 19):** Dify là nền tảng phát triển ứng dụng LLM toàn diện, hỗ trợ thiết kế workflow trực quan, đường ống RAG và giám sát vận hành. Windmill là công cụ thay thế cho Retool và Temporal, cho phép chuyển đổi các đoạn script (Python, TypeScript, Go, Rust...) thành các webhook, workflow và giao diện người dùng nội bộ với tốc độ thực thi cực nhanh.
- **Buzz (bài 57):** Nền tảng giao tiếp nhóm tự lưu trữ hoạt động như một Nostr relay. Mọi tin nhắn, phản hồi, phê duyệt code hay sự kiện git đều được ký số và lưu vào một nhật ký sự kiện chung. [[AI Agent]] trong Buzz có quyền hạn tương đương con người: có thể mở repo, gửi bản vá, duyệt code và tham gia thảo luận nhóm.
- **OpenHuman (bài 17):** Trợ lý AI cá nhân ưu tiên lưu trữ cục bộ (local-first), tự động xây dựng cây bộ nhớ dài hạn từ dữ liệu cuộc sống của người dùng dưới dạng các file Markdown tương thích với Obsidian.
- **RuView (bài 48):** Công nghệ biến đổi tín hiệu WiFi thành trí tuệ không gian. Bằng cách phân tích sự nhiễu loạn của sóng vô tuyến khi con người di chuyển hoặc hít thở, RuView có thể phát hiện sự hiện diện, đo nhịp tim, nhịp thở xuyên tường và tích hợp trực tiếp vào các hệ thống nhà thông minh (Home Assistant, Apple Home, Matter) mà không cần camera xâm phạm quyền riêng tư.
- **Instatic (bài 47):** Hệ quản trị nội dung (CMS) tự lưu trữ chạy trên một máy chủ Bun duy nhất. Instatic cho phép thiết kế giao diện trực quan nhưng xuất ra mã HTML/CSS tĩnh siêu sạch, không chứa các đoạn mã rác của trình soạn thảo, giúp trang tải nhanh như file tĩnh thông thường.
- **Các công cụ tiện ích tự lưu trữ khác:** Project N.O.M.A.D (bài 7 - máy chủ tri thức ngoại tuyến cho tình huống khẩn cấp), ConvertX (bài 11 - trình chuyển đổi hơn 1000 định dạng file chạy bằng Bun/Elysia), OmniGet (bài 23 - ứng dụng tải và đọc tài liệu đa phương tiện ngoại tuyến), Kata Containers (bài 25 - máy ảo siêu nhẹ hoạt động như container), Paperless-ngx (bài 40 - hệ thống quản lý và số hóa tài liệu giấy), LikeC4 (bài 51 - mô hình hóa kiến trúc phần mềm từ code), và World Monitor (bài 56 - bảng giám sát địa chính trị và tin tức toàn cầu thời gian thực).

## Nguồn (14)
- [[2026-07-26_radar_Crosstalk-Solutionsproject-nom|Crosstalk-Solutions/project-nomad]] · [link](https://github.com/Crosstalk-Solutions/project-nomad)
- [[2026-07-26_radar_langgeniusdify|langgenius/dify]] · [link](https://github.com/langgenius/dify)
- [[2026-07-26_radar_C4illinConvertX|C4illin/ConvertX]] · [link](https://github.com/C4illin/ConvertX)
- [[2026-07-26_radar_tinyhumansaiopenhuman|tinyhumansai/openhuman]] · [link](https://github.com/tinyhumansai/openhuman)
- [[2026-07-26_radar_windmill-labswindmill|windmill-labs/windmill]] · [link](https://github.com/windmill-labs/windmill)
- [[2026-07-26_radar_tonhowtfomniget|tonhowtf/omniget]] · [link](https://github.com/tonhowtf/omniget)
- [[2026-07-26_radar_kata-containerskata-containers|kata-containers/kata-containers]] · [link](https://github.com/kata-containers/kata-containers)
- [[2026-07-26_radar_calesthioOpenMontage|calesthio/OpenMontage]] · [link](https://github.com/calesthio/OpenMontage)
- [[2026-07-26_radar_paperless-ngxpaperless-ngx|paperless-ngx/paperless-ngx]] · [link](https://github.com/paperless-ngx/paperless-ngx)
- [[2026-07-26_radar_CoreBunchInstatic|CoreBunch/Instatic]] · [link](https://github.com/CoreBunch/Instatic)
- [[2026-07-26_radar_ruvnetRuView|ruvnet/RuView]] · [link](https://github.com/ruvnet/RuView)
- [[2026-07-26_radar_likec4likec4|likec4/likec4]] · [link](https://github.com/likec4/likec4)
- [[2026-07-26_radar_koala73worldmonitor|koala73/worldmonitor]] · [link](https://github.com/koala73/worldmonitor)
- [[2026-07-26_radar_blockbuzz|block/buzz]] · [link](https://github.com/block/buzz)

## Liên quan
- [[Radar — Hạ tầng & Công cụ Self-hosting]]
- [[Radar — Giải pháp tự lưu trữ (Self-hosted), Bảo mật và Giám sát hệ thống]]
- [[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)]]
- [[Radar — Quản lý nội dung & Tự động hóa truyền thông]]