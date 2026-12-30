---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Cryptography Policy
- Reflex-Guard
- SORU Unlearning
- textGrain Watermarking
- AI Governance
updated: '2026-12-30'
status: draft
source_count: 4
---

# An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ

> ⚠️ Vấn đề · 4 nguồn · 🗓 🆕 Mới 2026-12-09

## Vấn đề

- Các quy định hạn chế LLM thế hệ mới trong nghiên cứu mật mã học có rủi ro ngăn cản các phát hiện an ninh mạng hợp pháp và làm giảm khả năng phòng thủ hệ thống. · 🗓 2026-12-09
- Kỹ thuật xóa dữ liệu (machine unlearning) trong mô hình ngôn ngữ dễ gây sụt giảm hiệu năng tác vụ tổng quát hoặc mất ổn định khi quên hàng loạt chuỗi văn bản đồng thời. · 🗓 2026-12-09
- Các mô hình guardrail phát hiện prompt độc hại hiện tại bị rào cản về độ trễ cao (hàng trăm ms) và nguy cơ làm lộ dữ liệu khi gửi qua Cloud API. · 🗓 2026-12-09

## Điểm chính

- Bài luận của Paul Grubbs cảnh báo việc chính phủ và các lab AI hạn chế dùng LLM nghiên cứu mật mã sẽ gây tác động tiêu cực tới khoa học.
- Reflex-Guard kết hợp bộ mã hóa BGE 33M và tiền xử lý chuẩn hóa để phát hiện jailbreak với độ trễ chỉ 69,8 ms, đạt recall 95,9%.
- Phương pháp SORU thực hiện xóa tri thức (unlearning) dựa trên phân rã không gian con LoRA/SVD mà không làm suy giảm hiệu năng tác vụ chung.
- textGrain giới thiệu kỹ thuật đóng dấu bản quyền văn bản (watermarking) hiệu chỉnh theo entropy, giúp cân bằng giữa khả năng phát hiện và độ đa dạng văn bản sinh ra.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ (chi tiết)|An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (4)
- [[2026-12-09_radar_textGrain_Entropy-Calibrated_W|textGrain: Entropy-Calibrated Watermarking for Language Model Text]] · [link](https://arxiv.org/abs/2612.12290) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Un_cri_de_Cœur_chiffré_restric|Un cri de Cœur chiffré: restricting LLM usage for cryptography research is bad]] · [link](https://web.eecs.umich.edu/~paulgrub/essay.html) · 📅 Tue, 08 Dec 2026 19:57:30 +0000
- [[2026-12-09_radar_SORU_Decoupled-Subtraction_Unl|SORU: Decoupled-Subtraction Unlearning for Text Sequences in Post-Activation Space]] · [link](https://arxiv.org/abs/2612.12945) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Reflex-Guard_A_Low-Latency_Gua|Reflex-Guard: A Low-Latency Guardrail for LLM Prompt Safety Using Dense Semantic Embeddings]] · [link](https://arxiv.org/abs/2612.11742) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn, Bảo mật và Đánh giá AI]]
- [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]]
- [[Radar — Bảo mật và An toàn mô hình AI]]
- [[Radar — AI Safety, Security & Guardrails]]
- [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning]]
- [[Radar — Rủi ro An ninh Vật lý cho Các Trung tâm Dữ liệu tại Nga]]
- [[Radar — Bảo mật, An ninh mạng và Quyền riêng tư dữ liệu]]
- [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]]