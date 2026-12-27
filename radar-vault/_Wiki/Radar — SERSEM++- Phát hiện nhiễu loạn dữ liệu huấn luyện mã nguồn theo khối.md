---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["SERSEM++", "Membership Inference", "Code Language Models", "Data Contamination", "StarCoder2-3B"]
updated: 2026-12-27
status: draft
source_count: 1
---

# SERSEM++: Phát hiện nhiễu loạn dữ liệu huấn luyện mã nguồn theo khối

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- SERSEM++ là phương pháp Membership Inference (suy luận thành viên) hộp trắng giúp phát hiện tập dữ liệu mã nguồn có bị rò rỉ vào tập huấn luyện của LLM hay không.
- Kết hợp biểu diễn toàn bộ tệp (whole-file) và biểu diễn cấp khối mã (block-level) thông qua chú ý đầu đơn và gộp vai trò cú pháp.
- Đạt ROC-AUC 0.8914 trên StarCoder2-3B và 0.8909 trên Mellum-4B (vượt trội so với mức 0.8226 của SERSEM cũ).
- Tỷ lệ phát hiện đúng (TPR) đạt 24.2% và 25.5% tại mức ngân sách báo động giả (FPR) 1%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — SERSEM++- Phát hiện nhiễu loạn dữ liệu huấn luyện mã nguồn theo khối (chi tiết)|SERSEM++: Phát hiện nhiễu loạn dữ liệu huấn luyện mã nguồn theo khối — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_SERSEM_Block-Aware_Membership_|SERSEM++: Block-Aware Membership Inference in Code Language Models]] · [link](https://arxiv.org/abs/2612.32520) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
