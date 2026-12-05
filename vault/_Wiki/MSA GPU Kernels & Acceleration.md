---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["MSA GPU Acceleration", "MSA Kernel Implementation", "GPU Acceleration in MiniMax Sparse Attention"]
summary: "Tổng quan kỹ thuật về tối ưu hóa GPU kernel và tăng tốc tính toán cho MiniMax Sparse Attention với KV-outer iteration."
---

# MSA GPU Kernels & Acceleration

Tổng quan kỹ thuật về việc tối ưu hóa GPU kernel và tăng tốc tính toán cho mô hình [[MiniMax Sparse Attention]], bao gồm chiến lược KV-outer iteration, cơ chế gom Q (Q gather), bộ lập lịch cân bằng tải động và các benchmark hiệu năng Top-k.

## Kiến trúc Kernel và Chiến lược KV-Outer Iteration

Trong các cơ chế thưa hóa của [[Attention Mechanism]], khi query và key/value có cùng độ dài chuỗi, việc lựa chọn thứ tự vòng lặp lồng nhau ảnh hưởng trực tiếp đến cường độ tính toán (compute intensity). Nếu thực hiện lặp query ở vòng ngoài, tỷ lệ giữa số phép tính và dung lượng truyền dữ liệu đạt mức $\mathrm{FLOPs}/\mathrm{IO}\approx G$. Trái lại, khi thực hiện lặp KV block ở vòng ngoài (nền tảng của [[KV-outer Sparse Attention]]), tỷ lệ này tăng đáng kể lên mức $\mathrm{FLOPs}/\mathrm{IO}\approx \frac{2}{3}B_{k}$.

Do trong thực tế $\frac{2}{3}B_{k}\gg G$, phương pháp [[MiniMax Sparse Attention]] (MSA) chọn cơ chế lặp vòng ngoài theo KV block (KV-outer iteration) kết hợp với kỹ thuật thu thập Q (Q gather) nhằm tối đa hóa cường độ tính toán trên GPU.

Kernel của [[MSA Main Branch]] thực thi dưới dạng một *persistent grid* trên các tile $(\textit{kv\_block}, \textit{kv\_head})$. Kernel sẽ thực hiện:
1. Thu thập các vị trí query tương ứng thông qua chỉ số thưa ngược (inverted sparse index) thu được từ lựa chọn TopK của [[MSA Index Branch]].
2. Tải các khối dữ liệu vào shared memory bằng cơ chế TMA (Tensor Memory Accelerator).
3. Gom $\lceil 128/G\rceil$ vị trí query cùng $G$ head query tương ứng của chúng dưới một KV head vào một toán tử score MMA (Matrix Multiply-Accumulate) có kích thước $128\times 128$.

## Cân bằng Tải Động và Bộ Lập lịch GPU

Để xử lý hiện tượng tập trung truy cập tài nguyên tại các hàng chứa [[Attention Sink in MSA]] hoặc các KV block phổ biến, bộ lập lịch (scheduler) GPU áp dụng chiến lược phân chia linh hoạt:
- Chia mỗi tile KV theo chiều query thành các chunk có kích thước tối đa khoảng $2kB_{k}$ query.
- Gán trước cho mỗi cặp (query, chunk) một slot $s\in[0,k)$ trong bộ đệm $\mathbf{O}_{\text{buf}}$, đóng gói cùng chỉ số query $i$ thành một handle 32-bit. Cơ chế này cho phép kernel ghi trực tiếp kết quả trung gian mà không cần sử dụng các thao tác atomic gây nghẽn hiệu năng.

Bên cạnh đó, kernel cân bằng tải động (dynamic load balancing) vận hành dưới dạng một persistent grid. Kernel này tự động phân chia mỗi tile thành các sub-tile theo chiều query đã thu thập dựa trên tổng số lượng query và mức độ chi tiết tối thiểu (minimum granularity) nhằm tối ưu hóa tải và giảm thiểu chi phí quản lý (overhead).

