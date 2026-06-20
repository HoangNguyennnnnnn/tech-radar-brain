"""Test wiki.py — LLM-Wiki core (markdown-first, 0 Neo4j)."""

from __future__ import annotations

from pathlib import Path

from secondbrain import wiki


def _page(vault: Path, name: str, body: str, **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-06-19", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


def test_log_event_and_recent(tmp_path: Path):
    wiki.log_event(tmp_path, "ingest", "Knowledge Graph", "→ created")
    wiki.log_event(tmp_path, "query", "what is rag")
    heads = wiki.recent_log(tmp_path, n=5)
    assert len(heads) == 2
    assert heads[0].startswith("## [") and "ingest | Knowledge Graph" in heads[0]


def test_search_bm25(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "GraphRAG combines knowledge graph and retrieval generation.")
    _page(tmp_path, "PageRank", "PageRank ranks pages by link importance for search engines.")
    hits = wiki.search(tmp_path, "knowledge graph retrieval", k=5, use_vector=False)
    assert hits
    assert hits[0].title == "GraphRAG"


def test_rebuild_index(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "Synthesis page.", source_count=3)
    text = wiki.rebuild_index(tmp_path)
    assert "[[GraphRAG]]" in text
    assert wiki.index_path(tmp_path).exists()
    assert "3 nguồn" in text


def test_lint_detects_orphan_and_broken(tmp_path: Path):
    # A links to B (exists) and to Ghost (missing). B has no inbound except from A.
    _page(tmp_path, "A", "See [[B]] and [[Ghost]].")
    _page(tmp_path, "B", "Standalone page.")
    rep = wiki.lint(tmp_path)
    assert rep.total_pages == 2
    assert any("Ghost" in x for x in rep.broken_links)
    assert "A" in rep.orphans          # A has no inbound link
    assert "B" not in rep.orphans      # B is linked from A


def test_lint_missing_xref(tmp_path: Path):
    # A nhắc "PageRank" trong text nhưng không [[link]]; B tên PageRank tồn tại.
    _page(tmp_path, "GraphRAG", "GraphRAG borrows from PageRank to rank nodes.")
    _page(tmp_path, "PageRank", "PageRank ranks by link importance.")
    rep = wiki.lint(tmp_path)
    assert any("PageRank" in x and "GraphRAG" in x for x in rep.missing_xrefs)


def test_lint_missing_pages(tmp_path: Path):
    # 2 trang cùng link [[Mystery]] (chưa tồn tại) → đề xuất tạo trang.
    _page(tmp_path, "A", "ref [[Mystery]] here")
    _page(tmp_path, "B", "also [[Mystery]] there")
    rep = wiki.lint(tmp_path)
    assert any("Mystery" in x for x in rep.missing_pages)


def test_save_page_then_query_index_first(tmp_path: Path):
    res = wiki.save_page(tmp_path, "RAG vs GraphRAG", "So sánh retrieval augmented generation.")
    assert res["action"] == "created"
    assert (tmp_path / "_Wiki" / "RAG vs GraphRAG.md").exists()
    # save_page đã rebuild index → query index-first phải khớp qua summary.
    res2 = wiki.query_context(tmp_path, "retrieval augmented generation", k=5)
    assert res2["found"]
    assert "RAG vs GraphRAG" in [p["title"] for p in res2["pages"]]


def test_ingest_folder_batch(tmp_path: Path, monkeypatch):
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    for i in range(2):
        (raw / f"src{i}.md").write_text(
            f"---\ntags: []\n---\n# Src{i}\n\nNội dung nguồn {i}.", encoding="utf-8"
        )
    import secondbrain.llm as llm

    calls = {"n": 0}

    def fake_complete(prompt):
        calls["n"] += 1
        return "# Trang\n\nTổng hợp."

    monkeypatch.setattr(llm, "complete", fake_complete)
    res = wiki.ingest_folder(tmp_path, "00_Inbox")
    assert res["total"] == 2 and res["ingested"] == 2 and calls["n"] == 2

    # Token-saving: chạy lại → nguồn chưa đổi → bỏ qua, KHÔNG gọi LLM thêm.
    res2 = wiki.ingest_folder(tmp_path, "00_Inbox")
    assert res2["ingested"] == 0 and res2["skipped"] == 2 and calls["n"] == 2


def test_embed_cached_reuses(tmp_path: Path, monkeypatch):
    import secondbrain.embeddings as emb

    calls = {"n": 0}

    def fake_embed(texts, **kw):
        calls["n"] += len(texts)
        return [[float(len(t))] for t in texts]

    monkeypatch.setattr(emb, "embed", fake_embed)
    cache = tmp_path / ".embcache.json"
    v1 = emb.embed_cached(["a", "bb"], cache)
    assert calls["n"] == 2
    v2 = emb.embed_cached(["a", "bb"], cache)        # cached → 0 embed mới
    assert calls["n"] == 2 and v2 == v1
    emb.embed_cached(["a", "ccc"], cache)             # chỉ "ccc" mới
    assert calls["n"] == 3


def test_answer_synthesize_and_fallback(tmp_path: Path, monkeypatch):
    _page(tmp_path, "RAG", "Retrieval augmented generation nối LLM với nguồn ngoài.")
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p: "RAG nối LLM với nguồn. [[RAG]]")
    res = wiki.answer(tmp_path, "RAG là gì")
    assert res["found"] and "[[RAG]]" in res["answer"]

    def boom(p):
        raise RuntimeError("no llm")

    monkeypatch.setattr(llm, "complete", boom)
    res2 = wiki.answer(tmp_path, "RAG là gì")
    assert res2["answer"] is None and res2["pages"]   # fallback trả pages


def test_all_notes_outside_wiki(tmp_path: Path):
    _page(tmp_path, "WikiPage", "in wiki")
    raw = tmp_path / "03_Resources"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "Source.md").write_text("---\ntags: []\n---\n# Source\n\nraw note", encoding="utf-8")
    outside = {n.title for n in wiki.all_notes_outside_wiki(tmp_path)}
    assert "Source" in outside
    assert "WikiPage" not in outside
