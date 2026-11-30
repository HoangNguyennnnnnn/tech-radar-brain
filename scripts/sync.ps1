# Đồng bộ AN TOÀN Bộ Não giữa các máy — 1 lệnh, KHÔNG conflict.
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\sync.ps1
#
# Vì sao cần: máy này tạo note trong khi máy kia (hoặc job đêm) sinh nội dung →
# `git pull` thường (merge) đẻ conflict trên index.md/log.md. Script này khử tận gốc:
#   1) LƯU việc đang làm (commit) để không mất note mới.
#   2) pull --rebase --autostash: xếp commit của mình LÊN TRÊN bản mới nhất (không tạo
#      merge-commit rối). Kết hợp .gitattributes (log.md merge=union) + .gitignore
#      (index.md/.radar_seen.json không version) → không còn file nào để đụng nhau.
#   3) Dựng lại index cục bộ + push.
$ErrorActionPreference = "Continue"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo

$uv = (Get-Command uv -ErrorAction SilentlyContinue).Source
if (-not $uv) { $uv = "C:\Users\admin\AppData\Local\Programs\Python\Python310\Scripts\uv.exe" }

Write-Host "== 1/4  Lưu thay đổi cục bộ (note mới) ==" -ForegroundColor Cyan
git add -A
# Chỉ commit nếu có gì để commit (tránh commit rỗng gây lỗi).
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  git commit -q -m "notes: đồng bộ cục bộ $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
  Write-Host "   → đã commit note mới." -ForegroundColor Green
} else {
  Write-Host "   → không có thay đổi mới." -ForegroundColor DarkGray
}

Write-Host "== 2/4  Kéo bản mới nhất (rebase, autostash) ==" -ForegroundColor Cyan
git pull --rebase --autostash
if ($LASTEXITCODE -ne 0) {
  Write-Host "   ! Rebase vướng — chạy 'git rebase --abort' rồi gọi mình để hỗ trợ." -ForegroundColor Yellow
  exit 1
}

Write-Host "== 3/4  Dựng lại index cục bộ ==" -ForegroundColor Cyan
& $uv run --extra ai sb wiki index 2>&1 | Out-Null

Write-Host "== 4/4  Đẩy lên ==" -ForegroundColor Cyan
git push
Write-Host "✅ Đồng bộ xong — không conflict." -ForegroundColor Green
