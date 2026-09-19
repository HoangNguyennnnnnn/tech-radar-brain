---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kiến trúc mô hình nén chuỗi token dài thành các latent embeddings ngắn hơn, đóng vai trò là giải pháp thay thế hiệu quả cho nén KV Cache trong LLM."
aliases: []
---

# Encoder-decoder compressor

Encoder-decoder compressor là một kiến trúc mô hình được sử dụng để ánh xạ một chuỗi token dài thành một chuỗi nhúng tiềm ẩn (latent [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) ngắn hơn, sau đó được tiêu thụ bởi một bộ giải mã. Đây là một phương pháp tiếp cận chính trong [[Nén ngữ cảnh end-to-end]].

**Cơ chế:**
*   **Encoder:** Nhận một chuỗi token đầu vào dài và xử lý nó để trích xuất thông tin cốt lõi.
*   **Pooling method:** Tổng hợp các trạng thái ẩn từ encoder thành một chuỗi [[latent token]] ngắn hơn.
*   **Adapter (tùy chọn):** Điều chỉnh kích thước của các [[latent token]] để phù hợp với kích thước nhúng của bộ giải mã.
*   **Decoder:** Tiêu thụ các [[latent token]] này làm ngữ cảnh tiềm ẩn (latent context) để tạo ra đầu ra.

**Ưu điểm nguyên tắc:**
*   **Thay thế hấp dẫn:** Là một giải pháp thay thế đầy hứa hẹn cho [[Nén KV Cache]].
*   **Song song hóa:** Quá trình nén có thể được thực hiện song song.
*   **Tương thích:** Tương thích với các công cụ suy luận [[LLM Serving]] tiêu chuẩn.
*   **Mở rộng ngữ cảnh:** Có khả năng mở rộng đáng kể độ dài ngữ cảnh mà bộ giải mã có thể xử lý.

**Thách thức:**
Các phương pháp encoder-decoder compressor trước đây thường gặp phải vấn đề làm giảm chất lượng mô hình đáng kể hoặc yêu cầu huấn luyện chuyên biệt theo miền. [[Latent Context Language Models (LCLMs)]] đã được phát triển để khắc phục những hạn thức này, thu hẹp khoảng cách về độ chính xác-hiệu quả.

## Liên quan
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Matryoshka Representation Learning (MRL)]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[LCLM (Latent Context Language Models)]]
- [[Latent Context Compilation]]
- [[Tài liệu Tham khảo và Hệ sinh thái SOTA liên quan]]
- [[Qwen3-4B-Instruct-2507]]
- [[Transformer (deep learning)]]
- [[KV Cache]]
- [[KVzip]]
- [[Pooling method (LCLM)]]
- [[Latent token]]
- [[Nén hard-token]]
- [[Nén soft-token]]