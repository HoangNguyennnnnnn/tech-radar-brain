---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Healthcare LLM
- ReCAT
- Uncertainty Calibration
- Emotion Classification
- Clinical Safety
updated: '2026-12-18'
status: draft
source_count: 4
---

# Đánh giá Độ tin cậy và Sự Căn chỉnh của Mô hình LLM

> 📄 Thông tin · 4 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Khung đánh giá y tế hai trụ cột (cci và IWRI) kiểm tra 5 LLM hàng đầu; ChatGPT-5.5 và Gemini 3.5 đạt tỉ lệ đạt an toàn lâm sàng cao nhất (~97% và 95%).
- Các LLM cỡ nhỏ chuyên biệt y tế gặp tỉ lệ vi phạm an toàn nghiêm trọng lên tới 5,6% và dễ rơi vào trạng thái nịnh hót (sycophancy).
- Khung ReCAT ứng dụng Bayesian giúp hiệu chỉnh độ tin cậy của LLM trên 65 ngôn ngữ châu Phi, giảm từ 60,3% đến 92,2% Brier score.
- Phép đo SDM (Similarity-Distance-Magnitude) mở rộng thành công khả năng định lượng độ bất định trên các LLM Transformer dạng Mixture-of-Experts và kiến trúc lặp (looped architecture).
- Mất mát Overlap-Aware Soft-InfoNCE nâng cao hiệu năng phân loại cảm xúc tinh vi (GoEmotions) nhờ tận dụng phân bố nhãn để loại bỏ tín hiệu âm tính giả.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá Độ tin cậy và Sự Căn chỉnh của Mô hình LLM (chi tiết)|Đánh giá Độ tin cậy và Sự Căn chỉnh của Mô hình LLM — chi tiết]]

## Nguồn (4)
- [[2026-12-09_radar_Representations_for_Calibratin|Representations for Calibrating Uncertainty]] · [link](https://arxiv.org/abs/2502.20167) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Trustworthy_LLMs_for_Healthcar|Trustworthy LLMs for Healthcare: Benchmarking Clinical Safety, Empathy, and Sycophancy]] · [link](https://arxiv.org/abs/2612.11759) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_ReCAT_Recalibrating_LLM_Confid|ReCAT: Recalibrating LLM Confidence on African-Language Tasks]] · [link](https://arxiv.org/abs/2612.12449) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Overlap-Aware_Soft-InfoNCE_for|Overlap-Aware Soft-InfoNCE for Fine-Grained Emotion Classification]] · [link](https://arxiv.org/abs/2612.11754) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM]]