## Phân chia Kernel Forward và Tổng hợp Kết quả Split-K

Lượt forward của [[MiniMax Sparse Attention]] không thực thi trong một kernel duy nhất mà được tách thành hai kernel phân cách bởi các bộ đệm HBM trung gian:
- Bộ đệm đầu ra trung gian: $\mathbf{O}_{\text{buf}}\in\mathbb{R}^{k\times n\times H_{q}\times d}$
- Bộ đệm Log-Sum-Exp trung gian: $\mathrm{LSE}_{\text{buf}}\in\mathbb{R}^{k\times n\times H_{q}}$

Để triệt tiêu độ trễ khởi chạy giữa hai kernel này, hệ thống áp dụng tính năng *Programmatic Dependent Launch*, giúp ẩn hoàn toàn launch latency.

Ở giai đoạn cuối, combine kernel thực hiện tổng hợp các giá trị split-K từ bộ đệm HBM theo các công thức toán học sau:

1. Tìm giá trị LSE cực đại giữa các slot $s$:
\[
a = \max_{s}\mathrm{LSE}_{s}
\]

2. Tính toán giá trị $\mathrm{LSE}[i,h]$ hoàn chỉnh cho vị trí query $i$ và head $h$:
\[
\mathrm{LSE}[i,h] = a + \log\sum_{s}\exp(\mathrm{LSE}_{s}-a)
\]

3. Xác định trọng số split-K $w_{s}$:
\[
w_{s} = \exp(\mathrm{LSE}_{s}-\mathrm{LSE}[i,h])
\]

4. Xuất ma trận đầu ra $\mathbf{O}[i,h]$ cùng $\mathrm{LSE}[i,h]$ tích hợp:
\[
\mathbf{O}[i,h] = \sum_{s}w_{s}\,\mathbf{O}_{\text{buf}}[s,i,h]
\]

## Đánh giá Hiệu năng Top-k Latency Benchmark

Trong cấu hình mặc định của [[MSA Index Branch]], kernel TopK thiết lập kích thước khối $B_{k}=128$ và số lượng khối được chọn $k=16$. 

Dưới đây là bảng so sánh độ trễ Top-k (Top-k Latency Benchmark) giữa phương pháp đề xuất (Ours), PyTorch (`torch`) và `TileLang` trên các độ dài chuỗi $N$, số khối $B$, và số khối chọn $k$ khác nhau:

| Độ dài chuỗi ($N$) | Số khối ($B$) | Số khối chọn ($k$) | Ours Latency ($\mu$s) | PyTorch Latency ($\mu$s) | TileLang Latency ($\mu$s) | Gia tốc vs PyTorch | Gia tốc vs TileLang |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $128\text{K}$ | $1024$ | $16$ | $779$ | $3970$ | $2864$ | $5.1\times$ | $3.7\times$ |
| $128\text{K}$ | $2048$ | $32$ | $1991$ | $5378$ | $3630$ | $2.7\times$ | $1.8\times$ |
| $512\text{K}$ | $4096$ | $16$ | $7880$ | $33810$ | $17779$ | $4.3\times$ | $2.3\times$ |
| $512\text{K}$ | $8192$ | $32$ | $21326$ | $57659$ | $26100$ | $2.7\times$ | $1.2\times$ |

Các kết quả thực nghiệm khẳng định rằng việc kết hợp KV-outer iteration, thu thập Q theo khối và cân bằng tải động giúp hạ thấp độ trễ tính toán đáng kể trong các kịch bản [[LLM Serving]] và xử lý ngữ cảnh dài.

## Liên quan
- [[MiniMax Sparse Attention — Bảng số liệu (nguồn)]]
- [[MSA Baseline & Pre-training Models]]
- [[MSA Benchmark Performance]]
- [[Sparse KL Alignment Loss]]