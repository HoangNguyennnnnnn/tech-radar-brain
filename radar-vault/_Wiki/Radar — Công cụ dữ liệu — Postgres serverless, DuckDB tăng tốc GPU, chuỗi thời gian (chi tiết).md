---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Bốn tin về cơ sở dữ liệu và công cụ phân tích dữ liệu.

- Peat (Show HN): fork Neon ([[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] [[Radar — Công cụ Phát triển và Triển khai Ứng dụng|serverless]]) chạy trên [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] 18 và 19, kèm Kubernetes operator; giữ lớp lưu trữ chứa toàn bộ lịch sử CSDL để tạo branch tức thì. [[2026-11-30_radar_Show_HN_Peat_a_fork_of_Neons_s|nguồn]]
- Mason (Show HN): read-replica [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] nhẹ thay thế trực tiếp, lưu trữ dạng cột trên engine [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]], tăng tốc truy vấn phân tích. [[2026-11-25_radar_Show_HN_Mason_A_lightweight_Po|nguồn]]
- NVIDIA và DuckLabs ra [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Sirius]] thành extension lõi của [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|DuckDB]], đưa tăng tốc GPU vào engine truy vấn phân tích. [[2026-11-24_radar_Get_Started_with_GPU-Accelerat|nguồn]]
- IBM [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|Research]]: mô hình [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] chạy trong '[[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|streamhouse]]' (kiến trúc dữ liệu dòng) — hướng mới và các tình huống ứng dụng. [[2026-11-21_radar_Time-Series_Models_in_the_Stre|nguồn]]

## Nguồn (4)
- [[2026-11-30_radar_Show_HN_Peat_a_fork_of_Neons_s|Show HN: Peat, a fork of Neon's serverless Postgres, on Postgres 18 and 19]] · [link](https://github.com/Zabaca/peat) · 📅 Sat, 28 Nov 2026 22:39:20 +0000
- [[2026-11-25_radar_Show_HN_Mason_A_lightweight_Po|Show HN: Mason – A lightweight Postgres read-replica, built on columnar storage]] · [link](https://masondata.ai/) · 📅 Tue, 24 Nov 2026 16:11:52 +0000
- [[2026-11-24_radar_Get_Started_with_GPU-Accelerat|Get Started with GPU-Accelerated DuckDB Analytics Using the Sirius Core Extension]] · [link](https://developer.nvidia.com/blog/get-started-with-gpu-accelerated-duckdb-analytics-using-the-sirius-core-extension/) · 📅 2026-11-23T17:42:15Z
- [[2026-11-21_radar_Time-Series_Models_in_the_Stre|Time-Series Models in the Streamhouse: A New Frontier and Use Cases]] · [link](https://huggingface.co/blog/ibm-research/time-series-powered-streamhouse) · 📅 Wed, 18 Nov 2026 15:00:23 GMT