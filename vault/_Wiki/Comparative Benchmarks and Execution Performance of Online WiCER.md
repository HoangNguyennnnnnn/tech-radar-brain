---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phân tích độ trễ, thông lượng và biến thể siêu tham số khi triển khai Online WiCER framework trên phần cứng Apple M4."
aliases: ["Execution Performance WiCER"]
---

# Comparative Benchmarks and Execution Performance of Online WiCER

Phân tích chi tiết về độ trễ, thông lượng xử lý dòng tin tức, và các biến thể siêu tham số khi triển khai [[Online WiCER framework]] trên phần cứng Apple M4.

## Các Đường dẫn Suy luận và Hiệu năng Phần cứng
Hệ thống hỗ trợ nhiều đường dẫn suy luận khác nhau chạy trên phần cứng [[Apple M4]] với 24GB bộ nhớ hợp nhất sử dụng mô hình [[Llama 3.1 8B]] lượng tử hóa 4-bit qua MLX. Dòng cấp dữ liệu Finnhub S&P 500 có trạng thái ổn định khoảng $120$ bài báo/giờ và đạt đỉnh khoảng $500$ bài báo/giờ trong mùa công bố báo cáo tài chính. 

| Đường dẫn Suy luận (Scoring Path) | Độ trễ Trung bình (ms) | Thông lượng (Bài báo / Giờ) |
| :--- | :--- | :--- |
| **Hidden State Only Path** | $94.5$ | $38,102$ |
| **Classification Head Path** | $94.8$ | $37,992$ |
| **Zero-Shot Path** | $456.9$ | $7,879$ |
| **Hybrid Path ($\alpha = 0.4$)** | $113.9$ | $31,607$ |

Bộ định tuyến lai ([[Hybrid router]]) định tuyến chỉ 4% các bài báo mơ hồ sang chế độ zero-shot, giúp hệ thống đạt độ chính xác tương đương trong khi vẫn duy trì được 83% thông lượng của đường dẫn chỉ sử dụng phần đầu (head-only throughput) ở mức $31,607$ bài báo/giờ. Đầu phân loại mang lại khả năng mở rộng thông lượng gấp $63\times$ so với lưu lượng dòng đỉnh trên phần cứng thương mại.

## Phân tích Biến thể Kiến trúc và Siêu tham số
Các thực nghiệm đánh giá ảnh hưởng của các siêu tham số và mô hình nền tảng (backbone) khác nhau cho thấy:
- **Backbone Gemma 3 4B:** Với chiều ẩn $2560$-d đạt AUROC $0.578$, điểm F1 $0.146$.
- **Backbone Gemma 3 12B:** Với chiều ẩn $3840$-d đạt AUROC $0.631$, điểm F1 $0.177$.
- **[[Llama 3.1 8B]]:** Với chiều ẩn $4096$-d đạt AUROC $0.716$ (và đầu phân loại chuyên biệt đạt AUROC $0.728$, độ thu hồi (recall) $0.583$).
- **Zero-shot scorer:** Đạt AUROC $0.541$, F1 $0.157$, độ thu hồi $55.6\%$, và độ chính xác (precision) $9.2\%$.
- **Majority-class baseline:** Đạt độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] nhất $0.928$ bằng cách dự đoán tất cả là âm (all-negative).

Ảnh hưởng của các cửa sổ biến động giá (volatility windows): cửa sổ dài mang lại AUROC $0.890$ (ở mức 10 ngày) và $0.903$ (ở mức 20 ngày), trong khi cửa sổ 5 ngày tối đa hóa điểm F1 ở mức $0.230$. Về tham số suy giảm $\lambda$ (decay parameter $\lambda$):
- Khi $\lambda = 0.00$ (không suy giảm): tỷ lệ giữ lại tài liệu trọng yếu là $30.6\%$, độ chính xác hàng đợi là $0.110$.
- Khi $\lambda = 0.10$ (mặc định): tỷ lệ giữ lại tài liệu trọng yếu là $33.3\%$, độ chính xác hàng đợi là $0.120$.

## Liên quan
- [[Scorers, Baselines, and Inference Benchmarks]]
- [[Regret Analysis (Online WiCER)]]
- [[Wiki Compression and Hardware Benchmark]]
- [[Online WiCER]]