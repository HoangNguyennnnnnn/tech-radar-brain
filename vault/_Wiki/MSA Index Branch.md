---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Index Branch", "Nhánh chỉ số MSA", "Top-k Indexer"]
summary: "MSA Index Branch là thành phần tính toán nhẹ trong MiniMax Sparse Attention giúp chọn lọc Top-k khối key mà không cần dùng hàm softmax."
---

# MSA Index Branch

MSA Index Branch là thành phần tính toán nhẹ trong kiến trúc [[MiniMax Sparse Attention]], có nhiệm vụ đánh giá toàn bộ ngữ cảnh và chọn lọc ra tập Top-$k$ khối key quan trọng cho mỗi nhóm [[Grouped-Query Attention|Grouped-Query Attention]] mà không cần dùng hàm mũ softmax hay đường tổng hợp value.

---

## Kiến trúc và Thiết kế Mô-đun Index Branch

Index Branch trong mô hình [[MiniMax Sparse Attention]] bổ sung hai ma trận chiếu ${\bm{W}}_{q}^{\rm idx}$ và ${\bm{W}}_{k}^{\rm idx}$ vào cơ chế [[Grouped-Query Attention]] tiêu chuẩn. Thiết kế này bao gồm một index query head cho mỗi nhóm GQA và một index key head duy nhất được chia sẻ chung giữa tất cả các nhóm.

Kích thước đầu ra đại diện cho query và key trong Index Branch lần lượt được xác định theo công thức:
- ${\bm{Q}}^{\rm idx}\in\mathbb{R}^{N\times H_{kv}\times d_{\rm idx}}$
- ${\bm{K}}^{\rm idx}\in\mathbb{R}^{N\times 1\times d_{\rm idx}}$

Bằng việc sử dụng đầu nhẹ này, Index Branch có thể đánh giá toàn bộ ngữ cảnh đầu vào để chọn ra tập Top-$k$ khối key phù hợp nhất cho từng nhóm GQA, đồng thời luôn bao gồm khối gần nhất (local block).

---

## Cơ chế Exp-free Selection và Công thức Tính điểm Khối

Index Branch áp dụng chiến lược **Exp-free selection**: mô-đun chỉ số tiến hành xếp hạng trực tiếp điểm số chỉ số $s$ mà bỏ qua hoàn toàn các bước tính toán trung gian $max$, $exp$, và $sum$ của thao tác softmax tiêu chuẩn. Nhờ loại bỏ các phép tính hàm mũ này, mô hình đạt được hiệu năng chọn Top-$k$ tối ưu hơn về mặt tốc độ và chi phí phần cứng.

Điểm số của từng khối $M^{\rm idx,(r)}_{i,b}$ trong Index Branch được tổng hợp từ điểm số cấp token ${\bm{S}}^{\rm idx,(r)}_{i,j}$ theo công thức:

\[
M^{\rm idx,(r)}_{i,b} = \max_{\substack{j\in{\mathcal{B}}_{b}\\ j\leq i}}{\bm{S}}^{\rm idx,(r)}_{i,j}
\]

Dựa trên điểm số khối thu được, Index Branch chọn tập chỉ số $k$ khối ${\mathcal{I}}_{i}^{(r)}$ thông qua hàm $\mathrm{TopK}$. Tập hợp này đảm bảo luôn bao gồm khối cục bộ (local block) chứa vị trí $i$.

---

## Loại bỏ Index Value Head và Kết quả Ablation

Để tối ưu hóa tối đa hiệu suất suy luận, MSA thiết kế loại bỏ hoàn toàn index value head. Điều này cho phép top-$k$ indexer khi thực thi inference chỉ cần tính toán và sử dụng giá trị cực đại theo khối của ma trận tích ${\bm{Q}}_{\rm idx}{\bm{K}}_{\rm idx}^{\top}$ mà không phải duy trì đường tổng hợp value (value aggregation path) hay thực hiện tính toán hàm mũ.

Thực nghiệm ablation study so sánh giữa biến thể giữ lại value head (**With-value**) và biến thể loại bỏ value head (**No-value**) trên 19 benchmark đa dạng cho thấy hiệu năng tương đương hoặc vượt trội của thiết kế No-value:

| Benchmark | With-value | No-value |
| :--- | :---: | :---: |
| MMLU | 66.4 | 67.3 |
| MMLU-Pro | 39.0 | 39.1 |
| BBH | 65.3 | 65.9 |
| ARC Challenge | 82.2 | 82.4 |
| GSM8K | 77.6 | 76.4 |
| MathVista | 45.2 | 43.6 |
| MGSM | 48.4 | 47.6 |
| HumanEval | 60.4 | 59.1 |
| EvalPlus | 57.7 | 58.7 |
| BigCodeBench | 46.0 | 44.0 |
| AI2D | 69.3 | 70.4 |
| ChartQA | 75.3 | 74.9 |
| MMMU | 44.9 | 43.4 |
| OCRBench v2 | 53.2 | 53.9 |
| MLVU | 42.4 | 43.9 |
| MMVU | 44.9 | 43.7 |
| PerceptionTest | 45.0 | 47.3 |
| RULER-8K | 84.1 | 83.0 |
| RULER-32K | 79.7 | 80.4 |

---

## Quy trình Huấn luyện và Lan truyền Gradient

Do thao tác lựa chọn Top-$k$ trong MSA mang tính chất không liên tục và không thể lấy đạo hàm (non-differentiable), các ma trận chiếu index ${\bm{W}}^{\rm idx}_{q}$ và ${\bm{W}}^{\rm idx}_{k}$ không thể nhận gradient trực tiếp từ mục tiêu dự đoán token tiếp theo (next-token prediction) thông thường.

Để giải quyết vấn đề này, Index Branch của MSA được huấn luyện gián tiếp thông qua hàm tổn thất căn chỉnh KL ([[Sparse KL Alignment Loss]]) so với [[MSA Main Branch]]. Quá trình huấn luyện tuân theo lịch trình [[Indexer Warmup]] hai giai đoạn và áp dụng kỹ thuật stop-gradient trên các đầu vào chỉ số (index inputs) nhằm đảm bảo sự ổn định của hệ thống.

## Liên quan
- [[MSA Baseline & Pre-training Models]]
- [[Huấn luyện Indexer trong Sparse Attention]]
- [[MSA Benchmark Performance]]