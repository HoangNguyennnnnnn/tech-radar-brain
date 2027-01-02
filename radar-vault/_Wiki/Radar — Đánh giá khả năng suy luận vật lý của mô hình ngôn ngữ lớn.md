---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Physical Reasoning
- LLM Benchmarking
- Physics Engine
- RAG
- Code Execution
updated: '2027-01-02'
status: draft
source_count: 1
---

# Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Xây dựng bộ benchmark 200 kịch bản thuộc 10 lĩnh vực vật lý (thao tác và di chuyển) để kiểm tra khả năng suy luận vật lý của LLM cho robotics.
- So sánh 9 kiến trúc agent, từ prompt đơn giản, CoT đến RAG và thực thi mã Python.
- Agent hỗn hợp (RAG + Suy luận theo giai đoạn + Chạy mã) đạt điểm cao nhất 0.676 (so với 0.157 của baseline).
- Điểm yếu lớn nhất của các LLM nằm ở các trường hợp biên an toàn, ràng buộc lực kẹp và biến dạng đàn hồi.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn (chi tiết)|Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Benchmarking_and_Advancing_Phy|Benchmarking and Advancing Physical Reasoning in Large Language Models Through Agents]] · [link](https://arxiv.org/abs/2612.25837) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent]]
- [[Radar — Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy]]
- [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái]]
- [[Radar — Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]