---
type: concept
aliases: ["Experimental Setup & LoRA Optimization for Context Compilation", "Experimental Configuration and LoRA Optimization in Context Compression", "Cấu hình thực nghiệm nén ngữ cảnh", "Tối ưu hóa huấn luyện Gaze Estimation"]
source_count: 2
sources:
- 2026-07-23_260221221_LatentContextCompilation
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
status: draft
summary: Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể
  điều tiết trong quá trình biên dịch ngữ cảnh.
tags:
- type/concept
updated: '2026-12-06'
---

# Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh

Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể điều tiết trong quá trình biên dịch ngữ cảnh. Đây là quy trình thiết lập các siêu tham số (hyperparameters) và chiến lược huấn luyện nhằm tối ưu hóa hiệu suất cho các mô hình nén ngữ cảnh và ước lượng ánh nhìn như [[FGI-Net (Lightweight Gaze Estimation Model)]].

## Liên quan
- [[Lightweight Gaze Estimation Model Via Fusion Global Information]]
- [[Prompt engineering]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[Llama 3.1 8B]]
- [[LoRA (Low-Rank Adaptation)]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[Gaze Estimation Datasets]]
- [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]
- [[EYEDIAP]]
- [[Kỹ thuật Nén KV Cache và Ngữ cảnh]]
- [[Advanced RAG]]

## Cấu hình huấn luyện (Latent Context Compilation)

| Hạng mục | Giá trị |
|---|---|
| Backbone | Llama-3.1-8B-Instruct (đóng băng; chỉ LoRA + buffer token được học) |
| Module LoRA | gắn vào các lớp attention, `r = 8`, `α = 16` — "disposable LoRA" dùng làm **trình biên dịch** ngữ cảnh rồi bỏ đi |
| Tỷ lệ nén chuẩn | 16× cho kết quả chính (đã thử dải 2× → 32×) |
| Optimizer | AdamW, learning rate `2×10⁻⁵`, độ chính xác BF16 |
| Số epoch | 45 |
| Batch hiệu dụng | 8 (per-device 1 × 8 bước gradient accumulation) |
| Phần cứng | 8× [[NVIDIA]] H100 (80 GB) |
| Dữ liệu | 2.000 mẫu tái dựng (reconstruction) + 2.000 truy vấn không liên quan lấy ngẫu nhiên từ Alpaca |
| Giám sát | chỉ từ teacher đã đóng băng, qua mục tiêu KL-divergence (không dùng nhãn người) |

Điểm đáng chú ý: **không sửa trọng số mô hình gốc**. LoRA ở đây là công cụ DÙNG MỘT LẦN để chưng cất ngữ cảnh dài thành buffer token — sản phẩm cuối là các token đó, nên mô hình nền vẫn stateless và phục vụ song song bình thường (khác [[Test-Time Training (TTT)]], vốn nhét ngữ cảnh vào trọng số và làm hỏng KV-caching khi nhiều yêu cầu dùng trạng thái khác nhau).

Tỷ lệ 2.000/2.000 giữa mẫu tái dựng và truy vấn không liên quan là có chủ đích: phần "không liên quan" giữ cho LoRA khỏi học tủ theo ngữ cảnh đang nén, tức là một dạng chính quy hoá — xem [[Manifold Regularization và Context Reconstruction Task]].

Nguồn: [[Latent Context Compilation]] — Distilling Long Context into Compact Portable Memory (Zeju Li, Yizhou Zhou, Qiang Xu; preprint 26/02/2026), mục 4.1 Experimental Setup.

## Cấu hình Giai đoạn Pre-training (Tiền huấn luyện)

Trong giai đoạn pre-training, mô hình được huấn luyện trên tập dữ liệu ETH-Xgaze (thuộc [[Gaze Estimation Datasets]]) để thiết lập các trọng số cơ bản. Cấu hình thực nghiệm chi tiết bao gồm:

*   **Batch size**: 64.
*   **Số lượng Epochs**: 30.
*   **Weight decay**: 0.5 với **decay step** là 10.
*   **Optimizer**: Sử dụng AdamW với các tham số betas là $(0.88, 0.99)$.
*   **Learning Rate**: Áp dụng chiến lược Cyclical Learning Rate (CLR) với các ngưỡng:
    \[ \text{base\_lr} = 0.0001, \quad \text{max\_lr} = 0.0005 \]

Việc thiết lập này giúp mô hình hội tụ nhanh và ổn định trước khi bước vào giai đoạn tinh chỉnh (fine-tuning) hoặc tích hợp vào các hệ thống [[Kỹ thuật Nén KV Cache và Ngữ cảnh]].

## Cấu hình Giai đoạn Training (Huấn luyện) và Fine-tuning

Giai đoạn training được thực hiện trên nhiều tập dữ liệu khác nhau nhằm đảm bảo khả năng tổng quát hóa. Tất cả các thực nghiệm trong giai đoạn này đều sử dụng optimizer Adam với bộ tham số betas $(0.88, 0.999)$ và tốc độ học tập (learning rate) cố định ở mức $0.0005$.

Bảng dưới đây so sánh các biến thể cấu hình dựa trên từng dataset cụ thể:

| Dataset | Batch Size | Epochs | Tham chiếu Benchmark |
| :--- | :---: | :---: | :--- |
| Gaze360 | 32 | 60 | [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]] |
| MPIIFaceGaze | 64 | 80 | [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]] |
| [[EYEDIAP]] | 12 | 50 | [[Gaze Estimation Datasets]] |
| RT-Gene | 32 | 50 | [[Gaze Estimation Datasets]] |

## Chiến lược Tối ưu hóa và Chống Overfitting trên EyeDiap

Đối với tập dữ liệu [[EYEDIAP]], do đặc thù dữ liệu dễ dẫn đến hiện tượng overfitting (quá khớp), một chiến lược điều chỉnh dropout rate đặc biệt đã được áp dụng. Thay vì giữ nguyên một tỷ lệ cố định, dropout rate được giảm tuyến tính qua 3 giai đoạn huấn luyện để mô hình dần thích nghi với các đặc trưng tinh vi của dữ liệu:

1.  **Giai đoạn 1**: $0.09$
2.  **Giai đoạn 2**: $0.06$
3.  **Giai đoạn 3**: $0.03$

Sự điều chỉnh này đảm bảo tính bền vững của mô hình khi xử lý các tác vụ nén và truy hồi thông tin trong các hệ thống [[Advanced RAG]] hoặc khi sử dụng [[Disposable LoRA module]] để tối ưu hóa tài nguyên tính toán.