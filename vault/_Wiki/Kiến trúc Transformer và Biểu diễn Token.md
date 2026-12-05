---
type: concept
source_count: 2
sources:
- Transformer_deep_learning
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
status: draft
tags:
- type/concept
updated: '2026-12-06'
summary: Tổng quan về kiến trúc Transformer, cơ chế Attention và phương pháp chuyển
  đổi văn bản thành vector thông qua embedding và mã hóa vị trí.
aliases:
- Token Representation
- Cơ chế Self-Attention
---

# Kiến trúc Transformer và Biểu diễn Token

Tổng quan về [[Transformer (deep learning)]] dựa trên cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]] và phương pháp chuyển đổi văn bản thành vector thông qua embedding và mã hóa vị trí. [[Kiến trúc và Lịch sử Tiến hóa Transformer]] tập trung vào các cơ chế toán học để xử lý và trích xuất đặc trưng từ các chuỗi dữ liệu thông qua cơ chế self-attention.

## Cơ chế Hoạt động và Biểu diễn Văn bản
[[Transformer (deep learning)]] thuộc về một họ [[Kiến trúc và Lịch sử Tiến hóa Transformer]] (hoặc Kiến trúc và Tối ưu hóa Mô hình Hỗn hợp Chuyên gia (MoE)) được xây dựng cốt lõi dựa trên cơ chế chú ý đa đầu (multi-head attention mechanism). Trong các mô hình này, văn bản đầu vào không được xử lý trực tiếp mà trước hết trải qua quá trình [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]], nơi văn bản được chuyển đổi thành các biểu diễn số học gọi là token.

Mỗi token riêng lẻ tiếp tục được chuyển hóa thành một vector thông qua phép tra cứu từ bảng nhúng từ (word embedding table). Do bản chất của cơ chế attention là bất biến thứ tự, hệ thống cần tích hợp thông tin vị trí. Cụ thể, các biến thể trong [[Transformer (deep learning)]] tiến hành tiêm thông tin vị trí thông qua các phương pháp mã hóa vị trí cố định (positional encodings) hoặc nhúng vị trí học được (learned positional [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]), đảm bảo thứ tự của token có thể ảnh hưởng trực tiếp đến đầu ra của mạng [[Transformer (deep learning)]].

## Cơ chế Self-Attention và Tính toán Trọng số
Trong các mô hình [[Large Language Model]], đầu ra của module self-attention là thành phần cốt lõi để xác định mối quan hệ tương quan giữa các phần tử trong chuỗi. Quá trình này được thực hiện thông qua việc tính toán các ma trận Query ($\boldsymbol{Q}$), Key ($\boldsymbol{K}$) và Value ($\boldsymbol{V}$). Công thức tổng quát cho [[Attention Mechanism]] được xác định như sau:

\[
\rm{Attention}(\boldsymbol{Q},\boldsymbol{K},\boldsymbol{V})=softmax\left(\frac{\boldsymbol{QK}^{T}}{\sqrt{d_{k}}}\right)\boldsymbol{V}
\]

Trong đó, $d_k$ đại diện cho chiều của vector key, đóng vai trò là hệ số chuẩn hóa để tránh việc các giá trị của hàm softmax trở nên quá lớn, gây khó khăn cho việc tính toán gradient trong [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]].

## Cấu trúc Lớp Transformer và Luồng Dữ liệu
Một lớp Transformer tiêu chuẩn được cấu thành từ các khối Multi-Head Self-Attention (MSA) và [[Multi-Layer Perceptron]] (MLP), kết hợp với các kỹ thuật Layer Normalization (LN) và kết nối tắt (residual connections). Quá trình biến đổi dữ liệu qua một lớp Transformer được mô tả chi tiết bởi hệ phương trình sau:

\[
\boldsymbol{{x}^{\prime}}=\rm{MSA}(LN(\boldsymbol{X}))+\boldsymbol{X}
\]
\[
\boldsymbol{x}=\rm{MLP}(LN(\boldsymbol{{x}^{\prime}}))+\boldsymbol{{x}^{\prime}}
\]

Trong các phép toán này, $\boldsymbol{x}\in\mathbb{R}^{n\times d}$ đại diện cho ma trận biểu diễn token, với $n$ là độ dài chuỗi đầu vào và $d$ là số chiều đặc trưng của mỗi token. Cấu trúc này cho phép mô hình duy trì thông tin từ các lớp trước đó thông qua phép cộng $\boldsymbol{X}$ và $\boldsymbol{x}'$, đồng thời tối ưu hóa khả năng biểu diễn không gian vector.

## So sánh các thành phần trong khối Transformer
Dưới đây là bảng tóm tắt các bước tính toán chính trong kiến trúc Transformer để tạo ra biểu diễn token cuối cùng:

| Thành phần | Công thức / Phương trình | Vai trò kỹ thuật |
| :--- | :--- | :--- |
| **Self-Attention** | $\rm{Attention}(\boldsymbol{Q},\boldsymbol{K},\boldsymbol{V})=softmax(\frac{\boldsymbol{QK}^{T}}{\sqrt{d_{k}}})\boldsymbol{V}$ | Tính toán trọng số chú ý giữa các token trong chuỗi. |
| **Khối MSA** | $\boldsymbol{{x}^{\prime}}=\rm{MSA}(LN(\boldsymbol{X}))+\boldsymbol{X}$ | Kết hợp thông tin đa đầu (Multi-head) và chuẩn hóa lớp. |
| **Khối MLP** | $\boldsymbol{x}=\rm{MLP}(LN(\boldsymbol{{x}^{\prime}}))+\boldsymbol{{x}^{\prime}}$ | Áp dụng mạng thần kinh phi tuyến để tinh chỉnh biểu diễn. |
| **Không gian Vector** | $\boldsymbol{x}\in\mathbb{R}^{n\times d}$ | Định nghĩa kích thước của ma trận đặc trưng đầu ra. |

Kiến trúc này không chỉ là nền tảng cho các mô hình ngôn ngữ mà còn được ứng dụng hiệu quả trong các tác vụ [[Thị giác Máy tính|thị giác máy tính]] như [[GazeTR]], giúp cải thiện độ chính xác trong việc ước lượng hướng nhìn thông qua việc học các mối quan hệ không gian phức tạp.

## Liên kết và Tham chiếu SOTA
- [[Transformer (deep learning)]]
- [[Transformer (deep learning)]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]

## Liên quan
- [[Attention Mechanism]]
- [[Attention Is All You Need]]
- [[Encoder-decoder compressor]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]