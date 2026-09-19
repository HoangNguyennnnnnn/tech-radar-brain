---
aliases:
- iMF Hyperparameters
- Cấu hình Huấn luyện iMF
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: draft
summary: Tài liệu chi tiết về siêu tham số, tối ưu hóa và cấu trúc kỹ thuật của dòng
  mô hình improved MeanFlow (iMF).
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Cấu hình và Siêu tham số Huấn luyện iMF

Tài liệu chi tiết về siêu tham số, tối ưu hóa, và cấu trúc kỹ thuật của dòng mô hình [[improved MeanFlow (iMF)]].

## Siêu tham số và Trình tối ưu hóa

Quá trình huấn luyện [[improved MeanFlow (iMF)]] sử dụng optimizer Adam với thông số [[Adam parameters]] gồm $\beta_1 = 0.9$ và $\beta_2 = 0.95$. learning rate được cấu hình ở mức 0.0001 kèm theo learning rate warmup trong 10 epochs. weight decay và dropout đều được đặt bằng 0.0. ema decay cấu hình ở mức 0.9999. batch size sử dụng là 256 cho các thử nghiệm cắt tỉa ([[ablation models]]) hoặc 1024 cho các mô hình lớn. Quá trình đánh giá chất lượng sinh ảnh thực hiện lấy mẫu 50,000 ảnh để tính FID evaluation (FID-50K) so với tập dữ liệu gốc của ImageNet.

## Cải tiến Kiến trúc và Điều kiện hóa (Conditioning)

Việc loại bỏ adaLN-zero giúp giảm 1/3 kích thước model [[Improved MeanFlow (iMF)|iMF]]-Base model từ 133M xuống 89M tham số. Thay thế adaLN-zero bằng phương pháp in-context conditioning (sử dụng 8 token cho nhãn class và 4 token cho mỗi điều kiện khác) giúp cải thiện đáng kể chỉ số FID. Các cải tiến bổ sung bao gồm việc tích hợp SwiGLU, RMSnorm (từ nghiên cứu của Biao Zhang và Rico Sennrich về Root mean square layer normalization), và RoPE.

Hệ thống cũng hỗ trợ [[CFG interval]] (áp dụng classifier-free guidance trong khoảng thời gian $[t_{\min}, t_{\max}]$ tại thời điểm suy luận) với trường hướng dẫn cố định $v_{\text{cfg}}$ định nghĩa bởi:
\[
v_{\text{cfg}}(z_t \mid c) = \omega \cdot v(z_t \mid c) + (1 - \omega) \cdot v(z_t)
\]
với thang hướng dẫn tối đa $\omega_{\max}$ cố định ở mức 8.0. Biến thể [[auxiliary head]] khác với mạng chính ở 8 lớp cuối, giúp cải thiện độ chính xác và chất lượng sinh ảnh tổng thể.

## Liên quan
- [[Công nghệ Tạo sinh]]
- [[Thị giác Máy tính]]
- [[ImageNet và Các Tài liệu Tham khảo Liên quan]]
- [[MeanFlow]]
- [[Tham số và Kỹ thuật Tối ưu hóa trong iMF]]
- [[Flow Matching và Các Biến Thể Tạo Sinh]]
- [[Improved MeanFlow (iMF)]]