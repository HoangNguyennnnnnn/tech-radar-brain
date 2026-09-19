---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Họ mô hình encoder-decoder thực hiện nén ngữ cảnh end-to-end bằng cách chuyển đổi chuỗi token dài thành các latent token ngắn hơn."
aliases: []
---

# Latent Context Language Models (LCLMs)

Latent Context Language Models (LCLMs) là một họ các [[encoder-decoder compressor]] được thiết kế để thực hiện [[Nén ngữ cảnh end-to-end]] ở quy mô lớn. Mục tiêu chính của LCLM là giải quyết nút thắt cổ chai về bộ nhớ trong [[Long-Context Language Model Inference]] do sự phát triển của [[KV Cache]]. LCLMs nén các chuỗi token đầu vào dài thành một chuỗi nhúng liên tục ngắn hơn, gọi là [[latent token]], được tiêu thụ bởi bộ giải mã.

**Đặc điểm và Đóng góp chính:**
*   **Hiệu suất vượt trội:** LCLMs đạt được khả năng nén chất lượng cao, đồng thời nhanh chóng và tiết kiệm bộ nhớ. Chúng cải thiện đường Pareto trên hiệu suất tác vụ tổng quát, tốc độ nén và mức sử dụng bộ nhớ cao nhất.
*   **Khả năng tương thích:** Hoàn toàn tương thích với các công cụ suy luận sản xuất hiện đại như [[vLLM]] và [[SGLang]], điều mà nhiều phương pháp [[Nén KV Cache]] gặp khó khăn.
*   **Bảo toàn chất lượng:** LCLMs có thể bảo toàn hiệu suất của bộ giải mã trong khi giảm đáng kể bộ nhớ sử dụng cho ngữ cảnh đầu vào.
*   **Kiến trúc:** Bao gồm một encoder, một [[Pooling method (LCLM)]], một adapter để chiếu sang chiều nhúng của bộ giải mã, và một bộ giải mã tiêu thụ các [[latent token]] làm [[latent context]]. Encoder ánh xạ các khối N token đầu vào liên tục thành một [[latent token]] duy nhất.
*   **Huấn luyện quy mô lớn:** Được huấn luyện end-to-end context compression ở quy mô lớn, với các mô hình encoder 0.6B và decoder 4B được huấn luyện trên hơn 350 tỷ token. Quá trình này bao gồm [[Huấn luyện tiền liên tục (Continual Pre-training)]] và tinh chỉnh dữ liệu.
*   **Tìm kiếm kiến trúc:** Một [[Kiến trúc tìm kiếm (Architecture Search)]] quy mô lớn đã được thực hiện để xác định các lựa chọn thiết kế tối ưu cho các bộ nén encoder-decoder.
*   **Ứng dụng Agentic:** LCLMs có thể đóng vai trò là xương sống hiệu quả cho long-horizon agents thông qua một [[Agentic System with Latent Context]], cho phép agent lướt qua ngữ cảnh dài đã nén và mở rộng các phân đoạn liên quan theo yêu cầu.

**So sánh với các phương pháp khác:**
*   **So với [[Nén KV Cache]]:** LCLMs giải quyết các hạn chế của [[Nén KV Cache]], chẳng hạn như yêu cầu prefill toàn bộ ngữ cảnh, thời gian và bộ nhớ bổ sung đáng kể, và khó khăn trong việc tái sử dụng cache giữa các lượt (ví dụ: [[SnapKV]]) hoặc tích hợp với các công cụ suy luận hiện đại (ví dụ: [[KVzip]]).
*   **So với [[Nén soft-token]] hiện có:** LCLMs khắc phục nhược điểm của các phương pháp [[Nén soft-token]] trước đây, vốn thường làm giảm đáng kể khả năng của mô hình cơ sở hoặc yêu cầu huấn luyện chuyên biệt theo miền.

**Đánh giá:**
LCLMs được đánh giá trên các benchmark như [[RULER (Benchmark)]] và [[LongBench (Benchmark)]], chứng minh khả năng hiểu ngữ cảnh dài phức tạp và nén chất lượng cao.

**Mô hình và Mã nguồn:**
Các mô hình LCLM được công khai trên [[Hugging Face]] và mã nguồn có sẵn trên GitHub.

## Liên quan
- [[Latent Context Compilation]]
- [[Huấn luyện và Quy trình Đào tạo LCLM]]
- [[Qwen3-4B-Instruct-2507]]
- [[Disposable LoRA module]]
- [[Context Bottleneck]]
- [[Amortized Compression]]
- [[LCLM (Latent Context Language Models)]]