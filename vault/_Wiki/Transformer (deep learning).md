---
aliases: ["Transformer", "Kiến trúc Transformer", "Transformer Architecture", "Mạng Transformer"]
source_count: 4
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
- 00_Inbox\2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn.md
- 00_Inbox\Transformer_deep_learning.md
- '[[Transformer_deep_learning|Transformer deep learning]]'
status: review
summary: Họ kiến trúc mạng nơ-ron dựa trên multi-head attention — nền của LLM hiện
  đại.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-09-18'
---

**Transformer** là họ kiến trúc mạng nơ-ron dựa trên cơ chế multi-head attention (self-attention), được giới thiệu lần đầu vào năm 2017 bởi Vaswani et al. trong bài báo đột phá *"[[Attention Is All You Need]]"*. Kiến trúc này giải quyết triệt để các hạn chế của mạng Recurrent Neural Networks (RNN/LSTM/GRU) như:
1. **Sequential bottleneck:** Không thể song song hóa huấn luyện vì chuỗi độ dài $N$ đòi hỏi đúng $N$ bước tuần tự, bị ràng buộc bởi độ dài chuỗi thay vì kích thước phần cứng. Huấn luyện RNN phải lan truyền ngược (backpropagating) qua từng bước, nhân với cùng một trọng số dẫn đến triệt tiêu hoặc bùng nổ gradient (long-range decay).

Trong Transformer (deep learning), văn bản được chuyển đổi thành các **token**, sau đó mỗi token được ánh xạ thành một vector thông qua bảng tra cứu word embedding. Tại mỗi lớp, mỗi token được đặt vào ngữ cảnh với các token khác (unmasked) trong context window thông qua cơ chế self-attention song song bằng phép nhân ma trận trên mọi cặp token đồng thời — giúp khuếch đại token quan trọng và giảm token kém quan trọng, đồng thời không để thông tin bị suy giảm theo thời gian chuỗi. 

Vì self-attention có tính chất bất biến với hoán vị (permutation-invariant), transformer chèn thêm **thông tin vị trí** (thông qua *positional encodings* với sóng sine và [[Cosine similarity|cosine]] dao động nghiêm ngặt từ $-1$ đến $1$ để không lấn át ý nghĩa thực sự của từ, hoặc *learned positional [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]*) ngay sau khi chuyển đổi vector từ và trước các lớp attention, giúp thứ tự token ảnh hưởng đến đầu ra.

## Vai trò trong dự án
Là kiến trúc nền tảng của [[Large Language Model]] (dùng cho ingest/ask) **và** của các model embedding — sinh vector phục vụ cho [[Semantic Search]] + [[Cosine similarity]] (auto-link, search, dream).

## Kiến trúc và Các biến thể chính
Mô hình đi qua $N$ khối (blocks) giống hệt nhau và kết thúc bằng một **prediction head** (translator ở cuối mô hình chuyển đổi số liệu thành các raw scores gọi là **logits** cho mọi từ). Dựa trên sự phát triển của các nửa kiến trúc, ta có ba nhánh chính:

*   Encoder-only: Ví dụ BERT (Bidirectional Encoder Representations from Transformers, ra mắt 2018 bởi Google), được tích hợp vào backend Google Search năm 2019 để hiểu ngữ cảnh từ đồng thời, dùng tốt cho phân tích cảm xúc hoặc [[Named entity recognition]].
*   Encoder-Decoder: Nguyên bản Vaswani et al. 2017 dùng cho dịch máy (ví dụ dịch *"The cat sat on the mat"* sang *"猫坐在垫子上"*) hoặc tóm tắt văn bản.
*   Decoder-only: Khởi đầu với GPT-1 bởi Alec Radford, Karthik Narasimhan, Tim Salimans và Ilya Sutskever vào tháng 06/2018; GPT-2 năm 2019 với gấp $10\times$ tham số và dữ liệu giúp chạy zero-shot prompting không cần fine-tuning; GPT-3 năm 2020 scaled gấp $100\times$. Trở nên thống trị vì:
    1. Huấn luyện bằng cách dự đoán token tiếp theo (*predict next token*) không cần gán nhãn, biến toàn bộ dữ liệu internet thành tập huấn luyện.
    2. Mục tiêu huấn luyện mang tính phổ quát: mọi tác vụ (dịch, tóm tắt...) đều quy về viết tiếp văn bản (*continuation*).
    3. Tránh được phần *cross-attention* vốn làm tăng diện tích bề mặt lỗi và rủi ro huấn luyện của kiến trúc Encoder-Decoder.

