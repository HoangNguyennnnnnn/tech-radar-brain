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

# Kiến trúc và Lịch sử Tiến hóa Transformer

- **Type**: Khái niệm cốt lõi / Lịch sử kiến trúc
- **Summary**: Tổng quan lịch sử phát triển từ mạng RNN, cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] đến [[Kiến trúc Transformer]] hiện đại và các mốc mô hình ngôn ngữ lớn quan trọng.

Được nghiên cứu và tổng hợp qua bài viết của Sidwyn Koh vào ngày 20/06/2026, nền tảng của các mô hình ngôn ngữ lớn khởi nguồn từ các kỹ thuật mạng nơ-ron truyền thống. Vào năm 2014, Pieter Abbeel đã giảng dạy khóa học CS:188 tại Berkeley, trong đó bao gồm mạng Recurrent Neural Networks. Cũng trong năm 2014, Bahdanau et al. đã đặt nền móng cho cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer|Attention]] trong mạng nơ-ron. Ba năm sau, vào năm 2017, tám nhà nghiên cứu tại Google (bao gồm Vaswani et al.) đã xuất bản bài báo đột phá *"[[Attention Is All You Need]]"* ngay trước thời hạn của hội nghị NIPS.

### Các Mốc Phát Triển Mô Hình Ngôn Ngữ
Sự tiến hóa của các kiến trúc giải mã và mã hóa đã định hình [[Large Language Model|LLM]] hiện đại qua các mốc thời gian:
* **2018 (BERT)**: Google phát hành BERT, được xây dựng từ một [[Kiến trúc Transformer|transformer encoder]]. Tới năm 2019, Google đã tích hợp BERT vào hệ thống xếp hạng của [[Google Search]].
* **Tháng 6/2018 (GPT-1)**: Được tạo ra bởi Alec, Karthik Narasimhan, Tim Salimans và Ilya Sutskever dưới dạng một [[Kiến trúc Transformer|decoder-only transformer]].
* **2019 (GPT-2)**: Ra mắt với lượng tham số và dữ liệu lớn gấp khoảng 10 lần so với phiên bản tiền nhiệm.
* **2020 (GPT-3)**: Mở rộng quy mô kích thước mô hình thêm 100 lần nữa.

### Cơ Chế Tokenization và Biểu Diễn Dữ Liệu
Để xử lý văn bản, Tokenization đóng vai trò cốt lõi. Kỹ thuật Byte-Pair Encoding (BPE) ban đầu được phát minh vào năm 1994 bởi Philip Gage nhằm mục đích nén dữ liệu, sau đó được Sennrich et al. đưa vào lĩnh vực xử lý ngôn ngữ tự nhiên vào năm 2016 phục vụ bài toán dịch máy. Gần đây hơn, vào năm 2024, Meta đã giới thiệu **Byte Latent Transformer** để xử lý trực tiếp trên các byte thô mà không cần qua tầng token truyền thống.

## Liên quan
- [[Trinity and Conductor]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Transformer (deep learning)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]