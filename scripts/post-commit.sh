#!/usr/bin/env bash
# Phase 17B — Git Hook Capture
#
# Cài đặt: copy file này vào .git/hooks/post-commit và chmod +x
#   cp scripts/post-commit.sh .git/hooks/post-commit
#   chmod +x .git/hooks/post-commit
#
# Mỗi lần commit, message được capture thành Decision note trong 00_Inbox/.
# Đặt SB_CAPTURE_COMMITS=0 để tạm tắt.

set -euo pipefail

if [ "${SB_CAPTURE_COMMITS:-1}" = "0" ]; then
    exit 0
fi

COMMIT_MSG="$(git log -1 --pretty=%B)"
REPO_NAME="$(basename "$(git rev-parse --show-toplevel)")"

# Gọi sb capture commit (cần uv + secondbrain đã cài)
uv run sb capture commit "$COMMIT_MSG" --repo "$REPO_NAME" 2>/dev/null || {
    echo "[second-brain] capture skipped (sb not available)"
}
