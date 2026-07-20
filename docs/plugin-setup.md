# Hướng dẫn cài plugin Obsidian

Mở thư mục `vault/` bằng Obsidian → Settings → Community plugins → Browse.
**Nguyên tắc bảo mật:** chỉ cài plugin open-source, > 50K downloads.

| Plugin | Vai trò | Lưu ý |
|---|---|---|
| **Templater** | Template note (Daily/Meeting/Learning/Research/System_Design + Report_*) | **Tắt** core plugin "Templates" để tránh xung đột |
| **Obsidian Git** | Version history + backup vault | Đặt auto-commit, ví dụ mỗi 30 phút (git là tầng backup + lịch sử) |
| **Calendar** (tùy chọn) | Điều hướng daily note | |
| **Encrypt** (tùy chọn) | Mã hoá note nhạy cảm | Hoặc tách hẳn sang vault riêng (thư mục `secret/` + `task=privacy`) |

> Auto-link KHÔNG cần Smart Connections nữa — dự án tự nối `[[wikilink]]` bằng cascade nội bộ
> (`sb wiki link` / `sb radar autolink`, 0 LLM, cổng ngữ nghĩa). Xem `docs/KIEN-TRUC-PHUONG-PHAP.md` §8.

## Sau khi cài

1. Settings → Templater → Template folder location = `_Templates`.
2. Settings → Daily notes (hoặc Periodic Notes) → template = `_Templates/Daily_Note`.
3. (tùy chọn) Bật Obsidian Git để auto-commit vault định kỳ.

> File `vault/.obsidian/community-plugins.json` đã liệt kê sẵn các plugin này — Obsidian sẽ nhắc bật khi mở vault.
