---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Các mô hình điều khiển robot VLA thường xuất ra các hành động cấp thấp mà không báo cáo tiến độ tác vụ, khiến các bộ giám sát bên ngoài khó biết robot đang làm đúng hay làm sai. [[Radar — Hệ thống RelVerify giám sát và phát hiện lỗi thực thi của mô hình VLA|RelVerify]] giải quyết vấn đề này bằng cách tập trung vào "quan hệ giữa các vật thể" (ví dụ: tay cầm đã chạm vào cốc chưa, cốc đã nằm trên bàn chưa). Hệ thống sử dụng một LLM để lập bản đồ tiến trình chuẩn, sau đó bộ kiểm tra đối soát liên tục hoạt động của robot với bản đồ này, phát hiện lập tức các sai lệch để dừng robot trước khi gây ra va chạm hoặc hư hại.

---

## Nguồn (1)
- [[2026-12-22_radar_RelVerify_Detecting_VLA_Execut|RelVerify: Detecting VLA Execution Failures via Task-Critical Relational State Specifications]] · [link](https://arxiv.org/abs/2612.30140) · 📅 Mon, 21 Dec 2026 00:00:00 -0500