---
type: concept
source_count: 3
sources:
- Transformer_deep_learning
- 2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Thuật toán tối ưu hóa cơ chế attention bằng cách phân mảnh tính toán trên
  SRAM của GPU, giúp tăng tốc huấn luyện mà vẫn đảm bảo độ chính xác.
aliases: []
---

# FlashAttention

**FlashAttention** là một [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] tối ưu hóa cơ chế [[Attention Mechanism|attention]] cho kiến trúc [[Transformer (deep learning)]], được đề xuất bởi Tri Dao vào năm 2022.

## Cơ chế hoạt động
FlashAttention sử dụng kỹ thuật phân mảnh (tiling) để tính toán attention trực tiếp và lưu trữ các tính toán trung gian trong bộ nhớ SRAM nhanh của GPU, thay vì liên tục đọc/ghi và thực hiện các lượt truyền dữ liệu khứ hồi (round trips) tới bộ nhớ băng thông rộng HBM (High Bandwidth Memory).

## Đặc điểm nổi bật
*   **Chính xác tuyệt đối:** Kết quả tính toán của FlashAttention là chính xác (exact), không phải là một phương pháp xấp xỉ (approximate) làm suy giảm chất lượng mô hình.
*   **Tăng tốc vượt trội:** Giảm thiểu nghẽn cổ chai bộ nhớ, giúp tăng tốc độ huấn luyện và suy luận một cách đáng kể.

## Liên quan
- [[Transformer (deep learning)]]

## Nguồn
- Tri Dao (2022)
- Sidwyn Koh (Path to Staff, 06/2026)