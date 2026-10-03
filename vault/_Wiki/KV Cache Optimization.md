---
type: concept
source_count: 1
sources:
- 2026-07-23_260507068_WiCER
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Tập hợp các kỹ thuật như PagedAttention và lượng tử hóa nhằm cải thiện hiệu
  suất, bộ nhớ và tốc độ của KV Cache trong suy luận LLM.
aliases: []
---

# KV Cache Optimization

KV Cache Optimization là tập hợp các kỹ thuật và phương pháp nhằm cải thiện hiệu suất, hiệu quả bộ nhớ và tốc độ của [[KV Cache]] trong quá trình suy luận của [[Large Language Model]], đặc biệt là với các ngữ cảnh dài.

**Tầm quan trọng:**
Quản lý [[KV Cache]] hiệu quả là rất quan trọng để triển khai các hệ thống như [[Full-context KV cache inference]] một cách thực tế và có thể mở rộng, vì [[KV Cache]] có thể tiêu tốn một lượng lớn bộ nhớ, đặc biệt với các mô hình lớn và ngữ cảnh dài.

**Các kỹ thuật chính:**
*   **PagedAttention (Kwon et al. [2023]):** Cho phép quản lý bộ nhớ hiệu quả cho việc [[LLM Serving|phục vụ LLM]] bằng cách phân trang (paging) các khối [[KV Cache]], tương tự như quản lý bộ nhớ ảo của hệ điều hành. Điều này giúp giảm phân mảnh bộ nhớ và tăng thông lượng.
*   **Quantized KV caches (ví dụ: q8_0, 2-bit precision):** Giảm dung lượng bộ nhớ cần thiết cho [[KV Cache]] bằng cách lượng tử hóa (quantizing) các giá trị Key và Value xuống độ chính xác thấp hơn (ví dụ: từ FP16 xuống INT8 hoặc INT2), đồng thời cố gắng duy trì chất lượng suy luận.
*   **Flash [[Attention Mechanism|Attention]] (Dao et al. [2022], Dao [2023]):** Tăng tốc cả quá trình prefill (tính toán [[KV Cache]] ban đầu) và giải mã (decoding) bằng cách tối ưu hóa các phép toán attention để giảm số lần truy cập bộ nhớ HBM (High Bandwidth Memory), tận dụng bộ nhớ on-chip nhanh hơn.
*   **MInference (Jiang et al. [2024]):** Giải quyết nút thắt cổ chai prefill bằng cách xác định các mẫu attention thưa động (dynamic sparse attention patterns) trong mỗi đầu attention và chỉ tính toán các mục quan trọng, đạt được tốc độ prefill nhanh hơn tới 10 lần trên các ngữ cảnh dài mà không cần fine-tuning.

**Liên quan:** [[KV Cache]], [[Large Language Model]], [[Full-context KV cache inference]], [[KV Cache Sharing and Disaggregation]], [[LLM Serving]], [[Transformer (deep learning)]].

## Liên quan
- [[PagedAttention]]
- [[Post-Training Quantization]]
- [[GPTQ]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Full-Context KV cache inference vs RAG Benchmarks]]
- [[Kỹ thuật Nén KV Cache và Ngữ cảnh]]
- [[Full-Context KV cache inference vs RAG Benchmarks]]
- [[Chain-of-Verification (CoVe)]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[In praise of memcached blog post]]
- [[Mem0]]
- [[Memcached]]
- [[Embedding Cache]]
- [[SGLang]]
- [[vLLM]]
- [[Long-Context Language Model Inference]]
- [[Nén KV Cache]]
- [[Attention Matching (KV Cache Compression)]]
- [[Cartridges (KV Cache Compression)]]
- [[KVzip]]
- [[SnapKV]]
- [[Nén ngữ cảnh end-to-end]]
- [[Context Reconstruction Task]]
- [[Amortized Compression]]
- [[Context Bottleneck]]
- [[Self-aligned optimization strategy]]
- [[Latent Context Compilation]]
- [[Structured Knowledge Compilation]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Lost in the Middle Problem]]
- [[Cache-Augmented Generation (CAG)]]