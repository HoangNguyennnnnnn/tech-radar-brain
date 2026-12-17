---
aliases:
- Basalt
- NVIDIA Blackwell
- DGX Spark
- Local Inference
- Qwen
- DeepSeek
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-10'
---

# Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-08

## Điểm chính

- Trình làng Basalt, công cụ suy luận cục bộ (local inference engine) dành cho các mô hình ngôn ngữ lớn, được tối ưu riêng cho kiến trúc chip [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|NVIDIA Blackwell]] (sm_120, GB10).
- Hỗ trợ hàng loạt mô hình tiên tiến như Qwen3.8-Flash-Next, DeepSeek-V4.1-Flash, Gemma 4, GLM-5.3-Flash và ERNIE-5.5-Flash.
- Cho phép chạy các mô hình chuyên gia (Mixture-of-Experts - MoE) bằng cách đẩy phần chuyên gia không chứa vừa VRAM sang RAM của hệ thống.
- Tương thích chuẩn API của OpenAI và Anthropic, hỗ trợ hệ điều hành [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] (x86_64, Arm64) và [[Radar — Hệ điều hành & Tương tác người dùng|Windows]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell (chi tiết)|Basalt – Engine suy luận LLM cục bộ tối ưu cho kiến trúc NVIDIA Blackwell — chi tiết]]

## Nguồn (1)
- [[2026-12-08_radar_jesdga95basalt|jesdga95/basalt]] · [link](https://github.com/jesdga95/basalt)

## Liên quan
- [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell]]