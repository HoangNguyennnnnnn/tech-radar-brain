---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp nén ngữ cảnh bằng cách chọn lọc hoặc tóm tắt trực tiếp các token từ đầu vào thay vì chuyển đổi sang nhúng liên tục."
aliases: []
---

# Nén hard-token

Nén hard-token là một loại phương pháp [[Nén ngữ cảnh end-to-end]] nhằm giảm độ dài ngữ cảnh bằng cách chọn lọc hoặc tóm tắt các token thực tế từ chuỗi đầu vào gốc, thay vì chuyển đổi chúng thành các nhúng liên tục.

**Hiệu suất:**
Theo các nghiên cứu gần đây, các phương pháp Nén hard-token thường có hiệu suất kém hơn so với [[Nén soft-token]] và [[Nén KV Cache]]. Chi tiết thảo luận về các phương pháp này thường được đề cập trong các phần phụ lục của các bài báo khoa học.

## Liên quan
- [[KV Cache]]
- [[Cartridges (KV Cache Compression)]]
- [[Latent token]]
- [[Encoder-decoder compressor]]