---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# LCLM (Latent Context Language Models)

LCLM (Latent Context Language Models) là một họ các bộ nén (compressor) theo kiến trúc [[Encoder-decoder compressor]] được huấn luyện end-to-end ở quy mô lớn, nhằm giải quyết nút thắt cổ chai về bộ nhớ và độ trễ trong suy luận [[Large Language Model]] (LLM) với ngữ cảnh dài. LCLMs cải thiện đường Pareto frontier về hiệu suất tác vụ tổng quát, tốc độ nén và mức sử dụng bộ nhớ cao nhất.

**Mục tiêu và Vấn đề giải quyết:**
Các [[Large Language Model]] hiện đại thường gặp khó khăn khi xử lý ngữ cảnh dài do sự phát triển của [[KV Cache]], dẫn đến hạn chế về bộ nhớ và độ trễ. Các phương pháp [[Nén KV Cache]] hiện có thường làm giảm chất lượng mô hình hoặc yêu cầu thời gian và tài nguyên tính toán đáng kể, đồng thời không tương thích với các công cụ suy luận sản xuất hiện đại như [[vLLM]] hay [[SGLang]]. LCLM (Latent Context Language Models) được phát triển để khắc phục những hạn chế này.

**Kiến trúc:**
Một LCLM bao gồm:
*   **Encoder:** Ánh xạ các khối token đầu vào dài thành một chuỗi [[Latent token]] ngắn hơn.
*   **Pooling method:** Một toán tử tổng hợp các hidden state từ cửa sổ encoder thành các [[Latent token]].
*   **Adapter:** Một thành phần để chiếu (project) các embedding từ encoder sang không gian embedding của decoder.
*   **Decoder:** Tiêu thụ các [[Latent token]] này như một ngữ cảnh tiềm ẩn (latent context).

**Đào tạo và Phát triển:**
*   **[[Kiến trúc tìm kiếm (Architecture Search)]]:** Các nhà nghiên cứu đã thực hiện một quá trình tìm kiếm kiến trúc quy mô lớn để xác định các lựa chọn thiết kế tối ưu cho các mô hình nén encoder-decoder.
*   **[[Huấn luyện tiền liên tục (Continual Pre-training)]]:** Một họ các mô hình LCLM (encoder 0.6B, decoder 4B) đã được huấn luyện tiền liên tục trên hơn 350 tỷ token, với các tỷ lệ nén 1:4, 1:8 và 1:16. Decoder được sử dụng là [[Qwen3-4B-Instruct-2507]].

**Ưu điểm:**
*   **Hiệu suất cao:** Đạt được chất lượng nén cao trong khi vẫn nhanh và tiết kiệm bộ nhớ.
*   **Tương thích:** Hoàn toàn tương thích với các framework suy luận mã nguồn mở hiện đại.
*   **Bảo toàn chất lượng:** Có khả năng bảo toàn hiệu suất của decoder trong khi giảm bộ nhớ sử dụng cho ngữ cảnh đầu vào.
*   **Nén song song:** Quá trình nén có thể được song song hóa.

**Ứng dụng:**
LCLM (Latent Context Language Models) đóng vai trò là xương sống hiệu quả cho các [[AI Agent]] có tầm nhìn dài (long-horizon agents), cho phép agent lướt qua một ngữ cảnh dài đã nén và mở rộng các phân đoạn liên quan theo yêu cầu, đặc biệt hữu ích cho các tác vụ "needle-in-the-haystack".

**Liên kết:**
*   [[Nén ngữ cảnh end-to-end]]
*   [[Nén soft-token]]
*   [[Nén KV Cache]]
*   [[Context Bottleneck]]
*   [[KV Cache]]
*   [[Latent token]]
*   [[Encoder-decoder compressor]]
*   [[Kiến trúc tìm kiếm (Architecture Search)]]
*   [[Huấn luyện tiền liên tục (Continual Pre-training)]]
*   [[Pooling method (LCLM)]]
*   [[Adapter (LCLM)]]
*   [[Qwen3-4B-Instruct-2507]]
*   [[RULER (Benchmark)]]
*   [[LongBench (Benchmark)]]
*   [[NVIDIA]] (H200)
*   [[Hugging Face]]

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Long-Context Language Model Inference]]
- [[LongBench (Benchmark)]]
- [[RULER (Benchmark)]]
- [[Agentic System with Latent Context]]
- [[Architecture Search (LCLM)]]
- [[Latent Context Language Models (LCLMs)]]
- [[Amortized Compression]]
- [[LLMLingua]]
- [[Nén mô hình ngôn ngữ lớn]]