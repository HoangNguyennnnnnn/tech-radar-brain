---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Aldebaran", "Vector Datastores", "RAG", "Micro-cluster Balancing", "Adaptive nprobe"]
updated: 2026-12-12
status: draft
source_count: 1
---

# Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Đề xuất Aldebaran, khung đồng thiết kế thuật toán - hệ thống cho cơ sở dữ liệu vector phân tán trong ứng dụng RAG.
- Sử dụng phương pháp cân bằng vi cụm (micro-cluster balancing) để tách biệt việc phân nhóm ngữ nghĩa với phân mảnh vật lý.
- Loại bỏ hiệu ứng nghẽn rùa bò (straggler effect), giảm thời gian GPU chờ tại các rào cản đồng bộ.
- Tự động điều chỉnh độ sâu tìm kiếm `nprobe` theo độ khó của từng câu hỏi bằng một mô hình ML nhẹ.
- Giảm độ trễ truy xuất cuối-đến-cuối lên tới 1.61x so với baseline phân tán mạnh nhất và 8x so với hệ thống đơn khối (monolithic).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG (chi tiết)|Khung kiến trúc Aldebaran tối ưu truy xuất Vector cho RAG — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Aldebaran_Algorithm-system_Co-|Aldebaran: Algorithm-system Co-design via Micro-cluster Balancing and Adaptive Query Searching for Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2612.13965) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
