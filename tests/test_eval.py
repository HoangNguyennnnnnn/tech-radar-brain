"""Test eval harness (eval.py) — naive RAG + recall + report (deterministic)."""

from __future__ import annotations

from pathlib import Path

import pytest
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


def test_naive_retrieve_hybrid_uses_bm25(monkeypatch):
    """A1-hybrid: BM25 phải ĐỔI thứ hạng so cosine thuần (note chứa từ khoá được kéo lên)."""
    idx = ev.NaiveIndex(
        chunks=["alpha alpha alpha", "beta beta beta", "gamma zebra gamma"],
        sources=["A", "B", "C"],
        vecs=[[1.0, 0.0], [0.7, 0.71], [0.0, 1.0]],
    )
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])   # query gần A
    assert ev.naive_retrieve(idx, "zebra", 3) == ["A", "B", "C"]              # cosine: C cuối
    hyb = ev.naive_retrieve_hybrid(idx, "zebra", 3)
    assert hyb.index("C") < hyb.index("B")            # BM25 'zebra' kéo C VƯỢT B (cosine: C cuối)


def test_report_renders_h2_verdict(monkeypatch):
    monkeypatch.setattr(ev, "eval_qa", lambda v, g, k=8: {
        "n": 2, "k": k, "a1_recall": 0.50, "a2_recall": 0.80,
        "by_type": {"single-hop": 0.80}, "rows": [],
    })
    text = ev.report("x", [{"question": "q", "gold_notes": ["A"]}])
    assert "A2" in text and "80.0%" in text and "ủng hộ H2" in text


def test_inject_dup_noise_pollutes_top1():
    """Bản-trùng (vector y hệt, tên '⟨dup⟩') chiếm top-1 → naive recall@1 tụt."""
    idx = ev.NaiveIndex(chunks=["c"], sources=["Real"], vecs=[[1.0, 0.0]])
    noisy = ev._inject_dup_noise(idx, factor=2)
    assert len(noisy.sources) == 3                       # 1 gốc + 2 bản trùng
    import secondbrain.embeddings as emb  # noqa: PLC0415

    def fake(ts):
        return [[1.0, 0.0] for _ in ts]
    orig = emb.embed
    emb.embed = fake
    try:
        assert ev.naive_retrieve(noisy, "q", 1)[0].startswith("⟨dup")   # bản trùng lên top-1
    finally:
        emb.embed = orig


def test_distinct_ratio_counts_unique_sources():
    scored = [(0.9, "A"), (0.8, "A"), (0.7, "B"), (0.6, "A")]
    assert ev._distinct_ratio(scored, 4) == 0.5          # {A,B}/4 chunk = 2/4
    assert ev._distinct_ratio([], 4) == 0.0


def test_topk_sources_dedups_in_order():
    scored = [(0.9, "A"), (0.85, "A"), (0.8, "B"), (0.7, "C")]
    assert ev._topk_sources(scored, 2) == ["A", "B"]


def _mk_vault(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "Note A.md").write_text("---\ntags: []\n---\n# Note A\n\ngraph rag data\n", "utf-8")
    wiki = tmp_path / "_Wiki"
    wiki.mkdir()
    (wiki / "Note A.md").write_text(
        "---\ntype: concept\nsources: [Note A]\nstatus: evergreen\n---\n# Note A\n\ngraph rag\n",
        "utf-8",
    )
    return tmp_path


def test_compare_full_shape_and_a2_flat_under_noise(tmp_path: Path, monkeypatch):
    """compare_full trả đủ khối; A2 phẳng dưới nhiễu (đọc wiki đã hợp nhất)."""
    import secondbrain.embeddings as emb  # noqa: PLC0415
    monkeypatch.setattr(
        emb, "embed", lambda ts: [[1.0, 0.0] if "graph" in t else [0.0, 1.0] for t in ts]
    )
    vault = _mk_vault(tmp_path)
    golden = [{"question": "graph rag", "gold_notes": ["Note A"], "type": "single-hop"}]
    c = ev.compare_full(vault, golden, ks=(1, 3))
    assert set(c) >= {"recall_by_k", "latency", "corpus", "cost", "redundancy", "noise"}
    assert c["corpus"]["raw_notes"] == 1
    assert c["noise"]["a2_clean"] == c["noise"]["a2_noisy"]                   # A2 phẳng
    # cost: A1 quét nhiều chunk hơn A2 quét trang → nhiều phép/câu hơn (hoặc bằng)
    assert c["cost"]["a1_query_ops"] >= c["cost"]["a2_query_ops"]
    assert c["cost"]["dim"] == 2                                             # embed mock 2 chiều
    text = ev.report_full(vault, golden, ks=(1, 3))
    assert "Recall@k theo k" in text and "Stress-test nhiễu" in text
    assert "Chi phí (cost)" in text and "Quy mô (scale)" in text


def test_compare_full_reuses_prebuilt_index(tmp_path: Path, monkeypatch):
    """Truyền idx sẵn → compare_full KHÔNG gọi build_naive_index lại (tiết kiệm embed)."""
    import secondbrain.embeddings as emb  # noqa: PLC0415
    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    vault = _mk_vault(tmp_path)
    idx = ev.build_naive_index(vault)
    monkeypatch.setattr(
        ev, "build_naive_index", lambda *a, **k: (_ for _ in ()).throw(AssertionError("rebuilt!"))
    )
    c = ev.compare_full(vault, [{"question": "q", "gold_notes": ["Note A"]}], ks=(1,), idx=idx)
    assert c["cost"]["a1_query_ops"] == len(idx.chunks)


