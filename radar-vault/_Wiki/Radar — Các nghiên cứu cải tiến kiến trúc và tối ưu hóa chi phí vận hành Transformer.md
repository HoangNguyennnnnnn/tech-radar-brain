---
aliases:
- Amplitude Budget
- QKV Attention
- HiDraft
- Network of Theseus
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-12'
---

# Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Nghiên cứu "Price, Don't Erase" đề xuất cơ chế Amplitude Budget khắc phục hiện tượng sụp đổ định lượng (quantization collapse) trên Transformer.
- Phương pháp Comparison Machine thay thế toàn bộ cơ chế QKV Attention bằng một toán tử so sánh phản đối xứng (antisymmetric comparison operator).
- Thuật toán HiDraft giúp giải mã speculative decoding cho ngữ cảnh dài (256K token) nhanh hơn tới 2.6 lần.
- Kỹ thuật Network of Theseus (NoT) của MIT giúp thu nhỏ kích thước mô hình Transformer bằng cách thay thế từng lớp mạng đại diện.
- Phân tích về kiến trúc không chứa bias (bias-free) chỉ ra tác động hình học của việc loại bỏ [[Radar — Bất bình đẳng nguy cơ báo nhầm của công cụ phát hiện văn bản AI|bias]] tới khả năng tìm kiếm và định tuyến MoE.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer (chi tiết)|Các nghiên cứu cải tiến kiến trúc và tối ưu hóa chi phí vận hành Transformer — chi tiết]]

## Nguồn (5)
- [[2026-12-10_radar_Price_Dont_Erase_An_Amplitude_|Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization]] · [link](https://arxiv.org/abs/2612.14305) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Is_Bias-Free_Architecture_Real|Is Bias-Free Architecture Really Free?]] · [link](https://arxiv.org/abs/2612.14224) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HiDraft_Long_Context_Speculati|HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV]] · [link](https://arxiv.org/abs/2612.14420) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Replacing_QKV_with_a_Compariso|Replacing QKV with a Comparison Operator]] · [link](https://arxiv.org/abs/2612.14672) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_MIT_researchers_introduce_Netw|MIT researchers introduce Network of Theseus method to shrink deep-learning models]] · [link](https://digestai.news/story/mit-researchers-introduce-network-of-theseus-method-to-shrink-deep-lea?utm_source=rss) · 📅 Wed, 09 Dec 2026 05:00:00 GMT

## Liên quan
- [[Radar — Tối ưu hóa Biên dịch Lượng tử]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]
- [[Radar — Nghiên cứu Tối ưu hóa Kiến trúc Transformer & Học máy (Transformer Optimization]]