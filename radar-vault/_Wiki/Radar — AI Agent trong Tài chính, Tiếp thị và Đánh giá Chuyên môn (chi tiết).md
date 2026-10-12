---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-12
---

# AI Agent trong Tài chính, Tiếp thị và Đánh giá Chuyên môn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Agent trong Tài chính, Tiếp thị và Đánh giá Chuyên môn]] · 5 nguồn · 🗓 2026-08-12

## Tổng hợp đầy đủ

- **Tài chính định lượng và Giao dịch**:
  - `QuantMind` tinh lọc thông tin tài chính thô (báo cáo, tin tức, hồ sơ pháp lý) thành tri thức có cấu trúc, có trích dẫn và mốc thời gian rõ ràng. Hệ thống được thiết kế theo hướng agent-native để các coding agent có thể tự xây dựng và xác thực các đường ống (pipelines) dữ liệu.
  - `TradingAgents` (v0.3.1) cung cấp khung giao dịch đa tác nhân (Research Manager, Trader, Portfolio Manager) sử dụng LangGraph để lưu/khôi phục checkpoint, sửa lỗi crash-safety của bộ định tuyến đồ thị, và hỗ trợ các cổng API từ NVIDIA, Kimi, Groq, Mistral, Bedrock.
  - `daily_stock_analysis` hỗ trợ phân tích kỹ thuật (均线, 缠论, 波浪, v.v.) và tin tức vĩ mô, tự động đẩy "Bảng điều khiển quyết định" đến các kênh doanh nghiệp (WeChat, Lark, Telegram, Discord, Slack, Email) thông qua GitHub Actions hoặc Docker mà không tốn chi phí vận hành.
- **Tiếp thị nội dung tự động**: `AiToEarn` (v2.5) hỗ trợ phân phối nội dung lên hơn 10 nền tảng (TikTok, YouTube, Facebook, Instagram, Threads, X, LinkedIn, Bilibili, Douyin, Xiaohongshu). Phiên bản mới tích hợp giao thức MCP, cho phép gọi trực tiếp từ Claude hoặc Cursor để tạo và duyệt bản thảo tự động.
- **Đánh giá năng lực chuyên môn**: `Harvey LAB` cung cấp tập dữ liệu tác vụ thực tế (như rà soát phòng dữ liệu M&A), tài liệu đi kèm, tiêu chí chấm điểm (rubrics) và một khung thực thi (execution harness) sử dụng giám khảo LLM (LLM judge) để đánh giá độ chính xác của các tác nhân pháp lý.

## Nguồn (5)
- [[2026-08-11_radar_LLMQuantquant-mind|LLMQuant/quant-mind]] · [link](https://github.com/LLMQuant/quant-mind)
- [[2026-08-09_radar_yikartAiToEarn|yikart/AiToEarn]] · [link](https://github.com/yikart/AiToEarn)
- [[2026-08-09_radar_ZhuLinsendaily_stock_analysis|ZhuLinsen/daily_stock_analysis]] · [link](https://github.com/ZhuLinsen/daily_stock_analysis)
- [[2026-08-09_radar_harveyaiharvey-labs|harveyai/harvey-labs]] · [link](https://github.com/harveyai/harvey-labs)
- [[2026-08-09_radar_TauricResearchTradingAgents|TauricResearch/TradingAgents]] · [link](https://github.com/TauricResearch/TradingAgents)