---
type: concept
source_count: 1
sources:
- 2026-07-23_260609877_OnlineWiCER-Streaming
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Tín hiệu chấm điểm tầm quan trọng của tài liệu, hỗ trợ Online WiCER ghim
  thông tin vào KV Cache của LLM một cách chủ động.
aliases:
- Materiality Signal and Volatility Metrics
- Materiality Signal
- Abnormal Volatility Ratio
---

# Materiality Signal (ϕt)

Materiality Signal (ϕt) là một khái niệm cốt lõi trong [[Streaming Knowledge Compilation]] và [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Online WiCER]]. Nó được định nghĩa là ϕt(k, n)∈[0,1], một tín hiệu chấm điểm tầm quan trọng thông tin của tài liệu n đối với thực thể k tại thời điểm t.

**Vai trò và mục đích:**
*   **Proxy cho sự liên quan của truy vấn:** Materiality Signal (ϕt) đóng vai trò là một đại diện (surrogate) cho sự liên quan của truy vấn, cho phép hệ thống dự đoán tài liệu nào có khả năng quan trọng đối với các truy vấn trong tương lai.
*   **Ghim chủ động (Proactive Pinning):** Nhờ tín hiệu này, [[Online WiCER]] có thể chủ động ghim (pin) các thông tin quan trọng vào [[KV Cache]] của [[Large Language Model|LLM]] trước khi bất kỳ truy vấn nào đến và bộc lộ một khoảng trống tri thức. Điều này khác với cách tiếp cận phản ứng của [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống, nơi các "counterexample" (ví dụ phản bác) được phát hiện thông qua các lỗi QA.
*   **Độc lập với miền:** Mặc dù bản chất cụ thể của tín hiệu ϕt là phụ thuộc vào miền ứng dụng, thuật toán [[Online WiCER]] và lý thuyết đằng sau nó hoàn toàn không phụ thuộc vào lựa chọn này.

**Ví dụ về Materiality Signal (ϕt) trong các miền khác nhau:**
1.  **Tài chính:** Trong lĩnh vực tài chính, ϕt là [[Abnormal Stock Volatility]] (biến động cổ phiếu bất thường). Tín hiệu này được dự đoán bởi một classification head của [[Llama 3.1 8B]] đã đóng băng, đạt AUROC = 0.728.
2.  **Wikipedia:** Trong bối cảnh Wikipedia, ϕt là [[Abnormal Edit Ratio (AER)]] (tỷ lệ chỉnh sửa bất thường), được định nghĩa là tốc độ chỉnh sửa được chuẩn hóa theo mặt cắt ngang (cross-sectionally normalized edit velocity).

**Ý nghĩa:**
Việc sử dụng Materiality Signal (ϕt) là một "insight" (sự thấu hiểu) quan trọng, cho phép [[Online WiCER]] chuyển đổi từ chẩn đoán phản ứng sang bảo trì tri thức chủ động, dựa trên dự đoán, giúp các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] thích ứng với các corpus thông tin thay đổi liên tục.