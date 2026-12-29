---
aliases:
- ANCHOR
- Synthetic Supervision
- RAG
- Hard Negatives
- Confounder Robustness
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-29
---

# Khung ANCHOR cho dữ liệu tổng hợp trong Retrieval-Augmented Generation (RAG)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Nghiên cứu giới thiệu [[Radar — Xử lý Video Đa phương thức & Hệ thống Video-RAG|ANCHOR]], đường ống tạo dữ liệu huấn luyện tổng hợp cho hệ thống RAG dựa trên tiêu chí "hỗ trợ duy nhất" (unique support).
- ANCHOR khai thác các mẫu âm khó (hard negatives) trước khi sinh câu hỏi, đảm bảo câu trả lời chỉ suy ra được từ đoạn văn tích cực duy nhất.
- Giúp đồng bộ hóa bộ truy xuất (retriever) và bộ sinh (generator) trên cùng một độ tương phản ngữ cảnh.
- Thử nghiệm trên PubMedQA, BioASQ và TechQA cho thấy mô hình đạt hiệu năng ngang bằng hoặc vượt trội so với dữ liệu do con người gắn nhãn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung ANCHOR cho dữ liệu tổng hợp trong Retrieval-Augmented Generation (RAG) (chi tiết)|Khung ANCHOR cho dữ liệu tổng hợp trong Retrieval-Augmented Generation (RAG) — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_ANCHOR_Your_Data_Grounded_Synt|ANCHOR Your Data: Grounded Synthetic Supervision with Unique Support for End-to-End Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2612.32148) · 📅 Tue, 22 Dec 2026 00:00:00 -0500