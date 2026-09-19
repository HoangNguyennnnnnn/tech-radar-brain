---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật mã hóa các token đầu vào thô thành chuỗi nhúng liên tục ngắn hơn (latent token) để cung cấp cho bộ giải mã LLM thay vì ngữ cảnh gốc."
aliases: []
---

# Nén soft-token

Nén soft-token là một danh mục các phương pháp [[Nén ngữ cảnh end-to-end]] trong đó các token đầu vào thô được mã hóa thành một chuỗi nhúng liên tục ngắn hơn (thường được gọi là "soft token" hoặc [[latent token]]). Chuỗi nhúng này sau đó được cung cấp cho bộ giải mã [[Large Language Model]] thay cho ngữ cảnh gốc.

**Cơ chế hoạt động:**
Các phương pháp này thường sử dụng kiến trúc [[encoder-decoder compressor]]. Encoder xử lý chuỗi đầu vào dài, và một [[Pooling method (LCLM)]] tổng hợp thông tin thành các nhúng tiềm ẩn (latent [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]). Các nhúng này sau đó được truyền đến bộ giải mã.

**Ưu điểm:**
*   **Song song hóa:** Quá trình nén có thể được thực hiện song song, cải thiện hiệu quả.
*   **Tương thích:** Hỗ trợ bởi các công cụ suy luận [[LLM Serving]] tiêu chuẩn, không yêu cầu thay đổi kiến trúc phức tạp.
*   **Mở rộng ngữ cảnh:** Cho phép bộ giải mã xử lý ngữ cảnh dài hơn nhiều so với giới hạn cửa sổ ngữ cảnh tự nhiên của nó.

**Hạn chế (của các phương pháp trước đây):**
*   **Giảm chất lượng:** Thường làm giảm đáng kể khả năng của mô hình ngôn ngữ cơ sở.
*   **Phụ thuộc miền:** Yêu cầu huấn luyện chuyên biệt theo miền để duy trì hiệu quả, làm giảm tính tổng quát.
*   **Tiền xử lý offline:** Nhiều phương pháp dựa vào tiền xử lý offline, không phù hợp cho các ứng dụng thời gian thực.
*   **Đánh giá hạn chế:** Không phải lúc nào cũng được đánh giá trên các benchmark ngữ cảnh dài, thông tin dày đặc như [[RULER (Benchmark)]], vốn đòi hỏi sự hiểu biết chi tiết.

**Ví dụ nổi bật:**
[[Latent Context Language Models (LCLMs)]] là một ví dụ tiên phong trong việc khắc phục những hạn chế này, cung cấp một bộ nén tổng quát, không phụ thuộc tác vụ, có khả năng bảo toàn hiệu suất của mô hình cơ sở.

## Liên quan
- [[Latent Context Compilation]]
- [[LCLM (Latent Context Language Models)]]
- [[Buffer Tokens]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[Self-aligned optimization strategy]]
- [[Agentic System with Latent Context]]
- [[Encoder-decoder compressor]]