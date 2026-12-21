---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-24'
---

# Ứng dụng AI trong Tài chính & Đầu tư — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Tài chính & Đầu tư]] · 4 nguồn · 🗓 2026-09-22

## Tổng hợp đầy đủ

- **Hỗ trợ nghiệp vụ tài chính**: Kho tài nguyên của Anthropic (`financial-services`) chứa các Agent chuyên biệt như Pitch Agent, Market Researcher, GL Reconciler. Các Agent này hoạt động dưới dạng plugin của Claude Cowork hoặc triển khai qua Managed Agents API để soạn thảo mô hình tài chính, bản ghi nhớ, đối chiếu sổ cái, nhưng luôn yêu cầu con người phê duyệt cuối cùng.
- **Quỹ đầu tư mô phỏng**: `ai-hedge-fund` là dự án thử nghiệm (Proof of [[Radar — Sự Phát triển của AI Agent trong Tài chính và Doanh nghiệp|Concept]]) đang được tái cấu trúc thành một quỹ AI hoạt động liên tục. Các Agent đóng vai trò là các "alpha model" có thể cắm rút để backtest hoặc giao dịch thử nghiệm (paper-trade), sử dụng dữ liệu từ Financial Datasets API và LLM từ Anthropic, OpenAI, DeepSeek.
- **Nền tảng thị trường tự do**: OpenStock (phát triển bởi Open Dev Society dưới giấy phép AGPL-3.0) sử dụng Next.js, shadcn/ui, Better Auth, MongoDB và tích hợp dữ liệu từ Finnhub để cung cấp thông tin chi tiết về doanh nghiệp mà không thu phí.
- **Tự động hóa phân tích**: `tradingview-mcp` sử dụng giao thức Electron debug để truy cập các API nội bộ không công khai của TradingView Desktop, giúp Agent đọc dữ liệu biểu đồ và hỗ trợ phát triển Pine Script trực tiếp trên máy người dùng.

## Nguồn (4)
- [[2026-09-22_radar_anthropicsfinancial-services|anthropics/financial-services]] · [link](https://github.com/anthropics/financial-services)
- [[2026-09-21_radar_viratttai-hedge-fund|virattt/ai-hedge-fund]] · [link](https://github.com/virattt/ai-hedge-fund)
- [[2026-09-21_radar_Open-Dev-SocietyOpenStock|Open-Dev-Society/OpenStock]] · [link](https://github.com/Open-Dev-Society/OpenStock)
- [[2026-09-20_radar_tradesdontlietradingview-mcp|tradesdontlie/tradingview-mcp]] · [link](https://github.com/tradesdontlie/tradingview-mcp)

## Liên quan
- [[Radar — AI trong Tài chính và Đầu tư]]