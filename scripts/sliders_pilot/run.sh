#!/usr/bin/env bash
# Cài SLIDERS vào venv RIÊNG (.venv-sliders, không đụng venv chính của repo) rồi chạy pilot.py.
#   bash scripts/sliders_pilot/run.sh check | pilot | score | full [--limit N] [--yes]
# Bỏ docling/opencv (chỉ cần khi đọc PDF; radar-vault toàn Markdown). Phiên bản ghim theo uv.lock
# của SLIDERS commit dưới đây để không vỡ khi langchain đổi API.
set -euo pipefail
cd "$(dirname "$0")/../.."
VENV=.venv-sliders
REF=b66094d89b8068458c86a649668bed5fd0d6201c
if [ ! -x "$VENV/bin/python" ]; then
  uv venv -q --python ">=3.11" "$VENV"
fi
if ! "$VENV/bin/python" -c "import sliders, langchain_openai" 2>/dev/null; then
  echo "Cài SLIDERS (lần đầu, ~1–3 phút)…"
  VIRTUAL_ENV="$VENV" uv pip install -q --no-deps \
    "sliders-genie @ git+https://github.com/stanford-oval/sliders@$REF"
  VIRTUAL_ENV="$VENV" uv pip install -q \
    "duckdb==1.5.2" "jinja2==3.1.6" "langchain==1.2.15" "langchain-community==0.4.1" \
    "langchain-openai==1.2.0" "langchain-text-splitters==1.1.2" "langgraph==1.1.9" \
    "langchain-core==1.3.1" "loguru==0.7.3" "marko==2.2.2" "markdown==3.10.2" \
    "matplotlib==3.10.9" "numpy==2.4.4" "openai==2.32.0" "overrides==7.7.0" "pandas==3.0.2" \
    "pydantic==2.13.3" "python-dotenv==1.2.2" "pyyaml==6.0.3" "redis==7.4.0" "retry==0.9.2" \
    "rich==15.0.0" "tenacity==9.1.4" "tqdm==4.67.3"
fi
exec "$VENV/bin/python" scripts/sliders_pilot/pilot.py "$@"
