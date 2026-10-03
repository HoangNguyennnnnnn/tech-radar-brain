---
type: concept
source_count: 7
sources:
- 2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn
- 2026-06-20_gist_LLM_Wiki_2
- 2026-06-20_llm-wiki_GitHub
- 2026-07-23_260609877_OnlineWiCER-Streaming
- 2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr
- 2026-06-21_httpsrawgithubusercontentcomnashsullm_wi
status: draft
summary: Chi tiết về cấu trúc mạng chuyển tiếp (FFN), cơ chế chuyên gia hỗn hợp Mixture
  of Experts (MoE) và các kỹ thuật định tuyến chuyên gia quy mô lớn.
tags:
- type/concept
updated: '2026-10-03'
aliases: []
---

# Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)

Chi tiết về cấu trúc mạng chuyển tiếp (FFN), cơ chế chuyên gia hỗn hợp [[Mixture of Experts|MoE]], và các cơ chế định tuyến chuyên gia quy mô lớn.

Bên cạnh cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]], tầng mạng chuyển tiếp (feed-forward network) trong [[Transformer (deep learning)|transformer]] đóng vai trò mở rộng vector của mỗi token lên gấp $4$ lần chiều rộng trước khi nén thu nhỏ trở lại. Đối với transformer 512 chiều nguyên bản, các tham số feed-forward chiếm xấp xỉ $2.1$ triệu tham số cho mỗi tầng, cao gấp khoảng đôi so với lượng tham số mà tầng [[Attention Mechanism|attention]] sử dụng.

### Mô Hình Hỗn Hợp Chuyên Gia (Mixture of Experts - MoE)
Ý tưởng [[Mixture of Experts|MoE]] bắt nguồn từ Shazeer et al. vào năm 2017 và ngày nay đã trở thành tiêu chuẩn cho các siêu mô hình nguồn mở nhờ khả năng tăng số lượng tham số tổng thể nhưng vẫn giữ nguyên lượng tham số hoạt động (active parameters) trên mỗi token ở mức thấp nhằm tiết kiệm chi phí tính toán:
* **Mixtral 8x7B**: Sở hữu $8$ chuyên gia với cơ chế định tuyến top-2, tổng cộng có $47$ tỷ tham số nhưng chỉ có $13$ tỷ tham số hoạt động trên mỗi token.
* **DeepSeek-V3**: Sở hữu tới $256$ chuyên gia cộng thêm $1$ chuyên gia chung (shared expert) với cơ chế định tuyến top-8, tổng cộng đạt $671$ tỷ tham số với $37$ tỷ tham số hoạt động trên mỗi token.

Ngoài ra, các thành phần như **induction heads** trong mô hình có khả năng nhận diện các mẫu lặp dạng $A \ B \dots \ A$ trong prompt để dự đoán rằng $B$ là token tiếp theo xuất hiện.

## Liên quan
- [[Attention Is All You Need]]
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[Encoder-decoder compressor]]
- [[Tham số và Kỹ thuật Tối ưu hóa trong iMF]]
- [[Kiến trúc và Lịch sử Tiến hóa Transformer]]

 Encoder Only vs Encoder-Decoder Models

 Why do we do this? When we blow up the vector, we can analyze it across many more dimensions. Think of a detective who empties a cramped case folder out across a huge table: in the origin

## Cập nhật [2026-07-26]

**Fact đã pin:**
- **Cơ chế Masking (Masking Matrices):** Trong quá trình huấn luyện, mô hình sử dụng ma trận mặt nạ để thiết lập các kết nối bất hợp pháp thành $-\infty$ trong hàm softmax, ngăn chặn việc "nhìn trộm" các token tương lai (tính chất tự hồi quy).
- **Nguyên nhân lỗi đếm ký tự (ví dụ: "strawberry"):** Lỗi này xuất phát từ quá trình tokenization, khi các từ bị chia nhỏ thành các token con (ví dụ: "straw" và "berry") khiến mô hình không thể truy xuất chính xác cách đánh vần của từng token, buộc phải dựa vào suy luận hoặc công cụ bên ngoài.
- **Cơ chế Rotary Positional Encoding (RoPE):** Thay vì cộng trực tiếp các số vị trí vào vector (gây nhiễu ngữ nghĩa), RoPE injects thứ tự bằng cách xoay các vector trong không gian toán học dựa trên chỉ số vị trí, giúp bảo toàn độ dài (ý nghĩa) của vector.

[[Streaming Knowledge Compilation]]: Proactive
Materiality-Scored Pinning for Time-Evolving LLM
Wikis
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
information landscape evolves continuously. We formalizeStreaming Knowledge
against an offline oracle with perfect foresight. The enabling insight is amateriality
metric for compiled knowledge systems. Finance cumulative regret converges to
confound present in the finance evaluation. The predictive [[CEGAR (Counterexample-Guided Abstraction Refinement)|CEGAR]] formalization
predicted from streaming signals.
1 Introduction
Preprint.

This framework implicitly assumes astaticunderlying corpus. In practice, this assumption fails
failures. Amateriality signal ϕt(k, n)∈[