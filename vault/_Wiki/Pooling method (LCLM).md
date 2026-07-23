---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Pooling method (LCLM)

[[Pooling method (LCLM)]] là một toán tử quan trọng trong kiến trúc của [[LCLM (Latent Context Language Models)]]. Nó hoạt động sau khi encoder đã xử lý một cửa sổ token đầu vào.

**Chức năng:**
Nhiệm vụ của [[Pooling method (LCLM)]] là tổng hợp các hidden state cuối cùng của từng token trong một cửa sổ encoder thành một hoặc nhiều [[Latent token]]. Cụ thể, nếu một cửa sổ encoder chứa `W` token đầu vào, toán tử pooling sẽ tổng hợp các hidden state `h(i)1:|wi|` thành `Mi` [[Latent token]] `z(i)1:Mi`, với `Mi` được tính bằng `ceil(|wi| / N)` (trong đó `N` là tỷ lệ nén).

**Tầm quan trọng:**
[[Pooling method (LCLM)]] là yếu tố then chốt trong việc tạo ra các [[Latent token]] cô đọng, đại diện cho thông tin quan trọng từ một khối ngữ cảnh lớn, từ đó cho phép nén ngữ cảnh hiệu quả.

**Liên kết:**
*   [[LCLM (Latent Context Language Models)]]
*   [[Latent token]]
*   [[Encoder-decoder compressor]]

## Liên quan
- [[Nén soft-token]]
- [[LLMLingua]]
- [[Qwen3-4B-Instruct-2507]]
- [[Huấn luyện tiền liên tục (Continual Pre-training)]]
- [[Kiến trúc tìm kiếm (Architecture Search)]]