---
type: concept
aliases:
- Experimental Setup & LoRA Optimization for Context Compilation
source_count: 1
sources:
- 2026-07-23_260221221_LatentContextCompilation
status: draft
summary: Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể
  điều tiết trong quá trình biên dịch ngữ cảnh.
tags:
- type/concept
updated: '2026-10-03'
---

# Cấu hình Thực nghiệm và Tối ưu hóa LoRA trong Nén Ngữ cảnh

Chi tiết cấu hình phần cứng, siêu tham số huấn luyện LoRA và các biến thể điều tiết trong quá trình biên dịch ngữ cảnh.

## Liên quan
- [[Prompt engineering]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[Llama 3.1 8B]]
- [[LoRA (Low-Rank Adaptation)]]
- [[Đánh giá Điểm chuẩn và Trường hợp Sử dụng của Nén Ngữ cảnh]]
- [[Thông số Thực nghiệm và Môi trường Huấn luyện Latent Context Compilation]]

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

Điểm đáng chú ý: **không sửa trọng số mô hình gốc**. LoRA ở đây là công cụ DÙNG MỘT LẦN để chưng cất ngữ
cảnh dài thành buffer token — sản phẩm cuối là các token đó, nên mô hình nền vẫn stateless và phục vụ
song song bình thường (khác [[Test-Time Training (TTT)]], vốn nhét ngữ cảnh vào trọng số và làm hỏng
KV-caching khi nhiều yêu cầu dùng trạng thái khác nhau).

Tỷ lệ 2.000/2.000 giữa mẫu tái dựng và truy vấn không liên quan là có chủ đích: phần "không liên quan"
giữ cho LoRA khỏi học tủ theo ngữ cảnh đang nén, tức là một dạng chính quy hoá — xem
[[Manifold Regularization và Context Reconstruction Task]].

Nguồn: [[Latent Context Compilation]] — Distilling Long Context into Compact Portable Memory (Zeju Li,
Yizhou Zhou, Qiang Xu; preprint 26/02/2026), mục 4.1 Experimental Setup.