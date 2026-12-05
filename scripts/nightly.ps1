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

# Model: lấy từ .env (SB_LLM_COMPILE / SB_LLM_CHEAP / SB_LLM_FALLBACK — Gemini + Groq free tier xoay vòng).
# KHÔNG ép model ở đây nữa: env của process đè .env (load_dotenv không override) → từng ghim model cũ.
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
  # Hàng đợi: CHỈ tin chưa tổng hợp (14 ngày), xen kẽ nguồn — không gom lại tin cũ (radar/queue.py)
  Step "radar notes"       { & $uv run --extra ai sb radar notes --limit 240 --max-age 14 }
  Step "radar prune-links" { & $uv run --extra ai sb radar prune-links --apply }
  # Nhãn ⚠️ cũ → LLM phán lại (≤30/đêm, idempotent); trùng chủ đề CHUNG NGUỒN → gộp (0 LLM khi chắc)
  Step "radar rekind"      { & $uv run --extra ai sb radar rekind --apply --limit 30 }
  Step "radar dedupe nguồn" { & $uv run --extra ai sb radar dedupe --sources --apply --limit 20 }
  # Chống TRÙNG chủ đề: cosine đề cử → LLM phán CÙNG/KHÁC → gộp zero-loss cặp CÙNG (log từng cặp)
  Step "radar dedupe"      { & $uv run --extra ai sb radar dedupe --judge --apply --threshold 0.88 --limit 30 }
  # 2) TỰ XÂY khái niệm: concept nổi trong radar CHƯA có trang → vault cá nhân (full) + stub radar
  # --autolink: quét-nối toàn vault CHẬM nhiều phút — chạy đêm không ai chờ nên bật ở đây
  Step "radar concepts"    { & $uv run --extra ai sb radar concepts --apply --cap 10 --autolink }
  # Nợ cũ: trang khái niệm tự sinh KHÔNG nguồn → gắn bài Wikipedia + viết lại chỉ từ bài đó
  Step "radar reground"    { & $uv run --extra ai sb radar reground --apply --cap 5 }
}
# Tự dọn (0 LLM, idempotent): stub khái niệm đồng bộ summary/alias/deep-link + danh mục khái niệm
Step "radar repair"      { & $uv run --extra ai sb wiki repair --apply }
# Sức khoẻ radar (0 LLM): 4 bất biến → docs/radar-health.md
Step "radar health"      { & $uv run --extra ai sb radar health --out docs/radar-health.md }

# 3) Dreaming trên vault cá nhân (weak-tie + nguồn quên) + DỌN link gãy (ingest hay đẻ dangling)
$env:SB_VAULT_PATH = $vault
Step "wiki dream"        { & $uv run --extra ai sb wiki dream }
# Note thô CHỈ có tóm tắt (paywall / trang /abs/) → thử lấy lại TOÀN VĂN (HTML/PDF/arXiv/bản mở;
# bản cũ vào .trash). Trang wiki trích nguồn đó hiện ở lint "NGUỒN ĐÃ ĐỔI" → recompile --integrate.
Step "capture upgrade"   { & $uv run --extra ai sb capture upgrade --apply --limit 5 }
# Chống TRÙNG: trang gần trùng nghĩa → LLM phán → gộp (sửa tại chỗ + redirect link + alias)
Step "wiki dedupe"       { & $uv run --extra ai sb wiki dedupe --judge --apply --threshold 0.90 --limit 20 }
# OKF: mục '## Cập nhật [ngày]' còn sót → gộp vào đúng mục (cổng 0-LLM; bị chặn thì giữ nguyên)
Step "wiki fold-updates" { & $uv run --extra ai sb wiki fold-updates --apply --limit 10 }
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
