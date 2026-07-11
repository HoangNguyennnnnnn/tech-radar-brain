# Khởi động/dừng OpenKnowledge editor cho vault (Windows, bản >= 0.28).
#   powershell -File scripts/openknowledge.ps1 [start|stop|status]
# - UI ghim cổng 3001 → mở http://localhost:3001 (UI tự kéo collab server, cổng server tự cấp).
# - Chạy detached (Start-Process): chạy `open-knowledge` trực tiếp trong terminal sẽ chết theo
#   khi đóng terminal (đã gặp khi POC).
# - Scope nội dung: .ok/config.yml (content.dir: vault) + .okignore (loại 00_Inbox, _meta).
param([ValidateSet("start", "stop", "status")][string]$cmd = "start")

switch ($cmd) {
    "start" {
        Start-Process -FilePath "open-knowledge.cmd" -ArgumentList "ui", "-p", "3001" -WindowStyle Hidden
        Start-Sleep -Seconds 10
        open-knowledge status
        Write-Host "`nMở editor: http://localhost:3001" -ForegroundColor Green
    }
    "stop"   { open-knowledge stop }
    "status" { open-knowledge status }
}
