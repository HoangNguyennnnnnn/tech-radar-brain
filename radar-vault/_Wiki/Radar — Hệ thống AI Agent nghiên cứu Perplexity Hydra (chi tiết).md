---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-18
---

# Hệ thống AI Agent nghiên cứu Perplexity Hydra — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống AI Agent nghiên cứu Perplexity Hydra]] · 2 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

[[Radar — Hệ thống AI Agent nghiên cứu Perplexity Hydra|Perplexity]] đã công bố nghiên cứu và triển khai hệ thống AI Agent thử nghiệm mang tên Hydra. Phương pháp này tập trung vào kỹ thuật huấn luyện nhóm agent: thay vì một mô hình đơn lẻ xử lý toàn bộ truy vấn, Hydra cho phép phân chia tác vụ nghiên cứu lớn thành nhiều phần nhỏ cho các agent vệ tinh, sau đó kiểm tra chéo (cross-check) các bằng chứng và dữ liệu thu thập được để đảm bảo tính chuẩn xác.

Đi kèm với công bố quy trình, Perplexity đã phát hành mô hình trọng số mở ([[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]]) [[Radar — Hệ thống AI Agent nghiên cứu Perplexity Hydra|Hydra 1 Flash]] với quy mô 321 tỷ tham số. Mô hình này tích hợp sẵn khả năng duyệt web theo thời gian thực và phân nhiệm tự động cho các agent phụ, giúp tối ưu hóa chi phí hợp tác giữa các agent khi quy mô tác vụ tăng lên.

---

## Nguồn (2)
- [[2026-12-18_radar_Perplexity_Hydra_How_AI_Agents|Perplexity Hydra: How AI Agents Learn to Research Together]] · [link](https://www.theneuron.ai/explainer-articles/perplexity-hydra-ai-agents-research-together/) · 📅 2026-12-17T03:18:23.130Z
- [[2026-12-18_radar_The_Daily_Thursday_17_December|The Daily · Thursday 17 December 2026 — Google says Gemini Titanium helped researchers find over 100 zero-days]] · [link](https://ai.info/daily/2026-12-17) · 📅 Thu, 17 Dec 2026 00:30:41 GMT