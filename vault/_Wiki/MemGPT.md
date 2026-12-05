---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250419413_Mem0_Building_Production-Ready
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-06'
status: draft
source_count: 2
summary: "MemGPT là hệ thống quản lý bộ nhớ phân tầng cho LLM, sử dụng cơ chế paging giữa main context và external context."
aliases: ["Bộ nhớ GPT", "Memory-GPT", "Bộ nhớ đệm phân cấp LLM"]
---

# MemGPT

entity – Hệ thống quản lý bộ nhớ cho **Large Language Models** (LLM), chia bộ nhớ thành “main context” (tương đương RAM) và “external context” (tương đương đĩa) để thực hiện paging thông tin; còn được gọi là **Bộ nhớ GPT**, **MemGPT** (EN).  

**MemGPT** (aliases: Memory‑GPT, Bộ nhớ đệm phân cấp LLM) là một cơ chế quản trị bộ nhớ cho [[AI Agent]] dựa trên [[Large Language Model]], được thiết kế nhằm quản lý ngữ cảnh vượt giới hạn cửa sổ token thông qua cơ chế phân tầng tương tự như hệ thống nhớ của máy tính.  

MemGPT được thiết kế như một **entity** chuyên dụng cho việc mở rộng khả năng nhớ của các mô hình ngôn ngữ lớn. Kiến trúc của nó tách bộ nhớ thành hai lớp: **main context**, nơi các token hiện đang được xử lý (giống như RAM), và **external context**, một kho lưu trữ “đĩa” có khả năng chứa **vô hạn** dữ liệu. Khi cửa sổ ngữ cảnh (context window) của mô hình đạt giới hạn, MemGPT thực hiện **paging**: di chuyển các đoạn thông tin ít cần thiết từ main context sang external context và đưa các đoạn mới cần truy vấn lên main context. Nhờ cơ chế này, mô hình vẫn duy trì **cửa sổ ngữ cảnh cố định** nhưng có thể truy cập tới toàn bộ kiến thức đã lưu trữ.  

Một điểm mạnh đáng chú ý là khả năng **truy xuất đa hop**. Khi một truy vấn yêu cầu chuỗi các bước suy luận (ví dụ: “tìm nguồn gốc của một khái niệm, sau đó lấy ví dụ liên quan”), MemGPT có thể thực hiện các hop truy xuất liên tiếp trong external context mà không cần mở rộng kích thước cửa sổ ngữ cảnh. Điều này cho phép các LLM thực hiện các tác vụ phức tạp, như **multi‑hop reasoning**, trong khi vẫn giữ chi phí tính toán và bộ nhớ ở mức ổn định.  

Nhờ việc kết hợp **main context** (RAM) và **external context** (đĩa) cùng cơ chế paging và multi‑hop retrieval, MemGPT mở ra một hướng tiếp cận mới cho việc xây dựng các hệ thống AI có khả năng **long‑term memory** và **continual retrieval** mà không gặp phải giới hạn “window size” truyền thống.  

Liên quan: [[Mem0]], [[Mem0g|Mem0^g]], [[Mem0 — Bảng số liệu (nguồn)]], [[LoCoMo]], [[ReadAgent]], [[MemoryBank]], [[A-MEM (Agentic Memory)]], [[2WikiMultiHopQA (Benchmark)]], [[4-Signal Relevance Model]], [[A-RAG]], [[AI Agent]], [[AI Hermes (Nous Research)]], [[ARC-AGI Stream]], [[ARCH models]], [[AWQ (Activation-aware Weight Quantization)]], [[AWQ hay GPTQ — chọn mặc định cho model mới]], [[Abnormal Edit Ratio (AER)]], [[Adaptive Retrieval (MRL)]], [[Advanced RAG]], [[Agentic RAG]], [[Agentic RAG Taxonomy]], [[Agentic System with Latent Context]], [[AutoGPT]], [[AutoGPT System Requirements]], [[Awesome LLM Knowledge Bases]], [[Bản đồ — Các biến thể RAG SOTA]], [[Bản đồ — Hướng dẫn sử dụng]], [[Bản đồ — Kiến trúc kỹ thuật]], [[Bản đồ — Quản lý tri thức]], [[Bản đồ — RAG và Truy hồi]], [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]], [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]], [[Bối cảnh và Nền tảng Kỹ thuật giảm Ảo giác LLM]], [[Cache-Augmented Generation (CAG)]], [[Cartridges (KV Cache Compression)]], [[Chain-of-Thought]], [[Context Bottleneck]], [[Context Reconstruction Task]], [[Corrective RAG]], [[KV Cache]], [[KV Cache Optimization]], [[KV Cache Sharing and Disaggregation]], [[Long-Context Language Model Inference]], [[Long-Term Memory (AI)]], [[MemoryBank]], [[RAG]], Sparse Attention, Streaming Retrieval, [[Vector Database]], [[WiCER]].

