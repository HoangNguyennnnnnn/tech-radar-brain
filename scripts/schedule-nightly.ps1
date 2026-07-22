# Đăng ký Windows Scheduled Task chạy nightly.ps1 mỗi đêm (mặc định 02:00).
# Chạy 1 lần: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\schedule-nightly.ps1
# Đổi giờ:    ... schedule-nightly.ps1 -At 03:30
# Gỡ lịch:    Unregister-ScheduledTask -TaskName "SecondBrain-Nightly" -Confirm:$false
param([string]$At = "02:00")

$repo   = Split-Path -Parent $PSScriptRoot
$script = Join-Path $repo "scripts\nightly.ps1"

# Nối chuỗi -Argument (tránh escape quote lồng nhau); bọc đường dẫn bằng " vì có thể có dấu cách.
$arg = '-NoProfile -ExecutionPolicy Bypass -File "' + $script + '"'

$action   = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $arg
$trigger  = New-ScheduledTaskTrigger -Daily -At $At
# Bắt kịp lần lỡ (máy tắt lúc 2h) + không giới hạn thời gian chạy.
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit ([TimeSpan]::Zero)

Register-ScheduledTask -TaskName "SecondBrain-Nightly" -Action $action -Trigger $trigger -Settings $settings -Description "Bo Nao: crawl tin + tu xay concept + dream moi dem" -Force | Out-Null

Write-Host "OK - da dang ky 'SecondBrain-Nightly' chay $At moi dem."
Write-Host '  Xem log:        scripts\nightly.log'
Write-Host '  Chay thu ngay:  Start-ScheduledTask -TaskName SecondBrain-Nightly'
Write-Host '  Go lich:        Unregister-ScheduledTask -TaskName SecondBrain-Nightly -Confirm:$false'
