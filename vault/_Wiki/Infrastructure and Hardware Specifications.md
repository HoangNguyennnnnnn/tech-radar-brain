---
type: concept
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Cấu hình phần cứng và hạ tầng thực nghiệm cần thiết cho các hệ thống như
  HippoRAG, bao gồm yêu cầu về GPU H100, RTX A6000 và vi xử lý AMD EPYC.
aliases:
- Cấu hình phần cứng và hạ tầng thực nghiệm
---

# Infrastructure and Hardware Specifications
Type: System Hardware & Environment Configuration
Aliases: Cấu hình phần cứng và hạ tầng thực nghiệm

Các thực nghiệm và hệ thống đánh giá như [[Hippocampus (HippoRAG)]] yêu cầu hạ tầng phần cứng và cấu hình kỹ thuật cụ thể. Mô hình ngôn ngữ mặc định được sử dụng là GPT-3.5-turbo-1106 với nhiệt độ (*temperature*) bằng 0. 

Về phần cứng, quá trình lập chỉ mục với Llama-3.1-70B-Instruct có thể xử lý 10.000 tài liệu trong khoảng 4 giờ sử dụng 4 GPU H100. Các tác vụ lập chỉ mục và truy xuất của ColBERTv2 và Contriever sử dụng 4 GPU [[NVIDIA]] RTX A6000 dung lượng 48GB, trong khi lập chỉ mục với các mô hình Llama-3.1 sử dụng 4 GPU [[NVIDIA]] H100 dung lượng 80GB. [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|Thuật toán]] Personalized [[PageRank]] được chạy trên 2 vi xử lý AMD EPYC 7513 32-Core. Bộ đọc QA (*QA reader*) sử dụng 5 phân đoạn truy xuất hàng đầu làm ngữ cảnh kết hợp chiến lược nhắc nhở CoT với 1 mẫu ví dụ (1-shot QA demonstration). Nghiên cứu này nhận được sự tài trợ một phần bởi NSF OAC 2112606, NIH R01LM014199, ARL W911NF2220144 và Cisco.

## Liên quan
- [[Đánh giá và Phân tích Thực nghiệm của HippoRAG]]
- [[System Implementation and Additional Benchmarks]]
- [[LLM Wiki API & Local Server]]
- [[Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation]]
- [[AutoGPT System Requirements]]
- [[Open Information Extraction (OpenIE)]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]