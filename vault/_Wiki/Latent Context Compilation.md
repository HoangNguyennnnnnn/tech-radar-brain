---
aliases:
- LCC
- Biên dịch Ngữ cảnh Tiềm ẩn
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
summary: Phương pháp nén ngữ cảnh dài thành các buffer tokens gọn nhẹ tại thời điểm
  suy luận, giúp giảm bộ nhớ mà vẫn duy trì độ chính xác cao.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Latent Context Compilation

Biên dịch ngữ cảnh tiềm ẩn (**Latent Context Compilation**) là một phương pháp tiên tiến giúp chắt lọc một ngữ cảnh dài $C$ thành một chuỗi token đệm gọn nhẹ $T_{buf}$ (hay còn gọi là các [[Buffer Tokens]]) ngay tại thời điểm suy luận (inference time). Khác với các phương pháp cắt tỉa trích xuất hay nén dựa trên trọng số, kỹ thuật này đạt tỷ lệ nén từ $16\mathrm{x}$ đến $32\mathrm{x}$ nhưng vẫn duy trì độ chính xác và khả năng giữ lại các chi tiết tinh tế cùng năng lực suy luận vượt trội [[2WikiMultiHopQA (Benchmark)]], [[LLMLingua]]. 

Quá trình nén đạt tỷ lệ $16\mathrm{x}$ đồng nghĩa với việc mô hình chỉ giữ lại $6.25\%$ số token ban đầu. Việc này giúp giảm bớt $50\%$ dung lượng bộ nhớ (memory footprint) nhưng vẫn đảm bảo hiệu suất hoạt động ổn định qua các bài kiểm tra thực tế [[Context Bottleneck]], [[KV Cache Optimization]].

## Cơ sở Phương pháp và Đóng gói Mô hình
Nền tảng kiến trúc sử dụng [[Llama 3.1 8B|Llama-3.1-8B]]-Instruct làm mô hình xương sống (backbone) vận hành với độ chính xác chuẩn BFloat16. Cơ chế nén được tích hợp thông qua các module [[Disposable LoRA module]] áp dụng vào các tầng attention, cấu hình với hạng $r = 8$ và hệ số tỉ lệ $\alpha = 16$. 

Số lượng token đệm được tính toán động để tuân thủ nghiêm ngặt tỷ lệ nén $16\mathrm{x}$, ký hiệu qua các token giữ chỗ $\langle\mathrm{GIST}\rangle \times k$ với $k = \mathrm{len}(I)//16$. Việc tối ưu hóa mô hình được thực hiện trong 45 epoch sử dụng bộ tối ưu hóa AdamW, tốc độ học $2 \times 10^{-5}$ kèm theo lịch trình suy giảm tuyến tính (linear decay schedule). Các thực nghiệm chuyên sâu được triển khai trên 8 GPU [[NVIDIA]] H100 80GB sử dụng thư viện DeepSpeed ZeRO-3 với kích thước batch toàn cục hiệu dụng là 64 [[Infrastructure and Hardware Specifications]], [[Llama 3.1 8B]].

## So sánh với các Phương pháp Cũ và Các Biến Thể
Trong hệ sinh thái nén ngữ cảnh và trích xuất, có nhiều phương pháp đã được nghiên cứu trước đó:
- **[[LLMLingua]]** và **Selective Context**: Các chiến lược cắt tỉa trích xuất (extractive pruning strategy) công bố năm 2023.
- **[[LLMLingua]]-2** và **ChunkKV**: Các chiến lược công bố năm 2024, duy trì việc giữ lại $20\%$ token gốc (tương ứng với tỷ lệ nén $5\mathrm{x}$).
- **ICAE** và **AutoCompressors**: Các mô hình dựa trên mạng tự mã hóa (autoencoder-based model) xuất hiện vào năm 2023.
- **TENT** (2020) và **TLM** (2025): Các phương pháp thích ứng tại thời điểm kiểm tra (test-time adaptation).

| Phương pháp / Mô hình | Tỷ lệ nén | Điểm chuẩn CoQA | Đặc điểm chính |
| :--- | :--- | :--- | :--- |
| **Latent Context Compilation** | $16\mathrm{x}$ đến $32\mathrm{x}$ | $3.29$ | Giữ chi tiết tinh tế, vượt trội mốc cơ sở |
| **[[LLMLingua]]-2 / ChunkKV** | $5\mathrm{x}$ ($20\%$ token) | - | Cắt tỉa trích xuất tiêu chuẩn |
| **Model chuẩn (Không có LoRA/Regularization)** | $1\mathrm{x}$ | $2.89$ | Hiệu năng cơ sở không nén |

Bên cạnh đó, việc lựa chọn hàm mục tiêu đóng vai trò cốt lõi. Mô hình huấn luyện theo hàm mất mát Kullback-Leibler ($\mathrm{KL}$-trained model) đạt điểm số ấn tượng $4.08$ trên tập dữ liệu câu chuyện giả tưởng (Fictional Story dataset), trong khi biến thể sử dụng sai số bình phương trung bình ($\mathrm{MSE}$ variant) tỏ ra kém hơn hẳn với chỉ $2.87$ điểm. Trên tập dữ liệu [[CoQA dataset]], mô hình nén sử dụng mục tiêu $\mathrm{KL}$ vượt trội nhẹ so với mô hình cơ sở khi đạt $3.29$ điểm so với $2.89$ điểm [[Adaptive Retrieval (MRL)]].

## Liên quan
- [[Latent Context Language Models (LCLMs)]]
- [[LCLM (Latent Context Language Models)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Pooling method (LCLM)]]