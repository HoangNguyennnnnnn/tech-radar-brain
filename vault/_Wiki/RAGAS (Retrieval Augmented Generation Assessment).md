---
type: concept
tags:
  - domain/ai
  - domain/rag
  - domain/evaluation
aliases:
  - RAGAS
  - Ragas
  - Retrieval Augmented Generation Assessment
  - RAG Evaluation Framework
summary: "Framework reference-free đánh giá pipeline RAG theo 3 chiều: Faithfulness, Answer Relevance, Context Relevance — không cần ground truth, dùng LLM-as-Judge phân rã từng chiều."
sources:
  - "[[2026-09-18_230915217_Ragas_Automated_Evaluation_RAG|arXiv:2309.15217 — Ragas paper]]"
updated: 2026-09-18
status: draft
source_count: 1
---

# RAGAS (Retrieval Augmented Generation Assessment)

> **RAGAS** (Shahul Es, Jithin James, Luis Espinosa-Anke, Steven Schockaert — arXiv:2309.15217) là framework **reference-free** đánh giá pipeline [[Retrieval Augmented Generation|RAG]], không cần ground truth annotation từ người.

## Vấn đề giải quyết

Đánh giá hệ thống RAG là **khó** vì phải xét đa chiều đồng thời:
- Retriever có tìm đúng context không?
- LLM có sử dụng context trung thực không (hay [[Hallucination (LLM)|ảo giác]])?
- Câu trả lời có thực sự trả lời câu hỏi không?

Các cách đánh giá truyền thống (perplexity, extractive QA) không dự đoán tốt hiệu năng downstream, và không áp dụng được cho closed-model API (ChatGPT, GPT-4) vì không truy cập được token probability.

## 3 Metric cốt lõi

### 1. Faithfulness (Trung thực)

Đo mức độ câu trả lời **có cơ sở** trong context đã retrieve.

**Quy trình 2 bước:**
1. **Statement extraction**: LLM phân rã câu trả lời thành tập statements S(a_s(q))
   - Prompt: *"Given a question and answer, create one or more statements from each sentence in the given answer."*
2. **Verification**: Với mỗi statement s_i, LLM kiểm tra xem s_i có suy ra được từ context c(q) không
   - Prompt: *"Consider the given context and following statements, then determine whether they are supported... Provide verdict (Yes/No)."*

**Công thức:**
$$F = \frac{|V|}{|S|}$$
- |V| = số statements được hỗ trợ bởi context
- |S| = tổng số statements

### 2. Answer Relevance (Độ phù hợp câu trả lời)

Đo mức câu trả lời **trả lời đúng câu hỏi**. Phạt câu trả lời thiếu hoặc thừa thông tin. **Không** xét factuality.

**Quy trình:**
1. Từ câu trả lời a_s(q), prompt LLM sinh n câu hỏi tiềm năng q_i
   - Prompt: *"Generate a question for the given answer."*
2. Embed tất cả câu hỏi bằng **text-embedding-ada-002**
3. Tính [[Cosine similarity]] giữa mỗi q_i với câu hỏi gốc q

**Công thức:**
$$AR = \frac{1}{n} \sum_{i=1}^{n} \text{sim}(q, q_i)$$

### 3. Context Relevance (Độ phù hợp ngữ cảnh)

Đo context retrieve có **tập trung** và không chứa thông tin thừa không. Quan trọng vì:
- Chi phí feed long context cho LLM
- [[Lost in the Middle Problem]]: LLM kém hiệu quả khi context dài, đặc biệt thông tin ở giữa

**Quy trình:**
1. LLM trích tập câu S_ext từ context c(q) mà cần thiết để trả lời q
   - Prompt: *"Please extract relevant sentences from the provided context that can potentially help answer the following question..."*

**Công thức:**
$$CR = \frac{|S_{ext}|}{|\text{total sentences in } c(q)|}$$

## Thực nghiệm trên WikiEval

So sánh Ragas với 2 baseline trên dataset [[WikiEval (Dataset)|WikiEval]]:

| Phương pháp | Faithfulness | Answer Relevance | Context Relevance |
|---|---|---|---|
| GPT Score (0-10) | Thấp | Thấp | Thấp |
| GPT Ranking (pairwise) | Thấp | Thấp | Thấp |
| **RAGAS** | **Cao** | **Trung bình** | **Thấp nhất** (khó nhất) |

**Kết quả chính:**
- Ragas **gần human judgement** hơn hẳn cả 2 baseline
- Faithfulness: dự đoán chính xác cao nhất
- Answer Relevance: thấp hơn, do sự khác biệt giữa 2 candidates thường rất tinh tế
- Context Relevance: khó nhất — ChatGPT gặp khó khi trích câu then chốt từ context dài

## Tích hợp & Hệ sinh thái

- **GitHub**: https://github.com/explodinggradients/ragas
- Tích hợp sẵn với [[LlamaIndex]] và [[LangChain]]
- Model sử dụng: **gpt-3.5-turbo-16k** (trong paper gốc)

## Ý nghĩa với Second Brain

Ragas framework liên quan trực tiếp đến cách đánh giá chất lượng wiki-compiled knowledge:
- **Faithfulness** ↔ [[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER]] (chống mất fact khi compile)
- **Context Relevance** ↔ [[Thuật toán — Hybrid Search]] (chỉ retrieve context tập trung)
- **Answer Relevance** ↔ pipeline `wiki_ask` (trả lời đúng câu hỏi)

## Related Work đáng chú ý

- [[LLM-as-Judge Evaluation]] — paradigm dùng LLM đánh giá LLM
- [[Hallucination (LLM)]] — vấn đề cốt lõi mà Faithfulness metric giải quyết
- [[Self-verification (LLM)]] — hướng tự kiểm chứng output
- [[Chain-of-Verification (CoVe)]] — verify từng claim
- **SelfCheckGPT** (Manakul et al., 2023): phát hiện hallucination bằng cách so sánh nhiều câu trả lời sampled
- **FActScore** (Min et al., 2023): đánh giá atomic factual precision
- **BERTScore** (Zhang et al., 2020): so sánh embedding giữa generated và reference
- **BARTScore** (Yuan et al., 2021): ước lượng factuality qua conditional probability
- **GPTScore** (Fu et al., 2023): dùng prompt + token probability

## Liên quan

- [[Retrieval Augmented Generation]]
- [[WikiEval (Dataset)]]
- [[LLM-as-Judge Evaluation]]
- [[Hallucination (LLM)]]
- [[Cosine similarity]]
- [[Lost in the Middle Problem]]
- [[Retrieval & Search Performance Metrics]]