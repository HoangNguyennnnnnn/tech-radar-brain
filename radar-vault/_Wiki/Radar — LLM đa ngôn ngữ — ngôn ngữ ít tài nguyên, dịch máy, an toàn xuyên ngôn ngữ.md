---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["đa ngôn ngữ", "ngôn ngữ ít tài nguyên", "dịch máy", "Hy-MT3", "code-switching"]
updated: 2026-12-03
status: draft
source_count: 11
---

# LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Khoảng cách theo ngôn ngữ: persona trợ lý khác nhau giữa các ngôn ngữ, giải thích vì sao LLM kém an toàn hơn ở ngôn ngữ ít tài nguyên [[2026-11-24_radar_The_Assistant_Persona_Differs_|nguồn]]; VLM nhỏ sụt mạnh khi kiểm chứng sự thật bằng ngôn ngữ ít tài nguyên [[2026-11-24_radar_ORBIT_Offset-based_Activation_|nguồn]]; decision model xếp hạng gần như chỉ bằng tiếng Anh dù dùng cho 17 ngôn ngữ [[2026-11-27_radar_Lost_in_Translation_Not_in_Con|nguồn]].
- Nguyên nhân từ huấn luyện: tokenizer cấp quá ít từ vựng cho ngôn ngữ ít tài nguyên [[2026-11-24_radar_Alignment_without_Transfer_Tok|nguồn]]; ngôn ngữ trình bày suy luận khi chưng cất [[2026-11-24_radar_Isolating_the_Language_Shell_A|nguồn]]; suy luận trộn mã [[2026-11-21_radar_Think_Multilingual_Not_Harder_|nguồn]]; tự tiến hoá học bằng tiếng Anh có chuyển sang tiếng Urdu không [[2026-11-28_radar_IRTIQA_Evolving_in_English_Eva|nguồn]].
- Dịch máy và công cụ: Hy-MT3 (Hunyuan) 1.8B, 7B, 30B-A3B [[2026-11-24_radar_Hy-MT3_More_Accurate_Robust_an|nguồn]]; MADLAD-400 học biến thể vùng Tây Ban Nha, Asturias, Aragon, Aran [[2026-11-27_radar_Teaching_a_Multilingual_Transl|nguồn]]; bàn phím FUTO cho 5 ngôn ngữ Ural đang nguy cấp [[2026-11-27_radar_Open-Source_FUTO_Keyboard_Layo|nguồn]]; ngữ pháp tiếng Ukraina của 19 mô hình [[2026-11-27_radar_Evaluating_Ukrainian_Grammatic|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ (chi tiết)|LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ — chi tiết]]

## Nguồn (11)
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
