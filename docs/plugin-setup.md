# Hướng dẫn cài plugin Obsidian

Mở thư mục `vault/` bằng Obsidian → Settings → Community plugins → Browse.
**Nguyên tắc bảo mật:** chỉ cài plugin open-source, > 50K downloads.

| Plugin | Vai trò | Phase | Lưu ý |
|---|---|---|---|
| **Templater** | Template note (Daily/Meeting/Learning/Research/System_Design) | 1 | **Tắt** core plugin "Templates" để tránh xung đột |
| **Dataview** | Dashboard động trong `_Meta/` | 1 | Bật "Enable JavaScript Queries" nếu dùng `dataviewjs` |
| **Calendar** | Điều hướng daily note | 1 | |
| **Obsidian Git** | Version history + backup vault | 1 | Đặt auto-commit, ví dụ mỗi 30 phút |
| **Smart Connections** | Auto-link bằng embedding local-first | 2 | Zero-config (model `bge-micro`); vault >2000 note nên để index qua đêm |
| **Spaced Repetition** | Nhắc review note theo `last_reviewed` | 4 | Chống tri thức lỗi thời |
| **Encrypt** (tùy chọn) | Mã hoá note nhạy cảm | — | Hoặc tách hẳn sang vault riêng |

## Sau khi cài

1. Settings → Templater → Template folder location = `_Templates`.
2. Settings → Daily notes (hoặc Periodic Notes) → template = `_Templates/Daily_Note`.
3. Bật Dataview, mở `_Meta/Dashboard` để kiểm tra render.
4. (Phase 2) Mở Smart Connections, để nó index toàn vault lần đầu.

> File `vault/.obsidian/community-plugins.json` đã liệt kê sẵn các plugin này — Obsidian sẽ nhắc bật khi mở vault.
