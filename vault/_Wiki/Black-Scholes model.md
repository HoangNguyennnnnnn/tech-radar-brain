---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Mô hình toán học năm 1973 dùng để định giá quyền chọn kiểu châu Âu, một công thức quan trọng trong tài chính định lượng."
aliases: ["Black-Scholes-Merton model"]
---

# Black-Scholes model

Black-Scholes model (còn gọi là Black-Scholes-Merton model) là một mô hình toán học để định giá quyền chọn kiểu châu Âu, được phát triển bởi Fischer Black, Myron Scholes và Robert Merton vào năm 1973. Đây là một trong những công thức quan trọng nhất trong tài chính định lượng.

**Đặc điểm chính:**
*   **Định giá quyền chọn:** Mô hình cung cấp một công thức để tính toán giá lý thuyết của quyền chọn mua (call option) và quyền chọn bán (put option) kiểu châu Âu.
*   **Các yếu tố đầu vào:** Công thức Black-Scholes yêu cầu năm yếu tố đầu vào: giá cổ phiếu hiện tại, giá thực hiện (strike price) của quyền chọn, thời gian đáo hạn, lãi suất phi rủi ro, và biến động (volatility) của cổ phiếu cơ sở.
*   **Biến động là đầu vào không thể quan sát:** Một điểm mấu chốt được Black và Scholes chỉ ra là biến động là đầu vào duy nhất không thể quan sát trực tiếp trong công thức định giá quyền chọn. Điều này làm cho việc dự đoán biến động trở nên cực kỳ quan trọng và có giá trị kinh tế trực tiếp ("directly monetizable").

**Liên quan đến [[Streaming Knowledge Compilation]]:**
Trong bối cảnh [[Streaming Knowledge Compilation]] và [[Online WiCER]], Black-Scholes model được đề cập để nhấn mạnh vai trò nền tảng của biến động trong tài chính định lượng.
*   **Động lực cho [[Materiality Signal (ϕt)]]:** Việc biến động là yếu tố không thể quan sát và có giá trị kinh tế trực tiếp đã tạo động lực mạnh mẽ cho việc phát triển các phương pháp dự đoán biến động chính xác. Điều này củng cố lý do tại sao [[Abnormal Stock Volatility]] được chọn làm [[Materiality Signal (ϕt)]] trong ứng dụng tài chính của [[Online WiCER]].
*   **Kết nối với [[Realized Volatility]]:** Nhu cầu dự đoán biến động chính xác đã thúc đẩy sự phát triển của các khung ước tính như [[Realized Volatility]], mà [[Online WiCER]] sử dụng làm cơ sở cho tín hiệu biến động bất thường của mình.

Black-Scholes model là một minh chứng lịch sử về tầm quan trọng của biến động trong tài chính, cung cấp cơ sở lý luận cho việc tập trung vào biến động như một tín hiệu quan trọng để quản lý tri thức trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] động.