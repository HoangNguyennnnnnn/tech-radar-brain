---
type: concept
tags:
- type/concept
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Main Branch", "Sparse Attention Main Branch"]
summary: "Main Branch trong MiniMax Sparse Attention thực hiện tính toán chú ý block-sparse chính xác giúp giảm độ phức tạp xuống O(kB_k)."
---

# MSA Main Branch

Main Branch trong [[MiniMax Sparse Attention]] thực hiện tính toán chú ý block-sparse chính xác trên các khối key-value đã chọn, giúp giảm độ phức tạp tính toán chú ý trên mỗi query từ $O(N)$ xuống $O(kB_{k})$.

## Nguyên lý Hoạt động và Độ phức tạp Tính toán

Main Branch đảm nhận nhiệm vụ thực hiện phép tính chú ý block-sparse chính xác chỉ trên các khối key-value đã được chọn lọc trước đó bởi [[MSA Index Branch]].

Phép tính sparse attention trong Main Branch của MSA xử lý các cặp key-value theo từng đơn vị là các khối bao gồm $B_{k}$ token liên tiếp. Bằng cách giới hạn tính toán chú ý trong phạm vi tối đa $kB_{k}$ token visible từ các khối được lựa chọn, Main Branch giảm chi phí tính toán attention trên mỗi query từ độ phức tạp $O(N)$ xuống còn:

\[
O(kB_{k})
\]

## Chiến lược Lựa chọn Khối (Forced Selection)

Công thức huấn luyện cuối cùng của MSA không cần ép buộc chọn khối đầu tiên (forced sink — xem thêm [[Attention Sink in MSA]]) hay thiết lập một local window lớn, mà chỉ ép buộc chọn duy nhất khối incomplete self đặc biệt.

Kết quả thực nghiệm so sánh (Ablation Study) giữa hai cấu hình không ép buộc (No Forced) và có ép buộc (Forced) trên các benchmark năng lực tổng quát, khả năng lập trình, đa phương thức cũng như các chỉ số PPL và RULER được thể hiện dưới đây:

| Benchmark / Metric | No Forced | Forced |
| :--- | :--- | :--- |
| MMLU | 60.5 | 60.5 |
| MMLU-Pro | 32.5 | 33.4 |
| BBH | 58.2 | 58.2 |
| ARC Challenge | 78.1 | 77.9 |
| GSM8K | 66.0 | 66.9 |
| MGSM | 35.8 | 36.3 |
| EvalPlus | 54.0 | 53.6 |
| BigCodeBench | 35.6 | 35.7 |
| MultiPL-E MBPP P@10 | 80.1 | 79.5 |
| ChartQA | 73.5 | 73.7 |
| MMMU | 43.6 | 42.9 |
| VideoMMMU | 32.1 | 32.0 |
| TAU2 (PPL) | 1.175 | 1.175 |
| AgentCompany (PPL) | 1.268 | 1.266 |
| HLE (PPL) | 1.301 | 1.300 |
| SWE (PPL) | 1.235 | 1.233 |
| RULER-8K | 71.6 | 71.7 |
| RULER-32K | 61.5 | 65.8 |

## Phân tích Kích thước Khối Key-Value (Block Size Ablation)

Tăng kích thước khối key-value $B_{k}$ có thể cải thiện hiệu suất của kernel (liên quan đến [[MSA GPU Kernels & Acceleration]]) mà chỉ làm mất mát rất ít chất lượng mô hình khi đánh giá qua chỉ số PPL và benchmark RULER.

Bảng so sánh chi tiết giữa các kích thước khối $B_{k} \in \{32, 64, 128\}$ đối với các chỉ số PPL (TAU2, AgentCompany, HLE, SWE) và nhiệm vụ truy xuất ngữ cảnh dài (RULER-8K, RULER-32K):

| Benchmark / Metric | Block 32 | Block 64 | Block 128 |
| :--- | :--- | :--- | :--- |
| TAU2 (PPL) | 1.176 | 1.176 | 1.176 |
| AgentCompany (PPL) | 1.266 | 1.276 | 1.266 |
| HLE (PPL) | 1.299 | 1.299 | 1.300 |
| SWE (PPL) | 1.233 | 1.233 | 1.233 |
| RULER-8K | 72.5 | 72.8 | 73.8 |
| RULER-32K | 66.1 | 65.3 | 64.6 |

## Liên quan
- [[MSA Baseline & Pre-training Models]]
- [[MSA Benchmark Performance]]