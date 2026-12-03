---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 11
---

# LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ]] · 11 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

11 bài arXiv về LLM với các ngôn ngữ ngoài tiếng Anh.

- IRTIQA: khả năng tự tiến hoá của agent học bằng tiếng Anh có chuyển sang tiếng Urdu và đầu vào trộn mã Anh–Urdu không (benchmark song song DROP, SNIPS…). [[2026-11-28_radar_IRTIQA_Evolving_in_English_Eva|nguồn]]
- Dạy mô hình dịch MADLAD-400-3B các biến thể vùng — Tây Ban Nha Castilla và Mỹ Latinh, tiếng Asturias, Aragon, Aran — bằng LoRA. [[2026-11-27_radar_Teaching_a_Multilingual_Transl|nguồn]]
- Bố cục bàn phím FUTO mã nguồn mở và từ điển gõ đoán cho 5 ngôn ngữ Ural đang nguy cấp: Erzya, Moksha, Komi-Zyrian, Livonia, Skolt Sami. [[2026-11-27_radar_Open-Source_FUTO_Keyboard_Layo|nguồn]]
- Benchmark và hiệu chỉnh decision model đa ngôn ngữ: 25 mô hình open-weight trên 17 ngôn ngữ — vốn được xếp hạng gần như chỉ bằng tiếng Anh dù router và guardrail dùng ngưỡng xác suất trực tiếp. [[2026-11-27_radar_Lost_in_Translation_Not_in_Con|nguồn]]
- Đánh giá năng lực ngữ pháp tiếng Ukraina chuẩn của 19 mô hình: đo bằng xác suất so với prompting, bộ dữ liệu 1.444 mục công bố kèm. [[2026-11-27_radar_Evaluating_Ukrainian_Grammatic|nguồn]]
- Persona trợ lý khác nhau giữa các ngôn ngữ trong không gian kích hoạt — giải thích cơ chế vì sao LLM kém an toàn hơn ở ngôn ngữ ít tài nguyên. [[2026-11-24_radar_The_Assistant_Persona_Differs_|nguồn]]
- ORBIT: lái kích hoạt theo độ lệch cho kiểm chứng sự thật đa phương thức xuyên ngôn ngữ — VLM nhỏ sụt độ chính xác mạnh ở ngôn ngữ ít tài nguyên. [[2026-11-24_radar_ORBIT_Offset-based_Activation_|nguồn]]
- Tách 'vỏ ngôn ngữ': nghiên cứu kiểm soát nội dung về ngôn ngữ trình bày suy luận của mô hình thầy khi chưng cất suy luận đa ngôn ngữ. [[2026-11-24_radar_Isolating_the_Language_Shell_A|nguồn]]
- Hy-MT3 (Hunyuan): thế hệ 3 mô hình dịch đa ngôn ngữ — 1.8B, 7B và 30B-A3B MoE — dịch chính xác, đầy đủ, trung thành hơn Hy-MT2. [[2026-11-24_radar_Hy-MT3_More_Accurate_Robust_an|nguồn]]
- Căn chỉnh mà không chuyển giao: cách tokenization định hình biểu diễn xuyên ngôn ngữ khi pretraining đa ngôn ngữ — tokenizer thường cấp quá ít từ vựng cho ngôn ngữ ít tài nguyên. [[2026-11-24_radar_Alignment_without_Transfer_Tok|nguồn]]
- 'Nghĩ đa ngôn ngữ thay vì nghĩ nhiều hơn': khung phân tích và dạy suy luận trộn mã (code-switching) trong mô hình suy luận. [[2026-11-21_radar_Think_Multilingual_Not_Harder_|nguồn]]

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
