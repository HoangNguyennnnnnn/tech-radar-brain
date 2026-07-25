#!/usr/bin/env python3
"""Re-ingest toàn bộ 00_Inbox với 2-phase + WiCER. Tiếp tục khi 1 file lỗi."""
from __future__ import annotations

import argparse
import re
import sys
import time
from datetime import date
from pathlib import Path

from secondbrain import wiki
from secondbrain.config import get_settings


def _facts_path(vault: Path, src: Path) -> Path:
    key = wiki._ledger_key(vault, src)
    safe = re.sub(r"[^\w.\-]+", "_", key)[:120] or "src"
    return vault / "_Wiki" / "_meta" / ".source_facts" / f"{safe}.json"


def _done_today(vault: Path, src: Path) -> bool:
    p = _facts_path(vault, src)
    if not p.exists():
        return False
    try:
        data = __import__("json").loads(p.read_text(encoding="utf-8"))
        facts = data.get("facts") if isinstance(data, dict) else []
        if not facts:
            return False
        return date.fromtimestamp(p.stat().st_mtime) == date.today()
    except Exception:  # noqa: BLE001
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume", action="store_true", help="Bỏ qua nguồn đã có facts cache hôm nay")
    args = ap.parse_args()

    vault = get_settings().vault_path
    inbox = sorted((vault / "00_Inbox").glob("*.md"))
    if not inbox:
        print("Inbox trống.")
        return 0

    ok, fail, skip = 0, 0, 0
    failed: list[str] = []
    t0 = time.time()
    print(f"Re-ingest {len(inbox)} nguồn (force, 2-phase, WiCER)… resume={args.resume}")

    for i, path in enumerate(inbox, 1):
        rel = path.relative_to(vault).as_posix()
        if args.resume and _done_today(vault, path):
            print(f"\n[{i}/{len(inbox)}] {rel} — skip (đã xong hôm nay)", flush=True)
            skip += 1
            continue
        print(f"\n[{i}/{len(inbox)}] {rel}", flush=True)
        try:
            res = wiki.ingest(vault, rel, force=True, verify=True, two_phase=True)
        except Exception as e:  # noqa: BLE001
            print(f"  ✗ exception: {e}", flush=True)
            fail += 1
            failed.append(rel)
            continue
        act = res.get("action")
        if act == "failed":
            print(f"  ✗ {res.get('error')}", flush=True)
            fail += 1
            failed.append(rel)
        elif act == "skipped":
            print("  ⊘ skipped", flush=True)
            skip += 1
        else:
            nf = res.get("n_facts", 0)
            v = res.get("verify") or {}
            print(
                f"  ✓ {len(res.get('pages', []))} trang · {nf} facts · "
                f"verify {v.get('iters', 0)}v pin {len(v.get('pinned', []))}",
                flush=True,
            )
            ok += 1

    elapsed = int(time.time() - t0)
    print(f"\nDone: {ok} ok, {fail} fail, {skip} skip · {elapsed}s")
    if failed:
        out = vault / "_Wiki" / "_meta" / ".reingest_failed.txt"
        out.write_text("\n".join(failed) + "\n", encoding="utf-8")
        print(f"Failed list → {out.relative_to(vault)}")
    wiki.log_event(
        vault, "ingest", "full-reingest", f"{ok} ok, {fail} fail, {skip} skip / {len(inbox)}"
    )
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
