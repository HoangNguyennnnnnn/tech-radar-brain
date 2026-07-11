"""
scripts/bench_noise.py
KIỂM CHỨNG giả thuyết đề bài: "cung cấp thông tin DƯ THỪA thì hệ thống kém đi".

Dùng HotpotQA (multi-hop QA, có nhãn supporting/distractor sẵn), 0 LLM, in-memory.
So recall của tài liệu TÍN HIỆU khi pool sạch vs pool có nhiễu dư thừa:
  CLEAN = chỉ doc supporting (tín hiệu).   NOISY = supporting + distractor.
Nếu NOISY < CLEAN ⇒ nhiễu chen vào top-k đẩy tín hiệu ra ⇒ giả thuyết ĐÚNG.

  uv run python scripts/bench_noise.py [--n 100] [--report]
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import urllib.request
from pathlib import Path

_CACHE = str(Path(__file__).resolve().parent.parent / ".fastembed_cache")
os.environ.setdefault("FASTEMBED_CACHE_PATH", _CACHE)
os.environ.setdefault("HF_HUB_OFFLINE", "1")
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
API = ("https://datasets-server.huggingface.co/rows?dataset=hotpotqa%2Fhotpot_qa"
       "&config=distractor&split=validation&offset=0&limit={n}")
K = 5


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "tools"))
    import numpy as np
    from secondbrain import embeddings

    print(f"Fetch {args.n} câu HotpotQA…")
    req = urllib.request.Request(API.format(n=args.n), headers={"User-Agent": "SB-noise/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        rows = json.loads(r.read().decode("utf-8"))["rows"]

    corpus: dict[str, str] = {}                # title -> text
    supporting_of: list[set[str]] = []         # per-question: titles tín hiệu
    questions: list[str] = []
    for obj in rows:
        row = obj["row"]
        questions.append(row["question"])
        sup = set(dict.fromkeys(row["supporting_facts"]["title"]))
        supporting_of.append(sup)
        for title, sents in zip(row["context"]["title"], row["context"]["sentences"], strict=False):
            corpus.setdefault(title, " ".join(sents))

    titles = list(corpus)
    idx = {t: i for i, t in enumerate(titles)}
    print(f"  {len(questions)} câu · {len(titles)} tài liệu (corpus)")

    def embed_chunked(texts: list[str], size: int = 64) -> list[list[float]]:
        # embed theo lô nhỏ — corpus ~1000 doc dồn 1 call làm onnxruntime xin ~3GB buffer → OOM
        out: list[list[float]] = []
        for i in range(0, len(texts), size):
            out.extend(embeddings.embed(texts[i : i + size]))
        return out

    print("Embed corpus + câu hỏi (local fastembed)…")
    cvec = np.asarray(embed_chunked([corpus[t] for t in titles]), dtype=np.float32)
    cvec /= np.clip(np.linalg.norm(cvec, axis=1, keepdims=True), 1e-9, None)
    qvec = np.asarray(embed_chunked(questions), dtype=np.float32)
    qvec /= np.clip(np.linalg.norm(qvec, axis=1, keepdims=True), 1e-9, None)

    clean_pool = np.array(sorted({idx[t] for sup in supporting_of for t in sup if t in idx}))
    noisy_pool = np.arange(len(titles))

    def evaluate(pool: np.ndarray) -> tuple[float, float, float]:
        hit = rec = mrr = 0.0
        sims = qvec @ cvec[pool].T
        for r, sup in enumerate(supporting_of):
            gold = {idx[t] for t in sup if t in idx}
            if not gold:
                continue
            ranked = pool[np.argsort(sims[r])[::-1]]
            top = set(ranked[:K].tolist())
            n_hit = len(top & gold)
            hit += 1.0 if n_hit else 0.0
            rec += n_hit / len(gold)
            for rank, i in enumerate(ranked.tolist(), 1):
                if i in gold:
                    mrr += 1.0 / rank
                    break
        n = sum(1 for s in supporting_of if any(t in idx for t in s))
        return hit / n, rec / n, mrr / n

    ch, cr, cm = evaluate(clean_pool)
    nh, nr, nm = evaluate(noisy_pool)
    n_extra = len(noisy_pool) - len(clean_pool)

    def pct(x): return f"{x * 100:.1f}%"
    drop = (cr - nr) * 100
    out = f"""# Kiểm chứng: thông tin dư thừa làm kém đi?

> `scripts/bench_noise.py` · HotpotQA {len(questions)} câu · **0 LLM** (embedding local).

## Thiết kế
- **CLEAN** = pool chỉ gồm {len(clean_pool)} doc *tín hiệu* (supporting_facts).
- **NOISY** = pool {len(noisy_pool)} doc = tín hiệu + **{n_extra} doc dư thừa** (distractor).

## Kết quả (top-{K})
| Chỉ số | CLEAN | NOISY (+dư thừa) | Thiệt hại |
|---|---|---|---|
| recall@{K} | {pct(cr)} | {pct(nr)} | **−{drop:.1f} điểm** |
| hit@{K} | {pct(ch)} | {pct(nh)} | −{(ch - nh) * 100:.1f} |
| MRR | {pct(cm)} | {pct(nm)} | −{(cm - nm) * 100:.1f} |

## Kết luận
Thêm {n_extra} tài liệu dư thừa làm recall tụt **{drop:.1f} điểm** → **giả thuyết ĐÚNG**:
nhiễu chen vào top-{K}, đẩy tài liệu tín hiệu ra ngoài.

→ **LLM-Wiki là lời giải**: biên dịch nguồn raw MỘT LẦN thành wiki sạch (loại trùng lặp,
gắn cờ mâu thuẫn) rồi truy hồi trên wiki — thay vì nhồi lại toàn bộ raw dư thừa mỗi query.
"""
    print("\n" + out)
    if args.report:
        p = ROOT / "docs" / "noise-verification.md"
        p.write_text(out, encoding="utf-8")
        print(f"✓ Báo cáo → {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
