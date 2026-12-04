---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-27'
---

# Khai thác dữ liệu Web, Tìm kiếm & RAG thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khai thác dữ liệu Web, Tìm kiếm & RAG thế hệ mới]] · 4 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

- **Thu thập và Xử lý dữ liệu**: `Crawl4AI` là trình thu thập thông tin web mã nguồn mở thân thiện với LLM. Phiên bản v0.9.2 sửa lỗi rò rỉ tác vụ MemoryAdaptiveDispatcher và hỗ trợ build Docker GPU. Phiên bản v0.9.0 trước đó đã thắt chặt bảo mật cho Docker API server. `wigolo` chạy cục bộ trên máy tính (yêu cầu Node >= 20 và ~1.5 GB đĩa trống), tải xuống công cụ trình duyệt và chạy các mô hình trên thiết bị để thu thập dữ liệu mà không phát sinh chi phí đám mây.
- **RAG và Nghiên cứu chuyên sâu**: `LightRAG` đơn giản hóa và tăng tốc quá trình Retrieval-Augmented Generation. Các cập nhật mới bao gồm tích hợp OpenSearch làm kho lưu trữ hợp nhất, hỗ trợ cấu hình LLM theo vai trò (EXTRACT, QUERY, KEYWORDS, VLM) và tự động tái tạo đồ thị tri thức (KG) khi xóa tài liệu. `Open Deep Research` là một [[Radar — Agent nghiên cứu khoa học — sinh giả thuyết, tự chạy thí nghiệm ML, quản trị|agent nghiên cứu]] chuyên sâu mã nguồn mở, có thể cấu hình linh hoạt, hoạt động trên nhiều nhà cung cấp mô hình và máy chủ [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]].

## Nguồn (4)
- [[2026-07-23_radar_unclecodecrawl4ai|unclecode/crawl4ai]] · [link](https://github.com/unclecode/crawl4ai)
- [[2026-07-23_radar_langchain-aiopen_deep_research|langchain-ai/open_deep_research]] · [link](https://github.com/langchain-ai/open_deep_research)
- [[2026-07-23_radar_KnockOutEZwigolo|KnockOutEZ/wigolo]] · [link](https://github.com/KnockOutEZ/wigolo)
- [[2026-07-23_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)

## Liên quan
- [[Radar — Công cụ phát triển Web, Tự động hoá & Quản lý dữ liệu]]
- [[Radar — Công cụ Thu thập Dữ liệu Web và Tìm kiếm tối ưu cho LLM-AI Agent]]
- [[Radar — Công cụ thu thập dữ liệu Web (Web Scraping)]]
- [[Radar — Trích xuất tài liệu, RAG và Quản trị tri thức doanh nghiệp bằng AI]]
- [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động]]
- [[Radar — Giải pháp lưu trữ, Quản lý siêu dữ liệu và RAG thế hệ mới]]
- [[Radar — Trình duyệt và Công cụ Thu thập Dữ liệu tối ưu cho AI (Web Scraping & Browser]]