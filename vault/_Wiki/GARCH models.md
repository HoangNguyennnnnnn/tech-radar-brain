---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Các mô hình thống kê dùng để mô hình hóa và dự báo biến động (volatility) của chuỗi thời gian tài chính."
aliases: ["Generalized Autoregressive Conditional Heteroskedasticity models"]
---

# GARCH models

GARCH models (Generalized Autoregressive Conditional Heteroskedasticity models) là một sự tổng quát hóa của [[ARCH models]] (Autoregressive Conditional Heteroskedasticity models), được Tim Bollerslev giới thiệu vào năm 1986. Chúng là các mô hình thống kê được sử dụng rộng rãi để mô hình hóa và dự báo biến động (volatility) của chuỗi thời gian tài chính.

**Đặc điểm chính:**
*   **Tổng quát hóa của ARCH:** GARCH models mở rộng [[ARCH models]] bằng cách cho phép phương sai có điều kiện (conditional variance) không chỉ phụ thuộc vào các bình phương sai số trong quá khứ mà còn phụ thuộc vào các giá trị phương sai có điều kiện trong quá khứ. Điều này cho phép mô hình nắm bắt tốt hơn sự bền vững của biến động với ít tham số hơn so với ARCH khi có độ trễ dài.
*   **Cụm biến động (Volatility Clustering):** Giống như ARCH, GARCH hiệu quả trong việc mô hình hóa hiện tượng cụm biến động, nơi các giai đoạn biến động cao có xu hướng theo sau các giai đoạn biến động cao, và ngược lại.

**Tầm quan trọng:**
*   **Tiêu chuẩn ngành:** GARCH models đã trở thành công cụ tiêu chuẩn trong tài chính định lượng cho định giá phái sinh (derivatives pricing) và quản lý rủi ro thị trường (market-risk management).
*   **Nền tảng lý thuyết:** Cùng với [[ARCH models]], GARCH đã thiết lập rằng phương sai lợi nhuận là thay đổi theo thời gian và có thể dự báo, một khám phá đã mang lại giải Nobel Kinh tế cho Robert Engle.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
Trong bối cảnh [[Streaming Knowledge Compilation]] và [[Online WiCER]], sự phát triển của GARCH models và các mô hình biến động khác nhấn mạnh vai trò trung tâm của biến động trong tài chính. Điều này cung cấp cơ sở lý luận mạnh mẽ cho việc sử dụng [[Abnormal Stock Volatility]] (dựa trên [[Realized Volatility]]) làm [[Materiality Signal (ϕt)]] để xác định các sự kiện tin tức quan trọng. Khả năng dự đoán biến động của các mô hình này cho thấy rằng biến động là một tín hiệu có thể khai thác được để quản lý tri thức chủ động trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]].

## Liên quan
- [[HAR model]]