---
source_count: 2
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
summary: Tập dữ liệu chuẩn hóa gồm 17 miền chủ đề dùng để kiểm định khả năng xử lý
  ngữ cảnh dài và các giải pháp RAG.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# RULER (Benchmark)

[[RepLiQA]] là tập dữ liệu chuẩn hóa gồm 17 miền, 1.360 tài liệu và 6.800 câu hỏi được dùng để kiểm định [[Long-Context Language Model Inference|Long-Context]] và các giải pháp RAG.

## Cấu trúc Dữ liệu và Phân bố Miền
RepLiQA (Benchmark) bao gồm 17 miền chủ đề với tổng cộng 1.360 tài liệu, 6.800 câu hỏi, và khoảng 1.5 triệu token. Mỗi chủ đề chứa 80 tài liệu và 400 cặp câu hỏi - trả lời (QA pairs). Các corpus theo chủ đề dao động từ khoảng 55K token đối với mục *Company Policies* cho đến khoảng 95K token đối với mục *Regional Folklore*, chiếm từ $57\%$ đến $99\%$ dung lượng của cửa sổ ngữ cảnh 96K token. 

Đánh giá quy mô kiểm tra trên 17 chủ đề RepLiQA sử dụng 80 tài liệu mỗi chủ đề, lấp đầy 57% đến 99% cửa sổ 96K với 400 cặp QA cho mỗi phần. Riêng đối với [[Policygenius (Corpus)]], tập dữ liệu gồm 30 bài báo tuyển chọn có tổng dung lượng khoảng 67K token (trung bình 2.250 token mỗi bài), phủ sóng $70\%$ cửa sổ ngữ cảnh 96K và sinh ra 240 cặp QA (trung bình 8 câu hỏi mỗi bài).

## So sánh Hiệu năng Giữa Full-Context và RAG
Trên tập Policygenius với 67K token, suy luận [[Full-context KV cache inference]] vượt trội hơn [[Retrieval Augmented Generation|RAG]] với điểm số chất lượng 4.38 so với 4.08 trên thang điểm 5. 

| Chỉ số / Biến thể Model | Full-Context [[KV Cache]] | RAG (all-MiniLM-L6-v2) | WiCER / Biên dịch Wiki |
| :--- | :--- | :--- | :--- |
| **Điểm chất lượng trung bình** | **4.38** (Policygenius) / 3.47 (17 chủ đề) | 4.08 (Policygenius) / **3.64** (17 chủ đề) | 3.24 (sau 1-2 vòng lặp) |
| **Thời gian TTFT (Warm query)** | **0.857 s - 0.86 s** (nhanh hơn 7.3 lần) | 4.83 s – 6.28 s | ~0.38 s (Wiki-light) |
| **Tốc độ sinh token (Throughput)** | 12.01 tok/s | **30.74 tok/s** (cao hơn 2.6 lần) | Không áp dụng |
| **Tỷ lệ lỗi nghiêm trọng (Score 1)** | 17.0% | Gấp 4.7 lần lỗi RAG (ở một số trường hợp) | Giảm còn **24.8%** (giảm 55%) |
| **Độ chính xác truy hồi tài liệu** | Toàn bộ ngữ cảnh trực tiếp | 92.5% (Policygenius) / 87.9% (17 chủ đề) | Cải thiện liên tục qua [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] |

Chi tiết về cấu hình phần cứng: toàn bộ thực nghiệm vận hành trên máy Apple M4 Pro (24 GB RAM hợp nhất, băng thông 273 GB/s) kết hợp hệ sinh thái `llama.cpp` (`llama-server`), sử dụng mô hình [[Llama 3.1 8B]] Instruct Q5_K_M (hoặc Q4_K_M / Q8_0), cửa sổ ngữ cảnh 96K, Flash Attention, và giải mã tham lam (greedy decoding với $T = 0$).

Tham khảo thêm các phân tích tại [[So sánh Các Phương pháp Nén Ngữ cảnh và Đánh giá SOTA]] và [[Scorers, Baselines, and Inference Benchmarks]].

## Liên quan
- [[2WikiMultiHopQA (Benchmark)]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[RepLiQA]]