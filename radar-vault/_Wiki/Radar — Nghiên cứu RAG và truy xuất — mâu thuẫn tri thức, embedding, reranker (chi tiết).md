---
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-12'
---

# Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker]] · 19 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

13 bài arXiv về RAG, [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] và truy xuất.

- TASTE: chọn bằng chứng tuần tự theo thời gian, có dừng thích ứng, cho hỏi đáp nhạy thời gian — top-k cố định không biết lúc nào bằng chứng đã đủ. [[2026-12-01_radar_TASTE_Time-Aware_Sequential_Ev|nguồn]]
- ReCon: học cân bằng khi ngữ cảnh truy xuất mâu thuẫn nhau hoặc mâu thuẫn với bộ nhớ tham số của mô hình trong RAG, cải tiến cách dùng [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|RLVR]]. [[2026-12-01_radar_ReCon_Toward_Balanced_Learning|nguồn]]
- CA-RAG: truy xuất căn theo ràng buộc cấu trúc cho văn bản dài cần tuân thủ — truy xuất chỉ theo độ liên quan ngữ nghĩa có thể bỏ sót thông tin bắt buộc phải có. [[2026-11-28_radar_CA-RAG_Constraint-Aligned_Retr|nguồn]]
- Aligned Machine: benchmark đánh giá độ tương đồng của [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] đa phương thức bằng phán đoán so sánh của người, thay cho cặp [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] chuyên gia thang Likert. [[2026-11-28_radar_Aligned_Machine_A_Benchmark_fo|nguồn]]
- Khi tri thức cạn: đánh giá thí điểm theo từng phần cách LLM xử lý câu hỏi mà tài liệu cung cấp chỉ trả lời được một phần. [[2026-11-27_radar_When_the_Knowledge_Runs_Out_A_|nguồn]]
- Ghép các [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|reranker]] khác loại (lexical, single-vector, late-interaction…) không cần huấn luyện chung trong RAG nhiều tầng: vừa tốt hơn vừa nhanh hơn. [[2026-11-27_radar_When_Rerankers_Work_Together_B|nguồn]]
- [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|Embedding]] văn bản bất biến phong cách nhưng nhạy với sự thật: mô hình gốc ưa bản gần giống bị sửa sai một sự thật hơn bản viết lại vẫn giữ sự thật. [[2026-11-27_radar_Focus_On_Facts_Stylistically_I|nguồn]]
- BRAG: RAG theo khung Bayes — học từ phản hồi về thứ đã truy xuất trong một khung tổng quát giải thích khi nào cách nào phù hợp, thay cho các [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|heuristic]] rời rạc. [[2026-11-27_radar_BRAG_Bayesian_Retrieval_Augmen|nguồn]]
- Sửa mâu thuẫn và đo khả năng khái quát của 'ngân hàng ngữ cảnh' cho text-to-SQL doanh nghiệp — ví dụ truy vấn, định nghĩa chỉ số do nhiều analyst thêm dần qua nhiều năm. [[2026-11-24_radar_Know_Your_Context_Bank_Repairi|nguồn]]
- SPARK: điều chỉnh mức tham gia của tri thức tham số để RAG trung thực — mâu thuẫn giữa ngữ cảnh truy xuất và tri thức sẵn có làm LLM dựa sai nguồn. [[2026-11-21_radar_SPARK_Adaptive_Parametric_Know|nguồn]]
- Khảo sát và lộ trình cho [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] đa phương thức hợp nhất (omnimodal) — nghiên cứu [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] hiện phân mảnh theo từng phương thức. [[2026-11-21_radar_From_Fragmentation_to_Fusion_A|nguồn]]
- DEO: tối ưu [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] trực tiếp không cần huấn luyện để truy xuất đúng với câu hỏi có phủ định và loại trừ. [[2026-11-21_radar_DEO_Training-Free_Direct_Embed|nguồn]]
- 'Hỏi mà vẫn sót': độ bao phủ quyết định khi hỏi dữ liệu có cấu trúc bằng ngôn ngữ tự nhiên — nhận ra câu hỏi có nhiều cách hiểu tính toán. [[2026-11-21_radar_Asking_but_Missing_Decision_Co|nguồn]]

**🔄 Bổ sung 2026-12-04:**
6 bài arXiv (3/12) về mô hình truy xuất, RAG trên web và đồ thị tri thức, [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|nén ngữ cảnh]].

- [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|Nemotron 3.5 Embed]] và Rerank (NVIDIA): họ mô hình truy xuất mở cỡ 8B và 1B cho văn bản [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] và ảnh tài liệu, tái dùng được chỉ mục văn bản cũ [[2026-12-03_radar_Nemotron_35_Embed_and_Rerank_O|nguồn]]
- So sánh các pipeline RAG điền bảng từ web, nơi giá trị rải trên nhiều trang khác định dạng, độ mới và độ tin cậy, và gắn nguồn cho từng ô [[2026-12-03_radar_Web-to-Table_A_Comparison_of_R|nguồn]]
- Hỏi đáp trên đồ thị tri thức với mô hình 8B–27B tự host (vì yêu cầu [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]]): chọn đường đi để vừa ngữ cảnh giới hạn [[2026-12-03_radar_Coupled_Activation_Flow_and_Su|nguồn]]
- RLEF: huấn luyện bộ sinh nội dung LLM trong hệ gợi ý công nghiệp bằng phản hồi từ kết quả truy xuất và chuyển đổi, thay vì chỉ mục tiêu ngôn ngữ [[2026-12-03_radar_RLEF_Reinforcement_Learning_fr|nguồn]]
- LEAN: [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|nén ngữ cảnh]] RAG bằng trích bằng chứng gọn, cân bằng giữ bằng chứng, mức nén và độ trễ [[2026-12-03_radar_LEAN_Lightweight_Evidence_Extr|nguồn]]
- APE: nhúng mệnh đề nguyên tử với số vector thay đổi theo độ phức tạp câu, thay vì nén cả câu vào một vector cố định [[2026-12-03_radar_Variable-size_Discovery_and_Re|nguồn]]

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
- [[Radar — Khung GMM-RAG truy xuất đa phương thức kết hợp Đồ thị tri thức]]
- [[Radar — Nghiên cứu Tối ưu hóa Kỹ thuật Reasoning và Distillation cho LLM và RAG]]