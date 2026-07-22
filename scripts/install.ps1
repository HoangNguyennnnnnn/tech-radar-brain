# Cài đặt Bộ Não Thứ Hai — 1 việc tay DUY NHẤT cho người non-tech.
#   Cách chạy DỄ NHẤT: double-click CAI-DAT.bat ở gốc repo (Windows mở .ps1 bằng Notepad
#   khi double-click nên KHÔNG double-click file này). Tay: powershell -ExecutionPolicy Bypass -File scripts/install.ps1
# Tự: đảm bảo uv → cài thư viện (uv sync --extra ai) → vào wizard (sb setup).
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)   # về gốc repo

Write-Host "`n🧠 Cài đặt Bộ Não Thứ Hai" -ForegroundColor Cyan
Write-Host "----------------------------------------`n"

# 1. Đảm bảo uv (trình chạy Python nhẹ)
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "→ Cài uv..." -ForegroundColor Yellow
    # Thử winget; fallback script astral khi winget VẮNG (throw) HOẶC CÀI LỖI ($LASTEXITCODE≠0).
    # (native exit ≠ 0 KHÔNG throw trong PowerShell → phải kiểm $LASTEXITCODE, không chỉ try/catch.)
    $uvInstalled = $false
    try {
        winget install --id astral-sh.uv -e --accept-package-agreements --accept-source-agreements
        if ($LASTEXITCODE -eq 0) { $uvInstalled = $true }
    } catch {}
    if (-not $uvInstalled) {
        Invoke-RestMethod https://astral.sh/uv/install.ps1 | Invoke-Expression
    }
    # Nạp lại PATH để thấy uv vừa cài trong phiên hiện tại
    $env:Path = "$env:USERPROFILE\.local\bin;" +
        [Environment]::GetEnvironmentVariable("Path", "User") + ";" +
        [Environment]::GetEnvironmentVariable("Path", "Machine")
}

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "⚠ Đã cài uv nhưng chưa nhận. Đóng cửa sổ này, mở lại rồi chạy lại script." -ForegroundColor Red
    Read-Host "Enter để thoát"
    exit 1
}

# 2. Cài thư viện (litellm cho trả lời + fastembed cho tìm kiếm)
Write-Host "`n→ Cài thư viện (1-2 phút)..." -ForegroundColor Yellow
uv sync --extra ai

# 3. Wizard cấu hình (chọn AI, tải model, MCP, shortcut)
Write-Host "`n→ Cấu hình..." -ForegroundColor Yellow
uv run sb setup

Write-Host "`n✅ Xong! Bấm shortcut '🧠 Bộ Não' trên desktop để bắt đầu." -ForegroundColor Green
Read-Host "Enter để đóng"
