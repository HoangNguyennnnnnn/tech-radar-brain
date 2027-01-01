---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-30
---

# Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard]] · 2 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Hai công cụ bảo mật chuyên dụng cho hệ điều hành Windows vừa được công bố giúp khắc phục các nguy cơ an ninh phổ biến:

1. **[[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard|PrivEscAuditor]] (Bài 37):** Tập trung vào [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] nâng quyền hạn cục bộ CWE-428 (Unquoted Service Path). Công cụ quét Registry hệ thống để tìm các dịch vụ dịch vụ bên thứ ba có khoảng trắng trong đường dẫn lệnh mà thiếu dấu ngoặc kép. Khi chạy tùy chọn `--fix`, công cụ tự động thêm dấu ngoặc kép chuẩn xác để ngăn chặn [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] quyền thấp lợi dụng nâng quyền lên `NT AUTHORITY\SYSTEM`.

2. **[[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard|ClipboardCryptoGuard]] (Bài 41):** Giải pháp chống lại mã độc trộm tiền mã hóa (infostealer/clipper). Loại mã độc này thường chạy ngầm và thay địa chỉ ví của nạn nhân bằng địa chỉ ví kẻ tấn công ngay khi người dùng nhấn Copy. ClipboardCryptoGuard kiểm tra clipboard định kỳ 300ms, nhận diện chính xác các định dạng ví Bitcoin, Ethereum, TRON, Solana và tự động dán đè lại địa chỉ đúng của người dùng trước khi họ kịp thực hiện thao tác Paste.

---

## Nguồn (2)
- [[2026-12-30_radar_elsyegvirrePriv-esc-auditor|elsyegvirre/Priv-esc-auditor]] · [link](https://github.com/elsyegvirre/Priv-esc-auditor) · 📅 2026-12-28T17:24:40Z
- [[2026-12-30_radar_elsyegvirreClipboard-crypto-gu|elsyegvirre/Clipboard-crypto-guard]] · [link](https://github.com/elsyegvirre/Clipboard-crypto-guard) · 📅 2026-12-28T17:17:00Z