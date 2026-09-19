---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Chỉ báo tầm quan trọng thông tin dựa trên tốc độ chỉnh sửa được chuẩn hóa, dùng trong thuật toán Online WiCER để cập nhật tri thức cho LLM."
aliases: []
---

# Abnormal Edit Ratio (AER)

Abnormal Edit Ratio (AER) là một dạng cụ thể của [[Materiality Signal (ϕt)]] được sử dụng trong bối cảnh Wikipedia cho khuôn khổ [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]]. Nó được định nghĩa là tốc độ chỉnh sửa được chuẩn hóa theo mặt cắt ngang (cross-sectionally normalized edit velocity).

**Vai trò trong [[Online WiCER]]:**
Trong miền Wikipedia, Abnormal Edit Ratio (AER) đóng vai trò là một chỉ báo về tầm quan trọng thông tin của các trang wiki. Tốc độ chỉnh sửa bất thường cho thấy một trang đang trải qua những thay đổi đáng kể, có thể do một sự kiện tin tức nóng hổi hoặc một phát triển quan trọng, và do đó cần được ưu tiên để cập nhật trong wiki của [[Large Language Model|LLM]].

**Cách xác định:**
*   **Tốc độ chỉnh sửa (Edit Velocity):** Đo lường tần suất và mức độ thay đổi trên một trang Wikipedia.
*   **Chuẩn hóa theo mặt cắt ngang (Cross-sectional Normalization):** Điều chỉnh tốc độ chỉnh sửa để so sánh các trang khác nhau một cách công bằng, loại bỏ các yếu tố chung có thể ảnh hưởng đến tất cả các trang. Điều này giúp cô lập các sự kiện chỉnh sửa "bất thường" thực sự đối với một thực thể cụ thể.

**Ý nghĩa:**
Việc sử dụng Abnormal Edit Ratio (AER) minh họa rằng thuật toán [[Online WiCER]] có thể tổng quát hóa sang các corpus streaming phi tài chính, công khai. Nó cho phép hệ thống chủ động xác định và tích hợp các thông tin mới, quan trọng từ Wikipedia vào [[KV Cache]] của [[Large Language Model|LLM]], duy trì tính cập nhật và chính xác của wiki.

**Kết quả đánh giá:**
Trong đánh giá QA end-to-end, regret của Wikipedia là +16.0 (+0.13/step), với dấu dương xác nhận rằng nội dung chỉnh sửa của Wikipedia thực sự là "post-training" (sau huấn luyện). Điều này cho thấy ngữ cảnh phong phú hơn từ wiki được cập nhật liên tục cải thiện điểm số (No Wiki 3.80 so với Oracle 4.74), loại bỏ sự nhiễu loạn (confound) có mặt trong đánh giá tài chính.

Abnormal Edit Ratio (AER) là một ví dụ về cách một [[Materiality Signal (ϕt)]] có thể được thiết kế riêng cho các đặc điểm độc đáo của một miền dữ liệu cụ thể để hỗ trợ [[Streaming Knowledge Compilation]].

## Liên quan
- [[Wikipedia Domain Instantiation and Evaluation]]
- [[Realized Volatility]]
- [[Abnormal Stock Volatility]]