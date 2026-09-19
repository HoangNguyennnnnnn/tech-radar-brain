---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
summary: Thước đo biến động tài sản tài chính dựa trên dữ liệu giá tần số cao, dùng
  làm cơ sở tính toán tín hiệu Abnormal Stock Volatility.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Realized Volatility

Realized Volatility là một khái niệm nền tảng trong tài chính định lượng, được sử dụng để ước tính biến động (volatility) của một tài sản tài chính dựa trên dữ liệu giá tần số cao. Trong ngữ cảnh của [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]], nó là cơ sở để tính toán [[Abnormal Stock Volatility]] làm [[Materiality Signal (ϕt)]].

**Định nghĩa:**
Realized Volatility là một thước đo biến động "model-free" (không phụ thuộc mô hình) được tính toán từ dữ liệu giá tần số cao (ví dụ: giá mở, cao, thấp, đóng, khối lượng - OHLCV) trong một khoảng thời gian nhất định. Nó thường được tính bằng cách tổng hợp các bình phương lợi nhuận (squared returns) trong các khoảng thời gian nhỏ hơn trong ngày.

**Vai trò trong [[Abnormal Stock Volatility]]:**
*   **Cơ sở tính toán:** Trong nghiên cứu về [[Online WiCER]], Realized Volatility trong 5 ngày tới được tính toán từ dữ liệu Yahoo Finance.
*   **Chỉ số AVR ([[Materiality Signal and Volatility Metrics|Abnormal Volatility Ratio]]):** Chỉ số này kế thừa nền tảng của Realized Volatility và áp dụng chuẩn hóa theo mặt cắt ngang (cross-sectional normalization) để cô lập các sự kiện thông tin cụ thể của công ty khỏi các biến động thị trường chung.

**Bối cảnh tài chính:**
*   **Ước tính biến động:** Realized Volatility cung cấp một cách trực tiếp và hiệu quả để ước tính biến động, một yếu tố quan trọng trong định giá quyền chọn (options pricing) và quản lý rủi ro thị trường.
*   **Các mô hình liên quan:**
    *   [[ARCH models]] và [[GARCH models]]: Các mô hình này đã thiết lập rằng phương sai lợi nhuận thay đổi theo thời gian và có thể tự dự báo.
    *   [[Black-Scholes model]]: Biến động là đầu vào không thể quan sát duy nhất trong mô hình định giá quyền chọn này, làm cho việc dự đoán biến động trở nên có giá trị kinh tế trực tiếp.
    *   [[Heston model]]: Mở rộng các mô hình biến động ngẫu nhiên, nhấn mạnh thêm nhu cầu dự báo chính xác.
    *   [[HAR model]]: Đề xuất bởi Corsi (2009), nắm bắt sự bền vững đa quy mô của Realized Volatility. Các mô hình [[Machine Learning]] hiện nay thường vượt trội hơn HAR trong nhiệm vụ này.

**Ý nghĩa:**
Việc sử dụng Realized Volatility làm nền tảng cho [[Abnormal Stock Volatility]] đảm bảo rằng [[Materiality Signal (ϕt)]] trong miền tài chính được dựa trên một thước đo biến động vững chắc và được chấp nhận rộng rãi, kết nối văn học ước tính tần số cao với ứng dụng quản lý tri thức.

## Liên quan
- [[Materiality Signal and Volatility Metrics]]
- [[Regret Analysis (Online WiCER)]]
- [[Abnormal Edit Ratio (AER)]]