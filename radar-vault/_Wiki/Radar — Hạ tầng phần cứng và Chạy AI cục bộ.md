---
type: note
aliases:
- exo
- oMLX
- llmfit
- Apple Silicon
- Local LLM
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-12-07'
---

# Hạ tầng phần cứng và Chạy AI cục bộ

> 📈 Xu hướng · 3 nguồn · 🗓 🆕 Mới 2026-08-17

## Điểm chính

- Xu hướng kết nối nhiều thiết bị cá nhân thành cụm tính toán (cluster) để chạy các mô hình AI biên giới (frontier models) tại nhà.
- Dự án exo hỗ trợ liên kết các thiết bị qua Thunderbolt 5 (giảm 99% độ trễ nhờ RDMA) để chạy phân tán các mô hình như DeepSeek v3.1.
- oMLX tối ưu hóa suy luận LLM trên Apple Silicon với cơ chế phân tầng bộ nhớ [[Radar — Tối ưu hóa & Nén dữ liệu cho LLM|KV cache]] giữa RAM và SSD.
- llmfit cung cấp công cụ [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]] giúp tự động phát hiện phần cứng và đề xuất kích cỡ mô hình LLM phù hợp nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng phần cứng và Chạy AI cục bộ (chi tiết)|Hạ tầng phần cứng và Chạy AI cục bộ — chi tiết]]

## Nguồn (3)
- [[2026-08-17_radar_AlexsJonesllmfit|AlexsJones/llmfit]] · [link](https://github.com/AlexsJones/llmfit)
- [[2026-08-17_radar_jundotomlx|jundot/omlx]] · [link](https://github.com/jundot/omlx)
- [[2026-08-15_radar_exo-exploreexo|exo-explore/exo]] · [link](https://github.com/exo-explore/exo)

## Liên quan
- [[Radar — Sự phát triển của các mô hình AI chạy cục bộ]]
- [[Radar — Tối ưu hóa LLM & Xử lý âm thanh trên Apple Silicon]]
- [[Radar — Hạ tầng tối ưu hóa hiệu năng và Suy luận mô hình lớn (LLM)]]
- [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ]]
- [[Radar — Hạ tầng tính toán & Cổng kết nối AI cục bộ (chi tiết)]]
- [[Radar — Hạ tầng suy luận, Huấn luyện & Mô hình AI phân tán]]