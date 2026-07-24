#!/usr/bin/env python3
"""Re-compile toàn vault từ fact cache (Phase 2) — không extract lại."""
from __future__ import annotations

import argparse
import sys
import time

from secondbrain import wiki
from secondbrain.config import get_settings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--clean-first", action="store_true", help="Gỡ ## Facts trước (0 LLM)")
    ap.add_argument("--no-verify", action="store_true", help="Tắt WiCER (nhanh hơn)")
    ap.add_argument("--list", action="store_true", help="Chỉ liệt kê trang còn ## Facts")
    args = ap.parse_args()

    vault = get_settings().vault_path
    if args.list:
        bad = wiki.pages_with_facts_dump(vault)
        print(f"{len(bad)} trang còn ## Facts")
        for t in bad:
            print(f"  - {t}")
        return 0

    if args.clean_first:
        res = wiki.clean_wiki_artifacts(vault)
        print(f"Clean: {res['cleaned']} trang dọn, {res['skipped']} giữ nguyên")

    t0 = time.time()
    print("Re-compile từ fact cache (Phase 2 + WiCER)…")
    batch = wiki.recompile_all(vault, verify=not args.no_verify)
    elapsed = int(time.time() - t0)
    print(f"Done: {batch['ok']} ok, {batch['fail']} fail / {batch['total']} · {elapsed}s")
    remaining = wiki.pages_with_facts_dump(vault)
    print(f"Còn {len(remaining)} trang có ## Facts (cần recompile nguồn thiếu cache)")
    return 1 if batch["fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
