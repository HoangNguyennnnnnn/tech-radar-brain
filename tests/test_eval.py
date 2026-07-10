"""Test eval harness (eval.py) — naive RAG + recall + report (deterministic)."""

from __future__ import annotations

from pathlib import Path

from secondbrain import eval as ev


def test_chunk_overlap():
    text = " ".join(str(i) for i in range(120))
    chunks = ev._chunk(text, size=50, overlap=10)
    assert len(chunks) >= 2
    assert chunks[0].split()[0] == "0"                 # bắt đầu từ từ đầu
    assert chunks[1].split()[0] == "40"                # step = size - overlap = 40


def test_recall_at_k_loose_match():
    assert ev.recall_at_k(["GraphRAG", "Mem0"], ["graphrag"]) == 1.0        # chuẩn hoá tên
    assert ev.recall_at_k(["A-MEM (Agentic Memory)"], ["A-MEM"]) == 1.0      # substring
    assert ev.recall_at_k(["X"], ["Y"]) == 0.0
    assert ev.recall_at_k(["X"], []) == 0.0                                   # gold rỗng → 0


def test_load_golden_skips_comments(tmp_path: Path):
    f = tmp_path / "g.jsonl"
    f.write_text('# comment\n\n{"question":"q","gold_notes":["A"]}\n', encoding="utf-8")
    g = ev.load_golden(f)
    assert len(g) == 1 and g[0]["question"] == "q"


def test_naive_retrieve_ranks_by_chunk_cosine(tmp_path: Path, monkeypatch):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "Note A.md").write_text("---\ntags: []\n---\n# Note A\n\ngraph rag data\n", "utf-8")
    (inbox / "Note B.md").write_text("---\ntags: []\n---\n# Note B\n\ncooking recipe\n", "utf-8")
    import secondbrain.embeddings as emb
    monkeypatch.setattr(
        emb, "embed", lambda ts: [[1.0, 0.0] if "graph" in t else [0.0, 1.0] for t in ts]
    )
    idx = ev.build_naive_index(tmp_path)
    got = ev.naive_retrieve(idx, "graph rag", k=2)
    assert got[0] == "Note A"                          # chunk gần query nhất → note nguồn lên đầu


def test_report_renders_h2_verdict(monkeypatch):
    monkeypatch.setattr(ev, "eval_qa", lambda v, g, k=8: {
        "n": 2, "k": k, "a1_recall": 0.50, "a2_recall": 0.80,
        "by_type": {"single-hop": 0.80}, "rows": [],
    })
    text = ev.report("x", [{"question": "q", "gold_notes": ["A"]}])
    assert "A2" in text and "80.0%" in text and "ủng hộ H2" in text
