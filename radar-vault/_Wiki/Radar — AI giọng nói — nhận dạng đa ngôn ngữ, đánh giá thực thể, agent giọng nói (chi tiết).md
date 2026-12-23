---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Bốn tin và 3 bài arXiv về nhận dạng giọng nói và [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|agent giọng nói]].

- μ-Bench: [[Radar — Benchmark mới cho AI agent — điều khiển dài hạn, khoa học, 3D, doanh nghiệp|benchmark agent]] giọng nói trong không gian chung phục vụ nhiều người cùng lúc (song công, người dùng phản ứng giữa phiên), phải giữ quyền hạn và [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] của từng người. [[2026-11-28_radar_mu-Bench_Benchmarking_Multi-Us|nguồn]]
- Thích ứng nhận dạng giọng nói ([[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|ASR]]) dựa trên LLM chỉ bằng tài liệu viết của miền mới — không cần audio hay transcript đích, đúng tình huống onboarding khách hàng mới. [[2026-11-24_radar_No_Audio_No_Transcripts_No_Pro|nguồn]]
- TELEVAL: benchmark mô hình ngôn ngữ nói trong tương tác tiếng Trung — điểm tác vụ cao chưa chắc phản hồi bằng lời tự nhiên, phù hợp. [[2026-11-21_radar_TELEVAL_A_Benchmark_Designed_f|nguồn]]
- Voice Code Bench gia nhập [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|Open ASR Leaderboard]] ([[Hugging Face]]): đo lỗi nhận dạng các thực thể quan trọng (email, mã thành viên, lệnh) mà WER coi như mọi từ khác. [[2026-12-03_radar_Voice_Code_Bench_joins_the_Ope|nguồn]]
- IBM [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|Research]] dựng [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|agent giọng nói]] cho các ngôn ngữ [[Radar — Tích hợp tính năng ứng dụng liên kết và Gemini Agent trên Google Search|Ấn Độ]] trên nền CUGA. [[2026-11-26_radar_An_Indic_Voice_Agent_with_CUGA|nguồn]]
- [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|Rumble-2-Flash]]: mô hình nhận dạng giọng nói mở 0,5B tham số cho hơn 40 ngôn ngữ, giấy phép Apache 2.0. [[2026-11-21_radar_Rumble-2-Flash_an_open_05B_spe|nguồn]]
- Quebec (Yarn, Show HN): API [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|timestamp]] từng từ từ giọng nói, 75% sai lệch dưới 20 ms — cần cho cắt ghép video người nói. [[2026-11-21_radar_Show_HN_An_API_for_word_timest|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về nhận dạng giọng nói ít dữ liệu và [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|SpeechLLM]].

- Thích nghi Whisper cho [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|phương ngữ Hy Lạp]] ít dữ liệu: mượn ngôn ngữ gần, học đa nhiệm nhận dạng + dịch và học theo giáo trình [[2026-12-03_radar_Beyond_Standard_Greek_Adapting|nguồn]]
- SHEMA: cải thiện cách [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|SpeechLLM]] đóng băng 'nghe' luồng giọng nói bằng tiền tố theo thời gian và độ sâu, thay vì chỉ tăng phần suy luận [[2026-12-03_radar_SHEMA_Learning_to_Listen_with_|nguồn]]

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