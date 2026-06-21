---
source_count: 0
sources: []
status: draft
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Gemini API Free Tier

**Gemini API Free Tier** là chương trình miễn phí của Google cho phép sử dụng các mô hình Gemini qua API mà không tốn đồng nào. Đây là xương sống của [[LLM Router (Cost Optimization)]] trong kiến trúc [[SOTA Second Brain v3.0]] cho những người dùng không có GPU.

## Các Model Hiện có (Giữa 2026)
| Model | Trạng thái | Ghi chú |
|---|---|---|
| **Gemini 3.1 Flash-Lite** | ✅ Active | Nhẹ nhất, dùng cho Tier 1 (lint, format, tag) |
| **Gemini 3 Flash** | ✅ Active | Cân bằng chất lượng/tốc độ, dùng cho Tier 2 (tóm tắt, dreaming) |
| **Gemini 2.5 Flash** | ✅ Active | Reasoning mạnh, dùng cho Tier 3 (insight, mâu thuẫn) |
| Gemini 2.0 Flash | ❌ Deprecated (01/06/2026) | Không dùng |

## Giới hạn Free Tier
| Thông số | Giá trị |
|---|---|
| Requests Per Minute (RPM) | 10–30 RPM |
| Requests Per Day (RPD) | 1,000–1,500 RPD |
| Tokens Per Minute (TPM) | 250,000–1,000,000 TPM |
| Chi phí | **$0.00** |

## Lưu ý Quan trọng
- **Dữ liệu có thể bị Google sử dụng** để cải thiện sản phẩm. Vì vậy, không nên gửi dữ liệu nhạy cảm (mật khẩu, tài liệu mật) qua Free Tier. Các tài liệu trong [[Two-Vault Model (LLM Wiki)|Human Vault]] nên được xử lý local hoặc qua Paid Tier.
- **Dùng Google Cloud Project riêng** (không bật billing) để duy trì Free Tier vĩnh viễn. Nếu bật billing, tất cả lần gọi sẽ bị tính phí.

## ƨức tính Khả năng Xử lý
Với 1,500 RPD và ~1,000,000 TPM, Free Tier dư sức để:
- Chạy `wiki_lint` trên 500 file mỗi ngày.
- Chạy [[Nightly Dreaming (LLM Wiki)]] quét 50–100 trang Wiki mỗi đêm.
- Tạo 20–50 Flashcards tự động cho [[Learning Layers (LLM Wiki)]].
- Biên dịch 10–20 file `raw/` mới mỗi ngày qua [[Wiki Compiler]].