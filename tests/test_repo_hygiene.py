"""GUARD: giữ cho lỗi XUNG ĐỘT GIT (fix 2026-07-24) không tái diễn.

Gốc lỗi: file SINH-LẠI-ĐƯỢC (index.md) + STATE máy (.radar_seen.json) bị version → pull nội-dung
-đêm luôn conflict; log.md append 2 phía cũng vỡ. Fix: .gitignore 2 file đầu + .gitattributes
merge=union cho log.md. Test này khoá lại ý định đó (ai lỡ bỏ ignore/attr → đỏ ngay).
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]


def test_gitignore_excludes_regenerable_meta_files():
    gi = (REPO / ".gitignore").read_text(encoding="utf-8")
    assert "_Wiki/_meta/index.md" in gi           # index dựng lại bằng `sb wiki index`
    assert "_Wiki/_meta/.radar_seen.json" in gi    # state dedup crawl, ghi-đè-toàn-file


def test_gitattributes_union_merges_log():
    ga = (REPO / ".gitattributes").read_text(encoding="utf-8")
    assert "log.md merge=union" in ga              # append 2 phía tự gộp, 0 conflict


def test_regenerable_meta_files_not_tracked():
    # Không còn được git theo dõi (chống ai đó lỡ `git add -f` lại).
    if not (REPO / ".git").exists() or shutil.which("git") is None:
        pytest.skip("không phải git work-tree")
    out = subprocess.run(
        ["git", "ls-files",
         "vault/_Wiki/_meta/index.md", "radar-vault/_Wiki/_meta/index.md",
         "vault/_Wiki/_meta/.radar_seen.json", "radar-vault/_Wiki/_meta/.radar_seen.json"],
        cwd=REPO, capture_output=True, text=True,
    )
    assert out.stdout.strip() == "", f"file sinh-lại-được vẫn bị track:\n{out.stdout}"
