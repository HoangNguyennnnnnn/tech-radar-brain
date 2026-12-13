---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-08
---

# Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell]] · 1 nguồn · 🗓 2026-12-08

## Tổng hợp đầy đủ

Dự án nguồn mở [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|Basalt]] vừa ra mắt giải pháp chạy [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] trực tiếp trên máy cục bộ, tối ưu hóa triệt để cho dòng GPU thế hệ mới [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|NVIDIA Blackwell]] (bao gồm card đồ họa sm_120 và chip tích hợp GB10 trên hệ thống [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|DGX Spark]] / RTX Spark). [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell|Basalt]] giải quyết hạn chế dung lượng [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] khi chạy các mô hình hỗn hợp chuyên gia (MoE) bằng cách lưu trữ phần trọng số dư thừa trên bộ nhớ RAM hệ thống. Engine hỗ trợ danh sách dài các mô hình mã nguồn mở mới nhất như Qwen3.8, DeepSeek-V4.1-Flash, Gemma 4, GLM-5.3-Flash... Đồng thời, hệ thống cung cấp giao diện lập trình tương thích hoàn toàn với định dạng API của OpenAI và Anthropic, giúp việc tích hợp vào các ứng dụng sẵn có trở nên thuận tiện.

---

## Nguồn (1)
- [[2026-12-08_radar_jesdga95basalt|jesdga95/basalt]] · [link](https://github.com/jesdga95/basalt)