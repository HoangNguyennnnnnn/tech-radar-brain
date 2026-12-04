---
aliases:
- Postgres
- DuckDB
- Neon
- Sirius
- streamhouse
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-03
---

# Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Postgres: Peat giữ engine lưu trữ của Neon trên Postgres 18/19 kèm Kubernetes operator [[2026-11-30_radar_Show_HN_Peat_a_fork_of_Neons_s|nguồn]]; Mason làm read-replica dạng cột chạy trên DuckDB để truy vấn phân tích nhanh [[2026-11-25_radar_Show_HN_Mason_A_lightweight_Po|nguồn]].
- NVIDIA và DuckLabs đưa Sirius thành extension lõi của DuckDB, tăng tốc GPU cho truy vấn phân tích [[2026-11-24_radar_Get_Started_with_GPU-Accelerat|nguồn]].
- IBM [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|Research]]: mô hình [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] chạy ngay trong 'streamhouse' [[2026-11-21_radar_Time-Series_Models_in_the_Stre|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian (chi tiết)|Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian — chi tiết]]

## Nguồn (4)
- [[2026-11-30_radar_Show_HN_Peat_a_fork_of_Neons_s|Show HN: Peat, a fork of Neon's serverless Postgres, on Postgres 18 and 19]] · [link](https://github.com/Zabaca/peat) · 📅 Sat, 28 Nov 2026 22:39:20 +0000
- [[2026-11-25_radar_Show_HN_Mason_A_lightweight_Po|Show HN: Mason – A lightweight Postgres read-replica, built on columnar storage]] · [link](https://masondata.ai/) · 📅 Tue, 24 Nov 2026 16:11:52 +0000
- [[2026-11-24_radar_Get_Started_with_GPU-Accelerat|Get Started with GPU-Accelerated DuckDB Analytics Using the Sirius Core Extension]] · [link](https://developer.nvidia.com/blog/get-started-with-gpu-accelerated-duckdb-analytics-using-the-sirius-core-extension/) · 📅 2026-11-23T17:42:15Z
- [[2026-11-21_radar_Time-Series_Models_in_the_Stre|Time-Series Models in the Streamhouse: A New Frontier and Use Cases]] · [link](https://huggingface.co/blog/ibm-research/time-series-powered-streamhouse) · 📅 Wed, 18 Nov 2026 15:00:23 GMT