## Thành phần cốt lõi và Tokenization
*   **Feed-Forward Network (FFN):** Hoạt động như bộ nhớ key-value lưu trữ kiến thức.
*   **Tokenization (Byte-Pair Encoding - BPE):** Chuyển đổi văn bản thành token thông qua phương pháp BPE (do Philip Gage phát minh năm 1994 cho nén dữ liệu, được Sennrich et al. đưa vào NLP năm 2016 cho dịch máy). Quy trình: bắt đầu từ bộ từ vựng ký tự cơ sở (với GPT-2 chạy trên raw bytes có từ vựng cơ sở chính xác $256$ ký tự) $\rightarrow$ đếm các cặp token liền kề $\rightarrow$ gộp cặp xuất hiện nhiều nhất thành token mới $\rightarrow$ lặp lại đến khi đạt kích thước từ vựng mục tiêu (thường từ $32k$ đến $200k$, ví dụ tokenizer o200k của GPT-4o đẩy lên $200k$ token để giảm chi phí ngôn ngữ không phải tiếng Anh). BPE gặp khó khăn với chính tả token (như đếm chữ 'r' trong "strawberry"), số học (cần tách chữ số thành token riêng) và bất bình đẳng chi phí đa ngôn ngữ.

## Các kỹ thuật tối ưu hóa hiệu năng
*   [[Grouped-Query Attention]] (GQA): Tối ưu hóa dung lượng bộ nhớ [[KV Cache]].
*   [[FlashAttention]]: Tối ưu hóa tốc độ tính toán trên phần cứng.
*   [[Mixture of Experts]] (MoE): Tối ưu hóa hiệu quả sử dụng tham số.

## Ứng dụng
Ứng dụng rộng rãi trong xử lý ngôn ngữ tự nhiên (NLP), [[Thị giác Máy tính|computer vision]] (Vision Transformer - ViT), và học đa phương thức [[Multimodal AI|multimodal]].

## Liên quan
- [[Tham số và Kỹ thuật Tối ưu hóa trong iMF]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]
- [[Kiến trúc và Lịch sử Tiến hóa Transformer]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]
- [[Traditional Machine Learning]]
- [[Công nghệ Tạo sinh]]
- [[Matryoshka Representation Learning]]
- [[Context Bottleneck]]
- [[Non-neural network AI]]
- [[Multimodal AI]]
- [[Encoder-decoder compressor]]
- [[Non-neural network AI]]
- [[Machine Learning]]
- [[Blockchain]]
- [[Large Language Model]]
- [[Semantic Search]] · [[Cosine similarity]]

## Nguồn
- Wikipedia: Transformer (deep learning)
- Sidwyn Koh (Path to Staff, 06/2026)

## Bổ sung định lượng từ nguồn

This generative pre-training is the first step of an AI model, where it is trained on a massive general dataset to learn general-purpose representations and patterns (think grammar, language, reasoning). 
 Alec, together with Karthik Narasimhan, Tim Salimans and Ilya Sutskever, came up with GPT-1 in June 2018, a decoder-only transformer. 
 While Google was doubling down on BERT, OpenAI doubled down on Generative Pre-Training (GPT), pushing out GPT-2 in 2019 with the same architecture but roughly 10x the parameters and data. Now, the model could start doing tasks zero-shot from prompting, without any fine-tuning. GPT-3 in 2020 scaled another 100x. 
 What happened to the fine-tuning step? By GPT-3, the model showed that it mostly didn’t need it. A big enough model was smart enough to understand most tasks from a prompt alone. More work was put into post-training, which we will cover in a future chapter. 
 Encoder Only vs Encoder-Decoder Models

