"""
scripts/bench_wiki_scale.py
Test hiệu quả LLM-Wiki ở QUY MÔ LỚN (LLM-free — đo lớp search/lint/index).

Fetch ~N bài Wikipedia (category Machine learning) → wiki tạm (.bench_wiki/) →
đo: thời gian build index, search recall@5 + latency, thời gian lint.
KHÔNG đụng vault thật. Ingest (LLM synthesis) cần model nên không nằm trong test này.

  uv run python scripts/bench_wiki_scale.py [--n 150]
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

_CACHE = str(Path(__file__).resolve().parent.parent / ".fastembed_cache")
os.environ.setdefault("FASTEMBED_CACHE_PATH", _CACHE)
os.environ.setdefault("HF_HUB_OFFLINE", "1")
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / ".bench_wiki"
WIKI = BENCH / "_Wiki"
API = "https://en.wikipedia.org/w/api.php"
SUMMARY = "https://en.wikipedia.org/api/rest_v1/page/summary/"


def _get(url: str, retries: int = 4):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "SB-bench/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:  # noqa: BLE001
            time.sleep(1.5 * (a + 1))
    return None


def _slug(t: str) -> str:
    return "".join(c if c.isalnum() or c in " -" else "" for c in t).strip().replace(" ", "_")[:60]


def fetch_corpus(n: int) -> int:
    WIKI.mkdir(parents=True, exist_ok=True)
    members = _get(f"{API}?action=query&list=categorymembers"
                   f"&cmtitle=Category:Machine_learning&cmlimit={n}&cmtype=page&format=json")
    titles = [m["title"] for m in members["query"]["categorymembers"]] if members else []
    saved = 0
    for t in titles:
        data = _get(SUMMARY + urllib.parse.quote(t.replace(" ", "_")))
        if not data or data.get("type") == "disambiguation" or not data.get("extract"):
            continue
        body = data["extract"]
        page = (f"---\ntype: concept\ntags: [domain/ml]\nupdated: 2026-06-20\n"
                f"status: review\nsource_count: 1\n---\n# {data['title']}\n\n{body}\n")
        (WIKI / f"{_slug(data['title'])}.md").write_text(page, encoding="utf-8")
        saved += 1
        time.sleep(0.2)
    return saved


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=150)
    ap.add_argument("--keep", action="store_true", help="giữ .bench_wiki sau khi xong")
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "tools"))
    from secondbrain import wiki

    print(f"Fetch ~{args.n} bài Wikipedia (Category:Machine learning)…")
    n = fetch_corpus(args.n)
    if n < 10:
        print(f"  Chỉ lấy được {n} trang (mạng?). Dừng.")
        return
    print(f"  ✓ {n} trang wiki → {WIKI.relative_to(ROOT)}\n")

    # 1. Build index
    t0 = time.perf_counter()
    wiki.rebuild_index(BENCH)
    t_index = (time.perf_counter() - t0) * 1000

    # 2. Search recall@5: query = 8 từ đầu body (bỏ tiêu đề) → trang đó có trong top-5?
    pages = wiki.iter_wiki_pages(BENCH)
    pages = [p for p in pages if p.title != "index"]
    hit5 = hit1 = 0
    lat = []
    for p in pages:
        words = " ".join(p.body.split()[1:12])  # bỏ "#"/tiêu đề, lấy ~10 từ
        if len(words) < 15:
            continue
        t0 = time.perf_counter()
        hits = wiki.search(BENCH, words, k=5)
        lat.append((time.perf_counter() - t0) * 1000)
        top = [h.title for h in hits]
        if p.title in top:
            hit5 += 1
        if top and top[0] == p.title:
            hit1 += 1
    total = len(lat)

    # 3. Lint at scale
    t0 = time.perf_counter()
    rep = wiki.lint(BENCH)
    t_lint = (time.perf_counter() - t0) * 1000

    def pct(x): return f"{x/total*100:.1f}%" if total else "—"
    print("=" * 56)
    print(f"  HIỆU QUẢ Ở QUY MÔ {n} TRANG WIKI")
    print("=" * 56)
    print(f"  Build index.md          : {t_index:.0f} ms")
    print(f"  Search recall@5         : {pct(hit5)}  ({hit5}/{total})")
    print(f"  Search recall@1 (top-1) : {pct(hit1)}  ({hit1}/{total})")
    print(f"  Search latency (median) : {sorted(lat)[len(lat)//2]:.0f} ms" if lat else "")
    print(f"  Lint {n} trang          : {t_lint:.0f} ms")
    print(f"    orphan={len(rep.orphans)} broken={len(rep.broken_links)} "
          f"missing_xref={len(rep.missing_xrefs)} missing_page={len(rep.missing_pages)}")
    print("=" * 56)
    print("  → Search/lint/index thuần markdown xử lý tốt ở quy mô này, 0 DB, 0 LLM.")
    print("  (Ingest = LLM synthesis cần model — không nằm trong test LLM-free này.)")

    if not args.keep:
        import shutil
        shutil.rmtree(BENCH, ignore_errors=True)
        print(f"\n  Đã dọn {BENCH.name}/ (dùng --keep để giữ).")


if __name__ == "__main__":
    main()
