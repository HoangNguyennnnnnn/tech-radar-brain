---
source_count: 3
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# KV Cache

Trong kiến trúc [[Transformer (deep learning)]] của [[Large Language Model]], [[KV Cache]] (Key-Value Cache) là một cơ chế lưu trữ các cặp Key (K) và Value (V) đã được tính toán cho các token trước đó trong một chuỗi.

**Cơ chế hoạt động:**
Khi một token mới được xử lý trong quá trình suy luận (inference), đặc biệt là trong quá trình giải mã (decoding) khi mô hình tạo ra các token đầu ra tuần tự, thay vì tính toán lại các Key và Value cho tất cả các token trước đó trong chuỗi, mô hình có thể truy xuất chúng từ [[KV Cache]]. Điều này giúp:
*   **Tăng tốc độ suy luận:** Giảm đáng kể số lượng phép tính cần thiết cho mỗi token mới.
*   **Giảm chi phí tính toán:** Tránh lặp lại các phép tính attention cho các token đã xử lý.

**Ứng dụng trong LLM Wiki và CAG:**
Trong các phương pháp như [[Full-context KV cache inference]] và [[Cache-Augmented Generation (CAG)]], toàn bộ tri thức được tải vào ngữ cảnh một lần (giai đoạn "prefill"), và các trạng thái [[KV Cache]] kết quả được lưu trữ. Các truy vấn tiếp theo có thể được phục vụ bằng cách sử dụng [[KV Cache]] đã được điền sẵn này, mang lại độ trễ thấp và loại bỏ chi phí truy xuất.

**Tối ưu hóa và Quản lý:**
Việc quản lý [[KV Cache]] hiệu quả là rất quan trọng cho suy luận ngữ cảnh dài. Các kỹ thuật như [[KV Cache Optimization]] (ví dụ: PagedAttention, Quantized KV caches, Flash Attention) và [[KV Cache Sharing and Disaggregation]] (ví dụ: RadixAttention, Mooncake) được phát triển để tối ưu hóa việc sử dụng bộ nhớ và tốc độ tính toán của [[KV Cache]].

**Liên quan:** [[Transformer (deep learning)]], [[Large Language Model]], [[Full-context KV cache inference]], [[Cache-Augmented Generation (CAG)]], [[KV Cache Optimization]], [[KV Cache Sharing and Disaggregation]], [[LLM Serving]].

## Liên quan
- [[Nén hard-token]]
- [[Encoder-decoder compressor]]
- [[Attention Matching (KV Cache Compression)]]
- [[SnapKV]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Long-Term Memory (AI)]]
- [[Knowledge base]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Kiến trúc Transformer]]

## Cập nhật [2026-07-23]

[[KV Cache]] (Key-Value Cache) là một cơ chế tối ưu hóa quan trọng trong kiến trúc [[Kiến trúc Transformer|Transformer]] của [[Large Language Model|LLM]]. Nó lưu trữ các cặp khóa (key) và giá trị (value) của các token đã được xử lý trước đó trong quá trình tạo sinh văn bản.

**Cách thức hoạt động:**
Trong một [[Kiến trúc Transformer|Transformer]], mỗi token đầu vào được chuyển đổi thành các vector query (Q), key (K) và value (V). Trong quá trình tạo sinh văn bản (inference), khi mô hình tạo ra token tiếp theo, nó cần tính toán sự chú ý (attention) giữa token hiện tại và tất cả các token đã được tạo ra trước đó.
*   Thay vì tính toán lại các vector K và V cho tất cả các token trước đó ở mỗi bước tạo sinh, [[KV Cache]] lưu trữ chúng.
*   Ở mỗi bước, chỉ cần tính toán K và V cho token mới nhất và thêm chúng vào cache.
*   Sau đó, mô hình sử dụng Q của token hiện tại để truy vấn K và V từ toàn bộ [[KV Cache]] (bao gồm cả các token cũ và token mới nhất) để tính toán sự chú ý.

