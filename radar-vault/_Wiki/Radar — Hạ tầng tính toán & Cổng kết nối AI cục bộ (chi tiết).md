---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-17'
---

# Hạ tầng tính toán & Cổng kết nối AI cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng tính toán & Cổng kết nối AI cục bộ]] · 6 nguồn · 🗓 2026-07-25

## Tổng hợp đầy đủ

- **Tối ưu hóa phần cứng cục bộ**: `Rapid-MLX` là công cụ [[Radar — Chạy LLM cục bộ — lượng tử ≤3-bit, MoE trên SSD, llama.cpp cho AMD|AI cục bộ]] nhanh nhất dành cho chip Apple M-series, hỗ trợ prompt cache, phân tách suy luận (reasoning separation) và tương thích hoàn toàn với API của OpenAI/Anthropic. Công cụ này tự động phát hiện dung lượng RAM để đề xuất mô hình phù hợp (ví dụ: Qwen 3.5 4B cho máy 8-23GB RAM). `llmfit` cung cấp giao diện TUI/CLI giúp chấm điểm khả năng tương thích của mô hình với phần cứng hiện tại và cho phép người dùng đóng góp kết quả benchmark thực tế về dự án.
- **Quản lý tính toán đám mây**: `SkyPilot` hoạt động như một siêu máy tính AI hợp nhất, giúp các đội ngũ quản lý và mở rộng khối lượng công việc AI trên mọi hạ tầng đám mây. Các cập nhật mới bao gồm "GPU Compass" để so sánh giá GPU và "SkyPilot Sandboxes" giúp cô lập việc thực thi mã do AI viết trên Kubernetes.
- **Cổng kết nối hợp nhất**: `OmniRoute` là cổng AI Gateway miễn phí hỗ trợ hơn 500 mô hình (Kimi, Claude, GPT, DeepSeek...). Dự án tích hợp công nghệ nén RTK giúp tiết kiệm từ 15% đến 95% lượng token tiêu thụ, đồng thời tự động chuyển đổi dự phòng (fallback) khi chạm hạn mức (quota).

## Nguồn (6)
- [[2026-07-25_radar_AlexsJonesllmfit|AlexsJones/llmfit]] · [link](https://github.com/AlexsJones/llmfit)
- [[2026-07-25_radar_raullenchaiRapid-MLX|raullenchai/Rapid-MLX]] · [link](https://github.com/raullenchai/Rapid-MLX)
- [[2026-07-25_radar_skypilot-orgskypilot|skypilot-org/skypilot]] · [link](https://github.com/skypilot-org/skypilot)
- [[2026-07-25_radar_diegosouzapwOmniRoute|diegosouzapw/OmniRoute]] · [link](https://github.com/diegosouzapw/OmniRoute)
- [[2026-07-24_radar_skypilot-orgskypilot|skypilot-org/skypilot]] · [link](https://github.com/skypilot-org/skypilot)
- [[2026-07-24_radar_raullenchaiRapid-MLX|raullenchai/Rapid-MLX]] · [link](https://github.com/raullenchai/Rapid-MLX)

## Liên quan
- [[Radar — Hạ tầng phần cứng và Chạy AI cục bộ]]