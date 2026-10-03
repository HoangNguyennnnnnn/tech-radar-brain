---
type: concept
summary: Engine suy luận hiệu suất cao cho Large Language Models, tối ưu hóa thông
  lượng và độ trễ thông qua kỹ thuật PagedAttention và quản lý KV Cache.
aliases: []
tags:
- type/concept
sources:
- 2026-07-23_260609659_LCLM-ContextCompression
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-10-03'
status: draft
source_count: 2
---

# vLLM

vLLM là một engine suy luận hiệu suất cao dành cho [[Large Language Model]]s, được thiết kế để tối ưu hóa thông lượng và độ trễ. Nó sử dụng [[PagedAttention]] để quản lý [[KV Cache]] hiệu quả — cùng nhóm tác giả, công bố tại SOSP 2023 ([Efficient Memory Management for [[LLM Serving]] with PagedAttention](https://arxiv.org/abs/2309.06180)).

## Kiến trúc hệ thống

- **Frontend FastAPI** mở rộng giao diện API của OpenAI: mỗi request tự khai tham số sampling (độ dài tối đa, beam width $k$).
- **Engine**: 8,5K dòng Python (scheduler, block manager) + 2K dòng C++/CUDA (kernel PagedAttention và các phép trên KV cache) — phần điều khiển viết bằng Python để dễ sửa, phần nóng viết CUDA.
- **Block engine** trên mỗi GPU worker: cấp một vùng DRAM liên tục rồi chia thành các **khối KV vật lý**; cũng cấp vùng tương ứng trên **CPU RAM** để swap.
- **Phân tán (Megatron-LM tensor parallel)**: scheduler giữ **một** block table dùng chung cho mọi worker, nên các GPU cùng bước thực thi trên cùng ánh xạ khối — không cần đồng bộ bảng riêng từng worker.

Cấu hình đo trong bài báo (Table 1) cho thấy vì sao quản lý KV cache là sống còn:

| Mô hình | GPU | Tổng VRAM | Trọng số | Cho KV cache | Số slot KV tối đa |
|---|---|---|---|---|---|
| 13B | A100 | 40 GB | 26 GB | 12 GB | 15,7K |
| 66B | 4× A100 | 160 GB | 132 GB | 21 GB | 9,7K |
| 175B | 8× A100-80GB | 640 GB | 346 GB | 264 GB | 60,1K |

## Điều phối và trưng dụng (scheduling & preemption)

- **FCFS** (first-come-first-serve) cho mọi request → chống starvation, request đến trước được phục vụ trước, request đến sau bị trưng dụng trước.
- **Trưng dụng all-or-nothing**: vì mọi khối của một chuỗi luôn được truy cập cùng nhau, vLLM loại bỏ **toàn bộ** chuỗi chứ không loại từng khối.
- Hai cách khôi phục chuỗi bị trưng dụng:
  - **Swapping** — đẩy các khối KV sang CPU RAM rồi nạp lại khi có chỗ.
  - **Recomputation** — bỏ KV cache, tính lại bằng một lượt prompt (song song, nhanh hơn nhiều so với sinh từng token).
  - Đánh đổi đo được: recomputation lợi khi khối NHỎ, swapping lợi khi khối LỚN; **chi phí recomputation không bao giờ vượt 20% độ trễ của swapping**.

## Tương thích với nén ngữ cảnh

Nghiên cứu về [[LCLM (Latent Context Language Models)]] đã chỉ ra rằng các phương pháp [[Nén KV Cache]] truyền thống thường khó tích hợp với các engine suy luận hiện đại như vLLM và [[SGLang]]. Điều này là do các phương pháp [[Nén KV Cache]] thường không thể giảm chiều dài chuỗi của [[KV Cache]] mà thay vào đó chỉ che các vị trí bị loại bỏ, làm mất đi lợi ích về bộ nhớ và thông lượng của các engine PagedAttention.

Ngược lại, các phương pháp [[Nén soft-token]] như [[LCLM (Latent Context Language Models)]] hoàn toàn tương thích với vLLM, cho phép triển khai hiệu quả các mô hình ngôn ngữ lớn với ngữ cảnh dài.

## Liên quan
- [[PagedAttention]] — [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] nền (cơ chế khối, copy-on-write, số đo throughput)
- [[Embedding Cache]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Long-Context Language Model Inference]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[Nén mô hình ngôn ngữ lớn]]