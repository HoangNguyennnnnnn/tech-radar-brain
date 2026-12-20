---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- Cohere Transcribe 2
- fihrIA-ASR
- Contextual Biasing
- GeLDA
- Atypical Speech
updated: '2026-12-20'
status: draft
source_count: 5
---

# Tách chiết và Nhận dạng Giọng nói Đa ngôn ngữ

> 📈 Xu hướng · 5 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Cohere ra mắt Transcribe 2 (2B tham số) và bản Nano (450M tham số), dẫn đầu bảng xếp hạng OpenASR của HuggingFace và vượt qua ElevenLabs Scribe v3.
- Họ mô hình fihrIA-ASR dành riêng cho tiếng Darija (Morocco) giảm 42% độ phân rã subword và tăng tốc suy luận 1,65 lần nhờ bộ tokenizer 89.000 token.
- Bộ công cụ mã nguồn mở cbias cung cấp môi trường đánh giá chuẩn hóa cho 7 phương pháp Contextual Biasing trên Whisper và Parakeet.
- Tokenizer dựa trên âm tiết (Syllable-based) nâng cao độ bền vững cho mô hình CTC 1B tham số khi nhận dạng giọng nói bất thường (atypical speech).
- Khung GeLDA tổng hợp dữ liệu ẩn trong không gian SFM thông qua mô hình khuếch tán điều kiện, tăng 5,7% điểm recall cho nhận dạng cảm xúc giọng nói zero-shot.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tách chiết và Nhận dạng Giọng nói Đa ngôn ngữ (chi tiết)|Tách chiết và Nhận dạng Giọng nói Đa ngôn ngữ — chi tiết]]

## Nguồn (5)
- [[2026-12-09_radar_fihrIA-ASR_State-of-the-Art_Sp|fihrIA-ASR: State-of-the-Art Speech Recognition and Semantic Evaluation for Moroccan Darija]] · [link](https://arxiv.org/abs/2612.11785) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_cbias_A_Unified_Toolkit_for_Be|cbias: A Unified Toolkit for Benchmarking Contextual Biasing in ASR]] · [link](https://arxiv.org/abs/2612.12661) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Syllable-based_Tokenization_Im|Syllable-based Tokenization Improves Robustness for Atypical Speech]] · [link](https://arxiv.org/abs/2612.12935) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Semantics-Aware_Generative_Lat|Semantics-Aware Generative Latent Data Augmentation for Zero-shot Speech Emotion Recognition]] · [link](https://arxiv.org/abs/2602.02841) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Cohere_launches_Transcribe_2_a|Cohere launches Transcribe 2 and nano version with lower error rate]] · [link](https://digestai.news/story/cohere-launches-transcribe-2-and-nano-version-with-lower-error-rate?utm_source=rss) · 📅 Mon, 07 Dec 2026 14:00:00 GMT

## Liên quan
- [[Radar — Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ]]
- [[Radar — Tinh chỉnh Whisper trên thiết bị di động cho giọng tiếng Anh Đông Phi]]