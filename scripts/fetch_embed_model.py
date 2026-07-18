"""
scripts/fetch_embed_model.py
Tải model embedding RUNTIME đang dùng (multilingual mpnet — khớp Settings.embedding_model,
fastembed map sang repo HF xenova/) chịu lỗi mạng: resume + retry nhiều lần từng file.
Đặt vào .fastembed_cache/ (cố định trong repo — KHÔNG %TEMP%: Windows dọn temp là mất
model → tầng ngữ nghĩa degrade âm thầm; embeddings.py cũng ghim cache này).

Mạng ở đây hay bị antivirus/firewall cắt TLS giữa chừng (WinError 10053) khi tải
file lớn → hf_hub_download có resume sẽ nối tiếp phần đã tải ở lần retry sau.

Cách dùng:
  uv run python scripts/fetch_embed_model.py
"""

from __future__ import annotations

import io
import os
import sys
import time
from pathlib import Path

# Force UTF-8 stdout/stderr trên Windows (tránh cp1252 UnicodeEncodeError)
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".fastembed_cache"
CACHE.mkdir(exist_ok=True)
os.environ["FASTEMBED_CACHE_PATH"] = str(CACHE)
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "0"   # tắt hf_transfer (hay lỗi trên mạng chập chờn)

# Repo HF mà fastembed dùng cho sentence-transformers/paraphrase-multilingual-mpnet-base-v2
# (model đa ngữ VN/JP/EN của Settings.embedding_model — trước đây script tải nhầm bge-small-EN
# nên runtime lại tự tải model khác vào %TEMP% rồi bị dọn mất).
REPO = "xenova/paraphrase-multilingual-mpnet-base-v2"
FILES = [
    "config.json",
    "tokenizer.json",
    "tokenizer_config.json",
    "special_tokens_map.json",
    "onnx/model.onnx",        # file lớn ~1.1GB — thủ phạm hay bị cắt
]
MAX_RETRY = 40   # file 1.1GB + mạng bị cắt liên tục → cần NHIỀU lần resume


def main() -> None:
    from huggingface_hub import hf_hub_download
    from huggingface_hub.utils import HfHubHTTPError

    print(f"Tải {REPO} → {CACHE}")
    for fname in FILES:
        for attempt in range(1, MAX_RETRY + 1):
            try:
                p = hf_hub_download(
                    repo_id=REPO,
                    filename=fname,
                    cache_dir=str(CACHE),
                    # resume mặc định bật trong huggingface_hub mới
                )
                size = Path(p).stat().st_size
                print(f"  ✓ {fname}  ({size/1e6:.1f} MB)")
                break
            except (HfHubHTTPError, OSError, Exception) as e:  # noqa: BLE001
                wait = min(2 ** attempt, 30)
                print(f"  … {fname} lần {attempt}/{MAX_RETRY} lỗi {type(e).__name__}; chờ {wait}s")
                if attempt == MAX_RETRY:
                    print(f"  ✗ BỎ CUỘC {fname}")
                    sys.exit(1)
                time.sleep(wait)

    # Verify load được
    print("\nKiểm tra load model…")
    sys.path.insert(0, str(ROOT / "tools"))
    from secondbrain import embeddings
    v = embeddings.embed(["hello", "world"])
    print(f"  ✓ Model OK — embedding dim = {len(v[0])}")


if __name__ == "__main__":
    main()
