---
aliases:
- PrivEscAuditor
- ClipboardCryptoGuard
- Bảo mật Windows
- Privilege Escalation
- Anti-Clipper
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-30'
---

# Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- PrivEscAuditor: Công cụ quét lỗ hổng nâng quyền hạn cục bộ (Unquoted Service Path - CWE-428) trên Windows Registry và tự động sửa lỗi đóng ngoặc kép đường dẫn dịch vụ.
- ClipboardCryptoGuard: Shield bảo vệ clipboard thời gian thực, phát hiện mã độc clipper tự động tráo địa chỉ ví tiền điện tử (BTC, ETH, TRC-20, SOL) và tự phục hồi lại địa chỉ gốc.
- Cả hai công cụ đều viết bằng Python thuần (dùng winreg và thư viện chuẩn), không phụ thuộc vào bên thứ ba và không kết nối mạng.
- Phản hồi cực nhanh: ClipboardCryptoGuard quét trạng thái bộ nhớ tạm mỗi 300 ms để đánh chặn [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard (chi tiết)|Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard — chi tiết]]

## Nguồn (2)
- [[2026-12-30_radar_elsyegvirrePriv-esc-auditor|elsyegvirre/Priv-esc-auditor]] · [link](https://github.com/elsyegvirre/Priv-esc-auditor) · 📅 2026-12-28T17:24:40Z
- [[2026-12-30_radar_elsyegvirreClipboard-crypto-gu|elsyegvirre/Clipboard-crypto-guard]] · [link](https://github.com/elsyegvirre/Clipboard-crypto-guard) · 📅 2026-12-28T17:17:00Z

## Liên quan
- [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI]]
- [[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR]]