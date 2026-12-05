---
type: concept
tags:
- type/concept
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Chi tiết các giai đoạn (SFT, DPO), siêu tham số và hạ tầng phần cứng dùng để đào tạo Hermes 3."
aliases: []
---

# Huấn luyện và Quy trình Đào tạo Hermes 3

Chi tiết các giai đoạn, siêu tham số và hạ tầng phần cứng được sử dụng để đào tạo [[Hermes 3 (LLM)]].

## Tổng quan Quy trình
Quy trình huấn luyện của [[Hermes 3 (LLM)]] được triển khai thông qua hai giai đoạn chính:
1. Giai đoạn tinh chỉnh có giám sát (SFT - Supervised Fine-Tuning).
2. Giai đoạn tối ưu hóa sở thích trực tiếp ([[Hermes 3 DPO]] - Direct Preference Optimization).

## Giai đoạn Tinh chỉnh có Giám sát (SFT)
Giai đoạn SFT sử dụng mô hình cơ sở từ Llama 3.1 Herd of Models với ba kích thước tham số khác nhau là [[Hermes 3 8B]], [[Hermes 3 70B]], và [[Hermes 3 405B]], tất cả đều hỗ trợ độ dài ngữ cảnh là $131,072$ (128K) token.

### Siêu tham số và Cấu hình Huấn luyện
Quá trình SFT được thiết lập với các thông số kỹ thuật sau:
- **Bộ tối ưu hóa**: AdamW.
- **Weight decay**: $0.01$.
- **Tốc độ học (Learning rate)**: 
    - Đối với các mô hình nhỏ: Tốc độ học đỉnh là $7\times 10^{-6}$.
    - Đối với [[Hermes 3 405B]]: Tốc độ học được giảm xuống còn $3.5\times 10^{-6}$ (bằng một nửa so với các mô hình nhỏ hơn), mang lại kết quả vượt trội.
- **Lịch trình (Schedule)**: Cosine decay với 300 bước warmup.
- **Số epoch**: 4 epoch.

### Kỹ thuật Triển khai
- **Xử lý nhãn**: Trong PyTorch, các nhãn mục tiêu cho tất cả các token thuộc phần hướng dẫn và đầu ra công cụ được đặt giá trị là $-100$.
- **Tối ưu hóa chuỗi**: Sử dụng [[FlashAttention]] 2 thông qua hàm `flash_attn_varlen_func` để thực hiện đóng gói mẫu (sample packing). Với độ dài chuỗi mục tiêu là 8192, hệ thống đạt hiệu suất đóng gói 96%.

## Hạ tầng và Tài nguyên Tính toán

### Cấu hình cho Hermes 3 8B và 70B
Hai biến thể [[Hermes 3 8B]] và [[Hermes 3 70B]] được huấn luyện trên:
- **Phần cứng**: 6 nút HGX, mỗi nút trang bị 8 GPU H100 SXM5.
- **Kết nối**: Quantum-2 InfiniBand.
- **Framework**: PyTorch FSDP.

### Cấu hình cho Hermes 3 405B
Việc huấn luyện mô hình [[Hermes 3 405B]] đòi hỏi tài nguyên lớn hơn và có những điều chỉnh đặc thù:
- **Hạ tầng**: Lượt huấn luyện cuối cùng thực hiện trên 16 nút HGX.
- **Batch size**: Đạt batch size hiệu dụng (effective batch size) là 128.
- **Vấn đề hiệu suất**: Việc sử dụng offloading tham số sang CPU dưới tiêu chuẩn FSDP đã làm giảm 45% hiệu suất huấn luyện.
- **Định hướng tối ưu**: Để tránh tình trạng batch size quá lớn do số lượng GPU cao trong các lần chạy tương lai, việc áp dụng song song hóa chiều cao hơn (ví dụ: kết hợp data parallelism và tensor parallelism) thay vì chỉ sử dụng data parallelism là cần thiết.

### Bảng so sánh cấu hình huấn luyện SFT

| Thông số | [[Hermes 3 8B]] | [[Hermes 3 70B]] | [[Hermes 3 405B]] |
| :--- | :--- | :--- | :--- |
| Số tham số | 8 tỷ | 70 tỷ | 405 tỷ |
| Độ dài ngữ cảnh | 128K | 128K | 128K |
| Learning Rate | $7\times 10^{-6}$ | $7\times 10^{-6}$ | $3.5\times 10^{-6}$ |
| Số nút HGX | 6 | 6 | 16 |
| Effective Batch Size | - | - | 128 |

## Liên quan
- [[Hermes Function Calling]]
- [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]