#!/usr/bin/env python3
"""Đồng nhất toàn vault — chỉ ĐỌC 00_Inbox, không sửa/xoá nguồn raw."""
from __future__ import annotations

import argparse
import sys

from secondbrain import wiki
from secondbrain.config import get_settings


def main() -> int:
    ap = argparse.ArgumentParser(description="Sync vault (read-only inbox)")
    ap.add_argument("--no-verify", action="store_true", help="Tắt WiCER")
    ap.add_argument("--no-ingest", action="store_true", help="Không ingest nguồn thiếu cache")
    args = ap.parse_args()

    vault = get_settings().vault_path
    print("sync-vault: 00_Inbox chỉ ĐỌC — nguồn raw KHÔNG bị sửa/xoá\n")
    res = wiki.sync_vault(
        vault, verify=not args.no_verify, ingest_missing=not args.no_ingest,
    )
    c, b = res["clean"], res["recompile"]
    print(
        f"\nDone: clean {c['cleaned']} · recompile {b['ok']}/{b['total']} "
        f"· ingest {len(res['ingested'])} · facts-dump còn {res['facts_dump_remaining']}"
    )
    return 1 if b["fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
