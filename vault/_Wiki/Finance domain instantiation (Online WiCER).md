---
type: concept
aliases:
- Finance Domain Instantiation
source_count: 1
sources:
- 2026-07-23_260609877_OnlineWiCER-Streaming
status: draft
summary: Ứng dụng thực nghiệm của khung Online WiCER trong miền tài chính để dự báo
  biến động cổ phiếu S&P 500 từ dữ liệu tin tức.
tags:
- type/concept
updated: '2026-12-06'
---

# Finance domain instantiation (Online WiCER)

Ứng dụng thực tế của [[Online WiCER framework]] trong miền tài chính sử dụng dữ liệu tin tức Finnhub [[Financial and Wikipedia Evaluation Datasets|financial news corpus]] để dự báo sự biến động bất thường của cổ phiếu S&P 500.

## Kiến trúc Điểm số và [[FinBERT]] / [[BloombergGPT]]
Trong Finance domain instantiation, tín hiệu mức độ quan trọng $\phi_t$ đóng vai trò là mức độ biến động cổ phiếu bất thường được dự đoán bởi một đầu phân loại (classification head) gắn trên mô hình [[Llama 3.1 8B]] được đóng băng (frozen). [[Llama 3.1 8B]] sử dụng kiến trúc điểm số thống nhất với kích thước chiều ẩn $d = 4096$ trong các thí nghiệm đầu hồi quy (regression head), chạy cục bộ trên chip Apple M4 với 24GB bộ nhớ hợp nhất thông qua MLX. 

Chỉ số tỷ lệ biến động bất thường được định nghĩa chính thức qua công thức:
\[ \mathrm{AVR}(k, t) = \frac{\mathrm{RV}_{k,t}}{\mathrm{RV}_t}, \quad V(k, n) = \mathbb{I}[\mathrm{AVR}(k, t) > 2] \]
với định nghĩa [[Abnormal Stock Volatility|biến động giá cổ phiếu bất thường]] là biến động lợi nhuận thực tế trong 5 ngày vượt quá 2 lần giá trị trung bình cắt ngang hiện tại trên tất cả các cổ phiếu S&P 500.

Khung làm việc này bổ sung và mở rộng các nghiên cứu nền tảng trước đây trong Finance domain instantiation (Online [[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER]]), bao gồm [[FinBERT]] (2019) về phân tích cảm xúc tài chính, [[BloombergGPT]] (Wu et al., 2023) về LLM chuyên ngành tài chính, FinAgentBench do Choi et al. giới thiệu năm 2025 cho truy hồi tác tử trong QA tài chính, FinGPT (Yang et al., 2023), và InstructFinGPT (Zhang et al., 2023).

## Dữ liệu Huấn luyện và Kết quả Đánh giá Định lượng
Dữ liệu thử nghiệm thu thập $76,130$ bài báo tin tức tài chính từ Finnhub financial news corpus cho 39 công ty hàng đầu thuộc S&P 500 từ tháng 3 năm 2025 đến tháng 5 năm 2026. Tỷ lệ sự kiện biến động tổng thể là $7.2\%$, với mức phân hóa theo ngành cụ thể như sau:
- Ngành Tiêu dùng thiết yếu (Consumer Staples): $0.8\%$
- Ngành Năng lượng (Energy sector volatility): $0.0\%$
- Ngành Công nghệ (Technology sector volatility): $10.8\%$
- Ngành Tiêu dùng chu kỳ (Consumer Cyclical volatility): $13.4\%$

Tập dữ liệu được chia thành: tập huấn luyện chứa $45,672$ bài báo (khoảng $60\%$ cho đến tháng 12 năm 2025), tập kiểm định (validation) chứa $15,393$ bài báo (khoảng $20\%$ từ tháng 1 đến tháng 3 năm 2026), và tập kiểm tra chứa $15,020$ bài báo (sau ngày 18 tháng 3 năm 2026). 

Đầu phân loại phi trạng thái (stateless classification head) đạt độ đo AUROC là $0.728$ trên $76\mathrm{K}$ bài báo với việc chia tách thời gian nghiêm ngặt, cùng [[F1 Score|điểm F1]] là $0.212$. Các bài báo được dự đoán mang tính trọng yếu thể hiện mức độ biến động chuyển tiếp thực tế cao hơn $1.49\times$. Đầu hồi quy hối hận biên trạng thái sử dụng Ridge regression với hệ số $\alpha = 1,000$, đạt sai số bình phương trung bình kiểm định là $0.011$ và hệ số $R^2 = 0.21$. Đánh giá QA cuối cùng trên 173 cặp khớp nhau cho thấy mức hối hận tích lũy hội tụ về $-20.0$ với tốc độ $-0.12$ mỗi bước, đồng thời phản ánh hiện tượng nhiễu đánh giá LLM-as-judge đối với các dữ liệu sau huấn luyện ([[LLM-as-judge confound]]).

## Liên quan
- [[Online WiCER]]
- [[Literature References and Academic Works on WiCER]]
- [[Wikipedia Domain Instantiation and Evaluation]]