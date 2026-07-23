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

# Latent token

[[Latent token]] là một chuỗi các embedding liên tục ngắn hơn được tạo ra bởi encoder trong các phương pháp [[Nén soft-token]], đặc biệt là trong kiến trúc [[Encoder-decoder compressor]] như [[LCLM (Latent Context Language Models)]].

**Chức năng:**
Thay vì cung cấp toàn bộ ngữ cảnh đầu vào gốc cho [[Large Language Model]] (LLM), các [[Latent token]] này được sử dụng làm "ngữ cảnh tiềm ẩn" (latent context) mà decoder tiêu thụ. Chúng đại diện cho một phiên bản nén, cô đọng thông tin từ ngữ cảnh dài ban đầu, giúp giảm đáng kể yêu cầu về bộ nhớ và tính toán.

**Quá trình tạo ra:**
Trong [[LCLM (Latent Context Language Models)]], encoder xử lý các khối token đầu vào. Sau đó, một [[Pooling method (LCLM)]] tổng hợp các hidden state từ các token này thành một hoặc nhiều [[Latent token]]. Các [[Latent token]] này sau đó được một [[Adapter (LCLM)]] chiếu sang không gian embedding của decoder.

**Liên kết:**
*   [[LCLM (Latent Context Language Models)]]
*   [[Nén soft-token]]
*   [[Encoder-decoder compressor]]
*   [[Pooling method (LCLM)]]
*   [[Adapter (LCLM)]]
*   [[Large Language Model]]

## Liên quan
- [[Kiến trúc tìm kiếm (Architecture Search)]]
- [[Amortized Compression]]
- [[Context Reconstruction Task]]
- [[Huấn luyện tiền liên tục (Continual Pre-training)]]
- [[Nén hard-token]]