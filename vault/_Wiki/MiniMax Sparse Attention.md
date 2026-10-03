---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- MSA
summary: Cơ chế blockwise sparse attention xây trên GQA, dùng Index Branch chọn Top-k
  block, giảm 28.4x FLOPs cho context 1M.
---

# MiniMax Sparse Attention (MSA)

**MiniMax Sparse [[Attention Mechanism|Attention]] (MSA)** là một cơ chế attention thưa (sparse attention) dạng khối (blockwise) được xây dựng dựa trên [[Grouped-Query Attention]] (GQA), thiết kế cho các mô hình ngôn ngữ cực lớn với ngữ cảnh siêu dài (ví dụ: 1 triệu token). MSA được giới thiệu bởi MiniMax AI (2026) nhằm giải quyết chi phí bậc hai (quadratic cost) của softmax attention truyền thống, đồng thời giữ nguyên khả năng của mô hình ở cả tác vụ văn bản và đa phương thức.

## Kiến trúc 2 nhánh (Two-Stage Process)

MSA chia quá trình attention thành 2 nhánh:
1. **Index Branch (Nhánh chỉ mục):** Nhẹ, làm nhiệm vụ chấm điểm (score) các khối key-value và chọn ra một tập con $k$ khối (Top-k subset) cho mỗi nhóm GQA.
2. **Main Branch (Nhánh chính):** Thực hiện tính toán exact block-sparse attention (chỉ tính softmax attention trên các khối đã được nhánh Index chọn).

### 1. Index Branch
Để tối ưu, nhánh này dùng mức độ hạt (granularity) là **Khối (Block)** thay vì Token. 
Mỗi nhóm GQA (gồm $G$ query heads dùng chung 1 key-value head) sẽ có thêm một index query head, và toàn bộ mô hình dùng chung một index key head duy nhất:
$${\bm{Q}}^{\rm idx}={\bm{X}}{\bm{W}}_{q}^{\rm idx} \in \mathbb{R}^{N\times H_{kv}\times d_{\rm idx}}, \qquad {\bm{K}}^{\rm idx}={\bm{X}}{\bm{W}}_{k}^{\rm idx} \in \mathbb{R}^{N\times 1\times d_{\rm idx}}$$

Quá trình chọn khối diễn ra như sau:
- Tính điểm (score) từng token, sau đó dùng hàm Max-Pooling để lấy điểm cao nhất làm điểm đại diện cho cả khối (Block $b$):
$$M^{\rm idx,(r)}_{i,b} = \max_{j\in{\mathcal{B}}_{b}, j\leq i} {\bm{S}}^{\rm idx,(r)}_{i,j}$$
- Dùng hàm `TopK` để chọn ra $k$ khối có điểm cao nhất. Khối cục bộ (chứa token hiện tại) **luôn luôn được chọn** (Local Block).

### 2. Main Branch
Nhánh chính chỉ thực hiện attention trên giới hạn các khối được chọn ($k$ khối).
$${\bm{O}}_{i}^{(h)} = \mathrm{softmax}\Biggl(\frac{{\bm{Q}}_{i}^{(h)}\,\bigl({\bm{K}}^{(r)}\!\bigl[{\mathcal{I}}_{i}^{(r)}\bigr]\bigr)^{\top}}{\sqrt{d_{h}}}\Biggr){\bm{V}}^{(r)}\!\bigl[{\mathcal{I}}_{i}^{(r)}\bigr]$$
Vì số lượng token tối đa tham gia tính toán bị giới hạn ở mức $k \times B_k$ (với $B_k$ là kích thước block), độ phức tạp cho mỗi query được giảm từ $O(N)$ xuống còn $O(kB_k)$ - một hằng số cố định khi chuỗi dài ra.

## Phân tích Độ phức tạp (Complexity)
GQA truyền thống tốn FLOPs tỉ lệ thuận với bình phương độ dài chuỗi $N^2$. Trong khi đó, MSA có công thức FLOPs:
$$F_{\textsc{MSA}{}}(N) = \underbrace{H_{kv}d_{\rm idx}N^{2}}_{\text{Index Branch}} + \underbrace{4H_{q}d_{h}NkB_{k}}_{\text{Main Branch}}$$
Khi $kB_k \ll N$, sự chênh lệch FLOPs ngày càng lớn. Với ngữ cảnh 1 triệu token (cấu hình $B_k=128, k=16$), MSA giảm FLOPs attention tới **28.4 lần**.

## Kết quả thực nghiệm
Áp dụng trên mô hình MoE 109B tham số (3T token) của MiniMax:
- **Tốc độ:** Tăng tốc $14.2\times$ ở giai đoạn Prefill và $7.6\times$ ở Decoding trên GPU H800 (1M context).
- **Chất lượng:** Hiệu năng duy trì ngang ngửa với baseline Full-Attention GQA trên hàng loạt benchmark về Toán học, Code, MMLU, và cả Đa phương thức (Vision/Video). Có khả năng ứng dụng cho cả đào tạo từ đầu (MSA-PT) hoặc tiếp tục đào tạo từ checkpoint cũ (MSA-CPT).

## Nền tảng huấn luyện và tối ưu
Để MSA hoạt động thực sự hiệu quả trên phần cứng và ổn định khi hội tụ, nó phụ thuộc vào:
- [[Huấn luyện Indexer trong Sparse Attention]] (Giải quyết bài toán gradient không khả vi của Top-K).
- [[KV-outer Sparse Attention]] (Tối ưu GPU Kernel).

[2026-09-21 arxiv 260613392 MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392)