---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp giảm kích thước ngữ cảnh đầu vào cho LLM nhằm giải quyết nút thắt bộ nhớ và độ trễ của KV Cache trong quá trình suy luận ngữ cảnh dài."
aliases: []
---

# Nén ngữ cảnh end-to-end

Nén ngữ cảnh end-to-end là một phương pháp tiếp cận tổng quát nhằm giảm kích thước của ngữ cảnh đầu vào cho [[Large Language Model]]s. Mục tiêu chính là giải quyết các nút thắt cổ chai về bộ nhớ và độ trễ phát sinh từ sự phát triển của [[KV Cache]] trong [[Long-Context Language Model Inference]].

**Các loại phương pháp nén ngữ cảnh:**
1.  **[[Nén hard-token]]**: Các phương pháp này giảm độ dài ngữ cảnh bằng cách chọn hoặc tóm tắt các token thực tế từ chuỗi đầu vào. Nguồn cho thấy chúng thường có hiệu suất kém hơn so với các phương pháp khác.
2.  **[[Nén soft-token]]**: Các mô hình này mã hóa các token đầu vào thô thành một chuỗi nhúng liên tục ngắn hơn (gọi là [[latent token]] hoặc soft token), sau đó được cung cấp cho bộ giải mã [[Large Language Model]] thay vì ngữ cảnh gốc. [[Latent Context Language Models (LCLMs)]] là một ví dụ nổi bật của phương pháp này.
3.  **[[Nén KV Cache]]**: Các phương pháp này trực tiếp thao tác với [[KV Cache]] bằng cách loại bỏ các mục nhập cache hoặc huấn luyện một cache nhỏ gọn ngoại tuyến.

**Lợi ích (đặc biệt đối với [[Nén soft-token]]):**
*   Khả năng nén có thể song song hóa.
*   Tương thích với các công cụ suy luận [[LLM Serving]] tiêu chuẩn.
*   Mở rộng khả năng của bộ giải mã vượt xa độ dài ngữ cảnh gốc của nó.

**Thách thức:**
*   Duy trì chất lượng mô hình sau khi nén.
*   Tránh việc huấn luyện chuyên biệt theo miền để đảm bảo tính tổng quát.

Nén ngữ cảnh end-to-end là một lĩnh vực quan trọng trong việc cải thiện hiệu quả và khả năng của [[Large Language Model]]s khi xử lý các ngữ cảnh dài, giúp giải quyết vấn đề [[Context Bottleneck]] và [[Lost in the Middle Problem]].

## Liên quan
- [[Prompt engineering]]
- [[Named entity recognition]]
- [[Chain-of-Verification (CoVe)]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[Embedding Cache]]
- [[KV Cache Sharing and Disaggregation]]
- [[KVzip]]
- [[Amortized Compression]]