**Lợi ích:**
*   **Tăng tốc độ suy luận:** Giảm đáng kể số lượng phép tính cần thiết ở mỗi bước tạo sinh, đặc biệt là đối với các chuỗi dài, vì không cần tính toán lại K và V cho các token đã qua.
*   **Giảm chi phí tính toán:** Tiết kiệm tài nguyên tính toán bằng cách tránh các phép tính dư thừa.

**Liên quan đến [[Streaming Knowledge Compilation]] và [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]]:**
*   **Điền trước [[KV Cache]] (Pre-filling KV Cache):** Các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]], bao gồm [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] và [[Online WiCER]], sử dụng khái niệm "pre-filling the KV cache with compiled knowledge" (điền trước [[KV Cache]] bằng tri thức đã biên dịch).
*   **Suy luận nhanh, có căn cứ:** Bằng cách điền trước [[KV Cache]] với các thông tin liên quan từ wiki, [[Large Language Model|LLM]] có thể thực hiện suy luận nhanh chóng và có căn cứ mà không cần độ trễ truy xuất như trong [[Retrieval Augmented Generation|RAG]]. Tri thức đã biên dịch trở thành một phần của ngữ cảnh "in-context" của mô hình.
*   **Ngân sách token:** Việc điền trước [[KV Cache]] phải tuân thủ một "fixed token budget" (ngân sách token cố định), điều này là một thách thức chính trong [[Streaming Knowledge Compilation]] khi phải quyết định thông tin nào là quan trọng nhất để đưa vào.

[[KV Cache]] là một công nghệ nền tảng cho phép các [[Large Language Model|LLM]] hoạt động hiệu quả, và việc tận dụng nó để lưu trữ tri thức đã biên dịch là một chiến lược quan trọng trong việc phát triển các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] hiệu suất cao.

## Cập nhật [2026-07-24]

[[KV Cache]] là một cơ chế bộ nhớ được sử dụng trong các [[Kiến trúc Transformer]] của [[Large Language Model]]s để lưu trữ các cặp khóa (Key) và giá trị (Value) của các token đã được xử lý trước đó. Điều này giúp tránh tính toán lại các phép toán attention cho mỗi token mới trong quá trình tạo sinh, từ đó tăng tốc độ suy luận.

**Vấn đề nút thắt cổ chai:**
*   **Tăng trưởng tuyến tính:** Kích thước của [[KV Cache]] tăng tuyến tính với độ dài ngữ cảnh. Đối với [[Long-Context Language Model Inference]], khi ngữ cảnh đầu vào và working horizon mở rộng đến hàng triệu token, [[KV Cache]] trở thành một nút thắt cổ chai nghiêm trọng về bộ nhớ và độ trễ.
*   **Hạn chế triển khai:** Ngay cả khi đầu vào nằm trong cửa sổ ngữ cảnh tối đa của mô hình, việc quản lý [[KV Cache]] vẫn là một thách thức lớn đối với các hệ thống [[LLM Serving]] sản xuất.

**Giải pháp:**
Để giải quyết vấn đề này, nhiều phương pháp đã được phát triển, bao gồm:
*   [[Nén KV Cache]]: Các kỹ thuật trực tiếp giảm kích thước của cache bằng cách loại bỏ các mục nhập hoặc nén chúng. Tuy nhiên, các phương pháp này thường có những hạn chế về khả năng tương thích với các công cụ suy luận hiện đại như [[vLLM]] và [[SGLang]].
*   [[Nén ngữ cảnh end-to-end]]: Các phương pháp như [[Latent Context Language Models (LCLMs)]] nén toàn bộ ngữ cảnh đầu vào thành các [[latent token]] trước khi chúng được đưa vào mô hình, từ đó giảm đáng kể áp lực lên [[KV Cache]] của bộ giải mã.

Việc quản lý và tối ưu hóa [[KV Cache]] là một yếu tố then chốt để đạt được hiệu suất cao và khả năng mở rộng trong các ứng dụng [[Large Language Model]] hiện đại.