---
aliases:
- Transformer
source_count: 3
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
- 00_Inbox\2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn.md
- 00_Inbox\Transformer_deep_learning.md
status: review
summary: Họ kiến trúc mạng nơ-ron dựa trên multi-head attention — nền của LLM hiện
  đại.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

**Transformer** là họ kiến trúc mạng nơ-ron dựa trên cơ chế **self-attention**, được giới thiệu lần đầu vào năm 2017 bởi Vaswani et al. trong bài báo "Attention Is All You Need". 

Trong kiến trúc này, văn bản được chuyển đổi thành các **token**, sau đó mỗi token được biểu diễn dưới dạng một **vector** thông qua bảng tra cứu word embedding. Tại mỗi lớp, từng token được đặt vào ngữ cảnh với các token khác trong context window thông qua cơ chế attention song song — giúp khuếch đại các token quan trọng và giảm thiểu các token ít quan trọng. Vì self-attention có tính chất bất biến với hoán vị, transformer chèn thêm **thông tin vị trí** (positional encoding) để đảm bảo thứ tự của các token có ý nghĩa.

## Vai trò trong dự án
Là kiến trúc nền tảng của [[Large Language Model]] (dùng cho ingest/ask) **và** của các model embedding — sinh vector phục vụ cho [[Semantic Search]] + [[Cosine similarity]] (auto-link, search, dream).

## Kiến trúc và Biến thể
Kiến trúc nguyên bản bao gồm một encoder-decoder với cơ chế self-attention. Các biến thể hiện đại bao gồm:
*   **GPT (decoder-only):** Đang chiếm ưu thế vượt trội nhờ các lý do:
    1. Huấn luyện chỉ cần dự đoán token tiếp theo (predict next token) → không cần gán nhãn (label), có thể tận dụng toàn bộ internet làm dữ liệu huấn luyện.
    2. Mục tiêu huấn luyện (objective) mang tính phổ quát: mọi tác vụ đều có thể quy về dạng viết tiếp văn bản (continuation).
    3. Kiến trúc encoder-decoder bổ sung thêm vùng giao tiếp cross-attention → tăng diện tích bề mặt lỗi, dẫn đến nhiều khả năng thất bại hơn trong quá trình huấn luyện.
*   **BERT (encoder-only)**
*   **T5 (encoder-decoder)**

### Feed-Forward Network (FFN) trong Transformer
Mạng truyền thẳng Feed-Forward Network chiếm khoảng ~2/3 tổng số tham số (params) của mô hình. FFN có thể hoạt động như các bộ nhớ key-value (ví dụ: lưu trữ các sự thật như 'Paris is the capital of France') để lưu trữ kiến thức của mô hình.

### Các kỹ thuật tối ưu hóa hiệu năng
Để giải quyết các giới hạn vật lý và tăng tốc độ tính toán, các mô hình Transformer hiện đại áp dụng các cải tiến:
*   [[Grouped-Query Attention]] (GQA): Tối ưu hóa dung lượng bộ nhớ.
*   [[FlashAttention]]: Tối ưu hóa tốc độ tính toán trên phần cứng.
*   [[Mixture of Experts]] (MoE): Tối ưu hóa hiệu quả sử dụng tham số.

## Ứng dụng
Ứng dụng rộng rãi trong xử lý ngôn ngữ tự nhiên (NLP), [[Thị giác Máy tính|computer vision]] (ViT), và học đa phương thức [[Multimodal AI|multimodal]] learning.

## Liên quan
- [[Context Bottleneck]]
- [[Non-neural network AI]]
- [[Multimodal AI]]
- [[Encoder-decoder compressor]]
- [[Non-neural network artificial intelligence]]
- [[Machine Learning]]
- [[Blockchain]]
- [[Large Language Model]]
- [[Semantic Search]] · [[Cosine similarity]]

## Nguồn
- Wikipedia: Transformer (deep learning)
- Sidwyn Koh (Path to Staff, 06/2026)