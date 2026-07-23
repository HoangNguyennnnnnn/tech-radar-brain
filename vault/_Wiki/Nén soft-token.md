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

# Nén soft-token

[[Nén soft-token]] là một phương pháp nén ngữ cảnh trong [[Large Language Model]] (LLM) bằng cách mã hóa các token đầu vào thô thành một chuỗi các embedding liên tục ngắn hơn, được gọi là [[Latent token]]. Chuỗi embedding này sau đó được cung cấp cho LLM thay thế cho ngữ cảnh gốc.

**Ưu điểm:**
*   **Song song hóa:** Quá trình nén có thể được thực hiện song song.
*   **Tương thích:** Được hỗ trợ bởi các công cụ suy luận LLM tiêu chuẩn.
*   **Mở rộng ngữ cảnh:** Cho phép mở rộng khả năng của decoder vượt xa độ dài ngữ cảnh tự nhiên của nó.

**Hạn chế trước đây:**
Các phương pháp [[Nén soft-token]] trước đây thường đối mặt với sự đánh đổi:
*   Làm giảm đáng kể khả năng của mô hình ngôn ngữ cơ sở.
*   Phụ thuộc vào huấn luyện theo miền cụ thể để duy trì hiệu quả, khiến chúng không thể chuyển giao giữa các tác vụ.
*   Chưa được đánh giá trên các benchmark ngữ cảnh dài với các tác vụ đòi hỏi chi tiết tinh vi trong toàn bộ ngữ cảnh, như RULER (Benchmark).

**Tiến bộ với [[LCLM (Latent Context Language Models)]]:**
[[LCLM (Latent Context Language Models)]] đã khắc phục những hạn chế này thông qua huấn luyện quy mô lớn, end-to-end. LCLMs chứng minh rằng một bộ nén soft-token trực tuyến duy nhất có thể xử lý mạnh mẽ các đầu vào không đồng nhất tổng quát trong khi vẫn khớp chặt chẽ với hành vi không nén của mô hình.

**So sánh với [[Nén KV Cache]]:**
Không giống như [[Nén KV Cache]], các phương pháp [[Nén soft-token]] hoàn toàn tương thích với các framework suy luận mã nguồn mở hiện đại như vLLM và SGLang.

**Liên kết:**
*   [[LCLM (Latent Context Language Models)]]
*   [[Nén ngữ cảnh end-to-end]]
*   [[Nén KV Cache]]
*   [[Latent token]]
*   [[Encoder-decoder compressor]]
*   [[Large Language Model]]
*   RULER (Benchmark)

## Liên quan
- [[Pooling method (LCLM)]]
- [[Amortized Compression]]
- [[LLMLingua]]
- [[Nén mô hình ngôn ngữ lớn]]