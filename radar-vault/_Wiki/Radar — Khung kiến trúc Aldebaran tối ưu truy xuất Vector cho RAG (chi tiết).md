---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Khi các hệ thống RAG mở rộng, việc phân mảnh (sharding) cơ sở dữ liệu vector thường gây lệch tải giữa các máy chủ: máy chứa cụm dữ liệu dày phải tính toán lâu khiến toàn bộ hệ thống GPU bị nghẽn chờ. [[Radar — Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG|Aldebaran]] giải quyết bằng cách chia nhỏ dữ liệu thành các vi cụm có dung lượng tính toán bằng nhau về mặt vật lý bất kể mật độ ngữ nghĩa. Đồng thời, một mô hình ML siêu nhẹ sẽ phân tích câu hỏi để cắt giảm độ sâu tìm kiếm `nprobe` với các câu hỏi dễ, giúp hệ thống tăng tốc độ truy xuất tổng thể lên 1.61 lần và cải thiện độ hồi tưởng (recall) ở câu hỏi khó từ 77.5% lên 91%.

---

## Nguồn (1)
- [[2026-12-10_radar_Aldebaran_Algorithm-system_Co-|Aldebaran: Algorithm-system Co-design via Micro-cluster Balancing and Adaptive Query Searching for Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2612.13965) · 📅 Thu, 10 Dec 2026 00:00:00 -0500