## Tổng quan kiến trúc  

MemGPT [25] tận dụng kiến trúc kiểu bộ nhớ đệm để ưu tiên thông tin mới nhất trong quá trình tương tác và xử lý hội thoại dài hạn. Bằng cách thiết lập cấu trúc lưu trữ phân tầng, hệ thống duy trì khả năng truy xuất và cập nhật liên tục thông tin cần thiết vào ngữ cảnh làm việc của mô hình, hỗ trợ giải quyết các tác vụ trong [[Long-Term Memory (AI)]] và quản lý [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]. Mô hình này cũng thường được so sánh trực tiếp với các kiến trúc bộ nhớ động khác như [[A-MEM (Agentic Memory)]].  

Kiến trúc của MemGPT tách bộ nhớ thành hai lớp:  

* **main context** – bộ nhớ tạm thời (RAM) chứa các token đang được xử lý.  
* **external context** – kho lưu trữ “đĩa” có khả năng chứa dữ liệu vô hạn.  

Khi cửa sổ ngữ cảnh đạt giới hạn, MemGPT thực hiện **paging**: di chuyển các đoạn thông tin ít cần thiết từ main context sang external context và đưa các đoạn mới cần truy vấn lên main context. Cơ chế này cho phép duy trì **cửa sổ ngữ cảnh cố định** trong khi vẫn có thể truy cập toàn bộ kiến thức đã lưu trữ.  

Khả năng **truy xuất đa hop** cho phép thực hiện chuỗi các bước suy luận mà không mở rộng kích thước cửa sổ ngữ cảnh, nhờ đó các LLM có thể thực hiện các tác vụ phức tạp như **multi‑hop reasoning** với chi phí tính toán và bộ nhớ ổn định.

## Kết quả thực nghiệm và Đánh giá hiệu năng  

Hiệu năng của phương pháp MemGPT được đánh giá toàn diện trên nhiều mô hình nền tảng thông qua các thước đo như [[METEOR]] và điểm tương đồng ngữ nghĩa [[Sentence-BERT|SBERT]] trên các kịch bản kiểm thử: Multi Hop, Temporal, Open Domain, Single Hop và Adversial.

### Đánh giá trên họ mô hình OpenAI  

| Mô hình nền tảng / Cấu hình | Kịch bản đánh giá | Điểm [[METEOR]] | Điểm SBERT |
| :--- | :--- | :--- | :--- |
| **GPT‑4o‑mini MemGPT** | Multi Hop | 15.79 | 49.33 |
| | Temporal | 13.25 | 61.53 |
| | Open Domain | 4.59 | 32.77 |
| | Single Hop | 41.40 | 58.19 |
| | Adversial | 39.16 | 47.24 |
| **GPT‑4o MemGPT** | Multi Hop | 16.64 | 55.12 |
| | Temporal | 12.68 | 35.93 |
| | Open Domain | 7.78 | 37.91 |
| | Single Hop | 52.14 | 72.83 |
| | Adversial | 31.15 | 39.08 |

### Đánh giá trên Claude 3.5 Haiku  

Kết quả được ghi nhận qua chuỗi 10 cột giá trị (không kèm tiêu đề cột trong đoạn trích dữ liệu thực nghiệm):

- Cột 1: 8.27  
- Cột 2: 6.55  
- Cột 3: 3.99  
- Cột 4: 2.76  
- Cột 5: 4.71  
- Cột 6: 4.48  
- Cột 7: 16.52  
- Cột 8: 14.89  
- Cột 9: 5.64  
- Cột 10: 5.45

## Liên quan
- [[Self-Controlled Memory]]
- [[PagedAttention]]
- [[Memory skill (kỹ năng bộ nhớ)]]