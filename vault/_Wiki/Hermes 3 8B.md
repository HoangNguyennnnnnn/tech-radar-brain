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
- Hermes 3 8 Billion Parameters
summary: "Biến thể 8 tỷ tham số của dòng Hermes 3 (LLM), cân bằng giữa tốc độ và chất lượng suy luận."
---

# Hermes 3 8B

**Loại:** Entity
**Tóm tắt:** Biến thể 8B tham số của dòng mô hình Hermes 3, được huấn luyện với cấu hình 48 GPU và 147 giờ GPU.

## Tổng quan

Hermes 3 8B là một thực thể (entity) thuộc hệ sinh thái các [[Large Language Model|mô hình ngôn ngữ lớn]], cụ thể là phiên bản có quy mô 8 tỷ tham số của dòng [[Hermes 3 (LLM)]]. Mô hình này được phát triển và tối ưu hóa dựa trên các nguyên tắc kỹ thuật được mô tả trong báo cáo kỹ thuật của Hermes 3, đóng vai trò quan trọng trong việc cung cấp khả năng suy luận và tương tác ngôn ngữ với hiệu suất cân bằng giữa tốc độ và chất lượng.

## Thông số kỹ thuật và Cấu hình Huấn luyện

Quá trình phát triển Hermes 3 8B tuân theo các thông số kỹ thuật cụ thể nhằm đảm bảo hiệu quả hội tụ và chất lượng đầu ra. Các chỉ số kỹ thuật chính của mô hình bao gồm:

*   **Số lượng GPU:** 48 GPU
*   **Batch size:** 48
*   **Learning rate:** $7\times 10^{-6}$
*   **Thời gian huấn luyện:** 147 GPU hours
*   **Epoch:** 4

Cấu hình này phản ánh quy trình đào tạo được chuẩn hóa, nơi việc lựa chọn epoch là 4 kết hợp với learning rate thấp ($7\times 10^{-6}$) giúp ổn định quá trình tối ưu hóa trên tập dữ liệu huấn luyện. Việc sử dụng 48 GPU với batch size tương ứng (48) cho phép xử lý song song hiệu quả, dẫn đến tổng thời gian huấn luyện là 147 GPU hours.

## Mối liên hệ và Bối cảnh

Hermes 3 8B là một phần không thể tách rời của dự án [[Hermes 3 (LLM)]], nơi nó thường được so sánh với các biến thể lớn hơn như [[Hermes 3 70B]] và [[Hermes 3 405B]] để đánh giá hiệu quả theo quy mô tham số. Quy trình huấn luyện của mô hình này liên quan mật thiết đến các kỹ thuật được mô tả trong [[Huấn luyện và Quy trình Đào tạo Hermes 3]], bao gồm việc sử dụng bộ dữ liệu [[Hermes 3 SFT Dataset]] để tinh chỉnh (fine-tuning).

Các thông số kỹ thuật của Hermes 3 8B có thể được đối chiếu với bảng số liệu tổng hợp trong [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]] để xem xét sự khác biệt về hiệu suất so với các phiên bản khác. Ngoài ra, mô hình này có thể được tích hợp vào các hệ thống agent thông qua [[Hermes Agent]] và hỗ trợ các tính năng như [[Hermes Function Calling]].

## Tham khảo

*   [[Hermes 3 (LLM)]]
*   [[Hermes 3 SFT Dataset]]
*   [[Huấn luyện và Quy trình Đào tạo Hermes 3]]
*   [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]

## Liên quan
- [[Llama 3.1 8B]]
- [[AI Hermes (Nous Research)]]