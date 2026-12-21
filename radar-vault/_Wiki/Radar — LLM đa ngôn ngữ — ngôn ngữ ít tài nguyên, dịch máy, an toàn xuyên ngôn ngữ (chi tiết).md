---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ]] · 15 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

11 bài arXiv về LLM với các ngôn ngữ ngoài tiếng Anh.

- IRTIQA: khả năng tự tiến hoá của agent học bằng tiếng Anh có chuyển sang tiếng Urdu và đầu vào trộn mã Anh–Urdu không (benchmark song song DROP, SNIPS…). [[2026-11-28_radar_IRTIQA_Evolving_in_English_Eva|nguồn]]
- Dạy mô hình dịch MADLAD-400-3B các biến thể vùng — Tây Ban Nha Castilla và Mỹ Latinh, tiếng Asturias, Aragon, Aran — bằng LoRA. [[2026-11-27_radar_Teaching_a_Multilingual_Transl|nguồn]]
- Bố cục bàn phím FUTO mã nguồn mở và từ điển gõ đoán cho 5 ngôn ngữ Ural đang nguy cấp: Erzya, Moksha, Komi-Zyrian, Livonia, Skolt Sami. [[2026-11-27_radar_Open-Source_FUTO_Keyboard_Layo|nguồn]]
- Benchmark và hiệu chỉnh decision model [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]]: 25 mô hình [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] trên 17 ngôn ngữ — vốn được xếp hạng gần như chỉ bằng tiếng Anh dù router và guardrail dùng ngưỡng xác suất trực tiếp. [[2026-11-27_radar_Lost_in_Translation_Not_in_Con|nguồn]]
- Đánh giá năng lực ngữ pháp tiếng Ukraina chuẩn của 19 mô hình: đo bằng xác suất so với prompting, bộ dữ liệu 1.444 mục công bố kèm. [[2026-11-27_radar_Evaluating_Ukrainian_Grammatic|nguồn]]
- [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|Persona]] trợ lý khác nhau giữa các ngôn ngữ trong không gian kích hoạt — giải thích cơ chế vì sao LLM kém an toàn hơn ở [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]]. [[2026-11-24_radar_The_Assistant_Persona_Differs_|nguồn]]
- ORBIT: lái kích hoạt theo độ lệch cho kiểm chứng sự thật đa phương thức xuyên ngôn ngữ — VLM nhỏ sụt độ chính xác mạnh ở [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]]. [[2026-11-24_radar_ORBIT_Offset-based_Activation_|nguồn]]
- Tách 'vỏ ngôn ngữ': nghiên cứu kiểm soát nội dung về ngôn ngữ trình bày suy luận của mô hình thầy khi chưng cất suy luận [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]]. [[2026-11-24_radar_Isolating_the_Language_Shell_A|nguồn]]
- [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|Hy-MT3]] (Hunyuan): thế hệ 3 mô hình dịch [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] — 1.8B, 7B và 30B-A3B MoE — dịch chính xác, đầy đủ, trung thành hơn Hy-MT2. [[2026-11-24_radar_Hy-MT3_More_Accurate_Robust_an|nguồn]]
- Căn chỉnh mà không chuyển giao: cách [[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization|tokenization]] định hình biểu diễn xuyên ngôn ngữ khi [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI|pretraining]] [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] — [[Radar — Công cụ lập trình & Tối ưu hóa hiệu năng|tokenizer]] thường cấp quá ít từ vựng cho [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]]. [[2026-11-24_radar_Alignment_without_Transfer_Tok|nguồn]]
- 'Nghĩ [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] thay vì nghĩ nhiều hơn': khung phân tích và dạy suy luận trộn mã ([[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|code-switching]]) trong mô hình suy luận. [[2026-11-21_radar_Think_Multilingual_Not_Harder_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về an toàn, cấu trúc và giá trị của mô hình [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]].

- Tấn công trộn nhiều ngôn ngữ theo từng token có thể làm mô hình khó nhận ra ý đồ xấu; trên 17 nhóm trộn 4 ngôn ngữ và 3 mô hình ([[Radar — Định tuyến tối ưu hóa trong tinh chỉnh mô hình ngôn ngữ lớn|Qwen2.5]]-7B, Llama-3.1-8B, Aya-Expanse-8B), [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|hướng từ chối]] lấy từ tiếng Anh hay từ chính câu trộn đều tăng tỉ lệ từ chối 14–35 điểm % [[2026-12-03_radar_What_Gets_Lost_in_the_Mix_Revi|nguồn]]
- Lặp hoặc bỏ một khối 1–4 lớp liên tiếp (không đổi trọng số) trên 3 mô hình tiếng Ba Lan [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|Bielik]] 4.5B, 7B, 11B để đo độ dư thừa của các lớp [[2026-12-03_radar_Layer_duplication_and_redundan|nguồn]]
- [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|VALIGN]]: nối câu trả lời về giá trị của LLM [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] với lập trường trong dữ liệu tiền huấn luyện, thử trên 6 checkpoint BLOOM với kho ROOTS [[2026-12-03_radar_VALIGN_A_Corpus-to-Behavior_Fr|nguồn]]
- VLM nhỏ đọc văn bản trộn hai ngôn ngữ trong ảnh (ảnh chụp tweet Hinglish, ghi chú viết tay) bằng cùng cơ chế với văn bản thuần hay không [[2026-12-03_radar_Where_Language_Lives_Investiga|nguồn]]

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