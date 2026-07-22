# Nút desktop "Bo Nao - Second Brain": khởi động Web Control Panel + mở trình duyệt.
# Double-click (qua shortcut) là dùng — KHÔNG cần terminal.
# - Server đã chạy → chỉ mở trình duyệt (không spawn trùng).
# - Chưa chạy → npm install nếu thiếu node_modules → chạy dev server (cửa sổ thu nhỏ) → đợi
#   cổng 8765 sẵn sàng → mở http://127.0.0.1:8765.
$ErrorActionPreference = "Continue"

$repo = Split-Path -Parent $PSScriptRoot
$web  = Join-Path $repo "web"
$url  = "http://127.0.0.1:8765"

function Test-Up {
  try {
    $r = Invoke-WebRequest -Uri "$url/api/status?vault=personal" -UseBasicParsing -TimeoutSec 2
    return $r.StatusCode -eq 200
  } catch { return $false }
}

if (Test-Up) {
  Start-Process $url
  exit 0
}

if (-not (Test-Path (Join-Path $web "node_modules"))) {
  Write-Host "Lan dau: dang cai dependencies (npm install)..."
  Push-Location $web
  npm install
  Pop-Location
}

# Chạy dev server trong cửa sổ THU NHỎ (đóng cửa sổ đó = tắt server — dễ hiểu cho non-tech).
Start-Process -WindowStyle Minimized -WorkingDirectory $web cmd.exe -ArgumentList "/c", "npm run dev"

Write-Host "Dang khoi dong Bo Nao (~10-30s lan dau)..."
for ($i = 0; $i -lt 60; $i++) {
  Start-Sleep -Seconds 1
  if (Test-Up) { break }
}
Start-Process $url
