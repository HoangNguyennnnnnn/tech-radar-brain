---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
summary: Quy trình huấn luyện nhánh Indexer không khả vi bằng KL Loss, Gradient Detach,
  và Warmup.
aliases: []
---

# Huấn luyện Indexer trong Sparse Attention

Trong các cơ chế Sparse [[Attention Mechanism|Attention]] (như [[MiniMax Sparse Attention]]), việc chọn Top-$k$ khối quan trọng nhất (Top-k selection) là một phép toán không khả vi (non-differentiable). Điều này dẫn đến việc không thể dùng Backpropagation thông thường từ hàm loss ngôn ngữ (Language-modeling loss) để huấn luyện các trọng số của nhánh Indexer.

Để giải quyết vấn đề này, MiniMax AI thiết kế một quy trình huấn luyện chuyên biệt với 4 cơ chế ổn định:

## 1. Mất mát căn chỉnh KL (KL Alignment Loss)
Thay vì huấn luyện gián tiếp, nhánh Indexer được huấn luyện trực tiếp để **bắt chước** phân phối xác suất attention của nhánh chính ([[MSA Main Branch|Main Branch]]). 
Hàm KL Divergence ($\mathcal{L}_{\rm KL}$) được dùng để ép phân phối của Index Branch ($P^{\rm idx}$) khớp với phân phối trung bình của Main Branch ($P$) trên các token được chọn.

$$\mathcal{L}_{\rm KL}=\frac{1}{NH_{kv}}\sum_{i=1}^{N}\sum_{r=1}^{H_{kv}}D_{\mathrm{KL}}\bigl(\mathrm{stopgrad}(P^{(r)}_{i,\cdot})\,\|\,P^{{\rm idx},(r)}_{i,\cdot}\bigr)$$

## 2. Tách Gradient (Gradient Detach)
Để đảm bảo hàm $\mathcal{L}_{\rm KL}$ không làm hỏng trọng số của backbone (mạng chính), người ta áp dụng `stop-gradient` lên toàn bộ đầu vào của nhánh Indexer:
$${\bm{Q}}^{\rm idx} = \mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{q}, \qquad {\bm{K}}^{\rm idx} = \mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{k}$$
Nhờ đó, gradient từ $\mathcal{L}_{\rm KL}$ chỉ cập nhật duy nhất 2 ma trận ${\bm{W}}^{\rm idx}_{q}$ và ${\bm{W}}^{\rm idx}_{k}$, tạo ra một tín hiệu học tập cực kỳ sạch sẽ.

## 3. Khởi động Indexer (Indexer Warmup)
Để tránh việc mô hình chọn các khối ngẫu nhiên ở giai đoạn đầu, quá trình huấn luyện áp dụng lịch trình 2 giai đoạn:
- **Warmup:** Mô hình chạy Full-Attention ở cả 2 nhánh và huấn luyện Indexer qua hàm $\mathcal{L}_{\rm KL}$.
- **Sparse Training:** Sau khi Indexer đã "hiểu" cách chọn khối, mô hình chuyển sang chạy Sparse Attention, $\mathcal{L}_{\rm KL}$ lúc này chỉ tính trên Top-$k$ vị trí được chọn. 

## 4. Bắt buộc chọn khối cục bộ (Forced Local Block)
Trong mọi trường hợp, khối cục bộ (chứa token hiện tại đang xử lý) luôn được mặc định ưu tiên chọn vào danh sách Top-$k$. [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|Thuật toán]] chỉ cho phép Indexer tự do chọn $k-1$ khối còn lại. Cơ chế này chống lại các trạng thái thoái hóa (degenerate) khi mô hình bỏ qua chính các từ liền kề ngay sát nó.

[2026-09-21 arxiv 260613392 MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392)

## Liên quan
- [[Attention Sink in MSA]]
- [[MSA Benchmark Performance]]
- [[Indexer Warmup]]
- [[Sparse KL Alignment Loss]]
- [[MSA Index Branch]]
- [[KV-outer Sparse Attention]]