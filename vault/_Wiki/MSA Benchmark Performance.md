---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Hiệu suất thực nghiệm MSA
- MSA Performance Metrics
- Kết quả Benchmark MSA
summary: "Tổng hợp kết quả thực nghiệm và hiệu suất của cơ chế MiniMax Sparse Attention (MSA) trên các benchmark tiêu chuẩn."
---

# MSA Benchmark Performance

Trang: **MSA Benchmark Performance**
Type: #sub-page 
Summary: Tổng hợp kết quả thực nghiệm và hiệu suất của cơ chế [[MiniMax Sparse Attention]] (MSA) trên các tập dữ liệu đánh giá tiêu chuẩn so với mô hình Full-Attention baseline.
Aliases: Hiệu suất thực nghiệm MSA, MSA Performance Metrics, Kết quả Benchmark MSA.

## Tổng quan hiệu suất trên các Benchmark tiêu chuẩn

Hiệu suất của [[MiniMax Sparse Attention]] được đánh giá thông qua ba biến thể chính: Full-Attention (Full), MSA Pre-training (MSA-PT) và MSA Continual Pre-training (MSA-CPT). Các kết quả cho thấy MSA duy trì được năng lực của một [[Large Language Model]] mạnh mẽ trong khi tối ưu hóa [[Attention Mechanism]].

| Benchmark | Full-Attention | MSA-PT | MSA-CPT |
| :--- | :---: | :---: | :---: |
| MMLU | 67.0 | 67.2 | 66.8 |
| MMLU-Pro | 38.5 | 38.8 | 39.1 |
| BBH | 67.7 | 66.6 | 66.1 |
| GPQA Hard | 25.9 | 26.3 | 26.3 |
| ARC Challenge | 82.7 | 82.5 | 82.9 |
| TriviaQA | 66.0 | 65.5 | 67.7 |
| WinoGrande | 58.3 | 60.9 | 62.0 |
| GSM8K | 76.2 | 77.7 | 73.7 |
| MGSM | 44.1 | 46.0 | 44.2 |
| MathVista | 43.8 | 46.8 | 44.5 |
| OlymMATH Easy P@100 | 23.0 | 26.0 | 22.0 |
| HumanEval | 61.0 | 64.0 | 57.9 |
| EvalPlus | 59.4 | 61.8 | 60.0 |
| BigCodeBench | 44.8 | 44.0 | 45.7 |
| MultiPL-E MBPP P@10 | 82.1 | 81.6 | 81.1 |

## Hiệu suất Đa phương thức và Thị giác

Trong các tác vụ [[Thị giác Máy tính|thị giác máy tính]] và hiểu video, các mô hình dựa trên [[MSA Baseline & Pre-training Models]] thể hiện khả năng vượt trội hoặc tương đương với [[Full-context KV cache inference]] truyền thống.

*   **AI2D:** Full đạt 68.3, MSA-PT đạt 70.6, MSA-CPT đạt 67.3.
*   **ChartQA:** Full đạt 75.0, MSA-PT đạt 75.4, MSA-CPT đạt 71.4.
*   **MMMU:** Full đạt 46.8, MSA-PT đạt 45.9, MSA-CPT đạt 44.5.
*   **OCRBench v2:** Full đạt 55.0, MSA-PT đạt 55.7, MSA-CPT đạt 54.3.
*   **CharXiv:** Full đạt 37.55, MSA-PT đạt 41.55, MSA-CPT đạt 37.15.
*   **VisualWebBench:** Full đạt 55.6, MSA-PT đạt 68.4, MSA-CPT đạt 59.4.
*   **CVBench:** Full đạt 57.0, MSA-PT đạt 59.7, MSA-CPT đạt 58.8.
*   **EgoSchema:** Full đạt 29.6, MSA-PT đạt 37.6, MSA-CPT đạt 25.8.
*   **LongVideoBench:** Full đạt 38.5, MSA-PT đạt 41.8, MSA-CPT đạt 38.9.
*   **MLVU:** Full đạt 44.14, MSA-PT đạt 46.94, MSA-CPT đạt 43.68.
*   **MMVU:** Full đạt 45.8, MSA-PT đạt 47.5, MSA-CPT đạt 45.8.
*   **VideoMME:** Full đạt 41.11, MSA-PT đạt 45.48, MSA-CPT đạt 39.65.
*   **TemporalBench:** Full đạt 49.4, MSA-PT đạt 53.4, MSA-CPT đạt 50.6.

## Đánh giá trên Ngữ cảnh dài và Tác vụ Agent

Khả năng xử lý ngữ cảnh dài của MSA được kiểm chứng qua các tập dữ liệu RULER và HELMET, cùng với các chỉ số Perplexity (PPL) trên các tác vụ [[AI Agent]].

### Kết quả Perplexity (PPL)
Chỉ số PPL thấp hơn thể hiện khả năng dự đoán tốt hơn:
*   **TAU2 ($\tau^{2}$-bench):** Full (1.155), MSA-PT (1.148), MSA-CPT (1.150).
*   **AgentCompany:** Full (1.248), MSA-PT (1.249), MSA-CPT (1.247).
*   **HLE:** Full (1.275), MSA-PT (1.278), MSA-CPT (1.275).
*   **SWE:** Full (1.216), MSA-PT (1.218), MSA-CPT (1.216).

### So sánh chi tiết MSA-CPT vs Full-Attention (128K Context)
Dưới đây là bảng so sánh sự chênh lệch hiệu suất ($\Delta$) giữa MSA-CPT và baseline Full-Attention trên các tập dữ liệu ngữ cảnh dài 128K:

| Dataset | Sub-task | MSA-CPT | Full-Attention | Chênh lệch ($\Delta$) |
| :--- | :--- | :---: | :---: | :---: |
| **HELMET-128K** | Overall | 45.93 | 46.53 | $ \Delta = -0.60 $ |
| | ICL | 72.80 | 70.40 | $ \Delta = +2.40 $ |
| | Rerank/RAG | 32.50 | 34.60 | $ \Delta = -2.10 $ |
| **RULER-128K** | Overall | 72.12 | 72.00 | $ \Delta = +0.12 $ |
| | CWE/FWE | 45.00 | 46.35 | $ \Delta = -1.35 $ |
| | MK/MQ/MV | 98.87 | 96.63 | $ \Delta = +2.24 $ |
| | QA1/QA2 | 46.80 | 47.80 | $ \Delta = -1.00 $ |
| | VT | 96.80 | 97.80 | $ \Delta = -1.00 $ |

Ngoài ra, trên các biến thể RULER ngắn hơn, kết quả ghi nhận như sau:
*   **RULER-8K:** Full đạt 79.8, MSA-PT đạt 84.2, MSA-CPT đạt 77.2.
*   **RULER-32K:** Full đạt 75.0, MSA-PT đạt 77.5, MSA-CPT đạt 75.7.

## Liên quan
- [[Huấn luyện Indexer trong Sparse Attention]]
- [[MiniMax Sparse Attention — Bảng số liệu (nguồn)]]
- [[Attention Sink in MSA]]
- [[MSA GPU Kernels & Acceleration]]
- [[Sparse KL Alignment Loss]]
- [[MSA Main Branch]]
- [[MSA Index Branch]]