Repeat step 2-3 until the vocabulary hits your target size (which is a model hyperparameter, typically around 32-200k).

There are a couple of places where BPE falters. Here’s three of them: 
 Token spelling: “How many r’s are there in strawberry?” This is hard for a model because it could have broken out “straw” and “berry” into two different tokens, say token 2516 and 426. There would be no way for the model to know the spelling of token 426.

The model handles this by generating a unique positional vector for each index and merging it with the word vector . 
 Positional Vector: A 512-length vector is generated specifically for Position 1 . We used sine and [[Cosine similarity|cosine]] waves in 2017 since they would fluctuate strictly between -1 and 1 and would not overpower the actual meaning of words.

Step 1: “sat”’s Query dot-producted with every Key, then divided by √d k . 
 We then divide by √d k . This refers to the key dimension (e.g. if the Key is [0.1, -0.5, 0.9, 0.2], the dimension is 4, and the sqrt of that is 2). 
 The reason we do this is that dot products of bigger vectors produce bigger numbers: the variance of the dot product of two random d k -dimensional vectors grows to d k , so dividing by sqrt(d k ) brings the scores back to a sane scale before they hit the softmax. 
 Then we need to convert these scores to probabilities. 
 To do this, we use the softmax function. Softmax exponentiates each score and normalizes. 
 The reason for the exponent is to eliminate negative numbers, since e raised to any power is always positive.

Now to take this even more parallel, we can split up the vector dimension into multiple smaller vectors. Each of these smaller vectors is a head. In the paper, the model’s total vector dimension was set to 512, split into 8 heads of 64 dimensions each. Each head learns to look for something different: one might track which noun a word refers to, another might track syntax.

The 512-dimensional vector is split into 8 heads of 64 dims each. The heads run in parallel, then their outputs are concatenated back into a single 512-dim vector. 
 That 64 turns out to be a very hardware-friendly number. Remember GPU warps from the first chapter? A warp is a group of 32 threads executing in lockstep, so a 64-dimensional head divides cleanly across warps. These days, AI engineers choose the head dimension - usually 64, 128 or 256 - to align with the GPU’s Tensor Cores. 
 What do thousands of heads actually learn? Anthropic’s interpretability team found induction heads - heads that spot the pattern “A B ... A” in your prompt and predict B comes next. They’re one of the clearest known mechanisms behind in-context learning, where the model picks up a pattern from your prompt and continues it.

The FFN blows each token’s vector up 4x, bends it, and squashes it back. No token-to-token communication. 
 Why do we do this? When we blow up the vector, we can analyze it across many more dimensions. Think of a detective who empties a cramped case folder out across a huge table: in the original 512 dimensions, clues are stacked on top of each other and hard to tell apart, but spread across 2048 dimensions each pattern gets its own bit of room. 
 Now, there is no token-to-token communication here. This all happens within one token. 
 That GELU (Gaussian Error Linear Unit) in the middle is the activation function. Modern models like Llama, Mistral and PaLM have since moved on to SwiGLU , a different variant. 
 Here’s the part that surprised me: this boring block is where most of the model’s parameters live. 
 For the original 512-dimension transformer, is 512x2048 and is 2048x512 - about 2.1M parameters per layer, roughly double what attention uses. 
 In modern LLMs, the feed-forward layers hold around two-thirds of all weights. There’s research suggesting they act as key-value memories - this is plausibly where “Paris is the capital of France” is stored. 
 The Final Linear Layer

