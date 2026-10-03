---
type: concept
source_count: 7
sources:
- 2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn
- 2026-06-20_gist_LLM_Wiki_2
- 2026-06-20_llm-wiki_GitHub
- '2026-07-26'
- '2026-06-21'
- '2026-07-24'
status: draft
summary: Tổng quan lịch sử phát triển từ mạng RNN, cơ chế Attention đến kiến trúc
  Transformer hiện đại và các mốc mô hình ngôn ngữ lớn quan trọng.
tags:
- type/concept
updated: '2026-10-03'
aliases: []
---

# Kiến trúc và Lịch sử Tiến hóa Transformer

Tổng quan lịch sử phát triển từ mạng RNN, cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] đến [[Transformer (deep learning)]] hiện đại và các mốc mô hình ngôn ngữ lớn quan trọng.

Được nghiên cứu và tổng hợp qua bài viết của Sidwyn Koh vào ngày 20/06/2026, nền tảng của các mô hình ngôn ngữ lớn khởi nguồn từ các kỹ thuật mạng nơ-ron truyền thống. Vào năm 2014, Pieter Abbeel đã giảng dạy khóa học CS:188 tại Berkeley, trong đó bao gồm mạng Recurrent Neural Networks. Cũng trong năm 2014, Bahdanau et al. đã đặt nền móng cho cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] trong mạng nơ-ron. Ba năm sau, vào năm 2017, tám nhà nghiên cứu tại Google (bao gồm Vaswani et al.) đã xuất bản bài báo đột phá *"[[Attention Is All You Need]]"* ngay trước thời hạn của hội nghị NIPS.

### Các Mốc Phát Triển Mô Hình Ngôn Ngữ
Sự tiến hóa của các kiến trúc giải mã và mã hóa đã định hình [[Large Language Model|LLM]] hiện đại qua các mốc thời gian:
* **2018 (BERT)**: Google phát hành BERT, được xây dựng từ một [[Transformer (deep learning)|transformer encoder]]. Tới năm 2019, Google đã tích hợp BERT vào hệ thống xếp hạng của Google Search.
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
- Các thành phần cấu trúc quan trọng khác ngoài [[Attention Mechanism|Attention]] trong Transformer bao gồm: **Add & Norm** (giúp ổn định gradient và chuẩn hóa vector) và **Feed-Forward Network** (nơi lưu trữ phần lớn tham số của mô hình).
- Cơ chế **[[Grouped-Query Attention]] (GQA)**: kỹ thuật chia sẻ các đầu Key/Value giữa các đầu Query để giảm đáng kể bộ nhớ [[KV Cache]], được sử dụng trong hầu hết các mô hình mở từ năm 2023.
- Kỹ thuật **[[FlashAttention]]**: phương pháp tối ưu hóa bộ nhớ bằng cách sử dụng "tiling" để tính toán các khối nhỏ trong SRAM của GPU, giúp giảm thiểu việc truy xuất dữ liệu chậm từ VRAM.

 Encoder Only vs Encoder-Decoder Models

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