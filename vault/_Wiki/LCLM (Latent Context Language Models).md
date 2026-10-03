---
type: concept
aliases:
- LCLM family
- Latent Context Language Models
- LCLM 0.6B-4B
- Latent Context Language Models (LCLMs)
source_count: 1
sources:
- 2026-07-23_260609659_LCLM-ContextCompression
status: draft
summary: Họ mô hình sử dụng kiến trúc encoder-decoder để nén văn bản với tỷ lệ cao,
  giúp giảm đáng kể thời gian sinh token đầu tiên (TTFT).
tags:
- type/concept
updated: '2026-10-03'
---

# LCLM (Latent Context Language Models)

Mô hình ngôn ngữ ngữ cảnh tiềm ẩn (LCLM (Latent Context Language Models)) sử dụng kiến trúc encoder-decoder (0.6B-encoder, 4B-decoder) để nén văn bản với tỷ lệ cao ($1:4$, $1:8$, $1:16$), giảm đáng kể thời gian sinh token đầu tiên (Time to First Token - TTFT).

## Kiến trúc và Phương pháp Nén Ngữ Cảnh Tiềm Ẩn
Họ mô hình LCLM được huấn luyện tiền liên tục liên tục (continual pre-training) trên hơn $350\mathrm{B}$ token với các tỷ lệ nén $1:4$, $1:8$, và $1:16$ (tương ứng với việc loại bỏ $93.75\%$ token đầu vào ở tỷ lệ $16\times$ và $87.5\%$ ở tỷ lệ $8\times$). Qwen3-0.6B được sử dụng làm kiến trúc nền tảng cho cả encoder và decoder. Trong các thí nghiệm chính, hệ thống sử dụng Qwen3-Embedding-0.6B làm encoder và [[Qwen3-4B-Instruct-2507]] làm decoder.

Quá trình tìm kiếm kiến trúc (architecture search) chỉ ra rằng cấu hình tối ưu ở quy mô lớn sử dụng cửa sổ encoder $W = 1024$, cơ chế mặt nạ nhân quả (causal masking) thay vì chú ý hai chiều (bidirectional [[Attention Mechanism|attention]]) do đạt mất mát tiền huấn luyện thấp hơn, cùng với bộ điều hợp MLP (MLP-only adapter) giúp giảm thiểu khối lượng tính toán nhưng vẫn vượt trội so với adapter dựa trên cơ chế attention. Đối với toán tử gộp (pooling operator), phép gộp trung bình (mean pooling) chiếm ưu thế nhỏ ở tỷ lệ nén $16\times$, trong khi phép nối (concat pooling) duy trì biểu diễn đầy đủ từng token bằng cách ghép các trạng thái ẩn encoder liên tiếp thành vector chiều $N d_{enc}$ và vượt trội hơn một chút ở tỷ lệ nén $4\times$.

Cấu hình chi tiết của các giai đoạn huấn luyện (Stages 0–3) tuân thủ các thông số sau:
- **Tốc độ học tối đa (Peak LR)**: Encoder ở Stage 1 là $6.0\times 10^{-5}$, Stage 2 là $6.0\times 10^{-5}$, Stage 3 là $3.0\times 10^{-5}$. Adapter ở Stage 0 là $1.0\times 10^{-3}$, Stage 1 là $6.0\times 10^{-5}$, Stage 2 là $6.0\times 10^{-5}$, Stage 3 là $3.0\times 10^{-5}$. LLM ở Stage 2 là $1.0\times 10^{-5}$ và Stage 3 là $3.0\times 10^{-5}$.
- **Lịch trình LR**: Sử dụng 5% bước làm ấm (warmup steps) với suy giảm [[Cosine similarity|cosine]] đến $1.0\times 10^{-6}$. Bộ tối ưu hóa là AdamW với $\beta_1 = 0.9$ và $\beta_2 = 0.95$.
- **Quy mô Batch và Trình tự**: Kích thước batch toàn cục (global batch size) của LLM là $4$ triệu token với chiều dài chuỗi đặt ở $16384$ token.

