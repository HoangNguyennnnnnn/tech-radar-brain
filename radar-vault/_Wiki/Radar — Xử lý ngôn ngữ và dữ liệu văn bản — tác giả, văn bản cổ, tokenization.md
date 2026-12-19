---
type: note
aliases:
- xác định tác giả
- nhân văn số
- tokenization
- bộ dữ liệu văn bản
- phân loại văn bản
- Devanagari
- Coh-Metrix
- đa nghĩa lịch đại
- theo dõi mắt
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-19'
---

# Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Nhân văn số: thư từ Cải cách của Heinrich Bullinger (1504–1575) [[2026-11-21_radar_Retrieving_Patristic_Reference|nguồn]]; biểu diễn câu cho văn bản ngôn ngữ cổ nhiều nhiễu [[2026-11-21_radar_From_transcription_to_semantic|nguồn]]; lời thoại trực tiếp trong tiểu thuyết [[2026-11-24_radar_NightmareDiscourseBench_A_Benc|nguồn]]; cải thiện phương pháp Delta xác định tác giả [[2026-11-28_radar_How_resampling_method_can_help|nguồn]].
- Bộ dữ liệu: diễn ngôn chính trị Thượng viện Liên bang Đức [[2026-11-27_radar_The_Bundesrat_corpus_A_dataset|nguồn]]; tính năng ô tô trong tin rao bán [[2026-11-27_radar_Auto-Features_An_LLM-Assisted_|nguồn]].
- Mô hình và lý thuyết: mô hình BPE đã 'thấy' bao nhiêu byte ([[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]].8) [[2026-11-24_radar_How_Many_Bytes_Has_a_BPE_Model|nguồn]]; [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] câu và phân rã mệnh đề [[2026-11-27_radar_Verifiable_but_Not_Predictable|nguồn]]; phân loại xuyên miền (ICARE) [[2026-11-21_radar_ICARE_cross-domain_text_classi|nguồn]]; Merge có là đại số Hopf [[2026-11-21_radar_Does_Merge_Form_a_Hopf_Algebra|nguồn]].
- Tokenizer chữ Devanagari dùng ít token nhất, kèm câu hỏi ít token có đồng nghĩa mô hình tốt hơn không (Ancoda) [[2026-12-03_radar_Fewer_Tokens_Are_Not_Enough_A_|nguồn]].
- Coh-Metrix cho tiếng Đức [[2026-12-03_radar_Coh-Metrix_for_German_Developm|nguồn]]; nghĩa của từ tương tác theo thời gian [[2026-12-03_radar_This_Is_Not_a_Competition_Mode|nguồn]]; sinh đường quét mắt khi đọc cho từng nhóm người đọc [[2026-12-03_radar_Mixture-of-Readers_MoRe_Enabli|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization (chi tiết)|Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization — chi tiết]]

## Nguồn (14)
- [[2026-12-03_radar_Fewer_Tokens_Are_Not_Enough_A_|Fewer Tokens Are Not Enough: A Devanagari Tokenizer with Protected Letter Units, Tested at the Model Level]] · [link](https://arxiv.org/abs/2612.03368) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Coh-Metrix_for_German_Developm|Coh-Metrix for German: Development, Validation, and Cross-Linguistic Evaluation of a Multilevel Text Analysis Resource]] · [link](https://arxiv.org/abs/2612.02824) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_This_Is_Not_a_Competition_Mode|This Is Not a Competition: Modeling Interactions Between Word Senses in a Diachronic Polysemy Dataset Using Replicator Dynamics]] · [link](https://arxiv.org/abs/2612.04264) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Mixture-of-Readers_MoRe_Enabli|Mixture-of-Readers (MoRe): Enabling Scanpath Generation for Different Reader Groups]] · [link](https://arxiv.org/abs/2612.03499) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_How_resampling_method_can_help|How resampling method can help us: Improving the Delta model]] · [link](https://arxiv.org/abs/2611.34137) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Verifiable_but_Not_Predictable|Verifiable but Not Predictable: What Sentence Embeddings Know About Propositional Decomposition]] · [link](https://arxiv.org/abs/2611.33668) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Bundesrat_corpus_A_dataset|The Bundesrat corpus: A dataset of political discourse in the German Federal Council]] · [link](https://arxiv.org/abs/2611.33173) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Auto-Features_An_LLM-Assisted_|Auto-Features: An LLM-Assisted Corpus for Contextual Recognition of Standard and Optional Car Features]] · [link](https://arxiv.org/abs/2611.33974) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_NightmareDiscourseBench_A_Benc|NightmareDiscourseBench: A Benchmark Dataset for Fictional Direct Discourse Identification Pipelines]] · [link](https://arxiv.org/abs/2611.27059) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_How_Many_Bytes_Has_a_BPE_Model|How Many Bytes Has a BPE Model Seen? Estimating Byte-Token Exposure in Pretraining from Corpus Statistics and Embedding Norms]] · [link](https://arxiv.org/abs/2611.27506) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Retrieving_Patristic_Reference|Retrieving Patristic References and Modelling Topics in Bullinger's Reformation Correspondence]] · [link](https://arxiv.org/abs/2611.25247) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_ICARE_cross-domain_text_classi|ICARE: cross-domain text classification with incremental class-aware representation and distillation learning]] · [link](https://arxiv.org/abs/2611.24959) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_From_transcription_to_semantic|From transcription to semantic corpus analysis: unsupervised learning of sentence representations for ancient languages]] · [link](https://arxiv.org/abs/2607.24542) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Does_Merge_Form_a_Hopf_Algebra|Does Merge Form a Hopf Algebra? Coproducts, Traces, and the Prospects of Algebraic Minimalism]] · [link](https://arxiv.org/abs/2611.11502) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá và huấn luyện mô hình ngôn ngữ]]