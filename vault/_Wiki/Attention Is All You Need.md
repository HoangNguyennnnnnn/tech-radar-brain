---
aliases:
- Attention Is All You Need Paper
source_count: 4
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
- '[[2026-07-24_ImprovedMeanFlow]]'
- '[[2026-07-23_220513147_Matryoshka]]'
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn]]'
status: draft
summary: Bài báo khoa học giới thiệu kiến trúc Transformer, nền tảng cốt lõi cho hầu
  hết các mô hình ngôn ngữ lớn và AI tạo sinh hiện đại.
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# Attention Is All You Need

- **Type**: Bài báo khoa học nền tảng / Kiến trúc học sâu (Deep Learning Architecture)
- **Summary**: Bài báo giới thiệu [[Transformer (deep learning)]] hoàn toàn dựa trên cơ chế tự chú ý (self-attention), loại bỏ hoàn toàn mạng nơ-ron hồi quy (RNN) và mạng tích chập (CNN), trở thành nền tảng cốt lõi cho đa số các mô hình ngôn ngữ lớn (LLM) và mô hình tạo sinh hiện đại.
- **Authors**: Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin (8 nhà nghiên cứu thuộc Google Brain / Google Research).
- **Publication**: Xuất bản tại hội nghị NeurIPS vào năm 2017.

## Các Pinned Fact Bắt buộc
- [[Transformer (deep learning)]] được giới thiệu trong bài báo "Attention Is All You Need".
- Bài báo "Attention Is All You Need" được viết bởi Vaswani et al. (tám nhà nghiên cứu của Google).
- Bài báo giới thiệu [[Transformer (deep learning)|kiến trúc transformer]] được xuất bản tại NeurIPS vào năm 2017.

## Động lực và Bối cảnh Kỹ thuật

Trước khi Transformer ra đời, các bài toán xử lý chuỗi phụ thuộc vào Recurrent Neural Networks (RNN), LSTM và GRU. Các kiến trúc hồi quy này gặp phải hai hạn chế lớn:
1. **Nút thắt tuần tự (Sequential Bottleneck)**: Việc tính toán bước $t$ bắt buộc phải chờ kết quả từ bước $t-1$. Điều này khiến quá trình huấn luyện không thể song song hóa trên phần cứng tính toán GPU/TPU, thời gian huấn luyện bị giới hạn bởi độ dài chuỗi $N$.
2. **Suy giảm tín hiệu tầm xa (Long-range Decay / Vanishing Gradient)**: Thông tin từ các token ban đầu bị mờ nhạt dần khi đi qua chuỗi liên kết hồi quy dài do phép nhân lặp đi lặp lại với ma trận trọng số.

## Công thức và Cơ chế Cốt lõi

### 1. Scaled Dot-Product Attention
Thực hiện tính toán mối tương quan giữa tất cả các cặp token đồng thời thông qua phép nhân ma trận song song:
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
trong đó:
- $Q$ (Query), $K$ (Key), $V$ (Value) được tạo ra từ việc nhân biểu diễn đầu vào với các ma trận trọng số $W_Q, W_K, W_V$.
- Phép chia cho $\sqrt{d_k}$ (căn bậc hai chiều của Key) nhằm kiểm soát phương sai của tích vô hướng không bị quá lớn, tránh đẩy hàm Softmax vào vùng gradient triệt tiêu.

### 2. Multi-Head Attention
Thay vì tính chú ý trên toàn bộ vector không gian $d_{\text{model}}$ (ví dụ 512 chiều), Transformer chia vector thành $h$ đầu chú ý (heads) nhỏ hơn (ví dụ 8 heads, mỗi head $d_k = 64$ chiều):
$$\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h) W^O$$
$$\text{head}_i = \text{Attention}(Q W_i^Q, K W_i^K, V W_i^V)$$

Mỗi head cho phép mô hình tập trung vào các khía cạnh ngữ cảnh và quan hệ cú pháp/ngữ nghĩa khác nhau trong chuỗi.

### 3. Tăng cường Kiến trúc
- **Positional Encoding**: Do không sử dụng vòng lặp hồi quy, thứ tự của chuỗi được bổ sung bằng các hàm lượng giác sóng sine/[[Cosine similarity|cosine]] có tần số khác nhau cộng trực tiếp vào embedding đầu vào.
- **Residual Connections & Normalization (Add & Norm)**: Sử dụng đường truyền tắt residual $x + \text{SubLayer}(x)$ kết hợp Layer Normalization giúp huấn luyện mạng sâu hàng trăm lớp ổn định.
- **Feed-Forward Network (FFN)**: Mỗi token đi qua mạng lan truyền tiến biến đổi qua không gian rộng gấp 4 lần ($d_{\text{ff}} = 4 \times d_{\text{model}}$) rồi nén lại, hoạt động như bộ nhớ lưu trữ tri thức thực tế.

## Ảnh hưởng và Ứng dụng Mở rộng
Mô hình Transformer nguyên bản dạng Encoder-Decoder được phát triển cho bài toán dịch máy. Các thành phần sau đó được tách ra thành các họ mô hình chính:
- **Encoder-only**: BERT (Google) phục vụ hiểu ngôn ngữ, phân loại, embedding.
- **Decoder-only**: GPT (OpenAI), LLaMA (Meta), Mistral, DeepSeek dùng cho tạo sinh ngôn ngữ tự hồi quy (Autoregressive).
- **Cải tiến trong Generative Models**: Các thành phần như RoPE, SwiGLU, RMSnorm và In-context conditioning từ Transformer đã trở thành tiêu chuẩn trong các mô hình dòng chảy như [[Improved MeanFlow (iMF)]].

## Liên kết Khái niệm
- [[Improved MeanFlow (iMF)]]
- [[Matryoshka Representation Learning (MRL)]]
- [[Coarse-to-fine representations]]

## Cập nhật [2026-07-26]

Bài báo khoa học ra đời năm 2017 bởi các tác giả Ashish Vaswani et al. từ Google Brain & Google Research, giới thiệu kiến trúc Transformer và cơ chế Attention thay thế cho mạng học sâu truyền thống.

## Thông tin chính
- **Tác giả**: Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin.
- **Hội nghị công bố**: NeurIPS 2017.
- **Đóng góp quan trọng**:
  - Đề xuất kiến trúc **Transformer**.
  - Đề xuất cơ chế **Scaled Dot-Product Attention** và **Multi-Head Attention**.
  - Chứng minh mô hình không cần đến các lớp tuần tự (RNN) hay chập (CNN) vẫn đạt kết quả SOTA trong dịch máy (Machine Translation).

## Liên quan
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Transformer (deep learning)]]
- [[Large Language Model]]
- [[Flow Map Matching và Các Phương pháp Tạo sinh Dòng chảy]]