## Hiệu năng và Kết quả Đánh giá Benchmark
Các đo lường về bộ nhớ GPU đỉnh và thời gian sinh token đầu tiên (Time to First Token - TTFT) được thực hiện trên cùng một GPU H200 (giới hạn bộ nhớ $141\mathrm{GB}$) với trung bình qua $30$ lần đo và $20$ bước làm ấm. Mô hình LCLM 0.6B-4B đạt tốc độ TTFT nhanh hơn $8.8\times$ trên benchmark [[RULER (Benchmark)]] ở ngữ cảnh $4\text{k}$, và nhanh hơn $5.2\times$ trên [[LongBench (Benchmark)]] ở ngữ cảnh $64\text{k}$ so với các phương pháp cơ sở.

| Biến thể / Phương pháp | Tỷ lệ nén | Ngữ cảnh | Điểm RULER / LongBench tương ứng |
| :--- | :---: | :---: | :--- |
| **[[Qwen3-4B-Instruct-2507|Qwen 4B Instruct]]** (Baseline) | $1\times$ | $4\text{k}$ | RULER: $94.41$ |
| **LCLM 0.6B-4B (Mean)** | $16\times$ | $4\text{k}$ | RULER: $75.06$ |
| **[[KVzip]]** | $8\times$ | $4\text{k}$ | RULER: $90.27$ |
| **AM-Fast** | $8\times$ | $4\text{k}$ | RULER: $89.63$ |
| **LCLM 0.6B-4B (Concat)** | $4\times$ | $8\text{k}$ | RULER: $91.50$ |
| **[[SnapKV]]-QA** | $16\times$ | $16\text{k}$ | RULER: $61.96$ |
| **LCLM 0.6B-4B (Mean)** | $16\times$ | LongBench (en16) | LongBench En: $39.08$ |

Bên cạnh đó, mô hình tích hợp LCLM agent phân đoạn đầu vào thành các khối cố định $512$ token để nén và cung cấp công cụ `EXPAND(i)` cho phép mô hình truy xuất lại văn bản gốc của đoạn, giúp cải thiện đáng kể hiệu suất trên các tác vụ tìm kiếm kim đáy trong cỏ (Needle-in-a-Haystack) của [[RULER (Benchmark)]].

---

## Liên quan
- [[LLM Wiki Compiler]]
- [[Experimental Results and Scoring Performance of Context Compression]]
- [[Latent Context Compilation]]

## Cập nhật [2026-09-19]

Latent Context Language Models (LCLMs) là một họ các [[encoder-decoder compressor]] được thiết kế để thực hiện [[Nén ngữ cảnh end-to-end]] ở quy mô lớn. Mục tiêu chính của LCLM là giải quyết nút thắt cổ chai về bộ nhớ trong [[Long-Context Language Model Inference]] do sự phát triển của [[KV Cache]]. LCLMs nén các chuỗi token đầu vào dài thành một chuỗi nhúng liên tục ngắn hơn, gọi là [[latent token]], được tiêu thụ bởi bộ giải mã.

**Đặc điểm và Đóng góp chính:**
*   **Hiệu suất vượt trội:** LCLMs đạt được khả năng nén chất lượng cao, đồng thời nhanh chóng và tiết kiệm bộ nhớ. Chúng cải thiện đường Pareto trên hiệu suất tác vụ tổng quát, tốc độ nén và mức sử dụng bộ nhớ cao nhất.
*   **Khả năng tương thích:** Hoàn toàn tương thích với các công cụ suy luận sản xuất hiện đại như [[vLLM]] và [[SGLang]], điều mà nhiều phương pháp [[Nén KV Cache]] gặp khó khăn.
*   **Bảo toàn chất lượng:** LCLMs có thể bảo toàn hiệu suất của bộ giải mã trong khi giảm đáng kể bộ nhớ sử dụng cho ngữ cảnh đầu vào.
*   **Kiến trúc:** Bao gồm một encoder, một [[Pooling method (LCLM)]], một adapter để chiếu sang chiều nhúng của bộ giải mã, và một bộ giải mã tiêu thụ các [[latent token]] làm latent context. Encoder ánh xạ các khối N token đầu vào liên tục thành một [[latent token]] duy nhất.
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
- LCLM (Latent Context Language Models)