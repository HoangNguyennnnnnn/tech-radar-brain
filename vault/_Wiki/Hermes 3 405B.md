---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Hermes-3-405B
- Hermes 3 Llama 3.1 405B
summary: "Biến thể quy mô tham số lớn nhất của dòng Hermes 3 (LLM), tối ưu cho suy luận phức tạp và vận hành AI Agent."
---

# Hermes 3 405B

**Hermes 3 405B** là một [[Large Language Model]] thuộc hệ sinh thái [[AI Hermes (Nous Research)]], đại diện cho biến thể có quy mô tham số lớn nhất trong series [[Hermes 3 (LLM)]] nhằm tối ưu hóa khả năng suy luận và vận hành như một [[AI Agent]].

Biến thể lớn nhất trong dòng mô hình [[Hermes 3 (LLM)]], được thiết kế để xử lý các tác vụ suy luận phức tạp và điều khiển hệ thống [[AI Agent]].

## Quy trình Huấn luyện và Thông số Kỹ thuật
Trong khuôn khổ [[Huấn luyện và Quy trình Đào tạo Hermes 3]], mô hình Hermes 3 405B được tinh chỉnh với các siêu tham số (hyperparameters) khắt khe để đạt được hiệu suất tối ưu. Quá trình thực thi kỹ thuật đòi hỏi hạ tầng tính toán lớn, sử dụng tổng cộng 128 GPU để hoàn tất các giai đoạn đào tạo.

Các thông số kỹ thuật cốt lõi của quá trình huấn luyện bao gồm:
- **Cấu hình lô (Batch size)**: 128.
- **Tỷ lệ học (Learning rate)**: $3.5\times 10^{-6}$.
- **Thời gian huấn luyện**: Tổng cộng 2086 GPU hours.
- **Số lượng chu kỳ (Epoch)**: Được chọn là 4.

Việc thiết lập các thông số này giúp mô hình đạt được sự ổn định cao khi thực hiện [[Hermes Function Calling]] và tích hợp vào các cấu trúc bộ nhớ như [[A-MEM (Agentic Memory)]].

## So sánh cấu hình vận hành
Dưới đây là bảng tóm tắt các thông số kỹ thuật của Hermes 3 405B, đóng vai trò là mô hình chủ lực bên cạnh các biến thể khác như [[Hermes 3 8B]] và [[Hermes 3 70B]]:

| Thông số kỹ thuật | Giá trị chi tiết |
| :--- | :--- |
| Số lượng GPU sử dụng | 128 |
| Batch size | 128 |
| Learning rate | $3.5\times 10^{-6}$ |
| Tổng thời gian huấn luyện | 2086 GPU hours |
| Epochs | 4 |

Công thức tính toán tài nguyên tổng quát cho quá trình này có thể được biểu diễn qua mối liên hệ giữa số lượng GPU và thời gian thực thi:
\[ \text{Total GPU Hours} = \text{Number of GPUs} \times \text{Training Time per GPU} \]
Trong đó, giá trị thực tế ghi nhận được cho Hermes 3 405B là 2086 GPU hours.

Sự xuất hiện của Hermes 3 405B củng cố khả năng giải quyết các bài toán [[Thuật toán — Multi-hop & Bandit|đa bước]] như trong [[2WikiMultiHopQA (Benchmark)]] và nâng cao hiệu quả cho các hệ thống [[Agentic RAG]]. Mô hình này thường được triển khai trong các môi trường yêu cầu năng lực xử lý mạnh mẽ vượt xa các phiên bản tiêu chuẩn của [[Llama 3.1 8B]].

## Liên quan
- [[OpenHermes (Dataset)]]
- [[Hermes Agent]]