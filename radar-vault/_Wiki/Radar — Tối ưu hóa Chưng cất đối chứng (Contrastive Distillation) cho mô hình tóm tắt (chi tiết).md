---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu thực nghiệm đánh giá phương pháp chưng cất đối chứng (LLM-as-teacher contrastive distillation) áp dụng cho nhiệm vụ tóm tắt hội thoại. Tác giả phân tích trên hai trục: chiến lược huấn luyện và kiến trúc mô hình học sinh. Đánh giá kiểm thử Wilcoxon trên BART-Base cho thấy lợi ích ngữ nghĩa của học đối chứng chỉ xuất hiện rõ ràng dưới điều kiện tài nguyên huấn luyện đủ lớn. Khi mở rộng sang kiến trúc Decoder-only (Qwen2.5-0.5B), mô hình thể hiện mức độ phản hồi khác biệt: mặc dù nâng cao độ mạch lạc và nhất quán ngữ nghĩa, việc học đối chứng không mang lại mức cải thiện đồng đều như trên kiến trúc Encoder-Decoder truyền thống.

---

## Nguồn (1)
- [[2026-12-22_radar_When_Does_Contrastive_Distilla|When Does Contrastive Distillation Help? Contrastive Learning Strategy and Student Architecture in Dialogue Summarization]] · [link](https://arxiv.org/abs/2612.30771) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
