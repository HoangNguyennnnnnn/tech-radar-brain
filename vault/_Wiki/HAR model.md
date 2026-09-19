---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Mô hình biến động ngẫu nhiên mở rộng từ Black-Scholes, cho phép biến động thay đổi theo thời gian để nắm bắt đặc điểm thực tế của thị trường tài chính."
aliases: []
---

# HAR model

Heston model là một mô hình biến động ngẫu nhiên (stochastic volatility model) được Steven Heston giới thiệu vào năm 1993. Nó là một sự mở rộng của các mô hình định giá quyền chọn truyền thống như [[Black-Scholes model]] bằng cách cho phép biến động của tài sản cơ sở thay đổi theo thời gian một cách ngẫu nhiên, thay vì giả định biến động là hằng số.

**Đặc điểm chính:**
*   **Biến động ngẫu nhiên:** Không giống như [[Black-Scholes model]] giả định biến động không đổi, Heston model mô hình hóa biến động như một quá trình ngẫu nhiên riêng biệt, thường là một quá trình Ornstein-Uhlenbeck hoặc CIR (Cox-Ingersoll-Ross). Điều này cho phép mô hình nắm bắt các đặc điểm thực tế của thị trường như "volatility smile" và "skew".
*   **Đóng dạng (Closed-form) cho quyền chọn:** Mặc dù phức tạp hơn, Heston model vẫn cung cấp một giải pháp đóng dạng cho giá quyền chọn kiểu châu Âu, làm cho nó trở thành một công cụ mạnh mẽ trong thực tế.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
Trong bối cảnh [[Streaming Knowledge Compilation]] và [[Online WiCER]], Heston model được đề cập để nhấn mạnh sự phức tạp và tầm quan trọng ngày càng tăng của việc dự đoán biến động trong tài chính định lượng.
*   **Tăng cường nhu cầu dự báo chính xác:** Việc các mô hình như Heston mở rộng sang các quá trình phương sai tiềm ẩn (latent variance processes) càng làm tăng nhu cầu về các dự báo biến động chính xác. Điều này củng cố lý do tại sao [[Abnormal Stock Volatility]] được chọn làm [[Materiality Signal (ϕt)]] trong ứng dụng tài chính của [[Online WiCER]].
*   **Bối cảnh rộng hơn của biến động:** Sự phát triển từ [[Black-Scholes model]] đến Heston model cho thấy sự tiến hóa trong cách các nhà tài chính hiểu và mô hình hóa biến động, khẳng định vai trò trung tâm của nó như một chỉ báo về thông tin thị trường.

Heston model là một ví dụ về các mô hình tài chính tiên tiến hơn, phản ánh sự phức tạp của biến động và tầm quan trọng của việc nắm bắt các động lực của nó để đưa ra các quyết định tài chính và quản lý tri thức hiệu quả.

## Liên quan
- [[GARCH models]]