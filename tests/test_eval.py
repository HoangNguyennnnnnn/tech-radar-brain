"""Test eval harness (eval.py) — recall đường production + multihop A/B + bench (deterministic)."""

from __future__ import annotations

from pathlib import Path

import pytest
from secondbrain import eval as ev


def test_recall_at_k_loose_match():
    assert ev.recall_at_k(["GraphRAG", "Mem0"], ["graphrag"]) == 1.0        # chuẩn hoá tên
    assert ev.recall_at_k(["A-MEM (Agentic Memory)"], ["A-MEM"]) == 1.0      # substring
    assert ev.recall_at_k(["X"], ["Y"]) == 0.0
    assert ev.recall_at_k(["X"], []) == 0.0                                   # gold rỗng → 0


def test_load_golden_skips_comments(tmp_path: Path):
    f = tmp_path / "g.jsonl"
    f.write_text('# comment\n\n{"question":"q","gold_notes":["A"]}\n'
                 '{"question":"rác","gold_notes":["A"],"status":"invalid"}\n', encoding="utf-8")
    g = ev.load_golden(f)
    assert len(g) == 1 and g[0]["question"] == "q"          # câu đã duyệt là invalid bị bỏ


def test_retrieval_report_measures_query_context_on_a_copy(tmp_path: Path, monkeypatch):
    # Đo ĐÚNG đường production (query_context ghi log.md) → phải chạy trên bản sao vault.
    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "embed", lambda ts, **kw: [[1.0, 0.0] for _ in ts])
    vault = tmp_path / "vault"
    (vault / "_Wiki").mkdir(parents=True)
    for title, body in [("Mem0", "Mem0 là bộ nhớ dài hạn cho agent."),
                        ("Cosine similarity", "Cosine đo góc giữa hai vector.")]:
        (vault / "_Wiki" / f"{title}.md").write_text(
            f"---\ntype: concept\n---\n{body}\n", encoding="utf-8")
    before = {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()}
    golden = [
        {"question": "Mem0 là bộ nhớ gì?", "gold_notes": ["Mem0"], "type": "single-hop"},
        {"question": "Giá cổ phiếu mai?", "gold_notes": [], "type": "abstention"},
    ]
    text = ev.retrieval_report(vault, golden, ks=(1, 5))
    assert {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()} == before
    assert "| 1 | 100.0% | 100.0% |" in text          # abstention không tính vào mẫu số
    assert "- (không có)" in text                       # không câu nào hụt ở k=5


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


def test_generate_golden_from_raw_asks_about_cited_raw_only(tmp_path: Path, monkeypatch):
    # Golden sinh từ CHỮ WIKI thiên vị wiki (longctx 2026-12-02) → sinh từ NGUỒN THÔ, gold_notes =
    # trang trích nguồn đó. Nguồn chưa trang nào trích / note nhạy cảm không được dùng.
    inbox, wd = tmp_path / "00_Inbox", tmp_path / "_Wiki"
    inbox.mkdir()
    wd.mkdir()
    body = "Paper này đo recall@5 đạt 91.2% trên HotpotQA. " * 20
    (inbox / "paper.md").write_text(f"---\ncreated: x\n---\n{body}\n", encoding="utf-8")
    (inbox / "mo-coi.md").write_text(f"---\ncreated: x\n---\n{body}\n", encoding="utf-8")
    (inbox / "kin.md").write_text(f"---\ntags: [confidential]\n---\n{body}\n", encoding="utf-8")
    (wd / "Recall.md").write_text("---\ntype: concept\nsources: [paper, kin]\n---\nThân.\n",
                                  encoding="utf-8")
    seen: list[str] = []

    def fake(prompt: str, **_kw) -> str:
        seen.append(prompt)
        return '{"question": "Recall@5 trên HotpotQA là bao nhiêu?", "answer": "91.2%"}'

    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", fake)
    items = ev.generate_golden(tmp_path, n=5, from_raw=True, seed=1)
    assert len(items) == 1 and len(seen) == 1      # chỉ nguồn được trích, không nhạy cảm
    it = items[0]
    assert it["gold_notes"] == ["Recall"] and it["origin"] == "raw" and it["source"] == "paper"
    assert "Paper này đo recall@5" in seen[0] and it["status"] == "draft"
