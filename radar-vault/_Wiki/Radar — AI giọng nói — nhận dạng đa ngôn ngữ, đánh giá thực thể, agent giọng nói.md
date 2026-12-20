---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- ASR
- agent giọng nói
- Rumble-2-Flash
- Open ASR Leaderboard
- timestamp
- Whisper
- phương ngữ Hy Lạp
- SpeechLLM
updated: '2026-12-20'
status: draft
source_count: 9
---

# AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói

> 📄 Thông tin · 9 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mô hình và dịch vụ: Rumble-2-Flash — ASR mở 0,5B tham số cho hơn 40 ngôn ngữ, Apache 2.0 [[2026-11-21_radar_Rumble-2-Flash_an_open_05B_spe|nguồn]]; Quebec — API timestamp từng từ, 75% sai lệch dưới 20 ms [[2026-11-21_radar_Show_HN_An_API_for_word_timest|nguồn]]; IBM dựng agent giọng nói cho ngôn ngữ Ấn Độ [[2026-11-26_radar_An_Indic_Voice_Agent_with_CUGA|nguồn]].
- Đánh giá đúng chỗ quan trọng: Voice Code Bench đo lỗi ở email, mã thành viên, lệnh mà WER bỏ qua [[2026-12-03_radar_Voice_Code_Bench_joins_the_Ope|nguồn]]; agent giọng nói phục vụ nhiều người cùng lúc (μ-Bench) [[2026-11-28_radar_mu-Bench_Benchmarking_Multi-Us|nguồn]]; mô hình ngôn ngữ nói tiếng Trung (TELEVAL) [[2026-11-21_radar_TELEVAL_A_Benchmark_Designed_f|nguồn]].
- Thích ứng ASR chỉ bằng tài liệu viết của miền mới, không cần audio [[2026-11-24_radar_No_Audio_No_Transcripts_No_Pro|nguồn]].
- Thích nghi Whisper cho phương ngữ Hy Lạp ít dữ liệu [[2026-12-03_radar_Beyond_Standard_Greek_Adapting|nguồn]]; cải thiện cách SpeechLLM đóng băng 'nghe' luồng giọng nói (SHEMA) [[2026-12-03_radar_SHEMA_Learning_to_Listen_with_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói (chi tiết)|AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói — chi tiết]]

## Nguồn (9)
- [[2026-12-03_radar_Beyond_Standard_Greek_Adapting|Beyond Standard Greek: Adapting Whisper for Greek Dialects through Curriculum Multitask Learning]] · [link](https://arxiv.org/abs/2612.03953) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_SHEMA_Learning_to_Listen_with_|SHEMA: Learning to Listen with Temporal-Depth Prefixes for Frozen SpeechLLMs]] · [link](https://arxiv.org/abs/2612.03229) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_mu-Bench_Benchmarking_Multi-Us|$\mu$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents]] · [link](https://arxiv.org/abs/2611.34920) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_No_Audio_No_Transcripts_No_Pro|No Audio, No Transcripts, No Problem: LLM-based ASR Adaptation Using Only Domain Documents]] · [link](https://arxiv.org/abs/2611.27434) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_TELEVAL_A_Benchmark_Designed_f|TELEVAL: A Benchmark Designed for Spoken Language Models in Chinese Interactive Scenarios]] · [link](https://arxiv.org/abs/2507.18061) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-03_radar_Voice_Code_Bench_joins_the_Ope|Voice Code Bench joins the Open ASR Leaderboard]] · [link](https://huggingface.co/blog/voice-code-bench) · 📅 Wed, 02 Dec 2026 00:00:00 GMT
- [[2026-11-26_radar_An_Indic_Voice_Agent_with_CUGA|An Indic Voice Agent with CUGA]] · [link](https://huggingface.co/blog/ibm-research/an-indic-voice-agent-with-cuga) · 📅 Wed, 25 Nov 2026 10:22:09 GMT
- [[2026-11-21_radar_Rumble-2-Flash_an_open_05B_spe|Rumble-2-Flash: an open 0.5B speech model for 40+ languages]] · [link](https://huggingface.co/blog/rumble-2-flash) · 📅 Wed, 18 Nov 2026 00:00:00 GMT
- [[2026-11-21_radar_Show_HN_An_API_for_word_timest|Show HN: An API for word timestamps from speech, 75% within 20ms]] · [link](https://quebec.yarn.so) · 📅 Tue, 17 Nov 2026 15:16:45 +0000

## Liên quan
- [[Radar — Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ]]
- [[Radar — Mô hình Hoá Giọng nói, Xử lý Âm thanh và Hiệu chỉnh Chuỗi Văn bản Trực tiếp]]
- [[Radar — Xử lý Ngôn ngữ Tự nhiên, Xử lý Giọng nói và Retrieval cho Ngôn ngữ Ít tài nguyên]]