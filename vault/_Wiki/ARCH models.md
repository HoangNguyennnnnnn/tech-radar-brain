---
source_count: 3
sources:
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|A-MEM (arXiv 2502.12110)]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|2026-06-21 250212110 A-MEM
  Agentic Memory for LLM A]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Lớp mô hình thống kê dùng để dự báo biến động của chuỗi thời gian tài chính bằng cách cho phép phương sai thay đổi theo thời gian."
aliases: ["Autoregressive Conditional Heteroskedasticity models"]
---

# ARCH models

**ARCH models** (Autoregressive Conditional Heteroskedasticity models) là một lớp các mô hình thống kê được giới thiệu bởi Robert Engle vào năm 1982. Chúng được sử dụng để mô hình hóa và dự báo biến động (volatility) của chuỗi thời gian tài chính.

## Đặc điểm chính
* **Heteroskedasticity có điều kiện:** Đặc điểm nổi bật của ARCH models là chúng cho phép phương sai của các sai số (error terms) trong một chuỗi thời gian thay đổi theo thời gian, phụ thuộc vào độ lớn của các sai số trong quá khứ. Điều này phản ánh thực tế rằng biến động thị trường thường có xu hướng cụm lại (volatility clustering) – các giai đoạn biến động cao có xu hướng theo sau các giai đoạn biến động cao, và ngược lại.
* **Tự hồi quy (Autoregressive):** Phương sai có điều kiện (conditional variance) được mô hình hóa như một hàm của các bình phương sai số trong quá khứ.

## Lịch sử và tầm quan trọng
* **Giải Nobel Kinh tế:** Robert Engle đã được trao giải Nobel Kinh tế năm 2003 cho công trình của mình về ARCH models, chứng minh rằng phương sai lợi nhuận là thay đổi theo thời gian và có thể tự dự báo.
* **Nền tảng cho [[GARCH models]]:** ARCH models là tiền thân của [[GARCH models]] (Generalized Autoregressive Conditional Heteroskedasticity models), được Bollerslev (1986) tổng quát hóa và hiện là công cụ tiêu chuẩn cho định giá phái sinh và quản lý rủi ro thị trường.

## Liên quan đến [[Streaming Knowledge Compilation]]
Trong bối cảnh [[Streaming Knowledge Compilation]] và [[Online WiCER]], sự tồn tại của ARCH models và các mô hình biến động khác củng cố vai trò nền tảng của biến động trong tài chính định lượng. Điều này thúc đẩy việc sử dụng [[Abnormal Stock Volatility]] (dựa trên [[Realized Volatility]]) làm [[Materiality Signal (ϕt)]] để xác định các sự kiện tin tức quan trọng. Các mô hình này chứng minh rằng biến động không phải là ngẫu nhiên mà có thể được mô hình hóa và dự đoán, làm cho nó trở thành một tín hiệu có giá trị cho việc quản lý tri thức.