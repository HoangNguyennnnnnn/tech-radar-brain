---
source_count: 7
sources:
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn|2026-06-23 Everything a Senior
  Engineer Needs to Kn]]'
- '[[2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn]]'
- '[[2026-06-20_gist_LLM_Wiki_2]]'
- '[[2026-06-20_llm-wiki_GitHub]]'
- '[[2026-07-26]]'
- '[[2026-06-21]]'
- '[[2026-07-24]]'
status: draft
summary: Tổng quan lịch sử phát triển từ mạng RNN, cơ chế Attention đến kiến trúc
  Transformer hiện đại và các mốc mô hình ngôn ngữ lớn quan trọng.
tags:
- type/concept
type: concept
updated: '2026-07-26'
aliases: []
---

# Kiến trúc và Lịch sử Tiến hóa Transformer

Tổng quan lịch sử phát triển từ mạng RNN, cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] đến [[Transformer (deep learning)]] hiện đại và các mốc mô hình ngôn ngữ lớn quan trọng.

Được nghiên cứu và tổng hợp qua bài viết của Sidwyn Koh vào ngày 20/06/2026, nền tảng của các mô hình ngôn ngữ lớn khởi nguồn từ các kỹ thuật mạng nơ-ron truyền thống. Vào năm 2014, Pieter Abbeel đã giảng dạy khóa học CS:188 tại Berkeley, trong đó bao gồm mạng Recurrent Neural Networks. Cũng trong năm 2014, Bahdanau et al. đã đặt nền móng cho cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] trong mạng nơ-ron. Ba năm sau, vào năm 2017, tám nhà nghiên cứu tại Google (bao gồm Vaswani et al.) đã xuất bản bài báo đột phá *"[[Attention Is All You Need]]"* ngay trước thời hạn của hội nghị NIPS.

### Các Mốc Phát Triển Mô Hình Ngôn Ngữ
Sự tiến hóa của các kiến trúc giải mã và mã hóa đã định hình [[Large Language Model|LLM]] hiện đại qua các mốc thời gian:
* **2018 (BERT)**: Google phát hành BERT, được xây dựng từ một [[Transformer (deep learning)|transformer encoder]]. Tới năm 2019, Google đã tích hợp BERT vào hệ thống xếp hạng của [[Google Search]].
* **Tháng 6/2018 (GPT-1)**: Được tạo ra bởi Alec, Karthik Narasimhan, Tim Salimans và Ilya Sutskever dưới dạng một [[Transformer (deep learning)|decoder-only transformer]].
* **2019 (GPT-2)**: Ra mắt với lượng tham số và dữ liệu lớn gấp khoảng 10 lần so với phiên bản tiền nhiệm.
* **2020 (GPT-3)**: Mở rộng quy mô kích thước mô hình thêm 100 lần nữa.

### Cơ Chế Tokenization và Biểu Diễn Dữ Liệu
Để xử lý văn bản, Tokenization đóng vai trò cốt lõi. Kỹ thuật Byte-Pair Encoding (BPE) ban đầu được phát minh vào năm 1994 bởi Philip Gage nhằm mục đích nén dữ liệu, sau đó được Sennrich et al. đưa vào lĩnh vực xử lý ngôn ngữ tự nhiên vào năm 2016 phục vụ bài toán dịch máy. Gần đây hơn, vào năm 2024, Meta đã giới thiệu **Byte Latent Transformer** để xử lý trực tiếp trên các byte thô mà không cần qua tầng token truyền thống.

## Liên quan
- [[Trinity and Conductor]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Transformer (deep learning)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]

## Cập nhật [2026-07-26]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: Hôm nay tôi có lịch gì?

**Fact đã pin:**
- Các thành phần cấu trúc quan trọng khác ngoài Attention trong Transformer bao gồm: **Add & Norm** (giúp ổn định gradient và chuẩn hóa vector) và **Feed-Forward Network** (nơi lưu trữ phần lớn tham số của mô hình).
- Cơ chế **[[Grouped-Query Attention]] (GQA)**: kỹ thuật chia sẻ các đầu Key/Value giữa các đầu Query để giảm đáng kể bộ nhớ [[KV Cache]], được sử dụng trong hầu hết các mô hình mở từ năm 2023.
- Kỹ thuật **[[FlashAttention]]**: phương pháp tối ưu hóa bộ nhớ bằng cách sử dụng "tiling" để tính toán các khối nhỏ trong SRAM của GPU, giúp giảm thiểu việc truy xuất dữ liệu chậm từ VRAM.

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
 Why do we do this? When we blow up the vector, we can analyze it across many more dimensions. Think of a detective who empties a cramped case folder out across a huge table: in the origin

## Cập nhật [2026-07-26]

**Fact đã pin:**
- **Cơ chế Masking (Masking Matrices):** Trong quá trình huấn luyện, các mô hình sử dụng ma trận mặt nạ (mask matrix) để thiết lập các kết nối bất hợp pháp thành $-\infty$ trong hàm softmax, đảm bảo mô hình chỉ có thể nhìn thấy các từ trong quá khứ và hiện tại, không thể "nhìn trộm" tương lai (tính chất tự hồi quy - autoregression).
- **Nguyên nhân gây lỗi "How many r's in strawberry":** Lỗi này xuất phát từ quá trình tokenization, khi các từ bị chia nhỏ thành các token (ví dụ: "straw" và "berry") khiến mô hình không thể truy xuất chính xác cách đánh vần của từng token con, dẫn đến việc phải dựa vào suy luận, ghi nhớ hoặc sử dụng công cụ (viết code) để đếm.
- **Cơ chế Rotary Positional Encoding (RoPE):** Thay vì cộng trực tiếp các số vị trí vào vector (gây nhiễu ngữ nghĩa), RoPE injects thứ tự bằng cách xoay các vector trong không gian toán học dựa trên chỉ số vị trí, giúp bảo toàn độ dài (ý nghĩa) của vector và hỗ trợ tốt hơn cho các chuỗi có độ dài thay đổi.

## Cập nhật [2026-07-26]

**Fact đã pin:**
- Bạn có lịch thuyết trình project với giám đốc HBA vào lúc 13h chiều.
- Bạn có lịch ăn tối vào lúc 17h30.

## Ghi chú lúc 1:39:29 AM
今日は[[Antigravity]]にMCPを統合してみた。ローカルの知識ベースとAIエディタが直結して、とても素晴らしい体験だった！

## Ghi chú lúc 1:51:24 AM
今日、[[NexusFramework]]という新しいアーキテクチャを設計した。最大の特徴は、[[GraphRAG]]とVectorSearchを動的に切り替える「[[DynamicRouter]]」コンポーネントを搭載している点だ。

## Ghi chú lúc 1:58:33 AM
Hôm nay tôi có lịch thuyết trình project với giám đốc HBA vào 13h chiều và ăn tối lúc 17h30

## Ghi chú lúc 2:01:01 AM
Hôm nay tôi có lịch thuyết trình project với giám đốc HBA vào 13h chiều và ăn tối lúc 17h30