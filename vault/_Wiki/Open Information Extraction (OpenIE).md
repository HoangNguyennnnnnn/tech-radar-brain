---
aliases:
- OpenIE
- Trích xuất thông tin mở
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Kỹ thuật NLP trích xuất thông tin dạng cấu trúc từ văn bản tự nhiên để xây
  dựng đồ thị tri thức (Knowledge Graph).
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Open Information Extraction (OpenIE)
Type: NLP Technique / [[Knowledge Graph]] Construction
Aliases: OpenIE, Trích xuất thông tin mở

**Open Information Extraction (OpenIE)** là kỹ thuật trích xuất thông tin dạng cấu trúc từ văn bản tự nhiên, đóng vai trò quan trọng trong việc xây dựng [[Knowledge Graph|đồ thị tri thức]] cho các hệ thống như [[Hippocampus (HippoRAG)]]. Trong đánh giá nội tại OpenIE, GPT-3.5 Turbo đạt điểm AUC là 46.5, [[Llama 3.1 8B|Llama-3.1-8B]]-Instruct đạt 40.0, Llama-3.1-70B-Instruct đạt 42.3, trong khi REBEL đạt điểm AUC hoàn hảo là 1.0. Ngoài ra, khi đánh giá 10 phân đoạn ngắn nhất được chú thích bằng GPT-3.5 Turbo OpenIE, hệ thống đạt AUC 58.9, độ chính xác (*precision*) 79.2, độ phủ (*recall*) 65.7 và điểm F1 là 71.8; trong khi với 10 phân đoạn dài nhất, các chỉ số lần lượt là AUC 39.0, precision 60.7, recall 48.5 và F1 53.9.

## Liên quan
- [[LLM Wiki Graph & Search Signals]]
- [[Infrastructure and Hardware Specifications]]
- [[Knowledge Integration (AI)]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]