tokens = ["The", "cat", "sat", "on", "the", "mat"]
d_k = 4
np.random.seed(0)
E = np.random.randn(len(tokens), d_k) # pretend [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]
Wq, Wk, Wv = (np.random.randn(d_k, d_k) for _ in range(3))
Q, K, V = E @ Wq, E @ Wk, E @ Wv

scores = Q @ K.T / np.sqrt(d_k) # QKᵀ / √dk
mask = np.triu(np.ones_like(scores), k=1) # hide the future
scores = np.where(mask == 1, -np.inf, scores)
weights = np.exp(scores) / np.exp(scores).sum(-1, keepdims=True) # softmax
output = weights @ V # weighted sum of Values

The modern fix is [[Grouped-Query Attention]] (GQA): instead of every head keeping its own Keys and Values, groups of query heads share one K/V head. Llama 2 70B runs 64 query heads against just 8 shared K/V heads; Mistral 7B does 32 against 8. You keep almost all the quality of full multi-head attention with a fraction of the cache - which is why nearly every open model since 2023 ships with it. 
 [[FlashAttention]]

The MoE router scores all 8 experts and wakes only the top 2, while the rest of the parameters are inactive. 
 When a token vector enters the MoE layer, the router multiplies the token vector by its own weight matrix to score every expert, then routes the token to the top-k highest-scoring experts. Only those experts run; their outputs are summed, weighted by the router’s scores. Not all the experts are activated at the same time - that’s the entire trick. 
 The math here: 
 So when “cat” passes through, maybe expert 3 (which has drifted towards noun-ish, animal-ish patterns during training) and expert 7 fire, while the other six sleep. You get a model with trillions of potential parameters where each token only pays for a fraction of them. 
 The idea dates back to Shazeer et al. in 2017 (yes, the same Noam Shazeer from [[Attention Is All You Need]] - and yes this guy just moved to OpenAI this week.), scaled up by Google’s Switch Transformer . Today, Mixtral 8x7B (8 experts, top-2: 47B total parameters, only 13B active per token) and DeepSeek-V3 (256 experts plus 1 shared, top-8: 671B total, 37B active) are leveraging this. 
 One catch worth knowing: routers can collapse, learning to send everything to a couple of favorite experts while the rest atrophy. The fix is a load-balancing loss during training that nudges tokens to spread out evenly.

Transformer là họ kiến trúc mạng thần kinh nhân tạo trong học sâu dựa trên cơ chế multi-head attention và mã hóa thông tin vị trí.

## Tổng quan và Nguyên lý cốt lõi
Mô hình Transformer (deep learning) thuộc họ kiến trúc mạng thần kinh nhân tạo (artificial neural network architectures) trong học sâu (deep learning). Các Transformer (deep learning) được xây dựng dựa trên cơ chế multi-head attention, đóng vai trò nền tảng cho xử lý ngôn ngữ tự nhiên hiện đại và các [[Large Language Model]].

## Biểu diễn Token và Vector Embedding
Trong mô hình Transformer (deep learning), văn bản đầu vào được chuyển đổi thành các biểu diễn dạng số gọi là token. 
Tại giai đoạn đầu, mỗi token được biến đổi thành một vector thông qua thao tác tra cứu (lookup) từ bảng nhúng từ (word embedding table).

## Cơ chế Multi-Head Attention và Quá trình Ngữ cảnh hóa
Ở từng lớp (layer) của mô hình, mỗi token được ngữ cảnh hóa (contextualized) trong phạm vi của cửa sổ ngữ cảnh (context window) cùng với các token chưa bị che (unmasked tokens) khác thông qua cơ chế parallel multi-head attention.

Cơ chế parallel multi-head attention giúp điều phối tín hiệu thông tin một cách hiệu quả:
- Cho phép tín hiệu của các key tokens được khuếch đại (amplified).
- Cho phép các token ít quan trọng hơn (less important tokens) bị giảm bớt (diminished).

