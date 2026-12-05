---
type: concept
aliases:
- Experimental Evaluation of HippoRAG
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
summary: Báo cáo chi tiết về cấu hình phần cứng, thực nghiệm trích xuất OpenIE và
  bảng điểm chuẩn của hệ thống Hippocampus (HippoRAG).
tags:
- type/concept
updated: '2026-12-06'
---

# Đánh giá và Phân tích Thực nghiệm của HippoRAG

Trang này tổng hợp chi tiết cấu hình phần cứng, các thực nghiệm trích xuất [[Open Information Extraction (OpenIE)|OpenIE]] bằng [[Large Language Model|mô hình ngôn ngữ lớn]], các biến thể baseline và bảng điểm chuẩn chi tiết của [[Hippocampus (HippoRAG)]].

## Cấu hình Phần cứng và Hiệu năng Lập chỉ mục Offline
Quá trình lập chỉ mục và truy hồi ngoại tuyến cho các mô hình ColBERTv2 và Contriever sử dụng 4 GPU [[NVIDIA]] RTX A6000 với dung lượng bộ nhớ 48GB. Trong khi đó, quá trình lập chỉ mục sử dụng các biến thể họ mô hình Llama-3.1 đòi hỏi 4 GPU [[NVIDIA]] H100 với dung lượng bộ nhớ 80GB. Điển hình, mô hình Llama-3.1-70B-Instruct có khả năng lập chỉ mục 10.000 tài liệu trong khoảng thời gian 4 giờ.

## So sánh Trích xuất Thực thể Mở (OpenIE)
Trong phần đánh giá nội tại OpenIE trên 239 bộ ba chuẩn (gold triples) được trích xuất từ 20 ví dụ thuộc tập huấn luyện [[MuSiQue (Benchmark)]], các công cụ trích xuất khác nhau tạo ra số lượng node độc lập và điểm số AUC như sau:

| Hệ thống / Mô hình Trích xuất | Số lượng Node trên MuSiQue | Điểm số AUC (Intrinsic OpenIE) |
| :--- | :--- | :--- |
| GPT-3.5 Turbo | 91,729 | 46.5 |
| [[Llama 3.1 8B|Llama-3.1-8B]]-Instruct | 86,864 | 40.0 |
| Llama-3.1-70B-Instruct | 80,634 | 42.3 |
| REBEL / REBEL-large | 36,653 (REBEL-large) | 1.0 (REBEL) |

Đáng chú ý, việc đánh giá 10 đoạn văn bản được chú thích ngắn nhất bằngGPT-3.5 Turbo OpenIE (10 Shortest Passages) đạt giá trị AUC là 58.9, độ chính xác (precision) 79.2, độ hồi tưởng (recall) 65.7 và [[F1 Score|điểm F1]] là 71.8. Ngược lại, 10 đoạn văn bản được chú thích dài nhất (GPT-3.5 Turbo OpenIE (10 Longest Passages)) chỉ đạt AUC 39.0, độ chính xác 60.7, độ hồi tưởng 48.5 và điểm F1 là 53.9.

## So sánh Baseline và Các Biến thể Ensemble trên HotpotQA
Trên tập dữ liệu [[MuSiQue (Benchmark)]], các baseline đơn lẻ và kết hợp đạt kết quả Recall@2 (R@2) và Recall@5 (R@5) như sau:
- Baseline Contriever: R@2 đạt 34.8 và R@5 đạt 46.6.
- Baseline ColBERTv2: R@2 đạt 37.9 và R@5 đạt 49.2.
- HippoRAG Contriever: R@2 đạt 41.0 và R@5 đạt 52.1.

Đối với tập dữ liệu [[HotpotQA (Benchmark)]], các phương pháp tích hợp nâng cao đạt hiệu suất vượt trội:
- Tổ hợp ColBERTv2 + IRCoT + HippoRAG ensemble: đạt R@2 là 67.9 và R@5 là 82.0.
- Tổ hợp IRCoT + HippoRAG with Uncertainty Ensemble (ColBERTv2): đạt R@2 là 68.2 và R@5 là 85.3.

## Liên quan
- [[Parahippocampal Regions (HippoRAG)]]
- [[Infrastructure and Hardware Specifications]]
- [[Thuật toán — Graph Boost (PPR)]]