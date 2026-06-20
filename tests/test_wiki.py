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


def test_tok_keeps_unicode_multilingual():
    # BM25 tokenizer phải giữ tiếng Việt (dấu) + tiếng Nhật, không chặt cụt thành ASCII.
    toks = wiki._tok("Trí tuệ nhân tạo")
    assert "trí" in toks and "tuệ" in toks          # không bị cắt thành 'tr'/'tu'
    assert wiki._tok("検索拡張生成")                  # tiếng Nhật → có token, không rỗng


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


def test_index_summary_is_prose_not_title_echo(tmp_path: Path):
    # Summary trong index phải là CÂU prose đầu, KHÔNG lặp lại tiêu đề (H1).
    _page(tmp_path, "GraphRAG", "Kỹ thuật kết hợp knowledge graph với retrieval generation.")
    text = wiki.rebuild_index(tmp_path)
    line = next(ln for ln in text.splitlines() if "[[GraphRAG]]" in ln)
    assert "Kỹ thuật kết hợp" in line          # có câu mô tả thật
    assert line.strip() != "- [[GraphRAG]] — GraphRAG"   # không phải chỉ echo tên


def test_lint_detects_orphan_and_broken(tmp_path: Path):
    # A links to B (exists) and to Ghost (missing). B has no inbound except from A.
    _page(tmp_path, "A", "See [[B]] and [[Ghost]].")
    _page(tmp_path, "B", "Standalone page.")
    rep = wiki.lint(tmp_path)
    assert rep.total_pages == 2
    assert any("Ghost" in x for x in rep.broken_links)
    assert "A" in rep.orphans          # A has no inbound link
    assert "B" not in rep.orphans      # B is linked from A


def test_lint_flags_unreviewed_writeback(tmp_path: Path):
    # type=note (LLM tự viết) + draft → cần review. concept draft / note evergreen → bỏ qua.
    wiki.write_page(tmp_path, "Câu trả lời tự lưu", "Nội dung LLM viết.", page_type="note")
    wiki.write_page(tmp_path, "Khái niệm nguồn", "Từ nguồn.", page_type="concept")
    wiki.write_page(tmp_path, "Đã duyệt", "Đã đọc.", page_type="note", status="evergreen")
    rep = wiki.lint(tmp_path)
    assert "Câu trả lời tự lưu" in rep.unreviewed_writeback
    assert "Khái niệm nguồn" not in rep.unreviewed_writeback   # concept = nạp-từ-nguồn, khác
    assert "Đã duyệt" not in rep.unreviewed_writeback          # đã promote evergreen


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


def test_ingest_splits_into_multiple_linked_pages(tmp_path: Path, monkeypatch):
    # 1 nguồn → NHIỀU trang wiki nối nhau bằng [[link]] 2 chiều (đúng LLM-Wiki).
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    src = raw / "s.md"
    src.write_text("---\ntags: []\n---\n# S\n\nGraphRAG dùng Neo4j.", encoding="utf-8")
    import secondbrain.llm as llm

    out = (
        "=== PAGE: GraphRAG ===\n"
        "GraphRAG là kỹ thuật retrieval trên graph. Liên quan [[Neo4j]].\n"
        "=== PAGE: Neo4j ===\n"
        "Neo4j là graph database. Dùng trong [[GraphRAG]].\n"
    )
    monkeypatch.setattr(llm, "complete", lambda p: out)
    res = wiki.ingest(tmp_path, src)
    assert {w["title"] for w in res["pages"]} == {"GraphRAG", "Neo4j"}     # tách 2 trang
    assert "[[Neo4j]]" in wiki.load_note(tmp_path / "_Wiki" / "GraphRAG.md").body
    assert "[[GraphRAG]]" in wiki.load_note(tmp_path / "_Wiki" / "Neo4j.md").body  # 2 chiều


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


def test_embed_cache_keyed_by_model(tmp_path: Path, monkeypatch):
    # Đổi SB_EMBEDDING_MODEL → KHÔNG được tái dùng vector model cũ (khác số chiều → hỏng).
    import secondbrain.embeddings as emb

    calls = {"n": 0}

    def fake_embed(texts, **kw):
        calls["n"] += len(texts)
        return [[1.0] for _ in texts]

    monkeypatch.setattr(emb, "embed", fake_embed)
    cache = tmp_path / ".embcache.json"

    class S1:
        embedding_model = "model-A"

    monkeypatch.setattr(emb, "get_settings", lambda: S1)
    emb.embed_cached(["x"], cache)
    assert calls["n"] == 1

    class S2:
        embedding_model = "model-B"

    monkeypatch.setattr(emb, "get_settings", lambda: S2)
    emb.embed_cached(["x"], cache)                     # cùng text, khác model → embed lại
    assert calls["n"] == 2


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


def test_ingest_strips_double_frontmatter(tmp_path: Path, monkeypatch):
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    src = raw / "s.md"
    src.write_text("---\ntags: []\n---\n# S\n\nnội dung nguồn", encoding="utf-8")
    import secondbrain.llm as llm

    # LLM lỡ trả kèm frontmatter dù bị cấm → ingest phải bóc, không để frontmatter kép.
    monkeypatch.setattr(
        llm, "complete", lambda p: "---\ntype: bịa\n---\n# Trang\n\nThân bài đã tổng hợp."
    )
    res = wiki.ingest(tmp_path, src)
    raw_text = Path(res["page"]).read_text(encoding="utf-8")
    assert raw_text.count("---") == 2          # chỉ 1 khối frontmatter (mở + đóng)
    assert "type: bịa" not in raw_text         # frontmatter LLM bịa đã bị bóc
    loaded = wiki.load_note(Path(res["page"]))
    assert loaded.meta.get("type") == "concept" and "Thân bài" in loaded.body


