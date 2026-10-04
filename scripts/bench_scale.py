"""Đo quy mô trên vault TỔNG HỢP (thư mục tạm, không đụng vault thật).

    uv run --no-sync python scripts/bench_scale.py --pages 10000 --raw 100000

Sinh N trang wiki (frontmatter đủ, alias, nguồn, link chéo, văn xuôi Việt/Anh) + M note thô có
`source:` URL, rồi đo các đường phình theo N: ghi trang (save_page có guard), lint, search BM25,
search_raw, autolink dry-run, tìm cặp tương đồng. Chạy 2 lần ctx/lint để thấy phần cache bền.
"""

from __future__ import annotations

import argparse
import random
import tempfile
import time
from pathlib import Path

WORDS = ("cache bộ nhớ truy hồi ngữ cảnh mô hình nén lượng tử attention retrieval agent graph "
         "embedding vector token batch throughput latency kiến trúc huấn luyện đánh giá dữ liệu "
         "benchmark transformer diffusion policy world model orchestration memory index").split()


def _para(rng: random.Random, n: int) -> str:
    return " ".join(rng.choice(WORDS) for _ in range(n)).capitalize() + "."


def build(root: Path, pages: int, raws: int, seed: int = 7) -> None:
    rng = random.Random(seed)
    wiki, inbox = root / "_Wiki", root / "00_Inbox"
    (wiki / "_meta").mkdir(parents=True)
    inbox.mkdir()
    for j in range(raws):
        (inbox / f"2026-01-01_raw_{j}.md").write_text(
            f"---\nsource: https://example.org/p/{j}\ncreated: 2026-01-01\n---\n# Raw {j}\n\n"
            + "\n\n".join(_para(rng, 40) for _ in range(6)) + "\n", encoding="utf-8")
    titles = [f"Concept {i} {rng.choice(WORDS)}" for i in range(pages)]
    for i, t in enumerate(titles):
        links = " ".join(f"[[{titles[rng.randrange(pages)]}]]" for _ in range(3))
        mention = titles[rng.randrange(pages)]
        body = (f"# {t}\n\n{_para(rng, 30)} Xem {links}. Nhắc {mention} trong văn xuôi.\n\n"
                + "\n\n".join(_para(rng, 25) for _ in range(5)) + "\n\n## Liên quan\n"
                + f"- [[{titles[(i + 1) % pages]}]]\n")
        (wiki / f"{t}.md").write_text(
            f"---\ntype: concept\nstatus: draft\nupdated: '2026-01-01'\naliases:\n- C{i}x\n"
            f"sources:\n- 2026-01-01_raw_{i % max(raws, 1)}\nsummary: {_para(rng, 12)}\n"
            f"tags:\n- type/concept\n---\n\n{body}", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=2000)
    ap.add_argument("--raw", type=int, default=20000)
    args = ap.parse_args()

    from secondbrain import embeddings, wiki
    from secondbrain.wiki.maintenance import autolink
    from secondbrain.wiki.retrieval import search_raw

    with tempfile.TemporaryDirectory() as td:
        v = Path(td)
        t0 = time.perf_counter()
        build(v, args.pages, args.raw)
        rows = [("sinh vault", time.perf_counter() - t0)]

        def timed(label, fn):
            t = time.perf_counter()
            fn()
            rows.append((label, time.perf_counter() - t))

        timed("build_link_sanitize_ctx (lạnh)", lambda: wiki.build_link_sanitize_ctx(v))
        timed("build_link_sanitize_ctx (ấm)", lambda: wiki.build_link_sanitize_ctx(v))
        timed("save_page (guard, trang mới)", lambda: wiki.save_page(
            v, "Trang Bench Mới", "Một đoạn văn xuôi mới hoàn toàn về chủ đề đo quy mô hệ thống.",
            page_type="concept"))
        timed("lint (lần 1)", lambda: wiki.lint(v))
        timed("lint (lần 2)", lambda: wiki.lint(v))
        timed("search BM25 (lần 1, lạnh)", lambda: wiki.search(
            v, "cache truy hồi ngữ cảnh", k=8, use_vector=False))
        timed("search BM25 (lần 2, câu khác)", lambda: wiki.search(
            v, "kiến trúc huấn luyện mô hình", k=8, use_vector=False))
        timed("search_raw", lambda: search_raw(v, "cache truy hồi ngữ cảnh", k=5))
        timed("autolink dry-run", lambda: autolink(v, apply=False))
        import numpy as np
        vecs = np.random.default_rng(0).standard_normal((args.pages, 768)).astype("float32")
        timed("similar_pairs (N×768)", lambda: embeddings.similar_pairs(vecs, 0.9))

    print(f"\n### {args.pages:,} trang · {args.raw:,} note thô\n\n| Đường | Thời gian |\n|---|---|")
    for label, s in rows:
        print(f"| {label} | {s:.2f} s |")


if __name__ == "__main__":
    main()
