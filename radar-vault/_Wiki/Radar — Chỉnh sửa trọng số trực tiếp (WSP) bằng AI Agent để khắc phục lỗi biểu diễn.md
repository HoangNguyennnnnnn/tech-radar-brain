---
type: note
aliases:
- Weight-Space Programming
- WSP
- Scalpel
- LLM Agent
- Security Patch Classifiers
- Direct Weight Edit
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Lần đầu áp dụng Lập trình Không gian Trọng số (WSP) cho [[AI Agent]] (claude-fable-5-2) đọc và sửa trực tiếp trọng số mạng nơ-ron mà không cần lan truyền ngược hay vòng lặp huấn luyện.
- Thực nghiệm trên 12 mô hình phân loại bản vá bảo mật (silent security patch classifiers).
- Agent tự tìm ra lỗi trong bảng [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]]: các từ không xuất hiện trong tập huấn luyện bị giữ giá trị khởi tạo ngẫu nhiên.
- Agent sửa trực tiếp trọng số, giúp tăng điểm F1 lên tới 2.3 điểm chỉ trong vài miligiây trên CPU, tương đương hiệu quả huấn luyện lại với token UNK.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn (chi tiết)|Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Representing_Unseen_Tokens_by_|Representing Unseen Tokens by Direct Weight Editing: An LLM-Agent Study on Security-Patch Classifiers]] · [link](https://arxiv.org/abs/2612.17823) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Suy luận đặc tính mạng sinh học trực tiếp từ trọng số mô hình]]
- [[Radar — Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế]]
- [[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức]]
- [[Radar — Mô hình tiên phong viết lại trọng số (weight-space programming) và sửa tri thức (chi tiết)]]