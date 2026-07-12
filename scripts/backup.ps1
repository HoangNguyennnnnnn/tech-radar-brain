# Sao lưu vault: commit snapshot + push lên git remote (Windows).
#   powershell -File scripts/backup.ps1 [-NoPush] [-Message "..."]
# - Git là nguồn sự thật; script chỉ tiện tay chạy định kỳ (Task Scheduler / cron).
# - KHÔNG commit .env/API key (đã có .gitignore); xem docs/backup-sync.md + SECURITY_POLICY.md.
param(
    [switch]$NoPush,
    [string]$Message = ""
)

$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)   # về gốc repo

$status = git status --porcelain
if (-not $status) {
    Write-Host "Không có thay đổi — bỏ qua." -ForegroundColor Yellow
    exit 0
}

if (-not $Message) {
    $Message = "chore(backup): snapshot $(Get-Date -Format yyyy-MM-dd_HH:mm)"
}

git add -A
git commit -m $Message
if ($?) { Write-Host "✓ Đã commit: $Message" -ForegroundColor Green }

if (-not $NoPush) {
    git push
    if ($?) { Write-Host "✓ Đã push lên remote (off-site backup)." -ForegroundColor Green }
    else { Write-Host "⚠️ Push lỗi — kiểm tra remote (docs/backup-sync.md §2)." -ForegroundColor Red }
}
