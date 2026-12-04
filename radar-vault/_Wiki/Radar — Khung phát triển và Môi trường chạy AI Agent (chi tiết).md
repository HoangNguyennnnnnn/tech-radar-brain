---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-21
---

# Khung phát triển và Môi trường chạy AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển và Môi trường chạy AI Agent]] · 4 nguồn · 🗓 2026-09-21

## Tổng hợp đầy đủ

Sự phát triển của [[AI Agent]] đang chuyển dịch từ các cuộc gọi API LLM đơn giản sang các kiến trúc tự trị phức tạp. Framework [[Radar — Khung phát triển và Môi trường chạy AI Agent|Flue]] (withastro/flue) cung cấp một hệ thống [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] lập trình bằng TypeScript, cho phép tích hợp các môi trường sandbox (local, ảo hoặc container từ xa) để agent tự giải quyết các tác vụ phức tạp như sửa lỗi end-to-end. Trong khi đó, Strands Agents (strands-agents/[[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]-sdk) là một SDK mã nguồn mở chạy trực tiếp trong tiến trình của nhà phát triển (không cần control plane lưu trữ), hỗ trợ quản lý vòng đời agent, ngân sách token, đa agent, bộ nhớ và truyền phát (streaming) trên cả Python và TypeScript. Dự án Eve (vercel/eve) tiếp cận theo hướng ưu tiên hệ thống tệp, nơi các cấu hình mô hình, hướng dẫn hệ thống (instructions.md), công cụ (tools) và kỹ năng (skills) được tổ chức trong các thư mục quy chuẩn, giúp dễ dàng kiểm tra và vận hành. Cuối cùng, OpenBitFun 1.0.0 (GCWing/OpenBitFun) kết hợp runtime hiệu năng cao viết bằng Rust với ứng dụng desktop, cung cấp 4 chế độ Agent Harness (như Minimal, Standard) để tối ưu hóa cách thức lập trình và điều phối tác vụ trên nhiều thiết bị.

## Nguồn (4)
- [[2026-09-21_radar_withastroflue|withastro/flue]] · [link](https://github.com/withastro/flue)
- [[2026-09-19_radar_strands-agentsharness-sdk|strands-agents/harness-sdk]] · [link](https://github.com/strands-agents/harness-sdk)
- [[2026-09-19_radar_GCWingOpenBitFun|GCWing/OpenBitFun]] · [link](https://github.com/GCWing/OpenBitFun)
- [[2026-09-18_radar_verceleve|vercel/eve]] · [link](https://github.com/vercel/eve)