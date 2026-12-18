# Đồng bộ & Sao lưu — Second Brain (同期設定とバックアップ環境構築)

> Chiến lược giữ vault an toàn + đồng bộ đa-thiết-bị. Nguyên tắc: **git là nguồn sự thật**,
> mọi cơ chế khác chỉ bổ trợ. 0 dịch vụ trả phí bắt buộc.

## 1. Ba tầng an toàn

| Tầng | Cơ chế | Tần suất | Khôi phục |
|---|---|---|---|
| **Version history** | git commit | mỗi phiên làm việc | `git checkout <sha> -- <file>` |
| **Off-site backup** | git remote (GitHub private) | mỗi ngày / cuối phiên | `git clone` về máy mới |
| **Snapshot cục bộ** | copy thư mục / Obsidian Sync (tùy chọn) | realtime | chép đè |

Git đã bao trọn version + off-site: mỗi trang wiki, mỗi nguồn raw đều truy vết được, revert được,
và đẩy lên remote là đã có bản off-site. Đây là "backup environment" tối thiểu ĐỦ cho PoC.

## 2. Sao lưu bằng git (khuyến nghị chính)

```bash
# Một lần: trỏ remote riêng tư
git remote add origin git@github.com:<user>/second-brain-private.git

# Cuối mỗi phiên (hoặc chạy định kỳ)
git add -A && git commit -m "chore(backup): snapshot $(date +%F)" && git push
```

- ⛔ **KHÔNG commit `.env` / API key** (đã có `.gitignore`; xem `docs/SECURITY_POLICY.md`).
- Vault raw (`00_Inbox/`) là dữ liệu thật của bạn → nằm trong repo, được version cùng wiki.
- Note nhạy cảm: để trong thư mục `secret/` (đã loại khỏi cloud LLM qua `is_sensitive_note`);
  cân nhắc `git-crypt` nếu muốn mã hoá trước khi push.

## 3. Đồng bộ đa-thiết-bị

Chọn **một** tùy nhu cầu (không chồng lấn để tránh xung đột):

| Cách | Khi nào | Ghi chú |
|---|---|---|
| **git pull/push** | máy dev, quen git | miễn phí, có version; giải xung đột bằng git |
| **Syncthing** | 2+ máy cá nhân, realtime, tự host | miễn phí, P2P; loại trừ `.git/`, `_data/` khỏi sync để tránh chọi git |
| **Obsidian Sync** | nhiều thiết bị + mobile, ngại thao tác | trả phí; mã hoá đầu-cuối; **tắt** nếu đã dùng git để tránh double-write |

> **Quy tắc vàng:** chỉ để MỘT cơ chế ghi vào cùng file một lúc. Git + Syncthing/Obsidian-Sync
> cùng động `.git/` sẽ hỏng repo — cấu hình Syncthing/Sync **bỏ qua `.git/`**.

## 4. Tự động hoá (tùy chọn)

Snapshot nhanh bằng git (WSL/Git Bash):

```bash
git add -A && git commit -m "vault: snapshot $(date +%F)" && git push   # commit + push
git add -A && git commit -m "vault: snapshot $(date +%F)"               # chỉ commit cục bộ
```

Đặt lịch: cron (`0 22 * * *`) chạy dòng trên mỗi tối. Radar-vault đã có job đêm
`.github/workflows/nightly.yml` tự commit.

## 5. Kiểm tra khôi phục (đừng bỏ qua)

Backup chưa test = chưa có backup. Định kỳ:

```bash
git clone <remote> /tmp/restore-test && cd /tmp/restore-test
uv run sb wiki index && uv run sb wiki lint      # vault mở lại được, không hỏng
```

Nếu `index`/`lint` chạy sạch trên bản clone → backup toàn vẹn.
