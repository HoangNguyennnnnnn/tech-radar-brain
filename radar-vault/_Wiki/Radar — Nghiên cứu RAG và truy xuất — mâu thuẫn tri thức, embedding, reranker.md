---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["RAG", "embedding", "reranker", "xung đột tri thức", "text-to-SQL"]
updated: 2026-12-03
status: draft
source_count: 13
---

# Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker

> 🔬 Nghiên cứu · 13 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Mâu thuẫn giữa ngữ cảnh truy xuất và tri thức sẵn có của mô hình: ReCon [[2026-12-01_radar_ReCon_Toward_Balanced_Learning|nguồn]], SPARK [[2026-11-21_radar_SPARK_Adaptive_Parametric_Know|nguồn]]; câu hỏi chỉ được tài liệu trả lời một phần [[2026-11-27_radar_When_the_Knowledge_Runs_Out_A_|nguồn]].
- Truy xuất đúng thứ cần: dừng thích ứng khi bằng chứng đã đủ cho hỏi đáp nhạy thời gian (TASTE) [[2026-12-01_radar_TASTE_Time-Aware_Sequential_Ev|nguồn]]; truy xuất theo ràng buộc cấu trúc cho văn bản tuân thủ (CA-RAG) [[2026-11-28_radar_CA-RAG_Constraint-Aligned_Retr|nguồn]]; câu hỏi có phủ định, loại trừ (DEO) [[2026-11-21_radar_DEO_Training-Free_Direct_Embed|nguồn]]; RAG theo khung Bayes (BRAG) [[2026-11-27_radar_BRAG_Bayesian_Retrieval_Augmen|nguồn]].
- Embedding và reranker: embedding nhạy với sự thật hơn phong cách [[2026-11-27_radar_Focus_On_Facts_Stylistically_I|nguồn]]; đánh giá embedding đa phương thức bằng phán đoán của người [[2026-11-28_radar_Aligned_Machine_A_Benchmark_fo|nguồn]]; khảo sát embedding omnimodal [[2026-11-21_radar_From_Fragmentation_to_Fusion_A|nguồn]]; ghép reranker khác loại không cần huấn luyện chung [[2026-11-27_radar_When_Rerankers_Work_Together_B|nguồn]].
- Hỏi dữ liệu có cấu trúc: ngân hàng ngữ cảnh text-to-SQL doanh nghiệp [[2026-11-24_radar_Know_Your_Context_Bank_Repairi|nguồn]]; nhận ra câu hỏi có nhiều cách hiểu tính toán [[2026-11-21_radar_Asking_but_Missing_Decision_Co|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker (chi tiết)|Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker — chi tiết]]

## Nguồn (13)
- [[2026-12-01_radar_TASTE_Time-Aware_Sequential_Ev|TASTE: Time-Aware Sequential Evidence Selection with Adaptive Stopping for Time-Sensitive Question Answering]] · [link](https://arxiv.org/abs/2611.35454) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_ReCon_Toward_Balanced_Learning|ReCon: Toward Balanced Learning under Inter-Context and Context-Memory Conflicts]] · [link](https://arxiv.org/abs/2611.35803) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_CA-RAG_Constraint-Aligned_Retr|CA-RAG: Constraint-Aligned Retrieval for Structurally Faithful Long-Form Generation]] · [link](https://arxiv.org/abs/2611.33497) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Aligned_Machine_A_Benchmark_fo|Aligned Machine: A Benchmark for Evaluating Multimodal Embedding Similarity via Human Comparative Judgements]] · [link](https://arxiv.org/abs/2611.33594) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_When_the_Knowledge_Runs_Out_A_|When the Knowledge Runs Out: A Part-Level Pilot Evaluation of How Language Models Handle Partially Covered Questions]] · [link](https://arxiv.org/abs/2611.33428) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_When_Rerankers_Work_Together_B|When Rerankers Work Together: Better and Faster Reranking without Joint Training]] · [link](https://arxiv.org/abs/2611.33844) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Focus_On_Facts_Stylistically_I|Focus On Facts: Stylistically Invariant and Factually Sensitive Text Embeddings]] · [link](https://arxiv.org/abs/2611.33250) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_BRAG_Bayesian_Retrieval_Augmen|BRAG: Bayesian Retrieval Augmented Generation]] · [link](https://arxiv.org/abs/2611.31656) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Know_Your_Context_Bank_Repairi|Know Your Context Bank: Repairing Inconsistency and Measuring Generalization in Context-Aware Text-to-SQL]] · [link](https://arxiv.org/abs/2611.26775) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SPARK_Adaptive_Parametric_Know|SPARK: Adaptive Parametric Knowledge Participation for Faithful Retrieval-Augmented Generation]] · [link](https://arxiv.org/abs/2606.27786) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_From_Fragmentation_to_Fusion_A|From Fragmentation to Fusion: A Survey and Roadmap for Omnimodal Embeddings]] · [link](https://arxiv.org/abs/2611.00172) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_DEO_Training-Free_Direct_Embed|DEO: Training-Free Direct Embedding Optimization for Negation-Aware Retrieval]] · [link](https://arxiv.org/abs/2603.09185) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Asking_but_Missing_Decision_Co|Asking but Missing: Decision Coverage in Natural-Language Data Querying]] · [link](https://arxiv.org/abs/2611.23864) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
