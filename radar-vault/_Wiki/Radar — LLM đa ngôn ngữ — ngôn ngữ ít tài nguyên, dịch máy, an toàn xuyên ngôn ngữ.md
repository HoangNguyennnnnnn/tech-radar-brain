---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- đa ngôn ngữ
- ngôn ngữ ít tài nguyên
- dịch máy
- Hy-MT3
- code-switching
- hướng từ chối
- trộn ngôn ngữ
- Bielik
- VALIGN
updated: '2026-12-27'
status: draft
source_count: 15
---

# LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Khoảng cách theo ngôn ngữ: persona trợ lý khác nhau giữa các ngôn ngữ, giải thích vì sao LLM kém an toàn hơn ở ngôn ngữ ít tài nguyên [[2026-11-24_radar_The_Assistant_Persona_Differs_|nguồn]]; VLM nhỏ sụt mạnh khi kiểm chứng sự thật bằng ngôn ngữ ít tài nguyên [[2026-11-24_radar_ORBIT_Offset-based_Activation_|nguồn]]; decision model xếp hạng gần như chỉ bằng tiếng Anh dù dùng cho 17 ngôn ngữ [[2026-11-27_radar_Lost_in_Translation_Not_in_Con|nguồn]].
- Nguyên nhân từ huấn luyện: tokenizer cấp quá ít từ vựng cho ngôn ngữ ít tài nguyên [[2026-11-24_radar_Alignment_without_Transfer_Tok|nguồn]]; ngôn ngữ trình bày suy luận khi chưng cất [[2026-11-24_radar_Isolating_the_Language_Shell_A|nguồn]]; suy luận trộn mã [[2026-11-21_radar_Think_Multilingual_Not_Harder_|nguồn]]; tự tiến hoá học bằng tiếng Anh có chuyển sang tiếng Urdu không [[2026-11-28_radar_IRTIQA_Evolving_in_English_Eva|nguồn]].
- Dịch máy và công cụ: Hy-MT3 (Hunyuan) 1.8B, 7B, 30B-A3B [[2026-11-24_radar_Hy-MT3_More_Accurate_Robust_an|nguồn]]; MADLAD-400 học biến thể vùng Tây Ban Nha, Asturias, Aragon, Aran [[2026-11-27_radar_Teaching_a_Multilingual_Transl|nguồn]]; bàn phím FUTO cho 5 ngôn ngữ Ural đang nguy cấp [[2026-11-27_radar_Open-Source_FUTO_Keyboard_Layo|nguồn]]; ngữ pháp tiếng Ukraina của 19 mô hình [[2026-11-27_radar_Evaluating_Ukrainian_Grammatic|nguồn]].
- An toàn xuyên ngôn ngữ: tấn công trộn 4 ngôn ngữ theo từng token; hướng từ chối lấy từ tiếng Anh hay từ câu trộn đều tăng tỉ lệ từ chối 14–35 điểm % [[2026-12-03_radar_What_Gets_Lost_in_the_Mix_Revi|nguồn]].
- Hiểu mô hình đa ngôn ngữ: độ dư thừa lớp của mô hình tiếng Ba Lan Bielik [[2026-12-03_radar_Layer_duplication_and_redundan|nguồn]]; nối câu trả lời về giá trị với lập trường trong dữ liệu tiền huấn luyện (VALIGN) [[2026-12-03_radar_VALIGN_A_Corpus-to-Behavior_Fr|nguồn]]; VLM nhỏ đọc văn bản trộn hai ngôn ngữ trong ảnh [[2026-12-03_radar_Where_Language_Lives_Investiga|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ (chi tiết)|LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ — chi tiết]]

## Nguồn (15)
- [[2026-12-03_radar_What_Gets_Lost_in_the_Mix_Revi|What Gets Lost in the Mix: Revisiting the Universal Refusal Direction under Multilingual Blending]] · [link](https://arxiv.org/abs/2612.02865) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Layer_duplication_and_redundan|Layer duplication and redundancy in Bielik models on Polish benchmarks: 4.5B, 7B and 11B]] · [link](https://arxiv.org/abs/2612.02900) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_VALIGN_A_Corpus-to-Behavior_Fr|VALIGN: A Corpus-to-Behavior Framework for Predicting Multilingual LLM Value Responses]] · [link](https://arxiv.org/abs/2612.03227) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Where_Language_Lives_Investiga|Where Language Lives: Investigating Code-Switching Across Modalities in Small Vision-Language Models]] · [link](https://arxiv.org/abs/2612.03605) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_IRTIQA_Evolving_in_English_Eva|IRTIQA: Evolving in English, Evaluated in Urdu -- Does Agent Self-Evolution Transfer from English to Urdu and Code-Switched Input?]] · [link](https://arxiv.org/abs/2611.34303) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Teaching_a_Multilingual_Transl|Teaching a Multilingual Translation Model Regional Varieties: Castilian and Latin American Spanish, Asturian, Aragonese and Aranese with MADLAD-400-3B-MT]] · [link](https://arxiv.org/abs/2611.33831) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Open-Source_FUTO_Keyboard_Layo|Open-Source FUTO Keyboard Layouts and Predictive Text for a Few Endangered Languages]] · [link](https://arxiv.org/abs/2611.33432) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Lost_in_Translation_Not_in_Con|Lost in Translation, Not in Confidence: Benchmarking and Calibrating Multilingual Decision Models]] · [link](https://arxiv.org/abs/2611.33307) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Evaluating_Ukrainian_Grammatic|Evaluating Ukrainian Grammatical Competence in Language Models: Probability Versus Prompting]] · [link](https://arxiv.org/abs/2611.34016) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_The_Assistant_Persona_Differs_|The Assistant Persona Differs Across Languages in Activation Space]] · [link](https://arxiv.org/abs/2611.27504) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_ORBIT_Offset-based_Activation_|ORBIT: Offset-based Activation Steering for Cross-lingual Multimodal Fact Verification]] · [link](https://arxiv.org/abs/2611.27421) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Isolating_the_Language_Shell_A|Isolating the Language Shell: A Content-Controlled Study of Multilingual Reasoning]] · [link](https://arxiv.org/abs/2611.27053) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Hy-MT3_More_Accurate_Robust_an|Hy-MT3: More Accurate, Robust and Practical Multilingual Translation Models in the Wild]] · [link](https://arxiv.org/abs/2611.27673) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Alignment_without_Transfer_Tok|Alignment without Transfer: Tokenization Impacts Cross-lingual Representations during Multilingual Language Model Pretraining]] · [link](https://arxiv.org/abs/2611.27491) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Think_Multilingual_Not_Harder_|Think Multilingual, Not Harder: A Framework for Analyzing and Teaching Code-Switched Reasoning]] · [link](https://arxiv.org/abs/2604.15490) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ]]
- [[Radar — Hạn chế của LLM trong dịch thuật tin nhắn cảnh báo khẩn cấp]]
- [[Radar — Đánh giá LLM trên ngôn ngữ ít tài nguyên và ứng dụng chuyên biệt]]
- [[Radar — Sự suy giảm không đồng đều các năng lực ngôn ngữ khi lượng hóa LLM]]