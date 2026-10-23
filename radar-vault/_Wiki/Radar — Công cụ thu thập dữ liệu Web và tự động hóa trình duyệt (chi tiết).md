---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-23
---

# Công cụ thu thập dữ liệu Web và tự động hóa trình duyệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ thu thập dữ liệu Web và tự động hóa trình duyệt]] · 2 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Tự động hóa trình duyệt**:
  - `Puppeteer` (5) cho phép điều khiển trình duyệt Chrome hoặc Firefox ở chế độ không đầu (headless) mặc định qua DevTools Protocol hoặc WebDriver BiDi. Công cụ này tích hợp máy chủ MCP `chrome-devtools-mcp` phục vụ tự động hóa trình duyệt và gỡ lỗi cho các AI agent, đồng thời hỗ trợ [[Radar — Công cụ thu thập dữ liệu Web và tự động hóa trình duyệt|WebMCP]] API thử nghiệm.
- **Thu thập dữ liệu hiệu năng cao**:
  - `fastCRW` (6) là công cụ viết bằng Rust giúp chuyển đổi URL thành định dạng markdown sạch hoặc JSON có cấu trúc. Nó tích hợp các tính năng Scrape, Crawl, Map, Search và Extract trong một file thực thi duy nhất chỉ tiêu thụ 6 MB RAM. Trong các thử nghiệm benchmark 1000 URL công khai của Firecrawl, fastCRW đạt tốc độ nhanh hơn Tavily 2.3 lần và nhanh hơn Firecrawl 1.5 lần, đồng thời hỗ trợ máy chủ MCP cho AI agent.

## Nguồn (2)
- [[2026-08-23_radar_puppeteerpuppeteer|puppeteer/puppeteer]] · [link](https://github.com/puppeteer/puppeteer)
- [[2026-08-23_radar_uscrw|us/crw]] · [link](https://github.com/us/crw)