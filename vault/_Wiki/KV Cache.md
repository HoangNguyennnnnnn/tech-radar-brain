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

Trong kiến trúc [[Transformer (deep learning)]] (hay [[Kiến trúc Transformer]]) của [[Large Language Model]], **KV Cache (Key-Value Cache)** là một cơ chế bộ nhớ dùng để lưu trữ các cặp Khóa (Key - K) và Giá trị (Value - V) của các token đã được xử lý trước đó trong một chuỗi. 

Cơ chế này giúp tránh việc phải tính toán lại các phép toán attention cho mỗi token mới trong quá trình tạo sinh (inference/decoding), từ đó tăng tốc độ suy luận và giảm chi phí vận hành.

## Cơ chế hoạt động

Trong một Transformer, mỗi token đầu vào được chuyển đổi thành các vector Query (Q), Key (K) và Value (V). 

* **Giai đoạn Prefill (Điền trước):** Khi xử lý chuỗi đầu vào ban đầu, mô hình tính toán các vector K và V cho tất cả các token này và lưu chúng vào KV Cache.
* **Giai đoạn Decoding (Giải mã tuần tự):** Khi mô hình tạo ra từng token tiếp theo:
  1. Thay vì tính toán lại các vector K và V cho tất cả các token trước đó ở mỗi bước, mô hình chỉ cần tính toán Q, K, V cho duy nhất token mới nhất.
  2. Vector K và V mới này được thêm (append) vào KV Cache hiện có.
  3. Mô hình sử dụng vector Q của token hiện tại để truy vấn (attention) trên toàn bộ KV Cache (bao gồm cả các token cũ và token mới nhất) để tính toán phân phối xác suất cho token kế tiếp.

### Lợi ích
* **Tăng tốc độ suy luận:** Giảm đáng kể số lượng phép tính cần thiết ở mỗi bước tạo sinh, đặc biệt là đối với các chuỗi dài.
* **Giảm chi phí tính toán:** Tiết kiệm tài nguyên phần cứng bằng cách loại bỏ các phép tính attention dư thừa trên các token đã qua.

---

## Thách thức và Nút thắt cổ chai

Mặc dù mang lại hiệu quả lớn, KV Cache đối mặt với những giới hạn nghiêm trọng khi xử lý ngữ cảnh dài:
* **Tăng trưởng tuyến tính:** Kích thước của KV Cache tăng tuyến tính với độ dài ngữ cảnh và kích thước batch. Đối với [[Long-Context Language Model Inference]], khi ngữ cảnh đầu vào mở rộng đến hàng triệu token, KV Cache trở thành một nút thắt cổ chai cực kỳ nghiêm trọng về dung lượng bộ nhớ GPU và độ trễ truyền tải dữ liệu (I/O).
* **Hạn chế triển khai:** Việc quản lý và cấp phát động KV Cache hiệu quả là một thách thức lớn đối với các hệ thống [[LLM Serving]] trong môi trường sản xuất (production), ngay cả khi chiều dài chuỗi nằm trong giới hạn tối đa của mô hình.

---

## Ứng dụng trong LLM Wiki và CAG

KV Cache đóng vai trò nền tảng trong các kiến trúc tối ưu hóa tri thức không cần tinh chỉnh (fine-tuning):

* **[[Full-context KV cache inference]] & [[Cache-Augmented Generation (CAG)]]:** Toàn bộ tri thức hoặc tài liệu được tải vào ngữ cảnh một lần duy nhất trong giai đoạn "prefill", và trạng thái KV Cache kết quả được lưu trữ lại. Các truy vấn tiếp theo từ người dùng được phục vụ trực tiếp bằng cách sử dụng KV Cache đã điền sẵn này, giúp loại bỏ hoàn toàn độ trễ của bước truy xuất tài liệu (retrieval) và giảm chi phí tính toán prefill lặp lại.
* **Điền trước KV Cache trong [[Streaming Knowledge Compilation]]:** Các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] (như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] và [[Online WiCER]]) ứng dụng cơ chế điền trước KV Cache bằng tri thức đã được biên dịch (compiled knowledge). Tri thức này trở thành một phần ngữ cảnh "in-context" của mô hình, giúp LLM suy luận nhanh chóng và có căn cứ xác thực mà không gặp độ trễ như [[Retrieval Augmented Generation|RAG]].
* **Ngân sách token (Token Budget):** Việc điền trước KV Cache phải tuân thủ một "ngân sách token cố định" (fixed token budget). Đây là thách thức cốt lõi trong [[Streaming Knowledge Compilation]] khi hệ thống phải chọn lọc thông tin quan trọng nhất để đưa vào bộ nhớ đệm.

---

## Các hướng Tối ưu hóa và Quản lý

Để giải quyết các nút thắt cổ chai về bộ nhớ và hiệu năng của KV Cache, nhiều kỹ thuật và kiến trúc đã được phát triển:

* **[[KV Cache Optimization]]:** Các kỹ thuật quản lý và tối ưu hóa phần cứng trực tiếp như PagedAttention (giảm phân mảnh bộ nhớ), Quantized KV caches (lượng hóa giá trị K, V xuống số bit thấp hơn), và Flash Attention.
* **[[KV Cache Sharing and Disaggregation]]:** Các giải pháp chia sẻ hoặc phân rã bộ nhớ đệm như RadixAttention (chia sẻ tiền tố chung giữa các request) hay Mooncake.
* **[[Nén KV Cache]]:** Các phương pháp trực tiếp giảm kích thước cache bằng cách loại bỏ các mục nhập ít quan trọng hoặc nén chúng (ví dụ: [[SnapKV]], [[Attention Matching (KV Cache Compression)]]). Tuy nhiên, các phương pháp này đôi khi gặp hạn chế về khả năng tương thích với các công cụ suy luận hiệu năng cao như [[vLLM]] và [[SGLang]].
* **[[Nén ngữ cảnh end-to-end]]:** Các phương pháp như [[Latent Context Language Models (LCLMs)]] nén toàn bộ ngữ cảnh đầu vào thành các [[latent token]] trước khi đưa vào mô hình, từ đó giảm thiểu trực tiếp áp lực lưu trữ lên KV Cache của bộ giải mã.

---

## Liên quan
* [[Nén hard-token]]
* [[Encoder-decoder compressor]]
* [[Two-Vault Model (LLM Wiki)]]
* [[Nén mô hình ngôn ngữ lớn]]
* [[Long-Term Memory (AI)]]
* [[Knowledge base]]
* [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]