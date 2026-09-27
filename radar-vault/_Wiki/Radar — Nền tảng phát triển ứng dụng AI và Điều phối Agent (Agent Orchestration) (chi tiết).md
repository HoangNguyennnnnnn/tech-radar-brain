---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-28'
---

# Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)]] · 8 nguồn · 🗓 2026-07-27

## Tổng hợp đầy đủ

- **Khung phát triển ứng dụng**:
  - **[[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)|Genkit]] (Bài 5)**: Khung phát triển mã nguồn mở của Google hỗ trợ tích hợp mô hình từ Google, OpenAI, Anthropic. Bản JS/TS và Go đã sẵn sàng cho sản xuất, trong khi Python đang ở bản Beta.
  - **DataFlow (Bài 27)**: Công cụ chuẩn bị dữ liệu cho LLM, phiên bản WebUI mới hỗ trợ xây dựng và quản lý pipeline bằng AI Agent.
  - **Claude Cookbooks (Bài 34)**: Bộ sưu tập các notebook và công thức mẫu (recipes) giúp nhà phát triển dễ dàng tích hợp và tối ưu hóa các tính năng của Claude vào dự án.
- **Nền tảng tự động hóa và điều phối**:
  - **Dify (Bài 55)**: Nền tảng phát triển ứng dụng LLM toàn diện, hỗ trợ RAG pipeline, quản lý mô hình và tích hợp các công cụ quan sát như [[Radar — Giám sát & Đánh giá LLM (LLM Observability)|Opik]], [[Radar — Nền tảng và Framework Phát triển AI Agent|Langfuse]].
  - **n8n (Bài 7)**: Nền tảng tự động hóa quy trình dạng "fair-code", tích hợp hơn 1500 ứng dụng, cho phép kết hợp kéo thả trực quan với mã code tùy chỉnh (JS, Python).
- **Trợ lý cá nhân và Agent cục bộ**:
  - **[[Radar — Nền tảng phát triển ứng dụng AI và Điều phối Agent (Agent Orchestration)|Goose]] (Bài 19)**: Agent đa năng mã nguồn mở thuộc [[Radar — Hệ sinh thái AI Coding Agent và Công cụ hỗ trợ lập trình|Agentic AI]] Foundation (AAIF), hỗ trợ hơn 15 nhà cung cấp LLM và kết nối qua giao thức Model Context Protocol ([[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]]).
  - **OpenHuman (Bài 47)**: Kiến trúc AI cá nhân lưu trữ bộ nhớ dưới dạng Markdown nén trong SQLite cục bộ, đồng bộ với Obsidian Wiki và điều phối các luồng công việc phức tạp.
  - **OpenWorker / aisuite (Bài 30)**: Thư viện `aisuite` của Andrew Ng cung cấp API hợp nhất cho nhiều nhà cung cấp LLM, làm nền tảng cho OpenWorker - trợ lý ảo chạy trên desktop thực hiện các tác vụ văn phòng trực tiếp trên máy tính.

## Nguồn (8)
- [[2026-07-27_radar_genkit-aigenkit|genkit-ai/genkit]] · [link](https://github.com/genkit-ai/genkit)
- [[2026-07-27_radar_n8n-ion8n|n8n-io/n8n]] · [link](https://github.com/n8n-io/n8n)
- [[2026-07-27_radar_aaif-goosegoose|aaif-goose/goose]] · [link](https://github.com/aaif-goose/goose)
- [[2026-07-27_radar_OpenDCAIDataFlow|OpenDCAI/DataFlow]] · [link](https://github.com/OpenDCAI/DataFlow)
- [[2026-07-27_radar_andrewyngaisuite|andrewyng/aisuite]] · [link](https://github.com/andrewyng/aisuite)
- [[2026-07-27_radar_anthropicsclaude-cookbooks|anthropics/claude-cookbooks]] · [link](https://github.com/anthropics/claude-cookbooks)
- [[2026-07-26_radar_tinyhumansaiopenhuman|tinyhumansai/openhuman]] · [link](https://github.com/tinyhumansai/openhuman)
- [[2026-07-26_radar_langgeniusdify|langgenius/dify]] · [link](https://github.com/langgenius/dify)

## Liên quan
- [[Radar — Khung phát triển ứng dụng AI và Tự động hóa quy trình]]