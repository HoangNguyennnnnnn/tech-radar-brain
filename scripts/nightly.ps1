# Pipeline chạy ĐÊM cho Bộ Não (headless, gọi từ Task Scheduler).
# Luồng: crawl tin mới → gom chủ đề → dọn link sai → TỰ XÂY trang khái niệm (concept chưa có →
# LLM tự tra → vault cá nhân + stub radar) → dreaming. Trang mới = draft (chờ bạn duyệt).
#
# Chạy tay thử: powershell -NoProfile -ExecutionPolicy Bypass -File scripts\nightly.ps1
$ErrorActionPreference = "Continue"

$repo  = Split-Path -Parent $PSScriptRoot
$radar = Join-Path $repo "radar-vault"
$vault = Join-Path $repo "vault"
$log   = Join-Path $repo "scripts\nightly.log"

# Model: .env để 'antigravity' (chỉ chạy trong IDE) → chạy nền phải chỉ định gemini (cần GEMINI_API_KEY trong .env).
# CHEAP (radar gom tin) = bản RPD CAO 3.1 Flash Lite (500 req/ngày) → job đêm không đụng trần 20/ngày.
if (-not $env:SB_LLM_CHEAP)   { $env:SB_LLM_CHEAP   = "gemini/gemini-3.1-flash-lite" }
if (-not $env:SB_LLM_COMPILE) { $env:SB_LLM_COMPILE = "gemini/gemini-2.5-flash" }
$env:PYTHONUTF8 = "1"

$uv = (Get-Command uv -ErrorAction SilentlyContinue).Source
if (-not $uv) { $uv = "C:\Users\admin\AppData\Local\Programs\Python\Python310\Scripts\uv.exe" }

function Step($desc, [scriptblock]$cmd) {
  "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | >>> $desc" | Tee-Object -FilePath $log -Append
  try { & $cmd 2>&1 | Tee-Object -FilePath $log -Append }
  catch { "  LỖI: $_" | Tee-Object -FilePath $log -Append }
}

Set-Location $repo
"$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | ===== NIGHTLY BẮT ĐẦU =====" | Tee-Object -FilePath $log -Append

# 1) Radar: hút tin → gom chủ đề → dọn link sai (df-filter đã chống tái diễn ở tầng autolink)
# TẠM DỪNG (tiết kiệm token): nếu có marker _meta/.radar_paused → BỎ bước LLM (notes + concepts).
# Vẫn crawl (0 LLM) để tin về Inbox — bật lại là gom được ngay.
$env:SB_VAULT_PATH = $radar
$radarPaused = Test-Path (Join-Path $radar "_Wiki\_meta\.radar_paused")
Step "radar crawl"       { & $uv run --extra ai sb radar crawl --days 7 --enrich }
if ($radarPaused) {
  "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | radar TẠM DỪNG → bỏ notes + concepts (tiết kiệm token)" | Tee-Object -FilePath $log -Append
} else {
  Step "radar notes"       { & $uv run --extra ai sb radar notes }
  Step "radar prune-links" { & $uv run --extra ai sb radar prune-links --apply }
  # 2) TỰ XÂY khái niệm: concept nổi trong radar CHƯA có trang → vault cá nhân (full) + stub radar
  # --autolink: quét-nối toàn vault CHẬM nhiều phút — chạy đêm không ai chờ nên bật ở đây
  Step "radar concepts"    { & $uv run --extra ai sb radar concepts --apply --cap 10 --autolink }
  # Nợ cũ: trang khái niệm tự sinh KHÔNG nguồn → gắn bài Wikipedia + viết lại chỉ từ bài đó
  Step "radar reground"    { & $uv run --extra ai sb radar reground --apply --cap 5 }
}
# Tự dọn (0 LLM, idempotent): stub khái niệm đồng bộ summary/alias/deep-link + danh mục khái niệm
Step "radar repair"      { & $uv run --extra ai sb wiki repair --apply }

# 3) Dreaming trên vault cá nhân (weak-tie + nguồn quên) + DỌN link gãy (ingest hay đẻ dangling)
$env:SB_VAULT_PATH = $vault
Step "wiki dream"        { & $uv run --extra ai sb wiki dream }
Step "wiki fix-links"    { & $uv run --extra ai sb wiki fix-links --apply }
# Tự dọn (0 LLM): source_count · alias trong thân → frontmatter · khối Type/Summary/Aliases di sản
Step "wiki repair"       { & $uv run --extra ai sb wiki repair --apply }
Step "wiki gate"         { & $uv run --extra ai sb wiki gate }
# LINT (0 LLM, chỉ ĐỌC): surface cảnh báo cần NGƯỜI quyết — nhất là "NGUỒN ĐÃ ĐỔI sau khi trang
# biên dịch" (wiki lỗi thời so với raw). Không chạy ở đây thì không ai thấy cho tới khi gõ tay.
Step "wiki lint"         { & $uv run --extra ai sb wiki lint }

# 4) TỰ ĐỒNG BỘ GIT (opt-in): đặt SB_NIGHTLY_GIT=1 để job đêm tự commit+rebase+push nội dung
# sinh ra → sáng ra máy khác chỉ việc `git pull` (fast-forward, KHÔNG conflict, nhờ .gitattributes
# union log.md + .gitignore index/seen). KHÔNG bật mặc định để không tự đẩy khi bạn chưa muốn.
if ($env:SB_NIGHTLY_GIT -eq "1") {
  Step "git auto-sync" {
    git add -A
    git diff --cached --quiet
    if ($LASTEXITCODE -ne 0) { git commit -q -m "nightly: nội dung sinh đêm $(Get-Date -Format 'yyyy-MM-dd')" }
    git pull --rebase --autostash
    if ($LASTEXITCODE -eq 0) { git push } else { git rebase --abort; "  ! rebase vướng — bỏ qua push" }
  }
}

"$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | ===== NIGHTLY XONG =====`n" | Tee-Object -FilePath $log -Append
