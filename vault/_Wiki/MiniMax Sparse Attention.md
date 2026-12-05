---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- MSA
- Sparse Blockwise Attention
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

## Liên quan
- [[MiniMax Sparse Attention — Bảng số liệu (nguồn)]]

## Cập nhật [2026-12-06]

MiniMax Sparse Attention (MSA) là một cơ chế chú ý thưa theo khối (blockwise sparse attention) dựa trên [[Grouped-Query Attention]] (GQA), sử dụng kiến trúc hai nhánh (Index Branch và Main Branch) giúp giảm $28.4\times$ chi phí tính toán chú ý trên mỗi token ở độ dài ngữ cảnh $1\mathrm{M}$ token và đạt gia tăng tốc độ đáng kể khi thực thi trên phần cứng GPU H800.

MiniMax Sparse Attention (MSA) là cơ chế chú ý thưa theo khối được xây dựng dựa trên nền tảng [[Grouped-Query Attention]] (GQA) và cơ chế chú ý [[Attention Mechanism]]. Kiến trúc này giải quyết rào cản chi phí tính toán ngữ cảnh dài bằng cách kết hợp hai nhánh xử lý chuyên biệt: một nhánh đảm nhiệm việc tìm kiếm vị trí dữ liệu liên quan và một nhánh thực thi tính toán chú ý chi tiết.

Kiến trúc cốt lõi của MSA gồm hai nhánh hoạt động phối hợp:
1. **[[MSA Index Branch|Index Branch]]**: Đóng vai trò là một indexer có nhiệm vụ dự đoán và lựa chọn các khối key (key blocks) có mức độ liên quan cao.
2. **[[MSA Main Branch|Main Branch]]**: Đảm nhận nhiệm vụ tính toán softmax attention chuẩn trên các khối key đã được lọc bởi Index Branch.

MSA kết hợp việc chia sẻ Top-$k$ độc lập theo từng nhóm GQA với lựa chọn ở cấp độ khối (block-level selection) nhằm mục tiêu truy xuất dữ liệu dạng khối đa nhóm trong khi vẫn duy trì việc đọc [[KV Cache]] liên tục. Các thiết kế cốt lõi của MSA bao gồm:
- Lựa chọn độc lập theo từng nhóm GQA.
- Độ mịn ở cấp độ khối (block-level granularity).
- Một indexer được huấn luyện bằng mục tiêu căn chỉnh KL (KL alignment objective - xem thêm [[Sparse KL Alignment Loss]]).

Trong quy trình lựa chọn khối, khối cục bộ (Local Block) chứa vị trí truy vấn $i$ luôn cố định được chọn trong ${\mathcal essays}_{i}^{(r)}$ trong cả quá trình huấn luyện và suy luận để tránh bỏ sót lân cận cận kề.

## Phân tích Độ phức tạp và Metric Đánh giá

Trong cấu hình thực nghiệm chuẩn, MSA sử dụng kích thước khối $B_{k}=128$ và số khối được chọn $k=16$, tương ứng với ngân sách được chọn $kB_{k}=2{,}048$ token cho mỗi truy vấn.

Độ phức tạp FLOPs của chú ý nhân quả ở độ dài ngữ cảnh $N$ được so sánh giữa GQA và MSA như sau:
- Mức tiêu thụ FLOPs của chú ý nhân quả trong GQA:
\[
F_{\rm GQA}(N) = 2H_{q}d_{h}N^{2}
\]
- Mức tiêu thụ FLOPs của MSA:
\[
F_{\textsc{MSA}}(N) = H_{kv}d_{\rm idx}N^{2} + 4H_{q}d_{h}NkB_{k}
\]

Để đo lường hiệu quả lựa chọn khối của Index Branch so với chú ý toàn cục của Main Branch, MSA sử dụng hai chỉ số recall:
- **Block recall**:
\[
\text{Block recall} = \frac{|\mathcal{I}^{\star}\cap\widehat{\mathcal{I}}|}{|\mathcal{I}^{\star}|}
\]
- **Score recall**:
\[
\text{Score recall} = \frac{\sum_{b\in\mathcal{I}^{\star}\cap\widehat{\mathcal{I}}}P_{b}}{\sum_{b\in\mathcal{I}^{\star}}P_{b}}
\]
trong đó $P_{b}$ là chú ý xác suất của Main Branch tổng hợp trên các token trong block $b$.

## Phân phối Chú ý và Hiện tượng Tự phát sinh Attention Sink

Mô hình chú ý thưa được học bởi indexer của MSA duy trì phân bổ xác suất cao cho đường chéo cục bộ, cột sink, đồng thời tạo ra các dải dóng khoảng cách xa mang tính riêng biệt theo từng nhóm GQA.

Đáng chú ý, Index Branch trong MSA tự phát sinh hiện tượng chú ý sink ([[Attention Sink in MSA]]) bằng cách phân bổ xác suất chọn cao cho khối token đầu tiên trên toàn bộ các layer và attention head mà không cần cưỡng ép trực tiếp.

Trong tiến trình đào tạo mô hình, entropy của phân phối attention Main giảm nhanh trong vài trăm bước đầu tiên, sau đó ổn định, điều này thúc đẩy quá trình warmup cho indexer ([[Indexer Warmup]]).

## So sánh Hiệu năng và Đánh giá Thực nghiệm

MSA được kiểm chứng trên mô hình [[Mixture of Experts]] 109B tham số (109B-parameter MoE model) được huấn luyện từ đầu với ngân sách 3T token ([[MSA Baseline & Pre-training Models]]).

Tại độ dài ngữ cảnh $1\mathrm{M}$ token, MSA đạt mức giảm $28.4\times$ FLOPs tính toán chú ý trên mỗi token so với GQA dưới cùng một cấu hình đầu chú ý, đồng thời bảo toàn hoàn toàn năng lực của mô hình GQA Full-Attention baseline ([[MSA Benchmark Performance]]).

Khi triển khai thực tế trên phần cứng GPU H800, MSA đạt tốc độ xử lý vượt trội so với GQA baseline ([[MSA GPU Kernels & Acceleration]]):
- **Tăng tốc độ Prefill**: $14.2\times$
- **Tăng tốc độ Decoding**: $7.6\times$

### So sánh giữa Lựa chọn Động và Cửa sổ Trượt (Sliding Window)

Mô hình sliding-window baseline có cùng ngân sách lựa chọn nhưng sử dụng mẫu token cố định theo vị trí, dẫn đến perplexity cao hơn MSA trong suốt quá trình huấn luyện.

| Đặc tính / Mô hình | Dynamic Sparse Selection (MSA) | Sliding-Window Baseline |
| :--- | :--- | :--- |
| **Cơ chế chọn token** | Lựa chọn động dựa trên nội dung (Content-based dynamic selection) | Mẫu token cố định theo vị trí |
| **Perplexity (PPL)** | Thấp hơn trong toàn bộ quá trình huấn luyện | Cao hơn MSA |
| **Độ tương thích tác vụ** | Phù hợp vượt trội cho các tác vụ [[AI Agent]] | Hạn chế khi xử lý ngữ cảnh dài phụ thuộc nội dung |