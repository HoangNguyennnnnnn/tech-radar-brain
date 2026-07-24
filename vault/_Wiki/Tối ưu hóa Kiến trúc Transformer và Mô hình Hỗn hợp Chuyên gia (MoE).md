---
source_count: 1
sources:
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn|2026-06-23 Everything a Senior
  Engineer Needs to Kn]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)

- **Type**: Kiến trúc Mô hình Nâng cao
- **Summary**: Chi tiết về cấu trúc mạng chuyển tiếp (FFN), cơ chế chuyên gia hỗn hợp [[Mixture of Experts|MoE]], và các cơ chế định tuyến chuyên gia quy mô lớn.

Bên cạnh cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]], tầng mạng chuyển tiếp (feed-forward network) trong transformer đóng vai trò mở rộng vector của mỗi token lên gấp $4$ lần chiều rộng trước khi nén thu nhỏ trở lại. Đối với transformer 512 chiều nguyên bản, các tham số feed-forward chiếm xấp xỉ $2.1$ triệu tham số cho mỗi tầng, cao gấp khoảng đôi so với lượng tham số mà tầng attention sử dụng.

### Mô Hình Hỗn Hợp Chuyên Gia (Mixture of Experts - MoE)
Ý tưởng [[Mixture of Experts|MoE]] bắt nguồn từ Shazeer et al. vào năm 2017 và ngày nay đã trở thành tiêu chuẩn cho các siêu mô hình nguồn mở nhờ khả năng tăng số lượng tham số tổng thể nhưng vẫn giữ nguyên lượng tham số hoạt động (active parameters) trên mỗi token ở mức thấp nhằm tiết kiệm chi phí tính toán:
* **Mixtral 8x7B**: Sở hữu $8$ chuyên gia với cơ chế định tuyến top-2, tổng cộng có $47$ tỷ tham số nhưng chỉ có $13$ tỷ tham số hoạt động trên mỗi token.
* **DeepSeek-V3**: Sở hữu tới $256$ chuyên gia cộng thêm $1$ chuyên gia chung (shared expert) với cơ chế định tuyến top-8, tổng cộng đạt $671$ tỷ tham số với $37$ tỷ tham số hoạt động trên mỗi token.

Ngoài ra, các thành phần như **induction heads** trong mô hình có khả năng nhận diện các mẫu lặp dạng $A \ B \dots \ A$ trong prompt để dự đoán rằng $B$ là token tiếp theo xuất hiện.

## Liên quan
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[Encoder-decoder compressor]]
- [[Tham số và Kỹ thuật Tối ưu hóa trong iMF]]
- [[Kiến trúc và Lịch sử Tiến hóa Transformer]]