def test_ingest_verify_recovers_lost_fact(tmp_path: Path, monkeypatch):
    # WiCER: blind compile làm RỚT fact → probe phát hiện → pin → recompile phục hồi.
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    src = raw / "vn.md"
    src.write_text("---\ntags: []\n---\n# VN\n\nThủ đô Việt Nam là Hà Nội.", encoding="utf-8")
    import secondbrain.llm as llm

    def fake(prompt):
        if "Sinh 1 câu hỏi kiểm tra" in prompt:          # probe
            return "Thủ đô Việt Nam là gì?"
        if "Chấm điểm" in prompt:                          # judge: đủ fact thì 5, thiếu thì 1
            return "5" if "Hà Nội" in prompt else "1"
        if "Fact nào bị thiếu" in prompt:                  # diagnose
            return "- Thủ đô Việt Nam là Hà Nội"
        if "BẮT BUỘC giữ" in prompt:                       # recompile (có pin)
            return "# Việt Nam\n\nQuốc gia Đông Nam Á. Thủ đô là Hà Nội."
        return "# Việt Nam\n\nQuốc gia Đông Nam Á."        # blind compile (thiếu fact)

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.ingest(tmp_path, src, verify=True)
    page = Path(res["page"]).read_text(encoding="utf-8")
    assert "Hà Nội" in page                                # fact bị mất đã phục hồi
    assert res["verify"]["iters"] == 1 and res["verify"]["pinned"]
    assert res["verify"]["scores"] == [1, 5]               # trượt → pin → đạt


def test_safe_title_sanitizes_illegal_chars(tmp_path: Path):
    # Ký tự cấm Windows phải bị thay, Unicode (tiếng Việt) giữ nguyên.
    assert wiki.safe_title("RAG: A Survey") == "RAG- A Survey"
    assert wiki.safe_title('a/b\\c:d*e?f"g|h<i>j') == "a-b-c-d-e-f-g-h-i-j"
    assert wiki.safe_title("  Trí tuệ nhân tạo  ") == "Trí tuệ nhân tạo"
    assert wiki.safe_title("trailing...") == "trailing"
    assert wiki.safe_title("CON").startswith("_")     # reserved device name
    assert wiki.safe_title("") == "untitled"


def test_write_page_sanitizes_title_no_crash(tmp_path: Path):
    # Title có ':' '/' '|' từng làm OSError trên Windows → giờ phải ghi được + link khớp file.
    res = wiki.write_page(tmp_path, "GPT-4o: Vision/Audio | Notes", "thân bài")
    assert res["action"] == "created"
    assert res["title"] == "GPT-4o- Vision-Audio - Notes"      # title trả về = đã sanitize
    assert (tmp_path / "_Wiki" / f"{res['title']}.md").exists()  # filename khớp [[wikilink]]


def test_query_context_full_body_returns_page_body(tmp_path: Path):
    long_body = "Khởi đầu. " + "nội dung dài " * 60      # > 200 ký tự
    _page(tmp_path, "RAG", long_body)
    wiki.rebuild_index(tmp_path)
    res = wiki.query_context(tmp_path, "nội dung dài", k=3, full_body=True)
    body = res["pages"][0]["body"]
    assert len(body) > 200 and "nội dung dài" in body        # full page, không phải snippet 200


def test_answer_feeds_full_page_not_snippet(tmp_path: Path, monkeypatch):
    # Câu khác biệt nằm SAU mốc 200 ký tự → chỉ lọt vào prompt nếu answer đọc full body.
    tail = "ĐIỂM_MẤU_CHỐT_CUỐI_TRANG"
    _page(tmp_path, "RAG", "mở đầu " * 50 + tail)
    wiki.rebuild_index(tmp_path)
    import secondbrain.llm as llm

    captured = {}

    def cap(prompt):
        captured["p"] = prompt
        return "trả lời [[RAG]]"

    monkeypatch.setattr(llm, "complete", cap)
    res = wiki.answer(tmp_path, "RAG")
    assert res["found"] and tail in captured["p"]            # full page tới được LLM


def test_wiki_and_link_caches_do_not_thrash(tmp_path: Path, monkeypatch):
    # Regression: link cache và wiki cache TÁCH file → gọi find_related KHÔNG xoá vector wiki.
    _page(tmp_path, "GraphRAG", "graph retrieval augmented generation " * 20)
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "n.md").write_text("---\ntags: []\n---\n# N\n\nmột note raw bất kỳ", encoding="utf-8")

    import secondbrain.embeddings as emb

    calls = {"n": 0}

    def counting(texts, **kw):
        calls["n"] += len(texts)
        return [[float(len(t)), 1.0] for t in texts]

    monkeypatch.setattr(emb, "embed", counting)
    from secondbrain import linking, vault_io

    wiki.search(tmp_path, "graph retrieval", k=3)            # embed trang wiki + query
    note = vault_io.load_note(raw / "n.md")
    linking.find_related(note, tmp_path)                     # KHÔNG được evict cache wiki
    before = calls["n"]
    wiki.search(tmp_path, "graph retrieval", k=3)            # trang wiki vẫn cached
    assert calls["n"] == before + 1                          # +1 = chỉ embed lại query, 0 trang


def test_all_notes_outside_wiki(tmp_path: Path):
    _page(tmp_path, "WikiPage", "in wiki")
    raw = tmp_path / "03_Resources"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "Source.md").write_text("---\ntags: []\n---\n# Source\n\nraw note", encoding="utf-8")
    outside = {n.title for n in wiki.all_notes_outside_wiki(tmp_path)}
    assert "Source" in outside
    assert "WikiPage" not in outside
