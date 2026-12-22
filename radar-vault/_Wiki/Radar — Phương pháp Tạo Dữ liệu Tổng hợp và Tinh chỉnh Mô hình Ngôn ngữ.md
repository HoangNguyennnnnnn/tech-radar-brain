---
type: note
aliases:
- MarketingSynth
- Synthetic Data
- HyFi-Flow
- DataSmith
- DECoR
- Instruction Tuning
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- Khung MarketingSynth sử dụng 1.051 bản ghi khảo sát người thật để hiệu chỉnh nhóm khán giả tổng hợp LLM, nâng tương quan độ trung thực cá nhân từ r = 0,067 lên r = 0,489.
- Thêm 5–10% dữ liệu suy luận ký hiệu tổng hợp từ chương trình ngắn giúp tăng 14 điểm chính xác trên ProofWriter và 7 điểm trên GPQA-Diamond cho Qwen2.5-7B.
- HyFi-Flow sử dụng khớp dòng ẩn (latent flow matching) để tạo dữ liệu tài chính tổng hợp bảo toàn phụ thuộc cấu trúc giữa hồ sơ khách hàng và lịch sử giao dịch.
- DataSmith tích hợp công cụ tra cứu (web, kho tri thức ngôn ngữ) vào quá trình tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] đa ngữ, giúp tăng 5,5 điểm phần trăm hiệu suất ở các [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]].
- DECoR huấn luyện mô hình 1.5B bằng RL để tự động bổ sung chú thích mã nguồn, tạo ra 52 tỷ token dữ liệu làm giàu cho tiền huấn luyện.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ (chi tiết)|Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (5)
- [[2026-12-05_radar_MarketingSynth_Grounding_and_C|MarketingSynth: Grounding and Calibrating Synthetic Audiences for Marketing Research]] · [link](https://arxiv.org/abs/2612.05544) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Lead_into_Gold_The_Surprising_|Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs]] · [link](https://arxiv.org/abs/2612.04365) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_HyFi-Flow_Dependency-Preservin|HyFi-Flow: Dependency-Preserving Latent Generation for Hybrid Financial Data Synthesis]] · [link](https://arxiv.org/abs/2612.05829) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_DataSmith_Synthesizing_Multili|DataSmith: Synthesizing Multilingual Instruction-Tuning Data with the Help of External Tools]] · [link](https://arxiv.org/abs/2612.04691) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_DECoR_Boosting_Coding_LLMs_Thr|DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting]] · [link](https://arxiv.org/abs/2612.05203) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt]]
- [[Radar — Đánh giá mô hình ngôn ngữ lớn qua dữ liệu tổng hợp và định kiến]]
- [[Radar — Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM]]