## Xử lý Thứ tự Token bằng Thông tin Vị trí
Bản thân cơ chế self-attention khi đứng độc lập có tính chất hoán vị bất biến (permutation-invariant), nghĩa là không tự nhận biết được thứ tự của các yếu tố đầu vào. Do đó, các mô hình Transformer (deep learning) phải nhúng thêm thông tin vị trí (positional information).

## Cập nhật [2026-07-26]

## Các Thành phần cốt lõi
1. **Self-Attention Mechanism**: Cho phép mô hình gán trọng số chú ý giữa các từ/token trong cùng một chuỗi đầu vào cùng một lúc.
2. **Scaled Dot-Product Attention**: Công thức tính toán độ liên quan giữa Query ($Q$), Key ($K$), và Value ($V$):
   $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
3. **Multi-Head Attention**: Chia $Q, K, V$ thành nhiều không gian con (heads) để học các khía cạnh cú pháp và ngữ nghĩa khác nhau song song.
4. **Positional Encoding**: Thêm thông tin vị trí của các token vào vector embedding để giữ thứ tự chuỗi do mô hình xử lý song song toàn bộ dữ liệu.
5. **Encoder-Decoder Structure**:
   - **Encoder**: Mã hóa chuỗi đầu vào thành các biểu diễn ngữ cảnh.
   - **Decoder**: Sinh ra chuỗi đầu ra một cách tự hồi quy (autoregressively) dựa trên biểu diễn của Encoder và các token đã sinh trước đó.

## Ưu điểm và Tác động
- **Song song hóa (Parallelization)**: Tăng tốc độ huấn luyện đáng kể so với các mạng tuần tự như RNN/LSTM.
- **Nền tảng của [[Công nghệ Tạo sinh|Generative AI]]**: Đứng sau hầu hết các mô hình ngôn ngữ lớn (LLM) hiện đại như GPT, Gemini, Llama, cũng như ứng dụng trong [[Thị giác Máy tính]] (Vision Transformer - ViT).

## Liên quan
- [[Attention Is All You Need]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Large Language Model]]
- [[Embedding Cache]]
- [[Machine Learning]]

## Cập nhật [2026-09-18]

Kiến trúc Transformer là một kiến trúc mạng nơ-ron được giới thiệu vào năm 2017, đã cách mạng hóa lĩnh vực xử lý ngôn ngữ tự nhiên (NLP) và trở thành nền tảng cho hầu hết các mô hình AI tiên tiến hiện nay, bao gồm các [[Large Language Model|Mô hình ngôn ngữ lớn]] (LLM) và mô hình đa phương tiện.

- **Cơ chế Self-Attention:** Điểm đột phá của Transformer là cơ chế "self-attention" (tự chú ý), cho phép mô hình đánh giá tầm quan trọng của các phần khác nhau trong dữ liệu đầu vào khi xử lý từng phần tử, giúp nắm bắt các mối quan hệ ngữ cảnh xa.
- **Xử lý song song:** Không giống như các kiến trúc tuần tự trước đây (như RNN hay LSTM), Transformer có khả năng xử lý dữ liệu song song, giúp tăng tốc độ huấn luyện đáng kể trên các bộ dữ liệu lớn.
- **Khả năng mở rộng:** Kiến trúc này cho phép xây dựng các mô hình với hàng tỷ tham số, dẫn đến sự ra đời của các LLM mạnh mẽ như GPT-3, BERT, và các biến thể khác.
- **Ứng dụng rộng rãi:** Ban đầu được thiết kế cho NLP, Transformer đã được mở rộng thành công sang các lĩnh vực khác như [[Thị giác Máy tính|thị giác máy tính]] (Vision Transformers) và xử lý đa phương tiện.
- **Nghiên cứu và tối ưu hóa:** Các nghiên cứu liên tục tập trung vào tối ưu hóa kiến trúc Transformer, cải thiện hiệu quả tính toán, giảm chi phí và mở rộng khả năng ứng dụng của nó trong nhiều bài toán AI phức tạp.