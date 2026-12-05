---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Sparse KL Loss", "Auxiliary KL Loss", "Hàm mất mát căn chỉnh KL thưa"]
summary: "Sparse KL Alignment Loss là hàm mất mát phụ trợ trong MiniMax Sparse Attention giúp căn chỉnh phân phối chỉ số của MSA Index Branch."
---

# Sparse KL Alignment Loss

Sparse KL Alignment Loss là hàm mất mát phụ trợ trong cơ chế [[MiniMax Sparse Attention]], giúp căn chỉnh phân phối chỉ số của [[MSA Index Branch]] với phân phối của [[MSA Main Branch]] thông qua cơ chế tách gradient và tối ưu hóa LSE.

## Nền tảng và Mục đích Căn chỉnh

Do phép chọn top-$k$ không thể lấy đạo hàm trực tiếp từ hàm mất mát language-modeling (LM loss), [[MSA Index Branch]] không thể nhận gradient trực tiếp từ nhiệm vụ dự đoán token chính. Để giải quyết vấn đề này, [[MSA Index Branch]] được huấn luyện bằng hàm **Sparse KL Alignment Loss** (tổn thất căn chỉnh KL thưa phụ trợ) kết hợp với ba cơ chế ổn định bao gồm Gradient Detach, [[Indexer Warmup]], và Local Block bắt buộc.

Hàm mất mát KL phụ trợ được thiết kế để huấn luyện nhánh Index sao cho phân phối lựa chọn của nó khớp với phân phối lựa chọn (phân phối trung bình nhóm) của [[MSA Main Branch]] trên các khối (block) đã chọn.

\[
\mathcal{L}_{\rm KL}=\frac{1}{NH_{kv}}\sum_{i=1}^{N}\sum_{r=1}^{H_{kv}}D_{\mathrm{KL}}\bigl(\mathrm{stopgrad}(P^{(r)}_{i,\cdot})\,\|\,P^{{\rm idx},(r)}_{i,\cdot}\bigr)
\]

Trong đó $N$ là tổng số token và $H_{kv}$ là số lượng head KV. Phân phối $P^{(r)}_{i,\cdot}$ đại diện cho phân phối attention từ [[MSA Main Branch]] được áp dụng hàm `stopgrad`, nhằm liên kết chỉ số với phân phối của nhánh chính.

## Cơ chế Gradient Detach và Điều hướng Gradient

Để cô lập mục tiêu phụ trợ khỏi backbone và [[MSA Main Branch]], phép `stop-gradient` được áp dụng trực tiếp vào đầu vào của [[MSA Index Branch]] thông qua biểu thức:

\[
{\bm{Q}}^{\rm idx}=\mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{q}
\]
\[
{\bm{K}}^{\rm idx}=\mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{k}
\]

Việc ngăn chặn gradient KL tại đầu vào của nhánh Index giúp mỗi lớp có một tín hiệu giám sát cục bộ, từ đó giữ ổn định độ lớn gradient và tránh suy giảm hiệu năng trên ngữ cảnh ngắn.

Khi không thực hiện ngăn chặn (unconstrained routing), gradient của hàm KL có thể lan ngược vào backbone, gây ra các đỉnh gradient (gradient spikes) bất thường và dẫn đến sự phát triển của lỗi LM (LM error growth) chỉ trong vòng vài trăm bước huấn luyện. Khi áp dụng cấu hình kết hợp giữa LM Loss và KL Loss với đầu ra tổng hợp của layer dạng:

\[
{\bm{O}}^{\prime}={\bm{W}}_{o}{\bm{O}}+{\bm{W}}^{\rm idx}_{o}{\bm{O}}_{\rm idx}
\]

kết hợp cùng hàm mất mát phụ $\mathcal{L}_{\rm KL}$, mô hình đạt được sự cân bằng tối ưu giữa hiệu năng xử lý ngữ cảnh ngắn và khả năng truy xuất ngữ cảnh dài.

## Tối ưu hóa GPU Kernel và Thu gọn LSE

Sparse KL Loss được thiết kế tối ưu về mặt tính toán nhằm giảm thiểu thời gian thực thi trên GPU:
- **Bỏ qua Forward Pass của KL Loss**: Sparse KL Loss tối ưu hóa bằng cách xuất trực tiếp các giá trị $\mathrm{LSE}_{\rm main}$ (Log-Sum-Exp của nhánh Main) và $\mathrm{LSE}_{\rm idx}$ ra bộ nhớ toàn cục (global memory) ngay trong lượt chạy chính (main forward pass). Điều này giúp bỏ qua hoàn toàn lượt forward pass riêng biệt của KL loss.
- **Thu gọn LSE (LSE Reduction)**: Trong nhánh tính toán index của Sparse KL Loss, các giá trị LSE theo từng block được lưu lại và thực hiện thu gọn (reduction) trên tập top-$k$ block đã chọn. Quá trình này tạo ra giá trị $\mathrm{LSE}_{\rm idx}$ chính xác để nạp trực tiếp vào kernel backward của hàm softmax.

## So sánh Hành vi Lan truyền Gradient của KL Loss

| Tiêu chí | Unconstrained KL Routing (Không cô lập) | Sparse KL Alignment Loss (Có Gradient Detach) |
| :--- | :--- | :--- |
| **Đường đi Gradient** | Lan truyền tự do vào backbone và [[MSA Main Branch]] | Tách rời tại đầu vào: ${\bm{Q}}^{\rm idx}=\mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{q}$, ${\bm{K}}^{\rm idx}=\mathrm{stopgrad}({\bm{X}}){\bm{W}}^{\rm idx}_{k}$ |
| **Phạm vi Tín hiệu Giám sát** | Lan truyền toàn cục (Global supervision) | Giám sát cục bộ theo từng lớp (Local block supervision) |
| **Độ ổn định Huấn luyện** | Đỉnh gradient spike, tăng lỗi LM sau vài trăm bước | Giữ ổn định độ lớn gradient, bảo toàn hiệu năng ngắn ngữ cảnh |
| **Thao tác GPU Kernel** | Tính toán forward pass KL phụ trợ riêng | Tự động xuất $\mathrm{LSE}_{\rm main}$, $\mathrm{LSE}_{\rm idx}$ ra global memory và reduction trên top-$k$ block |

## Liên quan
- [[MSA Baseline & Pre-training Models]]
- [[MSA GPU Kernels & Acceleration]]
- [[MSA Benchmark Performance]]
- [[Huấn luyện Indexer trong Sparse Attention]]