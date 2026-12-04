---
aliases:
- LLM Gateway
- RTK
- SkyPilot
- Outlines
- OmniRoute
- Token Compression
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-11-29'
---

# Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-07-26

## Điểm chính

- RTK (bài 27) là proxy CLI viết bằng Rust giúp nén và lọc đầu ra của các lệnh terminal, giảm từ 60-90% lượng token mà LLM phải đọc.
- OmniRoute (bài 43) và [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM|LLM Gateway]] (bài 8) cung cấp giải pháp hợp nhất hàng trăm nhà cung cấp LLM vào một endpoint duy nhất, hỗ trợ tự động chuyển đổi dự phòng (fallback) và theo dõi chi phí.
- SkyPilot (bài 39) ra mắt tính năng Sandboxes cho phép chạy mã độc hại do LLM tạo ra một cách an toàn trên cụm Kubernetes hiện có.
- Outlines (bài 41) đảm bảo đầu ra của LLM luôn tuân thủ cấu trúc định sẵn (JSON, XML, Regex) ngay trong quá trình tạo, thay vì sửa lỗi sau khi tạo.
- Danh sách Free [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|LLM API]] Resources (bài 31) tổng hợp các nguồn cung cấp tài nguyên API LLM miễn phí hợp pháp từ các ông lớn công nghệ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways (chi tiết)|Cổng kết nối, Tối ưu hóa Token và Quản lý Hạ tầng Tính toán LLM (LLM Gateways — chi tiết]]

## Nguồn (6)
- [[2026-07-26_radar_theopencollmgateway|theopenco/llmgateway]] · [link](https://github.com/theopenco/llmgateway)
- [[2026-07-26_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)
- [[2026-07-26_radar_cheahjsfree-llm-api-resources|cheahjs/free-llm-api-resources]] · [link](https://github.com/cheahjs/free-llm-api-resources)
- [[2026-07-26_radar_skypilot-orgskypilot|skypilot-org/skypilot]] · [link](https://github.com/skypilot-org/skypilot)
- [[2026-07-26_radar_dottxt-aioutlines|dottxt-ai/outlines]] · [link](https://github.com/dottxt-ai/outlines)
- [[2026-07-26_radar_diegosouzapwOmniRoute|diegosouzapw/OmniRoute]] · [link](https://github.com/diegosouzapw/OmniRoute)

## Liên quan
- [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI]]
- [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM]]
- [[Radar — Cổng kết nối API AI và tối ưu hóa chi phí Token]]
- [[Radar — Tối ưu hóa chi phí và hiệu năng LLM]]
- [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động]]
- [[Radar — Cổng kết nối API và Tối ưu hóa chi phí LLM]]
- [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ]]
- [[Radar — Hạ tầng tính toán & Cổng kết nối AI cục bộ]]
- [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ (chi tiết)]]