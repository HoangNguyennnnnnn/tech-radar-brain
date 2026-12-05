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
aliases:
- Memory Bank
- bộ nhớ MemoryBank
- MemoryBank storage
summary: "MemoryBank là hệ thống quản lý ký ức hội thoại cho LLM tích hợp dual-tower dense retrieval, gated consolidation và KV-Cache compression."
---

# MemoryBank

Hệ thống lưu trữ và quản lý ký ức hội thoại và **Agentic Memory** hiệu quả cho các [[Large Language Model|mô hình ngôn ngữ lớn]] (LLM), tích hợp truy xuất mật độ hai tháp (dual-tower dense retrieval), cơ chế quên tự nhiên, **[[Bộ nhớ ưu tiên episode thô (gated consolidation)|gated consolidation]]** và **KV‑Cache compression**, hỗ trợ các tác vụ đa hop và thời gian thực.

## Thành phần Memory Storage

Trong kiến trúc của MemoryBank, thành phần Memory Storage đảm nhiệm chức năng tổ chức và lưu giữ dữ liệu gồm:
- Nhật ký hội thoại chi tiết.
- Tóm tắt sự kiện phân cấp.
- Hồ sơ cá nhân người dùng.

Để tối ưu hóa việc lưu trữ dữ liệu trong các mô hình LLM, MemoryBank sử dụng cấu trúc **gated consolidation** và **KV‑Cache compression**, giúp duy trì chi phí bộ nhớ tuyến tính theo kích thước dữ liệu.

## Cơ chế Truy xuất và Quên tự nhiên

MemoryBank vận hành việc khai thác và điều tiết ký ức thông qua hai kỹ thuật chính:
- **Truy xuất ngữ cảnh**: Sử dụng mô hình truy xuất mật độ hai tháp (dual-tower dense retrieval) để trích xuất các thông tin quá khứ có liên quan về mặt ngữ cảnh, đồng thời giữ thời gian truy xuất ở mức vi‑microseconds, phù hợp cho các ứng dụng yêu cầu phản hồi nhanh và thời gian thực.
- **Cơ chế quên tự nhiên**: Độ lưu giữ ký ức được điều chỉnh linh hoạt theo tần suất tương tác—ký ức sẽ mạnh lên khi được gọi lại và suy giảm dần nếu không được sử dụng.

## Độ mở rộng bộ nhớ

Bảng dưới đây tóm tắt **chi phí bộ nhớ** và **thời gian truy xuất** của MemoryBank ở bốn mức kích thước khác nhau:

| Kích thước bộ nhớ | Dung lượng (MB) | Thời gian truy xuất ($\mu$s) |
|-------------------|----------------|------------------------------|
| 1 000             | 1.46           | $0.24 \pm 0.20$              |
| 10 000            | 14.65          | $0.26 \pm 0.13$              |
| 100 000           | 146.48         | $0.78 \pm 0.26$              |
| 1 000 000         | 1464.84        | $1.91 \pm 0.31$              |

Khi quy mô dữ liệu tăng gấp 1 000 lần (từ 1 k → 1 M), **dung lượng** cũng tăng gấp 1 000 lần, trong khi **thời gian truy xuất** chỉ tăng khoảng 8 lần, cho thấy khả năng **linear scaling** (tăng trưởng tuyến tính) về bộ nhớ cùng độ trễ truy xuất siêu nhanh.

## Hiệu năng trên các benchmark đa dạng

MemoryBank được tích hợp vào hai mô hình GPT‑4o và GPT‑4o‑mini để đánh giá trên các nhiệm vụ **Multi Hop**, **Temporal**, **Open Domain**, **Single Hop**, và **Adversial**. Kết quả [[METEOR]] và [[Sentence-BERT|SBERT]] (đánh giá độ tương đồng ngữ nghĩa) được trình bày trong bảng sau:

| Model (MemoryBank) | Nhiệm vụ      | METEOR | SBERT |
|--------------------|---------------|--------|-------|
| **GPT‑4o‑mini**    | Multi Hop     | 3.42   | 21.71 |
|                    | Temporal      | 4.07   | 37.58 |
|                    | Open Domain   | 4.21   | 23.71 |
|                    | Single Hop    | 5.81   | 20.76 |
|                    | Adversial     | 6.24   | 13.00 |
| **GPT‑4o**         | Multi Hop     | 3.22   | 26.23 |
|                    | Temporal      | 2.29   | 23.49 |
|                    | Open Domain   | 4.18   | 24.89 |
|                    | Single Hop    | 6.64   | 23.90 |
|                    | Adversial     | 2.93   | 10.01 |

Các số liệu cho thấy MemoryBank không chỉ giảm chi phí bộ nhớ mà còn duy trì (và trong một số trường hợp cải thiện) chất lượng trả lời so với các phương pháp truyền thống. Đặc biệt, trên **Single Hop** và **Adversial**, GPT‑4o đạt METEOR cao nhất (6.64) nhờ khả năng truy xuất nhanh và chính xác các đoạn ngữ cảnh liên quan.

## Liên kết với hệ sinh thái Agentic

MemoryBank là một thành phần cốt lõi của [[A-MEM (Agentic Memory)]], cung cấp **latent context** cho các hệ thống [[Agentic RAG]] và các benchmark như [[2WikiMultiHopQA (Benchmark)]]. Khi được kết hợp với **Cache‑Augmented Generation (CAG)** và **KV‑Cache Sharing**, MemoryBank giúp giảm **[[Context Bottleneck]]** và cải thiện **Hallucination** trong các mô hình LLM, đồng thời hỗ trợ các hướng nghiên cứu về **Long‑Context Language Model Inference** và **Continual Pre‑training**.

## Liên quan
- [[KV Cache]]
- [[ReadAgent]]
- [[Mem0]]