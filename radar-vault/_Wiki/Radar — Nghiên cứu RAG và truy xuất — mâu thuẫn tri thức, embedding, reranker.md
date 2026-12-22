---
aliases:
- RAG
- embedding
- reranker
- xung đột tri thức
- text-to-SQL
- Nemotron 3.5 Embed
- nén ngữ cảnh
- Web-to-Table
- APE
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-20'
---

# Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker

> 🔬 Nghiên cứu · 19 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mâu thuẫn giữa ngữ cảnh truy xuất và tri thức sẵn có của mô hình: ReCon [[2026-12-01_radar_ReCon_Toward_Balanced_Learning|nguồn]], SPARK [[2026-11-21_radar_SPARK_Adaptive_Parametric_Know|nguồn]]; câu hỏi chỉ được tài liệu trả lời một phần [[2026-11-27_radar_When_the_Knowledge_Runs_Out_A_|nguồn]].
- Truy xuất đúng thứ cần: dừng thích ứng khi bằng chứng đã đủ cho hỏi đáp nhạy thời gian (TASTE) [[2026-12-01_radar_TASTE_Time-Aware_Sequential_Ev|nguồn]]; truy xuất theo ràng buộc cấu trúc cho văn bản tuân thủ (CA-RAG) [[2026-11-28_radar_CA-RAG_Constraint-Aligned_Retr|nguồn]]; câu hỏi có phủ định, loại trừ (DEO) [[2026-11-21_radar_DEO_Training-Free_Direct_Embed|nguồn]]; RAG theo khung Bayes (BRAG) [[2026-11-27_radar_BRAG_Bayesian_Retrieval_Augmen|nguồn]].
- [[Radar — Nghiên cứu mô hình thị giác và biểu diễn dữ liệu|Embedding]] và [[Radar — Hạn chế của mô hình Reranker trong giải quyết xung đột bộ nhớ hội thoại|reranker]]: [[Radar — Nghiên cứu mô hình thị giác và biểu diễn dữ liệu|embedding]] nhạy với sự thật hơn phong cách [[2026-11-27_radar_Focus_On_Facts_Stylistically_I|nguồn]]; đánh giá embedding đa phương thức bằng phán đoán của người [[2026-11-28_radar_Aligned_Machine_A_Benchmark_fo|nguồn]]; khảo sát embedding omnimodal [[2026-11-21_radar_From_Fragmentation_to_Fusion_A|nguồn]]; ghép reranker khác loại không cần huấn luyện chung [[2026-11-27_radar_When_Rerankers_Work_Together_B|nguồn]].
- Hỏi dữ liệu có cấu trúc: ngân hàng ngữ cảnh [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|text-to-SQL]] doanh nghiệp [[2026-11-24_radar_Know_Your_Context_Bank_Repairi|nguồn]]; nhận ra câu hỏi có nhiều cách hiểu tính toán [[2026-11-21_radar_Asking_but_Missing_Decision_Co|nguồn]].
- NVIDIA công bố Nemotron 3.5 Embed và Rerank, mô hình truy xuất mở cỡ 8B và 1B cho văn bản đa ngôn ngữ và ảnh tài liệu [[2026-12-03_radar_Nemotron_35_Embed_and_Rerank_O|nguồn]].
- RAG điền bảng từ web có gắn nguồn từng ô [[2026-12-03_radar_Web-to-Table_A_Comparison_of_R|nguồn]]; nén ngữ cảnh RAG bằng trích bằng chứng (LEAN) [[2026-12-03_radar_LEAN_Lightweight_Evidence_Extr|nguồn]]; hỏi đáp đồ thị tri thức với mô hình 8B–27B tự host [[2026-12-03_radar_Coupled_Activation_Flow_and_Su|nguồn]].
- Embedding và huấn luyện theo kết quả truy xuất: nhúng theo mệnh đề nguyên tử (APE) [[2026-12-03_radar_Variable-size_Discovery_and_Re|nguồn]]; huấn luyện bộ sinh nội dung bằng phản hồi chuyển đổi trong hệ gợi ý công nghiệp (RLEF) [[2026-12-03_radar_RLEF_Reinforcement_Learning_fr|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker (chi tiết)|Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker — chi tiết]]

## Nguồn (19)
- [[2026-12-03_radar_Nemotron_35_Embed_and_Rerank_O|Nemotron 3.5 Embed and Rerank: Open State-of-the-Art Models for Multimodal and Multilingual Retrieval]] · [link](https://arxiv.org/abs/2612.02850) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Web-to-Table_A_Comparison_of_R|Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion]] · [link](https://arxiv.org/abs/2612.03623) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Coupled_Activation_Flow_and_Su|Coupled Activation Flow and Submodular Path Selection for Context-Bounded Knowledge Graph Question Answering]] · [link](https://arxiv.org/abs/2612.03321) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_RLEF_Reinforcement_Learning_fr|RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval]] · [link](https://arxiv.org/abs/2612.03359) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_LEAN_Lightweight_Evidence_Extr|LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training]] · [link](https://arxiv.org/abs/2612.03679) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Variable-size_Discovery_and_Re|Variable-size Discovery and Representation of Atomic Propositions]] · [link](https://arxiv.org/abs/2612.04123) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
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

## Liên quan
- [[Radar — Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao]]
- [[Radar — Khung GMM-RAG truy xuất đa phương thức kết hợp Đồ thị tri thức]]
- [[Radar — Trích xuất Tri thức, Phân tích Ngôn ngữ và Ứng dụng AI Chuyên ngành]]