def test_compare_multihop_bandit_vs_fifo(tmp_path: Path, monkeypatch):
    """A/B: bandit gặp gold ở bước 1, FIFO ở bước 2 → recall@1 khác, recall@2 bằng."""
    import secondbrain.wiki as w

    def fake_traverse(vault, q, *, max_steps, k, use_bandit, stop_fn):
        order = ["Gold", "Other"] if use_bandit else ["Other", "Gold"]
        return [(t, "body") for t in order], order, 2, False, "search-first"
    monkeypatch.setattr(w, "_traverse", fake_traverse)
    monkeypatch.setattr(w, "iter_wiki_pages", lambda v: [])
    monkeypatch.setattr(w, "_frontier_vectors", lambda vault, q, pages: (None, {}))
    golden = [{"question": "q", "gold_notes": ["Gold"]}, {"question": "q2", "gold_notes": []}]
    c = ev.compare_multihop(tmp_path, golden, budgets=(1, 2))
    assert c["n"] == 1                               # bỏ câu abstention (gold rỗng)
    assert c["arms"]["bandit"]["recall"][1] == 1.0   # bandit gold @1
    assert c["arms"]["fifo"]["recall"][1] == 0.0     # fifo gold @2
    assert c["arms"]["fifo"]["recall"][2] == 1.0
    assert c["arms"]["bandit"]["avg_gold_rank"] == 1.0
    text = ev.report_multihop(tmp_path, golden, budgets=(1, 2))
    assert "Bandit" in text and "Recall@budget" in text


def test_scale_probe_grows_with_factor(tmp_path: Path, monkeypatch):
    """scale_probe: ×N → số chunk (và RAM) nở tuyến tính theo factor."""
    import secondbrain.embeddings as emb  # noqa: PLC0415
    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    monkeypatch.setattr(emb, "cosine", lambda a, b: 1.0)
    vault = _mk_vault(tmp_path)
    idx = ev.build_naive_index(vault)
    sc = ev.scale_probe([{"question": "q"}], idx, factors=(1, 2, 4))
    ns = [r["n_chunks"] for r in sc["rows"]]
    assert ns[1] == 2 * ns[0] and ns[2] == 4 * ns[0]                          # tuyến tính


def test_bench_bm25_prefers_term_match():
    """BM25 harness (cùng tham số prod): doc chứa từ khoá phải điểm cao hơn doc không chứa."""
    docs = [["ai", "agent", "tự", "trị"], ["nấu", "ăn", "món", "việt"], ["ai", "model"]]
    scores = ev._bm25_scores(docs, ["ai", "agent"])
    assert scores[0] > scores[2] > scores[1] == 0.0


def test_bench_rank_of_orders_desc():
    r = ev._rank_of([0.1, 0.9, 0.5])
    assert r[1] == 0 and r[2] == 1 and r[0] == 2


def test_bench_loaders_parse_mocked_rows(monkeypatch):
    """Loader HotpotQA/XQuAD: parse đúng gold + pool corpus dedup (mock fetch, offline)."""
    hotpot_rows = [{
        "question": "Ai sáng lập X?",
        "supporting_facts": {"title": ["A", "B", "A"]},
        "context": {"title": ["A", "B", "C"],
                    "sentences": [["A1.", "A2."], ["B1."], ["C1."]]},
    }]
    xquad_rows = [
        {"question": "Thủ đô VN?", "context": "Hà Nội là thủ đô của Việt Nam."},
        {"question": "Sông nào dài?", "context": "Hà Nội là thủ đô của Việt Nam."},
    ]

    def fake_fetch(ds, cfg, split, n):
        return hotpot_rows if "hotpot" in ds else xquad_rows

    monkeypatch.setattr(ev, "_fetch_rows", fake_fetch)
    q, g, corpus = ev._load_hotpot(1)
    assert g == [["A", "B"]] and set(corpus) == {"A", "B", "C"}
    assert corpus["A"][1] == "A1. A2."
    q2, g2, corpus2 = ev._load_xquad_vi(2)
    assert len(corpus2) == 1                       # 2 câu cùng đoạn → dedup còn 1 doc
    assert g2[0] == g2[1]                          # cùng gold id


def test_bench_loader_jsquad_ja(monkeypatch):
    """JSQuAD: bỏ is_impossible, dedup cùng đoạn, title lấy từ row (JA không dấu cách)."""
    rows = [
        {"id": "a-1", "title": "富士山", "question": "富士山の高さは？",
         "context": "富士山は日本一高い山である。標高3776メートル。", "is_impossible": False},
        {"id": "a-2", "title": "富士山", "question": "どこにある？",
         "context": "富士山は日本一高い山である。標高3776メートル。", "is_impossible": False},
        {"id": "a-3", "title": "東京", "question": "?", "context": "東京は首都。",
         "is_impossible": True},
    ]
    monkeypatch.setattr(ev, "_fetch_rows", lambda ds, cfg, split, n: rows)
    q, g, corpus = ev._load_jsquad_ja(10)
    assert len(q) == 2 and len(corpus) == 1        # bỏ is_impossible + dedup cùng đoạn
    assert g[0] == g[1]
    assert next(iter(corpus.values()))[0] == "富士山"


def test_bench_public_rejects_unknown_set():
    """--sets sai tên phải fail NGAY (trước khi tải data/embed) với danh sách hợp lệ."""
    with pytest.raises(ValueError, match="jsquad-ja"):
        ev.bench_public(n=1, sets="hotpot,tieng-phap")
