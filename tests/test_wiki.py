"""Test wiki.py — LLM-Wiki core (markdown-first, 0 Neo4j)."""

from __future__ import annotations

from pathlib import Path

from secondbrain import vault_io, wiki


def _page(vault: Path, name: str, body: str, **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-06-19", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


def test_page_vectors_no_thrash_across_page_filters(tmp_path: Path, monkeypatch):
    # Bug thrash: search cache MỌI trang (gồm moc); evolve/dedupe loại moc → chung
    # .embcache.json, prune ĐÈ nhau → re-embed trang nav mỗi vòng. Fix: cache full set ổn định.
    from secondbrain import embeddings
    _page(tmp_path, "Map", "map body", type="moc")
    _page(tmp_path, "A", "concept a body")
    calls = {"n": 0}

    def _fake(texts, **k):
        calls["n"] += 1
        return [[float(len(t)), 1.0] for t in texts]      # vector giả ổn định theo text

    monkeypatch.setattr(embeddings, "embed", _fake)
    wiki._page_vectors(tmp_path, wiki.iter_wiki_pages(tmp_path))       # cache đầy {Map, A}
    _page(tmp_path, "B", "concept b body")                            # thêm trang mới → 1 miss
    non_nav = [p for p in wiki.iter_wiki_pages(tmp_path) if str(p.meta.get("type")) != "moc"]
    wiki._page_vectors(tmp_path, non_nav)                             # caller loại Map (như evolve)
    n_after = calls["n"]
    wiki._page_vectors(tmp_path, wiki.iter_wiki_pages(tmp_path))      # full lại
    assert calls["n"] == n_after     # Map KHÔNG bị prune → 0 embed thêm (bản cũ re-embed → FAIL)


def test_measure_input_cost_fields(tmp_path: Path):
    """measure() đo chi phí nhập liệu: raw_notes, sources_total, đòn bẩy nguồn/trang."""
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    for i in range(3):
        (inbox / f"raw{i}.md").write_text("---\ntags: []\n---\n# r\n\nx\n", encoding="utf-8")
    wiki.write_page(tmp_path, "P1", "a", sources=["s1", "s2"], page_type="concept")
    wiki.write_page(tmp_path, "P2", "b", sources=["s3"], page_type="concept")
    m = wiki.measure(tmp_path)
    assert m.raw_notes == 3
    assert m.sources_total == 3                       # 2 + 1
    assert m.avg_sources_per_page == 1.5              # 3 nguồn / 2 trang
    assert "Chi phí nhập liệu" in wiki.measure_report(tmp_path)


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


def test_tok_drops_vietnamese_stopwords():
    # Từ chức năng/động từ phổ biến tiếng Việt phải bị lọc → query bám TỪ NỘI DUNG, bớt nhiễu.
    toks = wiki._tok("MediaCrawler có gì đáng học không")
    assert "mediacrawler" in toks
    assert not ({"có", "gì", "học", "không"} & set(toks))   # stopword Việt bị loại


def test_build_persona_synthesizes_from_vault(tmp_path: Path, monkeypatch):
    _page(tmp_path, "GraphRAG", "Đồ thị tri thức cho RAG.")
    _page(tmp_path, "Crypto Roadmap", "Lộ trình blockchain.")
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "quyet-dinh.md").write_text(
        "---\ntags: []\n---\n# Quyết định dùng markdown\n\nƯu tiên rẻ và đơn giản.\n",
        encoding="utf-8",
    )
    import secondbrain.llm as llm
    captured = {}

    def fake(prompt, **kwargs):
        captured["p"] = prompt
        return "# Hồ sơ chủ nhân\n\n## Lĩnh vực quan tâm & chuyên môn\n- GraphRAG, crypto."

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.build_persona(tmp_path)
    assert res["pages_seen"] >= 2 and res["inbox_seen"] >= 1
    assert "Lĩnh vực quan tâm" in wiki.load_persona(tmp_path)       # đã ghi _Persona.md
    assert "GraphRAG" in captured["p"] and "markdown" in captured["p"]  # bằng chứng vault → prompt


def test_build_persona_only_if_draft_respects_finalized(tmp_path: Path, monkeypatch):
    # Người dùng chốt tay (status != draft) → auto-update nightly KHÔNG đè.
    meta = tmp_path / "_Wiki" / "_meta"
    meta.mkdir(parents=True, exist_ok=True)
    (meta / "_Persona.md").write_text(
        "---\ntype: persona\nstatus: evergreen\n---\n# Hồ sơ chốt tay\n", encoding="utf-8"
    )
    import secondbrain.llm as llm

    def boom(_):
        raise AssertionError("KHÔNG được gọi LLM khi persona đã chốt")

    monkeypatch.setattr(llm, "complete", boom)
    res = wiki.build_persona(tmp_path, only_if_draft=True)
    assert res["action"] == "skipped"
    assert "chốt tay" in wiki.load_persona(tmp_path)               # giữ nguyên bản người dùng


def test_search_bm25(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "GraphRAG combines knowledge graph and retrieval generation.")
    _page(tmp_path, "PageRank", "PageRank ranks pages by link importance for search engines.")
    hits = wiki.search(tmp_path, "knowledge graph retrieval", k=5, use_vector=False)
    assert hits
    assert hits[0].title == "GraphRAG"


def test_search_title_boost_prefers_named_page(tmp_path: Path):
    # Cùng thân bài, trang có TÊN = khái niệm phải xếp trên (thưởng khớp-tiêu-đề → tìm đúng trang).
    body = "Đây là công cụ lưu embedding để tìm kiếm ngữ nghĩa, dùng vector database."
    _page(tmp_path, "Vector Database", body)      # tên = đúng khái niệm cần tìm
    _page(tmp_path, "Ghi chú của tôi", body)       # cùng thân bài, tên không khớp
    hits = wiki.search(tmp_path, "vector database", k=5, use_vector=False)
    assert hits[0].title == "Vector Database"


def test_name_bonus_mentioned_page_is_subject_longest_match_wins():
    # Golden thật: 'Mem0 ra quyết định gì…' xếp trang Mem0 hạng 5 — tên ngắn chìm trong câu dài
    # (1/6 từ query). Nhắc ĐỦ tên → sàn _MENTION; tên bị tên dài hơn bao trùm ('RAG' ⊂ 'Agentic
    # RAG', 'Cryptocurrency' ⊂ alias 'Cryptocurrency Wallet') thì không được sàn.
    from secondbrain.wiki.retrieval import _MENTION, _name_bonus, _tok

    q = _tok("Mem0 ra quyết định gì khi ghi một fact mới?")
    mem0, other = _name_bonus(q, [["Mem0"], ["Tool — Memory Evolution"]])
    assert mem0 == _MENTION and other == 0.0
    q = _tok("Agentic RAG khác Modular RAG ở kiến trúc nào?")
    agentic, modular, rag = _name_bonus(q, [["Agentic RAG"], ["Modular RAG"], ["RAG"]])
    assert agentic == modular == _MENTION and rag < _MENTION
    q = _tok("What kinds of cryptocurrency wallet exist?")
    wallet, coin = _name_bonus(q, [["Ví tiền mã hóa", "Cryptocurrency Wallet"], ["Cryptocurrency"]])
    assert wallet == _MENTION and coin < _MENTION
    assert _name_bonus([], [["X"]]) == [0.0]


def test_search_boosts_page_whose_SOURCE_matches_query(tmp_path: Path):
    # Điểm yếu #1: trang wiki là bản ĐÃ NẤU nên chữ trong paper không còn nguyên trên trang. Đo
    # thật (`sb eval raw`): hỏi bằng câu lấy từ nguồn chỉ hit@1 60%. Nay query khớp NỘI DUNG NGUỒN
    # sẽ nâng trang biên dịch từ nguồn đó (provenance-aware retrieval).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "paper.md").write_text(
        "---\ntags: []\n---\n# Paper\n\nSIMD-aware weight packing cho ARM NEON 128-bit.\n",
        encoding="utf-8")
    _page(tmp_path, "Trang từ nguồn", "Diễn giải tiếng Việt, không nhắc cụm gốc.",
          sources=["paper"])
    _page(tmp_path, "Trang khác", "Một trang nói về đóng gói và bộ nhớ nói chung.")
    wiki.rebuild_index(tmp_path)

    q = "SIMD-aware weight packing NEON"
    hits = wiki.search(tmp_path, q, k=5, use_vector=False)
    assert hits and hits[0].title == "Trang từ nguồn"          # nhờ khớp NGUỒN
    off = wiki.search(tmp_path, q, k=5, use_vector=False, source_weight=0.0)
    assert not off or off[0].title != "Trang từ nguồn"         # tắt thưởng → không nổi lên
    from secondbrain.wiki.retrieval import _source_bonus

    pages = [p for p in wiki.iter_wiki_pages(tmp_path)]
    sb = _source_bonus(tmp_path, pages, wiki._tok(q))
    got = {p.title: b for p, b in zip(pages, sb, strict=False)}
    assert got["Trang từ nguồn"] > 0 and got["Trang khác"] == 0


def test_search_verbatim_quote_from_source_beats_topical_page(tmp_path: Path):
    # "Tôi nhớ đã đọc CÂU NÀY ở đâu đó" — dán nguyên văn 1 câu trong nguồn. Trùng nguyên văn là
    # bằng chứng provenance gần như chắc chắn nên phải thắng trang chỉ ĐÚNG CHỦ ĐỀ (giàu từ khoá).
    from secondbrain.wiki.retrieval import _source_bonus

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    quote = "Atomic Memory gives agents runtime memory that is searchable and correctable."
    (inbox / "blog.md").write_text(f"---\ntags: []\n---\n# Blog\n\n{quote}\n", encoding="utf-8")
    _page(tmp_path, "Trang biên dịch từ blog", "Ghi chép lại ý chính bằng tiếng Việt.",
          sources=["blog"])
    _page(tmp_path, "Bộ nhớ agent", "memory memory agents runtime searchable correctable memory "
                                    "agents memory runtime searchable correctable agents memory.")
    wiki.rebuild_index(tmp_path)

    hits = wiki.search(tmp_path, quote, k=5, use_vector=False)
    assert hits and hits[0].title == "Trang biên dịch từ blog"
    pages = list(wiki.iter_wiki_pages(tmp_path))
    bonus = dict(zip([p.title for p in pages],
                     _source_bonus(tmp_path, pages, wiki._tok(quote), quote), strict=False))
    assert bonus["Trang biên dịch từ blog"] > 1.0     # thưởng TRÍCH NGUYÊN VĂN, không phải BM25

    # Cụm NGẮN trùng nguyên văn là chuyện thường ngày → KHÔNG được coi là trích dẫn.
    short = "Atomic Memory"
    b2 = _source_bonus(tmp_path, pages, wiki._tok(short), short)
    assert max(b2) <= 1.0


def test_query_context_lists_sibling_pages_from_same_source(tmp_path: Path):
    # 1 paper thường bị chẻ thành nhiều trang khái niệm; `sb eval raw` đo được: trúng ≥1 trang gold
    # 85% nhưng lấy ĐỦ mọi trang cùng nguồn chỉ ~46% @5 → thẻ trang phải nói "còn trang anh em nào".
    from secondbrain.wiki.retrieval import _pages_by_source, _same_source_siblings

    for i in range(3):
        _page(tmp_path, f"Khái niệm {i}", "Nội dung về phân trang bộ nhớ KV cache.",
              sources="[paper-x]")
    # Nguồn HUB: nhiều trang cùng trích → liệt kê ra là nhiễu, phải im lặng.
    for i in range(10):
        _page(tmp_path, f"Trang hub {i}", "Chuyện khác hẳn: nướng bánh mì.",
              sources="[survey-lon]")
    wiki.rebuild_index(tmp_path)

    ctx = wiki.query_context(tmp_path, "phân trang bộ nhớ KV cache", k=8, full_body=True)
    got = {p["title"]: p.get("same_source") for p in ctx["pages"]}
    fam = [t for t in got if t.startswith("Khái niệm")]
    assert fam, "không trang nào trong họ được truy hồi"
    for t in fam:
        assert sorted(got[t]) == sorted(x for x in ("Khái niệm 0", "Khái niệm 1", "Khái niệm 2")
                                        if x != t)

    pages = {p.title: p for p in wiki.iter_wiki_pages(tmp_path)}
    by_source = _pages_by_source(pages)
    assert _same_source_siblings(by_source, pages["Trang hub 3"]) == []


def test_source_bonus_cache_follows_edited_source(tmp_path: Path):
    # Thống kê BM25 của tập nguồn được CACHE (đo: +45ms/câu nếu dựng lại mỗi lượt). Cache phải
    # theo mtime — sửa nguồn thì lượt sau thấy chữ MỚI, không trả kết quả của bản cũ.
    import os

    from secondbrain.wiki.retrieval import _source_bonus

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    raw = inbox / "paper.md"
    raw.write_text("---\ntags: []\n---\n# Paper\n\nNội dung ban đầu về đóng gói.\n",
                   encoding="utf-8")
    _page(tmp_path, "Trang từ nguồn", "Diễn giải tiếng Việt.", sources=["paper"])
    pages = list(wiki.iter_wiki_pages(tmp_path))
    q = wiki._tok("SIMD-aware weight packing NEON")
    assert _source_bonus(tmp_path, pages, q) == [0.0]           # chưa có chữ đó trong nguồn

    raw.write_text("---\ntags: []\n---\n# Paper\n\nSIMD-aware weight packing ARM NEON.\n",
                   encoding="utf-8")
    os.utime(raw, (raw.stat().st_atime, raw.stat().st_mtime + 2))   # mtime chắc chắn khác
    assert _source_bonus(tmp_path, pages, q)[0] > 0              # cache tự làm mới theo mtime


def test_search_recency_prior_is_mild(tmp_path: Path):
    # Hai trang liên quan NGANG nhau (cùng thân bài) → trang cập nhật MỚI hơn xếp trên.
    _page(tmp_path, "RAG bản cũ", "Kỹ thuật retrieval augmented generation.", updated="2025-01-01")
    _page(tmp_path, "RAG bản mới", "Kỹ thuật retrieval augmented generation.", updated="2026-07-01")
    hits = wiki.search(tmp_path, "retrieval augmented generation", k=5, use_vector=False)
    assert hits[0].title == "RAG bản mới"


def test_search_recency_does_not_override_relevance(tmp_path: Path):
    # "Đừng ưu tiên quá": trang CŨ nhưng đúng hơn hẳn vẫn thắng trang MỚI chỉ hơi liên quan.
    _page(tmp_path, "GraphRAG chi tiết",
          "GraphRAG kết hợp knowledge graph và retrieval generation, đồ thị tri thức.",
          updated="2025-01-01")
    _page(tmp_path, "Tin mới", "Một mẩu tin có nhắc graph một lần.", updated="2026-07-01")
    hits = wiki.search(tmp_path, "graphrag knowledge graph retrieval", k=5, use_vector=False)
    assert hits[0].title == "GraphRAG chi tiết"


def test_search_rerank_param_invokes_cross_encoder(tmp_path: Path, monkeypatch):
    # rerank=True (toggle 'Chính xác cao' từ web) BẬT cross-encoder kể cả khi env SB_RERANKER chưa
    # set; mặc định rerank=False → KHÔNG gọi CE (giữ opt-in, không cộng độ trễ cho mọi câu).
    monkeypatch.delenv("SB_RERANKER", raising=False)
    _page(tmp_path, "GraphRAG", "GraphRAG kết hợp knowledge graph và retrieval generation.")
    _page(tmp_path, "PageRank", "PageRank xếp hạng trang theo liên kết cho tìm kiếm.")
    import secondbrain.embeddings as emb
    calls = {"n": 0}

    def fake_rerank(query, docs):
        calls["n"] += 1
        return list(range(len(docs), 0, -1))     # điểm giảm dần → CE xếp lại trong cửa sổ top-20

    monkeypatch.setattr(emb, "rerank", fake_rerank)
    wiki.search(tmp_path, "knowledge graph retrieval", k=5, use_vector=False)
    assert calls["n"] == 0                        # mặc định → KHÔNG rerank
    wiki.search(tmp_path, "knowledge graph retrieval", k=5, use_vector=False, rerank=True)
    assert calls["n"] == 1                        # rerank=True → gọi CE đúng 1 lần


def test_safe_title_strips_llm_bracket_wrapping():
    # LLM bọc tên trang trong [[...]] (sai format) → phải bóc, tránh file '[[X]].md' + link treo.
    assert wiki.safe_title("[[Attention dilution]]") == "Attention dilution"
    assert wiki.safe_title("[[[[CEGAR]]]]") == "CEGAR"            # bọc kép
    assert wiki.safe_title("[[slug|Nhãn đọc]]") == "slug"         # [[slug|nhãn]] → giữ slug
    assert wiki.safe_title("Transformer") == "Transformer"        # tên thường idempotent
    assert wiki.safe_title("index.md") == "index"                 # đuôi .md → khỏi file index.md.md
    assert wiki.safe_title("log.MD") == "log"


def test_parse_pages_normalizes_nested_brackets():
    raw = "=== PAGE: [[KV cache]] ===\nBody nhắc [[[[RadixAttention]]]] nhé."
    pages = wiki._parse_pages(raw, "fallback")
    assert pages[0][0] == "KV cache"                              # title bóc ngoặc thừa
    body = pages[0][1]
    assert "[[[[" not in body and "[[RadixAttention]]" in body   # body gộp về [[..]]


def test_apply_lang_english_overrides_hardcoded_vietnamese():
    # Đổi ngôn ngữ EN: chỉ thị 'TIẾNG VIỆT' trong template bị thay + system ép English.
    p, sys = wiki._apply_lang("Dựa wiki, trả lời bằng TIẾNG VIỆT theo mẫu.", "en")
    assert "TIẾNG VIỆT" not in p and "English" in p
    assert sys is not None and "English" in sys


def test_apply_lang_japanese_sets_system_directive():
    p, sys = wiki._apply_lang("trả lời bằng TIẾNG VIỆT.", "ja")
    assert "日本語" in p
    assert sys is not None and "日本語" in sys


def test_apply_lang_vietnamese_is_noop():
    # vi / rỗng → giữ nguyên tiếng Việt, không system directive.
    for lang in ("vi", "", "VN"):
        p, sys = wiki._apply_lang("giữ nguyên bằng TIẾNG VIỆT", lang)
        assert p == "giữ nguyên bằng TIẾNG VIỆT" and sys is None


def test_epistemic_status_grades_provenance():
    # per-page confidence (0-LLM): evergreen/≥2 nguồn=solid; có nguồn/trích=developing; 0=weak.
    assert wiki.epistemic_status({"status": "evergreen"}, "không nguồn gì") == "solid"
    assert wiki.epistemic_status({"source_count": 3}, "x") == "solid"
    assert wiki.epistemic_status({"source_count": 1}, "x") == "developing"
    assert wiki.epistemic_status({}, "xem [[bm25|BM25]] để rõ") == "developing"   # trích inline
    assert wiki.epistemic_status({}, "theo https://arxiv.org/abs/1 thì...") == "developing"  # URL
    assert wiki.epistemic_status({"source_count": 0}, "claim treo không nguồn") == "weak"


def test_lint_flags_weak_provenance_concept(tmp_path):
    wdir = wiki.wiki_dir(tmp_path)
    wdir.mkdir(parents=True, exist_ok=True)
    # concept 0 nguồn + không trích inline → weak_support; concept có trích → KHÔNG bị cờ.
    (wdir / "Treo.md").write_text(
        "---\ntype: concept\nupdated: '2026-07-24'\nsource_count: 0\n---\n# Treo\n\nClaim.",
        encoding="utf-8",
    )
    (wdir / "Vung.md").write_text(
        "---\ntype: concept\nupdated: '2026-07-24'\nsource_count: 0\n---\n# Vung\n\n"
        "Theo [[paper|Paper X]] thì đúng.",
        encoding="utf-8",
    )
    rep = wiki.lint(tmp_path)
    assert "Treo" in rep.weak_support and "Vung" not in rep.weak_support


def test_unlink_broken_links_removes_dangling_keeps_valid(tmp_path):
    # Vault 2 trang: A trỏ [[B]] (tồn tại, GIỮ) + [[Trang ma]] và [[Trang ma|nhãn]] (không có → GỠ).
    wdir = wiki.wiki_dir(tmp_path)
    wdir.mkdir(parents=True, exist_ok=True)
    (wdir / "B.md").write_text(
        "---\ntype: concept\nupdated: '2026-07-24'\n---\n# B\n\nnội dung B.", encoding="utf-8"
    )
    (wdir / "A.md").write_text(
        "---\ntype: concept\nupdated: '2026-07-24'\n---\n# A\n\nXem [[B]], [[Trang ma]] và "
        "[[Trang ma|cái này]].",
        encoding="utf-8",
    )
    dry = wiki.unlink_broken_links(tmp_path, apply=False)
    assert dry["unlinked"] >= 1 and "Trang ma" in dry["targets"]
    assert (wdir / "A.md").read_text(encoding="utf-8").count("[[Trang ma")  # dry-run KHÔNG ghi

    wiki.unlink_broken_links(tmp_path, apply=True)
    body = (wdir / "A.md").read_text(encoding="utf-8")
    assert "[[Trang ma]]" not in body and "[[Trang ma|" not in body  # dangling → gỡ
    assert "Trang ma" in body and "cái này" in body                  # giữ chữ (nhãn)
    assert "[[B]]" in body                                            # link hợp lệ GIỮ NGUYÊN


def test_fix_links_redirects_name_variants_instead_of_unlinking(tmp_path: Path):
    # [[Re-ranking]] chỉ viết thiếu '(RAG)', [[Retrieval encoder]] thiếu 's' → NỐI LẠI đúng trang
    # (trước đây bị gỡ thành chữ, mất cạnh đồ thị đúng). Dangling thật vẫn gỡ; YAML giữ nguyên văn.
    _page(tmp_path, "Re-ranking (RAG)", "xếp hạng lại.")
    _page(tmp_path, "Retrieval Encoders", "bộ mã hoá.")
    _page(tmp_path, "RepLiQA", "benchmark.")
    a = tmp_path / "_Wiki" / "A.md"
    a.write_text("---\ntype: concept\nupdated: '2026-07-24'\n---\n# A\n\nXem [[Re-ranking]], "
                 "[[Retrieval encoder|encoder]], [[RepLiQA (Benchmark)]] và [[Heston model]].",
                 encoding="utf-8")
    r = wiki.unlink_broken_links(tmp_path, apply=True)
    assert r["redirected"] == {"Re-ranking": "Re-ranking (RAG)", "RepLiQA (Benchmark)": "RepLiQA",
                               "Retrieval encoder": "Retrieval Encoders"}
    text = a.read_text(encoding="utf-8")
    assert text.startswith("---\ntype: concept\nupdated: '2026-07-24'\n---")   # YAML nguyên văn
    assert "[[Re-ranking (RAG)|Re-ranking]]" in text and "[[Retrieval Encoders|encoder]]" in text
    assert "[[Heston model]]" not in text and "Heston model" in text
    assert wiki.lint(tmp_path).broken_links == []


def test_sanitize_wikilinks_strips_self_and_dangling(tmp_path):
    # Ghi trang: self-link + [[ma]] → chữ thường; [[Peer]] cùng batch / đã có → giữ.
    wiki.write_page(tmp_path, "Peer", "nội dung peer", page_type="concept")
    res = wiki.write_page(
        tmp_path,
        "Alpha",
        "[[Alpha]] nói về [[Peer]] và [[Local SSDs]] với [[Alpha|nhãn tự]].",
        page_type="concept",
    )
    body = Path(res["page"]).read_text(encoding="utf-8")
    assert "[[Alpha]]" not in body and "[[Alpha|" not in body
    assert "Alpha nói về" in body and "nhãn tự" in body
    assert "[[Peer]]" in body
    assert "[[Local SSDs]]" not in body and "Local SSDs" in body


def test_sanitize_allows_batch_peers(tmp_path):
    # Ingest 2 trang cùng lúc: A↔B link nhau dù chưa có trên đĩa trước khi ghi.
    written = wiki._write_pages_evolving(
        tmp_path,
        [
            ("Page A", "A liên quan [[Page B]]."),
            ("Page B", "B liên quan [[Page A]] và [[Page B]]."),  # self trên B → gỡ
        ],
        "[[src]]",
    )
    assert {w["title"] for w in written} >= {"Page A", "Page B"}
    a = (wiki.wiki_dir(tmp_path) / "Page A.md").read_text(encoding="utf-8")
    b = (wiki.wiki_dir(tmp_path) / "Page B.md").read_text(encoding="utf-8")
    assert "[[Page B]]" in a
    assert "[[Page A]]" in b
    assert "[[Page B]]" not in b  # self-link đã gỡ


def test_lint_flags_self_links(tmp_path):
    wdir = wiki.wiki_dir(tmp_path)
    wdir.mkdir(parents=True, exist_ok=True)
    (wdir / "Me.md").write_text(
        "---\ntype: concept\nupdated: '2026-07-24'\n---\n# Me\n\n[[Me]] là tôi.",
        encoding="utf-8",
    )
    rep = wiki.lint(tmp_path)
    assert any("Me → [[Me]]" in x for x in rep.broken_links)


def test_deprioritize_noise_pushes_meta_last():
    # Báo cáo phải dẫn bằng TOOLS/AI/công nghệ; cáo phó/sự kiện/tuyển dụng bị đẩy xuống cuối.
    pages = [
        {"title": "Radar — Tin tức Tài chính (Om Malik qua đời)"},
        {"title": "Radar — Nghiên cứu Mô hình Ngôn ngữ lớn (LLM)"},
        {"title": "Radar — Sự kiện TechCrunch Disrupt 2026"},
        {"title": "Radar — Công cụ Lập trình AI & Agents"},
    ]
    titles = [p["title"] for p in wiki.deprioritize_noise(pages)]
    assert "LLM" in titles[0] and "Công cụ" in titles[1]     # kỹ thuật lên đầu (giữ thứ tự)
    assert "qua đời" in titles[2] and "Disrupt" in titles[3]  # meta dồn về cuối


def test_detect_mode_routes_questions():
    # Câu hỏi → đúng mẫu báo cáo. Cụm hẹp xét trước 'deepdive'; còn lại là 'qa'.
    assert wiki.detect_mode("Tổng hợp tin tức AI tuần này") == "news"
    assert wiki.detect_mode("Báo cáo công việc hôm nay của tôi") == "daily"
    assert wiki.detect_mode("So sánh GraphRAG vs vector search") == "compare"
    assert wiki.detect_mode("Có nên dùng Neo4j cho dự án này?") == "decision"
    assert wiki.detect_mode("Phân tích sâu cơ chế của RAG") == "deepdive"
    assert wiki.detect_mode("Định nghĩa RAG") == "qa"


def test_answer_uses_mode_specific_template(tmp_path: Path, monkeypatch):
    # answer('auto') phải chọn ĐÚNG mẫu theo câu hỏi và nhồi mẫu đó vào prompt LLM.
    _page(tmp_path, "GraphRAG", "GraphRAG kết hợp knowledge graph và retrieval.")
    import secondbrain.llm as llm
    captured = {}

    def fake(prompt, **kwargs):
        captured["p"] = prompt
        return "OK"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "Phân tích sâu GraphRAG", mode="auto", raw_fallback=False)
    assert res["mode"] == "deepdive"
    assert "BÁO CÁO ĐÀO SÂU" in captured["p"]           # đúng mẫu deepdive
    assert "Góc nhìn & đánh đổi" in captured["p"]


def test_answer_chat_mode_injects_history_and_routes_fast(tmp_path: Path, monkeypatch):
    # Chat: mẫu 'chat' SÚC TÍCH + history (bối cảnh) nhồi prompt + task='cheap' route model nhanh.
    _page(tmp_path, "A-MEM", "A-MEM là bộ nhớ tác tử tự tiến hoá kiểu Zettelkasten.")
    import secondbrain.llm as llm
    cap = {}

    def fake(prompt, **kwargs):
        cap["p"] = prompt
        cap["task"] = kwargs.get("task")
        return "ngắn gọn"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "A-MEM là gì?", mode="chat", task="cheap",
                      history="Bạn: chào\nAI: chào bạn, hỏi gì nào", raw_fallback=False)
    assert res["mode"] == "chat" and cap["task"] == "cheap"     # route model nhanh
    assert "Hội thoại trước" in cap["p"] and "chào bạn" in cap["p"]  # history vào prompt
    assert "ĐẦY ĐỦ" in cap["p"]                               # đúng mẫu chat đầy đủ


def test_summarize_dialogue_folds_and_falls_back(monkeypatch):
    # Nén hồi quy: gộp lượt mới vào tóm tắt; lượt rỗng giữ cũ; LLM lỗi → giữ tóm tắt cũ (0 mất).
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda p, **k: "- tóm tắt gộp")
    assert wiki.summarize_dialogue("- cũ", "Bạn: X\nAI: Y") == "- tóm tắt gộp"
    assert wiki.summarize_dialogue("- cũ", "   ") == "- cũ"      # rỗng → không gọi LLM

    def boom(*a, **k):
        raise RuntimeError("503")

    monkeypatch.setattr(llm, "complete", boom)
    assert wiki.summarize_dialogue("- giữ cũ", "Bạn: Z") == "- giữ cũ"


def test_answer_daily_injects_recent_activity(tmp_path: Path, monkeypatch):
    # Mẫu 'daily' bổ sung khối hoạt động gần đây (log.md + trang mới) vào ngữ cảnh.
    _page(tmp_path, "Dự án X", "Ghi chú dự án.")
    wiki.log_event(tmp_path, "ingest", "Dự án X", "→ created")     # sinh log.md
    import secondbrain.llm as llm
    captured = {}

    def fake(prompt, **kwargs):
        captured["p"] = prompt
        return "OK"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "Báo cáo công việc hôm nay", mode="daily", raw_fallback=False)
    assert res["mode"] == "daily"
    assert "BÁO CÁO CÔNG VIỆC" in captured["p"]
    assert "Nhật ký gần đây" in captured["p"] and "Dự án X" in captured["p"]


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


def test_lint_orphans_skip_archived_pages(tmp_path: Path):
    # Archive = CỐ Ý rời đồ thị (temporal hygiene) → báo orphan là nhiễu.
    _page(tmp_path, "Cũ", "tin một lần.", type="concept")         # thiếu aliases/summary
    _page(tmp_path, "Mới", "không ai trỏ tới.")
    wiki.archive_page(tmp_path, "Cũ")
    rep = wiki.lint(tmp_path)
    assert rep.orphans == ["Mới"] and "Cũ" not in rep.missing_meta   # archived: bỏ cả thiếu meta


def test_lint_detects_orphan_and_broken(tmp_path: Path):
    # A links to B (exists) and to Ghost (missing). B has no inbound except from A.
    _page(tmp_path, "A", "See [[B]] and [[Ghost]].")
    _page(tmp_path, "B", "Standalone page.")
    rep = wiki.lint(tmp_path)
    assert rep.total_pages == 2
    assert any("Ghost" in x for x in rep.broken_links)
    assert "A" in rep.orphans          # A has no inbound link
    assert "B" not in rep.orphans      # B is linked from A


def test_lint_flags_entity_missing_aliases_or_summary(tmp_path: Path):
    # Entity/concept thiếu aliases/summary → lint cảnh báo (nền auto-link đa ngữ + index).
    _page(tmp_path, "Neo4j thiếu meta", "Graph DB.", type="entity")   # thiếu aliases+summary
    _page(tmp_path, "Đầy đủ", "Có đủ.", type="concept", aliases="[A, B]", summary="Tóm tắt.")
    # aliases: [] = đã rà, KHÔNG có tên khác thật (NVIDIA…) → không báo mãi
    _page(tmp_path, "NVIDIA", "Hãng GPU.", type="entity", aliases="[]", summary="Hãng GPU.")
    rep = wiki.lint(tmp_path)
    assert "Neo4j thiếu meta" in rep.missing_meta
    assert "Đầy đủ" not in rep.missing_meta and "NVIDIA" not in rep.missing_meta


def test_lint_flags_review_overdue(tmp_path: Path):
    _page(tmp_path, "Cũ cần rà", "x", review_by="2020-01-01")     # quá hạn
    _page(tmp_path, "Còn hạn", "x", review_by="2999-01-01")
    rep = wiki.lint(tmp_path)
    assert any("Cũ cần rà" in x for x in rep.review_overdue)
    assert not any("Còn hạn" in x for x in rep.review_overdue)


def test_archive_excludes_from_search(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "Đồ thị RAG kết hợp knowledge graph retrieval.")
    seen = [h.title for h in wiki.search(tmp_path, "graph rag retrieval", k=5, use_vector=False)]
    assert "GraphRAG" in seen                                     # trước archive: thấy
    res = wiki.archive_page(tmp_path, "GraphRAG")
    assert res.get("archived") == "GraphRAG"
    assert (tmp_path / "_Wiki" / "archive" / "GraphRAG.md").exists()
    seen2 = [h.title for h in wiki.search(tmp_path, "graph rag retrieval", k=5, use_vector=False)]
    assert "GraphRAG" not in seen2                                # sau archive: loại khỏi tra cứu


def test_lint_flags_unreviewed_writeback(tmp_path: Path):
    # type=note (LLM tự viết) + draft → cần review. concept draft / note evergreen → bỏ qua.
    wiki.write_page(tmp_path, "Câu trả lời tự lưu", "Nội dung LLM viết.", page_type="note")
    wiki.write_page(tmp_path, "Khái niệm nguồn", "Từ nguồn.", page_type="concept")
    wiki.write_page(tmp_path, "Đã duyệt", "Đã đọc.", page_type="note", status="evergreen")
    rep = wiki.lint(tmp_path)
    assert "Câu trả lời tự lưu" in rep.unreviewed_writeback
    assert "Khái niệm nguồn" not in rep.unreviewed_writeback   # concept = nạp-từ-nguồn, khác
    assert "Đã duyệt" not in rep.unreviewed_writeback          # đã promote evergreen


def test_lint_queues_skip_archived_pages_but_still_check_their_links(tmp_path: Path):
    # Trang đã archive (dump bị tách, trang bịa số) không được bắt người dùng duyệt nữa —
    # nhưng link trong nó vẫn phải resolve (gate dựa vào broken_links).
    wiki.write_page(tmp_path, "Dump cũ", "Nháp LLM.", page_type="note")
    wiki.archive_page(tmp_path, "Dump cũ")
    arch = tmp_path / "_Wiki" / "archive" / "Dump cũ.md"     # write_page tự gỡ link gãy → ghi tay
    arch.write_text(arch.read_text(encoding="utf-8") + "\nTrỏ [[Trang Ma]].\n", encoding="utf-8")
    rep = wiki.lint(tmp_path)
    assert "Dump cũ" not in rep.unreviewed_writeback
    assert any("Trang Ma" in b for b in rep.broken_links)


def test_lint_skips_radar_notes_as_writeback(tmp_path: Path):
    # Radar topic notes = type=note + draft cố ý (hàng trăm) — không phải write-back cá nhân.
    wiki.write_page(
        tmp_path, "Radar — AI Agent", "tin radar",
        page_type="note", tags=["type/radar", "domain/tech"],
    )
    wiki.write_page(tmp_path, "Insight cá nhân", "LLM chat lưu lại", page_type="note")
    rep = wiki.lint(tmp_path)
    assert "Radar — AI Agent" not in rep.unreviewed_writeback
    assert "Insight cá nhân" in rep.unreviewed_writeback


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


def test_multiword_link_does_not_match_other_pages_by_shared_initials(tmp_path: Path):
    # Hồi quy 2026-09-19: [[CoQA dataset]] ('cd') "khớp" alias 'Community detection' ('cd') → lint
    # giấu link GÃY, wiki_save('CoQA dataset') UPDATE nhầm vào trang Community structure.
    _page(tmp_path, "Community structure", "cộng đồng.", aliases='["Community detection"]')
    _page(tmp_path, "RAG", "retrieval augmented generation.")
    _page(tmp_path, "Artificial Intelligence", "AI.")
    _page(tmp_path, "Latent", "Xem [[CoQA dataset]], [[Retrieval Augmented Generation]], [[AI]].")
    assert wiki.lint(tmp_path).broken_links == ["Latent → [[CoQA dataset]]"]
    assert wiki.resolve_link_target(tmp_path, "CoQA dataset") is None
    assert wiki.resolve_link_target(tmp_path, "Retrieval Augmented Generation") == "RAG"
    assert wiki.resolve_link_target(tmp_path, "AI") == "Artificial Intelligence"
    assert wiki.resolve_action(tmp_path, "CoQA dataset")["action"] == "add"


def test_write_page_turns_raw_cites_into_source_urls(tmp_path: Path):
    # Quy ước 2026-09-20: trang wiki chỉ [[link]] trang wiki. Trích nguồn thô → link URL GỐC
    # (bấm ra paper, không ra bản copy trong 00_Inbox; đồ thị Obsidian không lẫn nút Inbox).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "2026-09-19_arxiv_AWQ.md").write_text(
        "---\nsource: https://arxiv.org/abs/2306.00978\n---\n# AWQ\n", encoding="utf-8")
    (inbox / "ghi_tay.md").write_text("---\ncreated: x\n---\n# Ghi tay\n", encoding="utf-8")
    _page(tmp_path, "GPTQ", "Lượng tử hoá.")
    body = ("AWQ giữ 1% kênh nổi bật [[2026-09-19_arxiv_AWQ|AWQ §3]]. Ý khác "
            "[[ghi_tay|sổ tay]]. So với [[GPTQ]] thì khác.")
    res = wiki.write_page(tmp_path, "AWQ (Activation-aware Weight Quantization)", body,
                          sources=["2026-09-19_arxiv_AWQ"], page_type="concept")
    out = vault_io.load_note(res["page"]).body
    assert "[AWQ §3](https://arxiv.org/abs/2306.00978)" in out       # có URL → link ngoài
    assert "sổ tay" in out and "[[ghi_tay" not in out                # không URL → chữ thường
    assert "[[GPTQ]]" in out                                         # link trang wiki: giữ
    assert "[[2026-09-19_arxiv_AWQ" not in out
    again = wiki.write_page(tmp_path, "AWQ (Activation-aware Weight Quantization)", out,
                            sources=["2026-09-19_arxiv_AWQ"], page_type="concept")
    assert vault_io.load_note(again["page"]).body == out              # idempotent


def test_save_page_from_raw_source_is_concept_with_canonical_sources(tmp_path: Path):
    # Hồi quy 2026-09-19 (Antigravity ingest GPTQ qua wiki_save): trang bị gán `type: note`,
    # sources để dạng đường dẫn, không summary → lint coi là write-back chat.
    raw = tmp_path / "00_Inbox" / "2026-09-19_arxiv_GPTQ.md"
    raw.parent.mkdir(parents=True)
    raw.write_text("---\ncreated: 2026-09-19\n---\n# GPTQ\n", encoding="utf-8")
    res = wiki.save_page(tmp_path, "GPTQ", "GPTQ lượng tử hoá trọng số LLM xuống 3-4 bit một lần.",
                         sources=["00_Inbox/2026-09-19_arxiv_GPTQ.md"],
                         summary="PTQ một lần cho LLM, dùng thông tin bậc hai.")
    meta = vault_io.load_note(res["page"]).meta
    assert meta["type"] == "concept" and meta["summary"].startswith("PTQ một lần")
    assert meta["sources"] == ["2026-09-19_arxiv_GPTQ"]     # slug trơn, không wikilink
    note = wiki.save_page(tmp_path, "Câu trả lời", "Tổng hợp từ chat.")          # không nguồn thô
    assert vault_io.load_note(note["page"]).meta["type"] == "note"
    upd = wiki.save_page(tmp_path, "GPTQ", "Chạy OPT-175B trên 1 GPU.",           # trang đã có
                         sources=["00_Inbox/2026-09-19_arxiv_GPTQ.md"])
    assert upd["decision"] == "update"
    assert vault_io.load_note(upd["page"]).meta["sources"] == ["2026-09-19_arxiv_GPTQ"]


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

    def fake_complete(prompt, **kwargs):
        calls["n"] += 1
        return "# Trang\n\nTổng hợp."

    monkeypatch.setattr(llm, "complete", fake_complete)
    res = wiki.ingest_folder(tmp_path, "00_Inbox", verify=False, two_phase=False)
    assert res["total"] == 2 and res["ingested"] == 2 and calls["n"] == 2

    # Token-saving: chạy lại → nguồn chưa đổi → bỏ qua, KHÔNG gọi LLM thêm.
    res2 = wiki.ingest_folder(tmp_path, "00_Inbox", verify=False, two_phase=False)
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
    monkeypatch.setattr(llm, "complete", lambda p, **k: out)
    res = wiki.ingest(tmp_path, src, verify=False, two_phase=False)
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

    monkeypatch.setattr(llm, "complete", lambda p, **k: "RAG nối LLM với nguồn. [[RAG]]")
    res = wiki.answer(tmp_path, "RAG là gì", raw_fallback=False)
    assert res["found"] and "[[RAG]]" in res["answer"]

    def boom(p, **k):
        raise RuntimeError("no llm")

    monkeypatch.setattr(llm, "complete", boom)
    res2 = wiki.answer(tmp_path, "RAG là gì", raw_fallback=False)
    assert res2["answer"] is None and res2["pages"]   # fallback trả pages


def test_ingest_strips_double_frontmatter(tmp_path: Path, monkeypatch):
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    src = raw / "s.md"
    src.write_text("---\ntags: []\n---\n# S\n\nnội dung nguồn", encoding="utf-8")
    import secondbrain.llm as llm

    # LLM lỡ trả kèm frontmatter dù bị cấm → ingest phải bóc, không để frontmatter kép.
    monkeypatch.setattr(
        llm, "complete", lambda p, **k: "---\ntype: bịa\n---\n# Trang\n\nThân bài đã tổng hợp."
    )
    res = wiki.ingest(tmp_path, src, verify=False, two_phase=False)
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

    def fake(prompt, **kwargs):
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
    res = wiki.ingest(tmp_path, src, verify=True, two_phase=False)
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


def test_strip_ingest_artifacts_removes_facts_dump():
    body = (
        "# Test\n\nNội dung gốc.\n\n## Cập nhật [2026-07-24]\n\n"
        "## Facts\n- [X] English fact one.\n- [Y] English fact two.\n\n"
        "## Narrative\nTiếng Việt tích hợp.\n"
    )
    out = wiki.strip_ingest_artifacts(body)
    assert "## Facts" not in out
    assert "## Narrative" not in out
    assert "English fact" not in out
    assert "Tiếng Việt tích hợp" in out
    assert "Nội dung gốc" in out


def test_clean_wiki_artifacts(tmp_path: Path):
    from secondbrain.vault_io import Note, load_note, save_note

    wd = wiki.wiki_dir(tmp_path)
    wd.mkdir(parents=True, exist_ok=True)
    pf = wd / "Bad Page.md"
    save_note(Note(
        path=pf,
        meta={"type": "concept", "tags": [], "sources": [], "updated": "2026-07-24",
              "status": "draft", "source_count": 0},
        body="# Bad\n\nOK.\n\n## Facts\n- [a] dump.\n",
    ))
    res = wiki.clean_wiki_artifacts(tmp_path)
    assert res["cleaned"] == 1
    note = load_note(pf)
    assert "## Facts" not in note.body
    assert "OK." in note.body


def test_sanitize_latex_math_fixes_common_llm_corruption():
    raw = r"$$V_\theta = u\theta + \mathrm{JVP}{sg}(u\theta)$$"
    fixed = wiki.sanitize_latex_math(raw)
    assert r"u_\theta" in fixed
    assert r"\mathrm{JVP}_{sg}" in fixed
    assert "u\\theta" not in fixed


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


def test_query_context_blank_question_not_logged(tmp_path: Path):
    # MCP từng nhận câu hỏi rỗng → log.md có dòng `## [..] query | ` trống, nhiễu sổ ghi.
    _page(tmp_path, "RAG", "retrieval augmented generation")
    wiki.rebuild_index(tmp_path)
    wiki.query_context(tmp_path, "   ", k=3)
    wiki.query_context(tmp_path, "retrieval", k=3)
    import re

    log = wiki.log_path(tmp_path).read_text(encoding="utf-8")
    assert "query | retrieval" in log
    assert not re.search(r"query \|\s*$", log, re.M)


def test_answer_feeds_full_page_not_snippet(tmp_path: Path, monkeypatch):
    # Câu khác biệt nằm SAU mốc 200 ký tự → chỉ lọt vào prompt nếu answer đọc full body.
    tail = "ĐIỂM_MẤU_CHỐT_CUỐI_TRANG"
    _page(tmp_path, "RAG", "mở đầu " * 50 + tail)
    wiki.rebuild_index(tmp_path)
    import secondbrain.llm as llm

    captured = {}

    def cap(prompt, **kwargs):
        captured["p"] = prompt
        return "trả lời [[RAG]]"

    monkeypatch.setattr(llm, "complete", cap)
    res = wiki.answer(tmp_path, "RAG", raw_fallback=False)
    assert res["found"] and tail in captured["p"]            # full page tới được LLM


def test_answer_widens_wiki_budget_before_digging_raw(tmp_path: Path, monkeypatch):
    # Bẫy "sửa cái này hỏng cái khác": ngân sách thân trang làm trọng tài chấm THIẾU → answer lội
    # sang note THÔ (paper toàn văn 50 KB) → tốn hơn lúc chưa cắt. Nay nới ngân sách WIKI trước.
    for i in range(6):
        _page(tmp_path, f"RAG {i}", "graphrag " * 300 + ("\n\n## Kết luận\nMỐC_CUỐI" if i else ""))
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "paper.md").write_text("---\ntags: []\n---\n# Paper\n\n" + "graphrag thô " * 4000,
                                  encoding="utf-8")
    wiki.rebuild_index(tmp_path)
    import secondbrain.llm as llm

    seen: list[str] = []
    scores = iter(["2", "5"])          # lần 1 (bản cắt) thiếu → lần 2 (bản nới) đủ

    def fake(prompt, **kw):
        seen.append(prompt)
        if "Chấm điểm 1–5" in prompt:
            return next(scores, "5")
        return "trả lời [[RAG 1]]"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "graphrag")
    assert res["found"] and res["raw_fallback"] is False       # KHÔNG phải lội raw
    assert "graphrag thô" not in seen[-1]                      # note thô không vào prompt


def test_answer_clips_raw_notes_in_fallback_prompt(tmp_path: Path, monkeypatch):
    # Khi BUỘC phải lội raw, mỗi note thô bị chặn (_RAW_LIMIT) — không nhét nguyên paper 50 KB.
    from secondbrain.wiki.answering import _RAW_LIMIT

    _page(tmp_path, "RAG", "graphrag ngắn.")
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "paper.md").write_text("---\ntags: []\n---\n# Paper\n\n" + "graphrag thô " * 6000,
                                  encoding="utf-8")
    wiki.rebuild_index(tmp_path)
    import secondbrain.llm as llm

    seen: list[str] = []

    def fake(prompt, **kw):
        seen.append(prompt)
        return "1" if "Chấm điểm 1–5" in prompt else "trả lời"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "graphrag", refine=False)
    assert res["raw_fallback"] is True
    assert seen[-1].count("graphrag thô") < 6000               # đã chặn
    assert len(seen[-1]) < _RAW_LIMIT * 3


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


# ── Nightly Dreaming (SOTA) ──────────────────────────────────────────────────

def test_guide_type_is_navigational_not_noise(tmp_path: Path):
    # Trang type=guide (hướng dẫn): không bị tính orphan / low_coverage / weak-tie dù 0 nguồn.
    _page(tmp_path, "Concept", "noi dung", type="concept")
    _page(tmp_path, "Huong dan", "cách dùng", type="guide", source_count=0)
    # Guide giải thích marker '[!warning] Mâu thuẫn' KHÔNG bị tính là trang mâu thuẫn.
    _page(tmp_path, "Doc mau thuan", "ví dụ marker: > [!warning] Mâu thuẫn ...", type="guide")
    rep = wiki.lint(tmp_path)
    assert "Huong dan" not in rep.orphans                 # guide không cần inbound link
    assert "Doc mau thuan" not in rep.contradictions      # guide chỉ giải thích, không phải cờ thật
    dr = wiki.dream(tmp_path)
    assert "Huong dan" not in dr.low_coverage             # guide không bị đòi nguồn


def test_coverage_label_thresholds():
    assert wiki.coverage_label(15).startswith("high")
    assert wiki.coverage_label(3).startswith("medium")
    assert wiki.coverage_label(1).startswith("low")
    assert wiki.coverage_label(0) == "unsourced"
    assert wiki.coverage_label(None) == "unsourced"


def test_weak_ties_detects_similar_unlinked(tmp_path: Path, monkeypatch):
    # 2 trang giống nhau (vector giả trùng hướng → cosine 1.0) nhưng chưa nối → weak-tie.
    _page(tmp_path, "Alpha", "noi dung")
    _page(tmp_path, "Beta", "noi dung")
    monkeypatch.setattr(wiki, "_page_vectors", lambda v, pages: [[1.0, 0.0]] * len(pages))
    ties = wiki.weak_ties(tmp_path, threshold=0.5)
    assert len(ties) == 1
    assert {ties[0][0], ties[0][1]} == {"Alpha", "Beta"}


def test_weak_ties_skips_already_linked(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Alpha", "xem [[Beta]]")           # đã link
    _page(tmp_path, "Beta", "noi dung")
    monkeypatch.setattr(wiki, "_page_vectors", lambda v, pages: [[1.0, 0.0]] * len(pages))
    assert wiki.weak_ties(tmp_path, threshold=0.5) == []


def test_weak_ties_excludes_moc(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Bản đồ", "map", type="moc")
    _page(tmp_path, "Alpha", "noi dung")
    monkeypatch.setattr(wiki, "_page_vectors", lambda v, pages: [[1.0, 0.0]] * len(pages))
    assert wiki.weak_ties(tmp_path, threshold=0.5) == []   # moc bị loại → còn 1 trang


def test_forgotten_sources_lists_uningested_inbox(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "GhiChu.md").write_text(
        "---\ntags: []\n---\n# GhiChu\n\nchưa ingest", encoding="utf-8"
    )
    assert "GhiChu" in wiki.forgotten_sources(tmp_path)


def test_forgotten_sources_skips_frontmatter_ingested(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "Done.md").write_text(
        "---\nwiki_status: ingested\n---\n# Done\n\nx", encoding="utf-8"
    )
    (inbox / "Todo.md").write_text("---\ntags: []\n---\n# Todo\n\ny", encoding="utf-8")
    forgotten = wiki.forgotten_sources(tmp_path)
    assert "Todo" in forgotten and "Done" not in forgotten


def test_mark_sources_from_cites_stamps_inbox_slug(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "raw_src.md").write_text("# Raw\n\nbody", encoding="utf-8")
    marked = wiki.mark_sources_from_cites(tmp_path, ["[[raw_src|Nguồn]]"])
    assert "00_Inbox/raw_src.md" in marked
    assert wiki.is_source_ingested(tmp_path, inbox / "raw_src.md")


def test_dream_report_flags_low_coverage(tmp_path: Path):
    _page(tmp_path, "Draft", "khong nguon", type="note", source_count=0)
    rep = wiki.dream(tmp_path)
    assert "Draft" in rep.low_coverage
    assert hasattr(rep, "weak_ties") and hasattr(rep, "forgotten")


def test_generate_insight_creates_draft_linking_both(tmp_path: Path, monkeypatch):
    # Không có LLM → stub có cấu trúc, draft (lint sẽ bắt để duyệt), link cả 2 trang.
    import secondbrain.llm as llm

    def _no_llm(*a, **k):
        raise RuntimeError("no llm")

    monkeypatch.setattr(llm, "complete", _no_llm)
    _page(tmp_path, "Alpha", "noi dung a")
    _page(tmp_path, "Beta", "noi dung b")
    res = wiki.generate_insight(tmp_path, "Alpha", "Beta")
    body = (tmp_path / "_Wiki" / f"{res['title']}.md").read_text(encoding="utf-8")
    assert "[[Alpha]]" in body and "[[Beta]]" in body
    assert "status: draft" in body                          # chờ người duyệt


# ── Memory Evolution v4.0 (Mem0 ADD/UPDATE/NOOP + A-MEM) ─────────────────────

def test_resolve_action_add_update_noop(tmp_path: Path):
    assert wiki.resolve_action(tmp_path, "Mới")["action"] == "add"       # chưa có trang
    _page(tmp_path, "GraphRAG", "GraphRAG là retrieval trên đồ thị tri thức.")
    upd = wiki.resolve_action(tmp_path, "GraphRAG", body="Điều hoàn toàn mới")
    assert upd["action"] == "update"
    noop = wiki.resolve_action(tmp_path, "GraphRAG", body="retrieval trên đồ thị")
    assert noop["action"] == "noop"                                       # nội dung đã có sẵn


def test_resolve_action_fuzzy_title_updates_existing(tmp_path: Path):
    _page(tmp_path, "Hermes Agent", "agent tự trị")
    res = wiki.resolve_action(tmp_path, "Hermes  Agent")                  # tên gần trùng
    assert res["action"] == "update" and res["target"] == "Hermes Agent"


def test_merge_page_appends_without_overwrite(tmp_path: Path):
    wiki.write_page(tmp_path, "Mem0", "Định nghĩa gốc.", sources=["s1"], page_type="concept")
    res = wiki.merge_page(tmp_path, "Mem0", "Thêm: ADD/UPDATE/DELETE.", sources=["s2"])
    assert res["action"] == "merged"
    page = (tmp_path / "_Wiki" / "Mem0.md").read_text(encoding="utf-8")
    assert "Định nghĩa gốc." in page                       # fact cũ KHÔNG mất
    assert "ADD/UPDATE/DELETE" in page                     # fact mới được thêm
    assert "## Cập nhật" in page and "s1" in page and "s2" in page   # hợp nhất sources


def test_merge_page_keeps_new_subheading(tmp_path: Path):
    # merge_page CHỈ bỏ H1 lặp tiêu đề — KHÔNG được nuốt '## subheading' của nội dung mới.
    wiki.write_page(tmp_path, "P", "gốc.", page_type="concept")
    wiki.merge_page(tmp_path, "P", "## Chi tiết\n\nnội dung con.")
    page = (tmp_path / "_Wiki" / "P.md").read_text(encoding="utf-8")
    assert "## Chi tiết" in page and "nội dung con." in page   # subheading GIỮ (bản cũ nuốt mất)


def test_merge_page_flags_contradiction(tmp_path: Path):
    # Thông tin mới TRÁI claim cũ → callout ⚠️ Mâu thuẫn → lint bắt được, người duyệt.
    wiki.write_page(tmp_path, "X", "Ra mắt 2024.", page_type="concept")
    res = wiki.merge_page(tmp_path, "X", "Thực ra ra mắt 2026.", contradicts="Ra mắt 2024.")
    assert res["action"] == "conflict"
    page = (tmp_path / "_Wiki" / "X.md").read_text(encoding="utf-8")
    assert "[!warning] Mâu thuẫn" in page
    assert "Ra mắt 2024." in page and "ra mắt 2026." in page
    assert "X" in wiki.lint(tmp_path).contradictions     # lint nhặt cờ mâu thuẫn


def test_supersede_claim_moves_old_to_history(tmp_path: Path):
    # Thông tin mới ĐÈ cũ AN TOÀN: thân chính thành mới, claim cũ vào lịch sử (không xoá).
    wiki.write_page(tmp_path, "Y", "Giá là 5 đô.", page_type="concept")
    res = wiki.supersede_claim(tmp_path, "Y", "Giá là 5 đô.", "Giá là 8 đô.")
    assert res["action"] == "superseded" and res["found_old"] is True
    page = (tmp_path / "_Wiki" / "Y.md").read_text(encoding="utf-8")
    assert "Giá là 8 đô." in page                          # thân chính = mới
    assert "## Đã thay thế (lịch sử)" in page and "~~Giá là 5 đô.~~" in page  # cũ giữ ở lịch sử


def test_supersede_history_heading_is_line_anchored_and_one_line(tmp_path: Path):
    # Hồi quy 2026-09-18: trang nhắc chuỗi '## Đã thay thế (lịch sử)' TRONG bảng → lịch sử bị chèn
    # giữa bảng; claim nhiều dòng có '## …' → heading bị nhân đôi trong mục lịch sử.
    wiki.write_page(tmp_path, "Z", (
        "| Tool | Việc |\n|---|---|\n| `sup` | cũ vào `## Đã thay thế (lịch sử)` |\n\n"
        "## 2. Query\n1. bước cũ\n"
    ), page_type="guide")
    wiki.supersede_claim(tmp_path, "Z", "## 2. Query\n1. bước cũ", "## 2. Query\n1. bước mới")
    body = wiki.load_note(tmp_path / "_Wiki" / "Z.md").body
    assert "| `sup` | cũ vào `## Đã thay thế (lịch sử)` |" in body      # bảng nguyên vẹn
    assert [ln for ln in body.splitlines() if ln.startswith("## ")] == \
        ["## 2. Query", "## Đã thay thế (lịch sử)"]                    # 0 heading rò vào lịch sử
    hist = body.split("## Đã thay thế (lịch sử)\n")[1].strip()
    assert hist.count("\n") == 0 and "~~## 2. Query ⏎ 1. bước cũ~~" in hist


def test_pages_referencing_for_propagation(tmp_path: Path):
    _page(tmp_path, "Core", "trung tâm")
    _page(tmp_path, "User", "xem [[Core]] để biết")
    _page(tmp_path, "Other", "không liên quan")
    refs = wiki.pages_referencing(tmp_path, "Core")
    assert refs == ["User"]                               # chỉ trang trỏ tới Core


def test_lint_flags_untraceable_url_source(tmp_path: Path):
    # Nguồn URL ngoài không có bản capture → provenance đáng ngờ (D2).
    _page(tmp_path, "Fake", "claim mạnh", type="note", sources=["https://made-up.example/x"])
    rep = wiki.lint(tmp_path)
    assert any("made-up.example" in s for s in rep.untraceable_sources)


def test_lint_flags_source_changed_after_ingest(tmp_path: Path):
    # Điểm yếu #5 (docs/diem-yeu-va-gioi-han): wiki có thể LỖI THỜI so với raw mà hệ không tự biết —
    # 'stale' cũ chỉ nhìn NGÀY. Ca thật: note arXiv chỉ-abstract được nâng cấp TOÀN VĂN tại chỗ.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    src = inbox / "paper.md"
    src.write_text("---\nsource: https://x.example/p\ntags: []\n---\n# P\n\nBản abstract ngắn.",
                   encoding="utf-8")
    _page(tmp_path, "P", "tổng hợp từ abstract", type="concept", sources=["paper"])
    wiki.mark_source_ingested(tmp_path, src)                 # đóng dấu hash lúc nạp
    assert wiki.lint(tmp_path).outdated_sources == []        # chưa đổi → im lặng

    src.write_text("---\nsource: https://x.example/p\ntags: []\n---\n# P\n\nBản TOÀN VĂN dài hơn "
                   "nhiều, có bảng số liệu và công thức.", encoding="utf-8")
    out = wiki.lint(tmp_path).outdated_sources
    assert out and out[0].startswith("P ← paper") and "đã đổi sau lần nạp" in out[0]


def test_page_snapshot_rereads_after_a_write_inside_window(tmp_path: Path):
    # save_page chạy trong cửa sổ snapshot (guard dùng chung 1 lần đọc) — trang vừa ghi phải
    # thấy ngay ở lần đọc kế tiếp (rebuild_index, evolve…), không được trả danh sách cũ.
    from secondbrain.wiki.base import page_snapshot

    wiki.write_page(tmp_path, "A", "Nội dung A.", page_type="concept")
    with page_snapshot(tmp_path):
        assert [p.title for p in wiki.iter_wiki_pages(tmp_path)] == ["A"]
        wiki.write_page(tmp_path, "B", "Nội dung B.", page_type="concept")
        assert [p.title for p in wiki.iter_wiki_pages(tmp_path)] == ["A", "B"]
    assert "[[B]]" in (tmp_path / "_Wiki" / "_meta" / "index.md").read_text(encoding="utf-8")


def test_page_snapshot_reads_disk_once_per_window(tmp_path: Path):
    # Profile query_context: nó nạp lại TOÀN BỘ trang 3 lần/câu (chính nó + search + _page_vectors)
    # → parse YAML 445 trang ×3. Cửa sổ chỉ-đọc chụp 1 lần; ra khỏi cửa sổ phải thấy đĩa mới lại.
    from secondbrain.wiki.base import page_snapshot

    _page(tmp_path, "A", "nội dung a")
    calls = {"n": 0}
    import secondbrain.wiki.base as wb

    orig = wb._read_wiki_pages
    try:
        wb._read_wiki_pages = lambda v: (calls.__setitem__("n", calls["n"] + 1), orig(v))[1]
        with page_snapshot(tmp_path):
            a = wiki.iter_wiki_pages(tmp_path)
            b = wiki.iter_wiki_pages(tmp_path)
            with page_snapshot(tmp_path):                 # tái nhập: vẫn cùng 1 lần đọc
                c = wiki.iter_wiki_pages(tmp_path)
            _page(tmp_path, "B", "trang mới giữa cửa sổ")
            assert [p.title for p in wiki.iter_wiki_pages(tmp_path)] == ["A"]   # ảnh chụp cũ
        assert calls["n"] == 1 and a is b is c
        titles = sorted(p.title for p in wiki.iter_wiki_pages(tmp_path))
        assert titles == ["A", "B"] and calls["n"] == 2   # ra ngoài → đọc lại đĩa
    finally:
        wb._read_wiki_pages = orig


def test_privacy_scan_cache_follows_edited_note(tmp_path: Path):
    # (tên test KHÔNG được chứa 'secret'/'_sensitive': luật ĐƯỜNG DẪN của is_sensitive_note coi
    #  thư mục chứa các chuỗi đó là nhãn nhạy cảm → tmp_path của pytest làm test tự bẫy mình.)
    # `query_context` gọi is_sensitive_note cho MỌI trang MỖI query (đo: 288ms/câu) → phải cache,
    # nhưng cache theo mtime/size: thêm secret vào note thì lượt sau PHẢI thấy, không có cửa sổ mù.
    import os

    from secondbrain.vault_io import load_note

    p = tmp_path / "n.md"
    p.write_text("---\ntags: []\n---\n# N\n\nnội dung thường\n", encoding="utf-8")
    assert not wiki.is_sensitive_note(load_note(p))

    p.write_text("---\ntags: []\n---\n# N\n\nkhoá: sk-q8Xm2LwT9vRk4ZpN7cYb1HdF3sJ6\n",
                 encoding="utf-8")
    os.utime(p, (p.stat().st_atime, p.stat().st_mtime + 2))
    assert wiki.is_sensitive_note(load_note(p))


def test_vault_lock_blocks_other_process_and_steals_stale(tmp_path: Path):
    # Điểm yếu #9: MCP là mặt phẳng ĐA CLIENT trên cùng 1 vault + nightly repair → hai bên cùng
    # ghi một trang thì bên sau ĐÈ mất phần của bên trước, âm thầm. Khoá tuần tự hoá chuỗi ghi.
    import os
    import time

    import pytest
    from secondbrain.wiki.base import lock_path, vault_lock

    lp = lock_path(tmp_path)
    lp.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text("99999 tiến-trình-khác", encoding="utf-8")   # giả lập client khác đang giữ khoá
    t0 = time.perf_counter()
    with pytest.raises(TimeoutError):
        with vault_lock(tmp_path, timeout=0.2):
            pass
    assert time.perf_counter() - t0 < 5                        # phải BÁO LỖI nhanh, không treo

    # Khoá MỒ CÔI (tiến trình chết giữa đường) không được treo vault vĩnh viễn → giành sau `stale`.
    os.utime(lp, (time.time() - 600, time.time() - 600))
    with vault_lock(tmp_path, timeout=0.2, stale=60):
        assert lp.exists()
        with vault_lock(tmp_path, timeout=0.2):                # tái nhập trong cùng tiến trình
            pass
        assert lp.exists()                                     # lối ra trong cùng KHÔNG nhả khoá
    assert not lp.exists()                                     # ra khỏi khối ngoài mới nhả


def test_page_write_holds_lock_so_concurrent_writer_fails_fast(tmp_path: Path):
    # Đường ghi thật (`write_page`) phải nắm khoá: client khác đang ghi thì lượt này báo lỗi thay
    # vì lặng lẽ ghi đè. Chứng minh bằng cách chiếm khoá trước rồi gọi save_page.
    import pytest
    from secondbrain.wiki.base import lock_path

    lp = lock_path(tmp_path)
    lp.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text("99999 client-khác", encoding="utf-8")
    import secondbrain.wiki.base as wb

    orig = wb.vault_lock
    try:                     # timeout mặc định 10s → rút ngắn cho test khỏi chờ
        wb.vault_lock = lambda v, **kw: orig(v, timeout=0.2, stale=kw.get("stale", 60))
        with pytest.raises(TimeoutError):
            wiki.save_page(tmp_path, "Trang mới", "nội dung")
    finally:
        wb.vault_lock = orig
    assert not (tmp_path / "_Wiki" / "Trang mới.md").exists()   # KHÔNG ghi gì khi chưa có khoá


# ── Guard ghi + lint chống "dồn 1 trang / chép trùng / xoá ngầm" (ca ERCF 2026-10-03) ─────────

_S1 = "Backbone chung trích feature maps ở ba mức khác nhau cho cả hai nhánh của mô hình."
_S2 = "Nhánh cục bộ lấy ROI mắt từ các tầng sớm có độ phân giải không gian cao hơn."
_S3 = "Query của cross-attention được điều kiện hoá bởi vector ngữ cảnh khuôn mặt toàn cục."


def test_prose_sentences_ignores_nav_lines_and_short_fragments():
    # Đo vault thật: không bỏ dòng '- [[Trang]]' thì tên trang dài ≥8 từ trong '## Liên quan' bị
    # đếm thành "câu trùng" ở hàng chục trang.
    from secondbrain.wiki.text import prose_sentences

    body = (f"{_S1}\n\n## Liên quan\n- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp "
            "Chuyên gia (MoE)]]\n| ô | bảng |\n### 5.1. Tiêu đề ngắn\n"
            # Hàng tiêu đề bảng ≥8 'từ' lặp ở mọi bảng cùng paper — không phải văn xuôi bị chép.
            "| Method | 16k | 32k | 64k | 128k | 16k | 32k | 64k | 128k |")
    assert prose_sentences(body) == {_S1.lower().rstrip(".")}


def test_save_refuses_oversized_page(tmp_path: Path):
    # Gemini dồn nguyên bản đặc tả ERCF (36k ký tự) vào MỘT trang; trang hợp lệ lớn nhất: 20.9k.
    big = "Một câu mô tả kiến trúc đủ dài để tính là văn xuôi số {i}. " * 600
    res = wiki.save_page(tmp_path, "Trang khổng lồ", big.format(i=1))
    assert res.get("reason") == "oversized" and "TÁCH" in res["error"]
    assert not (tmp_path / "_Wiki" / "Trang khổng lồ.md").exists()


def test_save_refuses_copying_sentences_from_another_page(tmp_path: Path):
    _page(tmp_path, "Trang gốc", f"{_S1} {_S2} {_S3}")
    res = wiki.save_page(tmp_path, "Trang chép", f"Mở đầu riêng.\n\n{_S1} {_S2} {_S3}")
    assert res.get("reason") == "duplicate" and "[[Trang gốc]] (3 câu)" in res["error"]
    assert not (tmp_path / "_Wiki" / "Trang chép.md").exists()
    # Trích 1–2 câu (định nghĩa dùng chung) vẫn được — chỉ chặn chép hàng loạt.
    ok = wiki.save_page(tmp_path, "Trang trích ít", f"Ý riêng hoàn toàn mới ở đây nhé.\n\n{_S1}")
    assert "error" not in ok


def test_save_guard_counts_only_new_sentences_and_skips_archived(tmp_path: Path):
    # Trang CŨ đã lỡ trùng vẫn sửa được (chỉ tính câu MỚI so với bản cũ của chính nó) — guard mà
    # khoá luôn đường sửa thì agent hết cách chữa trang xấu.
    _page(tmp_path, "Trang gốc", f"{_S1} {_S2} {_S3}")
    _page(tmp_path, "Trang lỡ trùng", f"{_S1} {_S2} {_S3}")
    res = wiki.save_page(tmp_path, "Trang lỡ trùng", f"{_S1} {_S2} {_S3}\n\nBổ sung một ý mới.",
                         replace=True)
    assert "error" not in res
    # Trang đã ARCHIVE nằm ngoài truy hồi → không chặn việc viết lại nội dung sau khi dọn (đúng ca:
    # archive trang dump ERCF rồi tách lại thành nhiều trang).
    wiki.archive_page(tmp_path, "Trang gốc")
    wiki.archive_page(tmp_path, "Trang lỡ trùng")
    assert "error" not in wiki.save_page(tmp_path, "Trang tách", f"{_S1} {_S2} {_S3}")


def test_save_refuses_alias_equal_to_existing_page_title(tmp_path: Path):
    # Gemini tạo 'FGI-Net (…)' với alias đúng bằng tên trang 'Lightweight Gaze…' đã có → 1 paper,
    # 2 trang, còn mâu thuẫn số liệu (FLOPs 0.38G vs 0.98G).
    _page(tmp_path, "Lightweight Gaze Model", "Trang có sẵn về một paper.")
    res = wiki.save_page(tmp_path, "FGI-Net", "Trang mới về cùng paper đó.",
                         aliases=["Lightweight Gaze Model"])
    assert res.get("reason") == "alias_clash" and "[[Lightweight Gaze Model]]" in res["error"]


def test_ask_save_path_can_skip_guard(tmp_path: Path):
    # `ask --save` lưu câu trả lời GHÉP từ chính các trang wiki → trùng câu là bản chất.
    _page(tmp_path, "Trang gốc", f"{_S1} {_S2} {_S3}")
    res = wiki.save_page(tmp_path, "Câu trả lời", f"{_S1} {_S2} {_S3}", guard=False)
    assert "error" not in res


def test_lint_flags_duplicates_oversized_and_vanished_pages(tmp_path: Path):
    from secondbrain.wiki.base import log_path

    _page(tmp_path, "A", f"{_S1} {_S2} {_S3}")
    _page(tmp_path, "B", f"{_S1} {_S2} {_S3}")
    _page(tmp_path, "To", "x " * 13_000)                 # > trần 25k ký tự
    _page(tmp_path, "Hub", "Xem [[Mất ngầm]] và [[Tên cũ]].")   # còn trỏ tới trang bị xoá ngầm
    _page(tmp_path, "Tên mới", "Trang thay thế.", aliases="[Tên cũ]")  # tên cũ đã thành alias
    lp = log_path(tmp_path)
    lp.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text(
        "## [2026-10-03] save | Tên cũ\n→ [[Tên cũ]] (created)\n\n"          # đã chuyển hướng
        "## [2026-10-03] save | Mất ngầm\n→ [[Mất ngầm]] (created)\n\n"      # xoá ngoài tool
        "## [2020-01-01] save | Cũ đã dọn\n→ [[Cũ đã dọn]] (created)\n\n"    # cũ + không ai trỏ
        "## [2026-10-02] save | Đã gộp\n→ [[Đã gộp]] (created)\n\n"
        "## [2026-10-02] merge | Đã gộp\n→ gộp vào [[A]]\n", encoding="utf-8")
    rep = wiki.lint(tmp_path)
    assert rep.duplicated_passages == ["A ⟷ B: 3 câu"]
    assert rep.oversized_pages and rep.oversized_pages[0].startswith("To ")
    assert [v.split(" (")[0] for v in rep.vanished_pages] == ["Mất ngầm"]


def _paper_raw(vault: Path, slug: str, title: str, text: str) -> None:
    inbox = vault / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / f"{slug}.md").write_text(
        f"---\nsource: https://arxiv.org/abs/x\n---\n# {title}\n\n{text}\n", encoding="utf-8")


def test_save_refuses_many_numbers_without_source_but_allows_internal_callout(tmp_path: Path):
    # Trang FGI-Net tiếng Việt (Gemini 2026-10-01, `sources: []`) có bảng benchmark BỊA (FLOPs 0.98G
    # thay 0.38G…) — lint số liệu không chạy vì trang không có nguồn để so.
    table = "| A | 3.74° | 0.98G |\n| B | 4.27° | 5.42° |\n| C | 3.99° | 10.19° |"
    res = wiki.save_page(tmp_path, "Bảng không nguồn", f"Kết quả các phương pháp.\n\n{table}")
    assert res.get("reason") == "unsourced_numbers" and "0.98" in res["error"]
    # Có nguồn thô → được ghi (lint unsupported_numbers sẽ đối chiếu từng số với nguồn).
    _paper_raw(tmp_path, "p", "Some Paper", "Bảng: 3.74 0.98 4.27 5.42 3.99 10.19.")
    assert "error" not in wiki.save_page(tmp_path, "Bảng có nguồn", table, sources=["p"])
    # Số từ thí nghiệm CỦA DỰ ÁN, khai minh bạch trong callout 'Kết quả nội bộ' → được ghi, lint im.
    internal = ("Ý chính của trang.\n\n> [!note] Kết quả nội bộ (PoC 3-fold)\n"
                "> ROI-CA đạt 2.86° test, 3.25° val, 11.6M tham số, 1.2 ms, 4.5% lỗi.")
    assert "error" not in wiki.save_page(tmp_path, "Ghi chú dự án", internal)
    assert not any(s.startswith("Ghi chú dự án") for s in wiki.lint(tmp_path).unsourced_numbers)


def test_save_refuses_full_paper_title_as_page_name(tmp_path: Path):
    # 'L2CS-Net - Fine-Grained…' không viết HOA nên lọt `_shouty_title` (agent thay ':' bằng ' - ').
    _paper_raw(tmp_path, "l2cs",
               "L2CS-Net: Fine-Grained Gaze Estimation in Unconstrained Environments",
               "Nội dung paper.")
    res = wiki.save_page(tmp_path, "L2CS-Net - Fine-Grained Gaze Estimation in Unconstrained "
                         "Environments", "Trang về paper.", sources=["l2cs"])
    assert res.get("reason") == "paper_title"
    assert "error" not in wiki.save_page(
        tmp_path, "L2CS-Net", "L2CS-Net ước lượng hướng nhìn bằng hai nhánh hồi quy góc riêng.",
        sources=["l2cs"])


def test_save_refuses_second_page_for_same_paper_but_allows_sub_concepts(tmp_path: Path):
    # Gemini tạo trang FGI-Net thứ hai (H1 chứa nguyên tiêu đề paper) dù đã có trang mang tên paper.
    paper = "Lightweight Gaze Estimation Model Via Fusion Global Information"
    _paper_raw(tmp_path, "fgi", paper, "Nội dung paper.")
    _page(tmp_path, paper, "Trang paper có sẵn.")
    res = wiki.save_page(tmp_path, "FGI-Net", f"# {paper} (FGI-Net)\n\nTóm tắt khác.",
                         sources=["fgi"])
    assert res.get("reason") == "same_paper" and res["existing"] == paper
    # Tách KHÁI NIỆM CON từ cùng paper (tên riêng, không tự nhận là trang paper) → hợp lệ.
    assert "error" not in wiki.save_page(
        tmp_path, "Res_CBAM", "Res_CBAM là module attention kênh và không gian trong backbone.",
        sources=["fgi"])


def test_enrich_does_not_paste_same_raw_block_into_second_page(tmp_path: Path):
    # Gốc của 16 cặp trang trùng cũ: `enrich` dán CÙNG khối định lượng của một nguồn vào MỌI trang
    # trích nguồn đó (đoạn paper OnlineWiCER nằm cả ở 'KV Cache' lẫn 'Reranker').
    from secondbrain.wiki.consolidation import enrich_from_raw

    _paper_raw(tmp_path, "w", "WiCER Paper",
               "One to two iterations recover 80% of lost quality "
               "with mean score 3.24 versus 1.99.\n\n"
               "Accuracy rises from 41.2% to 63.5% on the hardest split of the benchmark suite.")
    _page(tmp_path, "Trang A", "Nội dung A.", sources=["w"])
    _page(tmp_path, "Trang B", "Nội dung B.", sources=["w"])
    first = enrich_from_raw(tmp_path, "Trang A")
    assert first["added"] > 0
    second = enrich_from_raw(tmp_path, "Trang B")
    assert second["action"] == "noop" and second["reason"] == "owned_elsewhere"
    assert wiki.lint(tmp_path).duplicated_passages == []


def test_repair_dedupes_passages_zero_loss_keeping_most_on_topic_page(tmp_path: Path):
    # Nợ cũ: 4 khối (39/37/35/13 câu) dán vào 2–5 trang. Repair giữ ở trang hợp TÊN nhất, gỡ khỏi
    # trang còn lại — chỉ gỡ dòng mà mọi câu đều đã có ở trang giữ ⇒ không mất câu nào.
    from secondbrain import repair
    from secondbrain.vault_io import load_note
    from secondbrain.wiki.text import prose_sentences

    block = ("Full context KV cache inference keeps every document in the cache window.\n"
             "Full context KV cache inference avoids retrieval errors entirely on short corpora.\n"
             "Full context KV cache inference costs more memory than retrieval on long corpora.\n")
    _page(tmp_path, "Full-context KV cache inference", "Trang đúng chủ đề.\n\n" + block)
    _page(tmp_path, "Cache-Augmented Generation", "Ý riêng của CAG không trùng ai cả nhé.\n\n"
          "## Bổ sung định lượng từ nguồn\n\n" + block)
    before = set().union(*(prose_sentences(p.body) for p in wiki.iter_wiki_pages(tmp_path)))
    repair.apply(tmp_path, repair.plan(tmp_path))
    cag = load_note(tmp_path / "_Wiki" / "Cache-Augmented Generation.md").body
    full = load_note(tmp_path / "_Wiki" / "Full-context KV cache inference.md").body
    assert "keeps every document" not in cag and "keeps every document" in full
    assert "Ý riêng của CAG" in cag and "Bổ sung định lượng" not in cag     # vỏ mục rỗng bị gỡ
    after = set().union(*(prose_sentences(p.body) for p in wiki.iter_wiki_pages(tmp_path)))
    assert before == after                                                  # zero-loss
    assert wiki.lint(tmp_path).duplicated_passages == []


def test_write_page_strips_embedded_frontmatter_and_keeps_its_aliases(tmp_path: Path):
    # Ca 2026-10-01: Gemini dán nguyên note Obsidian (kèm frontmatter riêng) vào body → khối YAML
    # lồng sau H1, H1 lặp 2 lần, và alias trong khối KHÔNG có hiệu lực (hỏi 'GazeTR' không khớp).
    from secondbrain.vault_io import load_note

    body = ("# Gaze Estimation using Transformer\n\n---\ntags: [paper, gaze]\n"
            "aliases: [GazeTR, GazeTR-Hybrid]\ndate: 2021\n---\n\n"
            "# Gaze Estimation using Transformer\n\nNội dung thật.\n\n---\n\n"
            "Thước kẻ ngang giữ nguyên.")
    wiki.save_page(tmp_path, "Gaze Estimation using Transformer", body)
    n = load_note(tmp_path / "_Wiki" / "Gaze Estimation using Transformer.md")
    assert "tags: [paper" not in n.body and n.body.count("# Gaze Estimation using Transformer") == 1
    assert {"GazeTR", "GazeTR-Hybrid"} <= set(n.meta.get("aliases") or [])
    assert "Thước kẻ ngang giữ nguyên." in n.body             # '---' thường không bị đụng


def test_repair_cleans_existing_embedded_frontmatter(tmp_path: Path):
    from secondbrain import repair
    from secondbrain.vault_io import load_note

    # `_page` tự thêm '# EYEDIAP' → thân thành đúng mẫu Gemini: H1, khối YAML lồng, H1 lặp.
    _page(tmp_path, "EYEDIAP",
          "---\ntags: [dataset]\naliases: [Eye-DIAP]\n---\n\n# EYEDIAP\n\nDataset trong lab.")
    repair.apply(tmp_path, repair.plan(tmp_path))
    n = load_note(tmp_path / "_Wiki" / "EYEDIAP.md")
    assert "tags: [dataset]" not in n.body and "Eye-DIAP" in (n.meta.get("aliases") or [])


def test_rename_redirects_escaped_pipe_links_in_tables_and_archive(tmp_path: Path):
    # Link trong BẢNG markdown phải escape pipe: `[[Tên\|nhãn]]`. rename/merge từng bỏ sót dạng này
    # (đổi tên L2CS-Net 2026-10-03 báo '0 link redirect') và bỏ sót trang trong archive/ → gate đỏ.
    from secondbrain.wiki.memory import _redirect_links

    _page(tmp_path, "Old Paper Title", "nội dung")
    _page(tmp_path, "Bảng",
          "| Phương pháp | Lỗi |\n|---|---|\n| [[Old Paper Title\\|L2CS]] | 3.92° |")
    arch = tmp_path / "_Wiki" / "archive"
    arch.mkdir(parents=True, exist_ok=True)
    (arch / "Cũ.md").write_text("---\ntype: concept\nstatus: archived\n---\n# Cũ\n\nXem "
                                "[[Old Paper Title]].\n", encoding="utf-8")
    assert _redirect_links(tmp_path, "Old Paper Title", "L2CS-Net", apply=True) == 2
    assert "[[L2CS-Net\\|L2CS]]" in (tmp_path / "_Wiki" / "Bảng.md").read_text(encoding="utf-8")
    assert "[[L2CS-Net]]" in (arch / "Cũ.md").read_text(encoding="utf-8")


def test_lint_numbers_ignore_heading_section_numbers(tmp_path: Path):
    # '### 5.1. So với…' là số thứ tự mục, không phải số đo (báo oan khi viết lại trang FGI-Net).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "p.md").write_text("---\ntags: []\n---\n# P\n\nSai số 3.74 độ.\n", encoding="utf-8")
    _page(tmp_path, "Trang P", "## 5. Kết quả\n### 5.1. Bảng\nSai số 3.74°.\n### 5.2. Khác\n",
          sources=["p"])
    assert not any(s.startswith("Trang P") for s in wiki.lint(tmp_path).unsupported_numbers)


def test_lint_flags_measurement_number_absent_from_sources(tmp_path: Path):
    # Điểm yếu #4/#8: fact-check bằng LLM phải TẮT (gắn cờ nhầm synthesis hợp lệ), nhưng một CON SỐ
    # thì kiểm được máy móc: số đo trên trang phải có trong nguồn trang đang trích.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "paper.md").write_text(
        "---\ntags: []\n---\n# P\n\nF1 đạt 46.6 trên 11,656 câu hỏi, tăng tốc 4x, mô hình 70B.\n",
        encoding="utf-8")
    _page(tmp_path, "Đúng nguồn",
          "Đạt F1 46,6 trên 11.656 câu hỏi (viết kiểu Việt), nhanh 4×, bản 70B.",
          sources=["paper"])
    _page(tmp_path, "Bịa số", "Kết quả F1 đạt 88.8 và nhanh gấp 9×.", sources=["paper"])
    _page(tmp_path, "Không nguồn", "Một con số 77.7 treo lơ lửng.")

    # Bản trích PDF hay chèn dấu cách giữa số (`11, 656`, `79 .2`) → phải dán lại trước khi so.
    (inbox / "pdf.md").write_text(
        "---\ntags: []\n---\n# PDF\n\nBảng: # of Passages (P ) 11, 656 6 , 119 · AUC 79 .2\n",
        encoding="utf-8")
    _page(tmp_path, "Trang từ PDF", "Tập có 11.656 phân đoạn, AUC 79,2%.", sources=["pdf"])
    # Trang TỰ TÀI LIỆU HOÁ repo mang số đo tại chỗ → nguồn nghiên cứu không thể chứa, đừng báo oan.
    _page(tmp_path, "Thuật toán — Đo tại chỗ", "MRR 0.884 → 0.944 (đo trong repo).",
          sources=["paper"], tags="[project/algorithms]")

    flagged = {s.split(" → ")[0]: s for s in wiki.lint(tmp_path).unsupported_numbers}
    assert "Trang từ PDF" not in flagged
    assert "Thuật toán — Đo tại chỗ" not in flagged
    # Dấu phân cách thập phân Việt/Anh khác nhau nhưng GIÁ TRỊ trùng → không được báo oan.
    assert "Đúng nguồn" not in flagged
    assert "Không nguồn" not in flagged           # 0 nguồn đọc được → để rule weak_support lo
    assert "88.8" in flagged["Bịa số"] and "9" in flagged["Bịa số"]


def test_lint_traceable_when_source_captured(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "cap.md").write_text(
        "---\nsource: https://real.example/x\ntags: []\n---\n# Cap\n\nnội dung", encoding="utf-8"
    )
    _page(tmp_path, "Good", "claim", type="note", sources=["https://real.example/x"])
    rep = wiki.lint(tmp_path)
    assert not any("real.example" in s for s in rep.untraceable_sources)


def test_query_context_spends_body_budget_then_returns_cards(tmp_path: Path):
    # Đo thật 2026-09-20: trả 12 trang FULL = 12.5k token/câu, mà 39/40 câu đáp án ở trang hạng 1
    # → tiêu ngân sách từ trang hạng cao xuống; trang còn lại chỉ THẺ (outline + links) để agent
    # gọi wiki_read khi cần. Nếu không, mỗi câu hỏi nuốt nguyên vault vào context.
    big = "# T\n\nMở đầu về graphrag.\n\n## Chi tiết\n" + ("graphrag dày. " * 400)
    for name in ("Alpha", "Beta", "Gamma"):
        _page(tmp_path, name,
              big.replace("# T", f"# {name}") + f"\n\n## Liên quan\n- [[{name}X]]\n")
        _page(tmp_path, f"{name}X", "Trang phụ graphrag.")
    res = wiki.query_context(tmp_path, "graphrag", k=8, full_body=True, body_budget=7000)
    got = res["pages"]
    assert (got[0].get("body") or "").startswith("# ")            # hạng 1: nguyên trang
    assert sum(len(p.get("body") or "") for p in got) <= 7000     # KHÔNG vượt ngân sách
    cards = [p for p in got if p.get("body_omitted")]
    assert cards and all("body" not in p for p in cards)
    assert any(p["outline"] for p in got)                          # thẻ vẫn nói trang có mục gì
    assert any(p["links"] for p in got)                            # … và đi tiếp được sang đâu
    kept = wiki._enrich_page_bodies(tmp_path, got)                 # answer() không được phình lại
    assert sum(len(p.get("body") or "") for p in kept) <= 7000
    unlimited = wiki.query_context(tmp_path, "graphrag", k=8, full_body=True, body_budget=0)
    assert sum(len(p.get("body") or "") for p in unlimited["pages"]) > 7000   # 0 = như cũ


def test_fit_body_keeps_intro_and_matching_section(tmp_path: Path):
    from secondbrain.wiki.retrieval import _fit_body, page_outline

    body = ("# X\n\nĐịnh nghĩa mở đầu.\n\n## Cài đặt\n" + ("cài đặt docker. " * 60)
            + "\n\n## Đánh giá\n" + ("recall benchmark hotpot. " * 60))
    assert page_outline(body) == ["Cài đặt", "Đánh giá"]
    out = _fit_body(body, ["recall", "benchmark"], 1400)
    assert "Định nghĩa mở đầu" in out and "recall benchmark" in out
    assert "cài đặt docker" not in out                  # mục không khớp: cắt
    assert "✂️ Mục chưa hiện" in out and "Cài đặt" in out    # nhưng NÓI RÕ đã cắt gì


def test_query_context_tags_coverage_for_gate(tmp_path: Path):
    # D4: query_context gắn coverage + status để LLM cân nhắc độ tin.
    _page(tmp_path, "Solid", "graphrag là gì", source_count=5, status="evergreen")
    res = wiki.query_context(tmp_path, "graphrag", full_body=True)
    p = next((x for x in res["pages"] if x["title"] == "Solid"), None)
    assert p and p["coverage"].startswith("high") and p["status"] == "evergreen"


def test_evolve_neighbors_auto_links_similar(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Alpha", "noi dung")
    _page(tmp_path, "Beta", "noi dung")                    # giống nhưng chưa nối
    monkeypatch.setattr(wiki, "_page_vectors", lambda v, pages: [[1.0, 0.0]] * len(pages))
    linked = wiki.evolve_neighbors(tmp_path, "Alpha")
    assert "Beta" in linked
    alpha = (tmp_path / "_Wiki" / "Alpha.md").read_text(encoding="utf-8")
    beta = (tmp_path / "_Wiki" / "Beta.md").read_text(encoding="utf-8")
    assert "[[Beta]]" in alpha and "[[Alpha]]" in beta     # nối 2 chiều
    assert "## Liên quan" in alpha


def test_evolve_neighbors_needs_two_way_closeness(tmp_path: Path, monkeypatch):
    # Hồi quy vault thật 2026-09-20: trang AWQ (lượng tử hoá TRỌNG SỐ) bị nối sang 3 trang nén NGỮ
    # CẢNH (cosine 0.56–0.60 một chiều). Nay cần cosine ≥0.62 VÀ gần nhau HAI CHIỀU (mutual k-NN).
    vecs = {"AWQ": [1.0, 0.0, 0.0],
            "GPTQ": [0.95, 0.31, 0.0],          # gần AWQ cả 2 chiều → ĐƯỢC nối
            "Nén ngữ cảnh": [0.72, 0.0, 0.70],  # ≥0.62 với AWQ, nhưng có 11 trang gần nó hơn
            "Xa": [0.0, 0.0, 1.0]}              # dưới ngưỡng
    for t in vecs:
        _page(tmp_path, t, "noi dung")
    for i in range(11):                          # cụm sát 'Nén ngữ cảnh' → đẩy AWQ khỏi top-10
        n = f"Nén {i}"
        _page(tmp_path, n, "noi dung")
        vecs[n] = [0.70, 0.02 * (i + 1), 0.71]
    monkeypatch.setattr(wiki, "_page_vectors",
                        lambda v, pages: [vecs[p.title] for p in pages])
    linked = wiki.evolve_neighbors(tmp_path, "AWQ")
    assert linked == ["GPTQ"]
    body = (tmp_path / "_Wiki" / "Nén ngữ cảnh.md").read_text(encoding="utf-8")
    assert "[[AWQ]]" not in body                 # không còn back-link sai


# ── Auto-linker thông minh: fuzzy viết tắt/ký hiệu + alias (Todo wiki_save) ──────

def test_norm_name_and_acronym_helpers():
    assert wiki._norm_name("AI & ML") == "ai and ml"       # '&' → 'and'
    assert wiki._norm_name("A.I.") == "ai"                 # bỏ dấu chấm
    assert wiki._acronym("Artificial Intelligence") == "ai"
    assert wiki._acronym("RAG") == ""                      # 1 từ → không có acronym


def test_resolve_action_acronym_avoids_duplicate(tmp_path: Path):
    # 'AI' nạp khi đã có 'Artificial Intelligence' → UPDATE trang cũ, KHÔNG tạo trang trùng.
    _page(tmp_path, "Artificial Intelligence", "trí tuệ nhân tạo")
    res = wiki.resolve_action(tmp_path, "AI")
    assert res["action"] == "update" and res["target"] == "Artificial Intelligence"


def test_resolve_action_symbol_variant(tmp_path: Path):
    _page(tmp_path, "Research and Development", "R&D")
    res = wiki.resolve_action(tmp_path, "Research & Development")  # '&' ↔ 'and'
    assert res["action"] == "update" and res["target"] == "Research and Development"


def test_resolve_action_matches_frontmatter_alias(tmp_path: Path):
    # Alias KHÔNG phải acronym → chỉ khớp được nhờ đọc frontmatter aliases.
    _page(tmp_path, "Mem0", "bộ nhớ", aliases=["Memory Zero"])
    res = wiki.resolve_action(tmp_path, "Memory Zero")
    assert res["action"] == "update" and res["target"] == "Mem0"


def test_check_links_alias_link_not_broken(tmp_path: Path):
    _page(tmp_path, "Artificial Intelligence", "tri tue", aliases=["AI"])
    chk = wiki.check_links(tmp_path, "Xem thêm [[AI]] và [[Không Có Trang]].")
    assert "AI" not in chk["broken_links"]                 # alias → hợp lệ
    assert "Không Có Trang" in chk["broken_links"]         # thật sự thiếu → vẫn báo


def test_lint_alias_link_valid_and_counts_inbound(tmp_path: Path):
    _page(tmp_path, "Artificial Intelligence", "tri tue", aliases=["AI"])
    _page(tmp_path, "User", "tham khảo [[AI]] ở đây")
    rep = wiki.lint(tmp_path)
    assert rep.broken_links == []                          # [[AI]] không bị tính gãy
    assert "Artificial Intelligence" not in rep.orphans    # alias link vẫn tính inbound


def test_write_page_persists_aliases(tmp_path: Path):
    wiki.write_page(tmp_path, "Large Language Model", "mô hình", aliases=["LLM", "đại ngôn ngữ"])
    page = (tmp_path / "_Wiki" / "Large Language Model.md").read_text(encoding="utf-8")
    assert "aliases:" in page and "LLM" in page


def test_write_page_update_keeps_unmanaged_meta(tmp_path: Path):
    """Ghi đè thân trang (re-ingest/wiki_save) KHÔNG xoá summary/review_by/alias cũ."""
    wiki.write_page(tmp_path, "Mem0", "bản 1", aliases=["mem-zero"])
    pf = tmp_path / "_Wiki" / "Mem0.md"
    vault_io.patch_frontmatter(pf, {"summary": "Lớp bộ nhớ cho agent.", "review_by": "2027-01-01"})
    wiki.write_page(tmp_path, "Mem0", "bản 2", aliases=["Mem 0"], sources=["s1"])
    meta = vault_io.load_note(pf).meta
    assert meta["summary"] == "Lớp bộ nhớ cho agent." and str(meta["review_by"]) == "2027-01-01"
    assert meta["aliases"] == ["mem-zero", "Mem 0"] and meta["sources"] == ["s1"]
    assert "bản 2" in vault_io.load_note(pf).body


# ── Autolink: quét cả vault, gắn [[link]] cho mention chưa nối ───────────────────

def test_autolink_automaton_matches_regex_loop_exactly():
    # Automaton (1 lượt quét) phải cho ĐÚNG kết quả vòng re.search cũ — kể cả ca 'Graph' chỉ xuất
    # hiện lần đầu BÊN TRONG 'Knowledge Graph' (cũ: không nối lần sau), ranh giới quanh ký hiệu.
    from secondbrain.vault_io import Note
    from secondbrain.wiki.maintenance import _autolink_body, _surface_automaton

    smap = {"knowledge graph": "Knowledge Graph", "graph": "Graph Theory", "c++": "C++",
            "rag": "RAG", "vector database": "Vector Database", "database": "Database"}
    surfaces = sorted(smap, key=len, reverse=True)
    bodies = [
        "Knowledge Graph dùng graph; sau đó lại nói Graph.",
        "Dùng C++ và c++17, không phải xc++ hay RAGs; RAG thì có.",
        "A vector database (Vector Database) khác database thường. Database!",
        "`rag` trong code, [[RAG]] sẵn có, còn rag ở đây.",
        "Đoạn tiếng Việt có İstanbul và graph-theory.",
    ]
    auto = _surface_automaton(surfaces)
    for b in bodies:
        note = Note(path=Path("T.md"), meta={}, body=b)
        assert _autolink_body(note, surfaces, smap, None, auto) == \
            _autolink_body(note, surfaces, smap, None, None), b


def test_save_refuses_empty_shell_page_from_source_but_allows_short_real_page(tmp_path: Path):
    # Di sản: 'Online WiCER' chỉ còn tiêu đề + mục lục link, 'Redis' rỗng — dù có nguồn thô.
    _paper_raw(tmp_path, "src", "Some Paper", "Nội dung nguồn.")
    res = wiki.save_page(tmp_path, "Vỏ", "# Vỏ\n\n## Liên quan\n- [[A]]\n- [[B]]", sources=["src"])
    assert res.get("reason") == "stub"
    ok = wiki.save_page(tmp_path, "Ngắn mà thật",
                        "Khái niệm này nén KV cache bằng lượng tử hoá theo khối, giảm bộ nhớ.",
                        sources=["src"])
    assert "error" not in ok


def test_save_refuses_same_concept_page_with_shared_source(tmp_path: Path):
    # Ca MRL ×3: 'X (MRL)' và 'X' cùng một paper → trang thứ hai bị từ chối; khác nguồn thì được.
    _paper_raw(tmp_path, "mrl", "Matryoshka Representation Learning", "Nội dung nguồn.")
    _paper_raw(tmp_path, "other", "Another Source", "Nội dung khác.")
    body = "Học biểu diễn lồng nhau cho phép cắt bớt số chiều embedding mà vẫn giữ độ chính xác."
    assert "error" not in wiki.save_page(tmp_path, "Matryoshka Learning (MRL)", body,
                                         sources=["mrl"])
    res = wiki.save_page(tmp_path, "Matryoshka Learning", body + " Bản thứ hai.",
                         sources=["mrl"])
    # resolve_action (A-MEM) có thể đã gộp vào trang cũ; nếu không thì guard từ chối — cả hai
    # đường đều KHÔNG được sinh trang thứ hai.
    assert res.get("reason") == "same_concept" or res.get("title") == "Matryoshka Learning (MRL)"
    assert not (tmp_path / "_Wiki" / "Matryoshka Learning.md").exists()
    from secondbrain.wiki.memory import provenance_guard
    direct = provenance_guard(tmp_path, "Matryoshka Learning", "Matryoshka Learning", body,
                              sources=["mrl"], aliases=None, has_raw_source=True, exempt=False,
                              is_new=True)
    assert direct["reason"] == "same_concept"
    assert direct["existing"] == "Matryoshka Learning (MRL)"
    assert "error" not in wiki.save_page(tmp_path, "Matryoshka Learning (khác)",
                                         body + " Góc nhìn khác.", sources=["other"])


def test_lint_flags_same_concept_pages_and_stubs(tmp_path: Path):
    wiki.write_page(tmp_path, "AutoGPT", "Nền tảng agent tự trị " * 10, sources=["s1"])
    wiki.write_page(tmp_path, "AutoGPT (GitHub Stats)", "Thống kê kho GitHub " * 12,
                    sources=["s1"])
    wiki.write_page(tmp_path, "LLM Wiki App (a)", "Ứng dụng wiki của tác giả a " * 8,
                    sources=["sa"])
    wiki.write_page(tmp_path, "LLM Wiki App (b)", "Ứng dụng wiki của tác giả b " * 8,
                    sources=["sb"])
    wiki.write_page(tmp_path, "Vỏ Rỗng", "## Liên quan\n- [[AutoGPT]]", sources=["s2"])
    rep = wiki.lint(tmp_path)
    assert rep.same_concept_pages == ["AutoGPT ↔ AutoGPT (GitHub Stats)"]   # khác nguồn: không
    assert any(s.startswith("Vỏ Rỗng") for s in rep.stub_pages)
    assert not any(s.startswith("AutoGPT") for s in rep.stub_pages)


def test_defer_index_rebuilds_once_with_every_page(tmp_path: Path, monkeypatch):
    # Lô N lần ghi: index.md dựng 1 lần khi thoát (trước: sau MỖI lần ghi → O(N²)).
    import secondbrain.wiki.pages as pg

    calls = {"n": 0}
    real = pg.iter_wiki_pages

    def counting(v):
        calls["n"] += 1
        return real(v)
    with wiki.defer_index(tmp_path):
        for i in range(5):
            wiki.write_page(tmp_path, f"Trang {i}", f"Nội dung {i}.", page_type="concept")
        monkeypatch.setattr(pg, "iter_wiki_pages", counting)
        with wiki.defer_index(tmp_path):                       # lồng nhau an toàn
            wiki.rebuild_index(tmp_path)
        assert calls["n"] == 0                                  # còn trong cửa sổ → chưa dựng
    assert calls["n"] == 1
    idx = (tmp_path / "_Wiki" / "_meta" / "index.md").read_text(encoding="utf-8")
    assert all(f"[[Trang {i}]]" in idx for i in range(5))


def test_leftmost_longest_matches_regex_finditer():
    # lint missing_xrefs: automaton phải ra ĐÚNG chuỗi kết quả của regex alternation cũ.
    import re as _re

    from secondbrain.wiki.maintenance import _leftmost_longest, _surface_automaton

    names = ["knowledge graph", "graph", "rag", "agentic rag", "c++", "kv cache", "cache"]
    pat = _re.compile(r"\b(?:" + "|".join(_re.escape(n) for n in sorted(
        names, key=len, reverse=True)) + r")\b")
    auto = _surface_automaton(names)
    for text in ["knowledge graph và graph, agentic rag rồi rag; kv cache khác cache.",
                 "kv cachex không khớp nhưng cache thì có; c++ và xc++ và c++17.",
                 "graphrag, ragtime, knowledge graphs, agentic ragx rag."]:
        assert _leftmost_longest(text, auto) == [m.group(0) for m in pat.finditer(text)], text


def test_autolink_skips_ambiguous_single_word_alias(tmp_path: Path):
    # Ca thật: alias 'Orca' của 'Orca (ADE)' nối nhầm 'Orca' (hệ thống serving) trong LLM Serving.
    wiki.write_page(tmp_path, "Orca (ADE)", "Môi trường chạy agent song song.",
                    aliases=["Orca", "Orca ADE", "ADE"])
    wiki.write_page(tmp_path, "LLM Serving", "So với FasterTransformer và Orca, còn Orca ADE "
                    "là chuyện khác; ADE cũng vậy.")
    added = wiki.autolink(tmp_path).by_page.get("LLM Serving", [])
    assert any("Orca ADE" in a for a in added)                  # alias nhiều từ vẫn nối
    assert not any(a.startswith("Orca →") for a in added)


def test_autolink_never_targets_navigation_pages(tmp_path: Path):
    # Ca thật 2026-12-05: alias 'Thuật toán' của MOC 'Bản đồ — Thuật toán…' nối mọi lần nhắc chữ đó.
    wiki.write_page(tmp_path, "Bản đồ — Thuật toán", "Mục lục.", page_type="moc",
                    aliases=["Thuật toán", "Bản đồ thuật toán"])
    wiki.write_page(tmp_path, "GraphRAG", "Đồ thị tri thức cho RAG.")
    wiki.write_page(tmp_path, "Note", "Thuật toán này dùng GraphRAG.")
    added = wiki.autolink(tmp_path).by_page.get("Note", [])
    assert any("GraphRAG" in a for a in added)
    assert not any("Bản đồ" in a for a in added)


def test_autolink_wraps_first_mention_only(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "đồ thị")
    _page(tmp_path, "Note", "GraphRAG rất tốt. GraphRAG cũng mạnh.")
    rep = wiki.autolink(tmp_path, apply=True)
    body = (tmp_path / "_Wiki" / "Note.md").read_text(encoding="utf-8")
    assert body.count("[[GraphRAG]]") == 1          # chỉ lần nhắc ĐẦU
    assert "GraphRAG cũng mạnh" in body             # lần 2 giữ nguyên
    assert rep.links_added == 1 and rep.applied is True


def test_autolink_dry_run_does_not_modify(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "x")
    _page(tmp_path, "Note", "GraphRAG tốt")
    before = (tmp_path / "_Wiki" / "Note.md").read_text(encoding="utf-8")
    rep = wiki.autolink(tmp_path, apply=False)
    after = (tmp_path / "_Wiki" / "Note.md").read_text(encoding="utf-8")
    assert before == after                          # DRY-RUN: không ghi
    assert rep.links_added == 1 and rep.applied is False


def test_autolink_skips_code_and_existing_link(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "x")
    _page(tmp_path, "Note", "Đã có [[GraphRAG]]. Còn `GraphRAG` trong code.")
    rep = wiki.autolink(tmp_path, apply=True)
    body = (tmp_path / "_Wiki" / "Note.md").read_text(encoding="utf-8")
    assert body.count("[[GraphRAG]]") == 1          # không nhân đôi link sẵn
    assert "`GraphRAG`" in body                     # trong code giữ nguyên
    assert "Note" not in rep.by_page                # không gắn gì mới


def test_autolink_uses_alias_with_label(tmp_path: Path):
    _page(tmp_path, "Mem0", "bộ nhớ", aliases=["Memory Zero"])
    _page(tmp_path, "Note", "Tôi thích Memory Zero lắm.")
    wiki.autolink(tmp_path, apply=True)
    body = (tmp_path / "_Wiki" / "Note.md").read_text(encoding="utf-8")
    assert "[[Mem0|Memory Zero]]" in body           # alias → link có nhãn giữ chữ gốc


def test_autolink_skips_heading_and_self(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "# GraphRAG\n\nGraphRAG là chính nó, không tự link.")
    rep = wiki.autolink(tmp_path, apply=True)
    body = (tmp_path / "_Wiki" / "GraphRAG.md").read_text(encoding="utf-8")
    assert "[[GraphRAG]]" not in body               # không tự-link + không đụng heading
    assert "GraphRAG" not in rep.by_page


def test_autolink_semantic_gate_filters_homonym(tmp_path: Path, monkeypatch):
    # 'Python' (ngôn ngữ) vs câu nói về con rắn → cổng ngữ nghĩa chỉ nối câu ĐÚNG chủ đề.
    _page(tmp_path, "Python", "ngôn ngữ lập trình để code")
    _page(tmp_path, "Note A", "Tôi học Python để code mỗi ngày.")     # liên quan
    _page(tmp_path, "Note B", "Con Python siết chặt con mồi rồi nuốt.")  # con rắn

    def fake_embed(texts, **kw):
        out = []
        for t in texts:
            tl = t.lower()
            prog = 1.0 if ("code" in tl or "lập trình" in tl or "học" in tl) else 0.0
            snake = 1.0 if ("mồi" in tl or "siết" in tl or "nuốt" in tl) else 0.0
            out.append([prog, snake] if (prog or snake) else [0.0, 0.0])
        return out

    monkeypatch.setattr(
        wiki, "_page_vectors", lambda v, pages: fake_embed([wiki._emb_text(p) for p in pages])
    )
    monkeypatch.setattr("secondbrain.embeddings.embed", fake_embed)
    wiki.autolink(tmp_path, apply=True, semantic=True, sem_threshold=0.5)
    a = (tmp_path / "_Wiki" / "Note A.md").read_text(encoding="utf-8")
    b = (tmp_path / "_Wiki" / "Note B.md").read_text(encoding="utf-8")
    assert "[[Python]]" in a                         # ngữ cảnh lập trình → nối
    assert "[[Python]]" not in b                     # ngữ cảnh con rắn → cổng chặn


def test_find_duplicates_flags_near_dupe_keeps_canonical(tmp_path: Path, monkeypatch):
    # Bản gần-trùng chiếm chỗ top-k khi search (E2) → máy dò phải bắt đúng cặp, giữ bản canonical.
    _page(tmp_path, "GraphRAG", "Đồ thị tri thức cho RAG. Xem thêm [[Vector DB]].")
    _page(tmp_path, "GraphRAG (bản nháp)", "Đồ thị tri thức cho RAG.")
    _page(tmp_path, "Vector DB", "Cơ sở dữ liệu vector cho embedding.")

    import secondbrain.embeddings as emb

    def fake_cached(texts, path):
        return [[1.0, 0.0] if "GraphRAG" in t else [0.0, 1.0] for t in texts]

    monkeypatch.setattr(emb, "embed_cached", fake_cached)
    dupes = wiki.find_duplicates(tmp_path, threshold=0.92)
    assert len(dupes) == 1                            # KHÔNG oan trang khác nghĩa (Vector DB)
    assert dupes[0]["keep"] == "GraphRAG"             # canonical: body dài hơn (tie inbound=0)
    assert dupes[0]["drop"] == "GraphRAG (bản nháp)"


def test_search_reranker_optin_reorders_top(tmp_path: Path, monkeypatch):
    """SB_RERANKER bật → CE re-score cửa sổ top-20: trang CE chấm cao lên đầu."""
    _page(tmp_path, "Python (ngôn ngữ)", "python python python lập trình code thư viện.")
    _page(tmp_path, "Trăn Python", "python là loài trăn lớn sống ở châu Á.")

    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "embed", lambda ts, **kw: (_ for _ in ()).throw(RuntimeError()))
    monkeypatch.setenv("SB_RERANKER", "1")
    monkeypatch.setattr(
        emb, "rerank", lambda q, docs, **kw: [1.0 if "trăn" in d else 0.0 for d in docs]
    )
    hits = wiki.search(tmp_path, "python", k=2)
    assert hits[0].title == "Trăn Python"             # CE quyết định trong cửa sổ

    monkeypatch.setattr(
        emb, "rerank", lambda q, docs, **kw: (_ for _ in ()).throw(RuntimeError("no CE"))
    )
    hits = wiki.search(tmp_path, "python", k=2)
    assert hits[0].title == "Python (ngôn ngữ)"       # CE lỗi → giữ thứ tự hybrid (bm25)

    monkeypatch.delenv("SB_RERANKER")
    monkeypatch.setattr(emb, "rerank", lambda q, docs, **kw: [0.0, 1.0])
    hits = wiki.search(tmp_path, "python", k=2)
    assert hits[0].title == "Python (ngôn ngữ)"       # không bật env → không rerank


def test_write_page_prevents_case_collision(tmp_path: Path):
    """LLM tạo 'Sức khỏe' rồi 'sức khỏe' → guard tái dùng bản cũ, KHÔNG sinh file lệch case."""
    r1 = wiki.write_page(tmp_path, "Sức khỏe", "body 1", page_type="note")
    assert r1["action"] == "created" and r1["title"] == "Sức khỏe"
    r2 = wiki.write_page(tmp_path, "sức khỏe", "body 2 cập nhật", page_type="note")
    assert r2["action"] == "updated"                 # cập nhật bản cũ, không tạo mới
    assert r2["title"] == "Sức khỏe"                 # dùng case CANONICAL cũ
    files = list((tmp_path / "_Wiki").glob("*ức khỏe.md"))
    assert len(files) == 1                            # chỉ 1 file vật lý, không collision


def test_canonical_title_returns_existing_case(tmp_path: Path):
    _page(tmp_path, "GraphRAG", "body")
    assert wiki.canonical_title(tmp_path, "graphrag") == "GraphRAG"   # khác case → bản cũ
    assert wiki.canonical_title(tmp_path, "GraphRAG") == "GraphRAG"   # đúng case → nguyên
    assert wiki.canonical_title(tmp_path, "Mới toanh") == "Mới toanh"  # chưa có → giữ nguyên


def test_find_duplicates_skips_designed_detail_pair(tmp_path: Path, monkeypatch):
    """Cặp 2 lớp radar 'X' ↔ 'X (chi tiết)' là THIẾT KẾ (tóm tắt ↔ kho) — không đề xuất gộp."""
    _page(tmp_path, "Radar — AI Y tế", "Điểm chính về AI y tế.")
    _page(tmp_path, "Radar — AI Y tế (chi tiết)", "Kho tích luỹ đầy đủ về AI y tế.")

    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "embed_cached", lambda ts, p: [[1.0, 0.0] for _ in ts])
    assert wiki.find_duplicates(tmp_path, threshold=0.92) == []   # vector y hệt vẫn bỏ qua


def test_find_duplicates_offline_returns_empty(tmp_path: Path, monkeypatch):
    # Offline / thiếu model embedding → không đề xuất bừa, trả rỗng thay vì sập.
    _page(tmp_path, "A", "Nội dung A.")
    _page(tmp_path, "B", "Nội dung B.")

    import secondbrain.embeddings as emb

    def boom(texts, path):
        raise RuntimeError("no model")

    monkeypatch.setattr(emb, "embed_cached", boom)
    assert wiki.find_duplicates(tmp_path) == []


def test_assoc_graph_resolves_and_filters(tmp_path: Path):
    """Đồ thị liên tưởng: cạnh wiki↔wiki 2 chiều, resolve alias, BỎ link tới note raw."""
    _page(tmp_path, "Knowledge Graph", "Nói về [[Ontology]] và [[2026-01-01_raw_note|nguồn]].")
    _page(tmp_path, "Ontology", "Khái niệm nền.")
    from secondbrain.wiki import _assoc_graph, _is_active, iter_wiki_pages
    pages = [p for p in iter_wiki_pages(tmp_path) if _is_active(p)]
    adj = _assoc_graph(pages)
    assert "Ontology" in adj["Knowledge Graph"]          # cạnh xuôi
    assert "Knowledge Graph" in adj["Ontology"]          # 2 chiều
    assert all(u in adj for out in adj.values() for u in out)   # KHÔNG cạnh trỏ ra ngoài


def test_ppr_mass_flows_to_linked(tmp_path: Path):
    from secondbrain.wiki import _ppr
    adj = {"A": {"B"}, "B": {"A"}, "C": set()}
    pr = _ppr(adj, {"A": 1.0})
    assert pr["B"] > pr.get("C", 0.0)                    # hàng xóm của seed > trang cô lập


def test_search_graph_boost_lifts_linked_page(tmp_path: Path, monkeypatch):
    """Trang bản đồ khớp mạnh + LINK tới trang đích khớp yếu → boost kéo đích lên top."""
    _page(tmp_path, "Bản đồ RAG", "Tổng quan retrieval. Xem [[Trang Sâu]]. " + "retrieval " * 30)
    _page(tmp_path, "Trang Sâu", "chi tiết kỹ thuật riêng biệt retrieval")
    _page(tmp_path, "Trang Lạc", "chủ đề khác hẳn nhưng nhắc retrieval một lần")
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts, **k: [[1.0, 0.0] for _ in ts])
    from secondbrain import wiki
    off = wiki.search(tmp_path, "retrieval tổng quan", k=3, graph_boost=False)
    on = wiki.search(tmp_path, "retrieval tổng quan", k=3, graph_boost=True)
    rank_off = [h.title for h in off].index("Trang Sâu")
    rank_on = [h.title for h in on].index("Trang Sâu")
    assert rank_on <= rank_off                           # PPR không được làm TỤT trang có link


def test_ingest_resolves_vault_relative_source(tmp_path: Path, monkeypatch):
    # Regression: web capture trả 'saved_path' vault-relative ('00_Inbox/x.md'); ingest xưa gọi
    # load_note(source) thô → mở theo CWD worker → [Errno 2] ngay sau khi 'Đã lưu nguồn'.
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "s.md").write_text("---\ntags: []\n---\n# S\n\nNội dung nguồn.", encoding="utf-8")
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p, **k: "=== PAGE: Trang S ===\nThân trang.\n")
    res = wiki.ingest(tmp_path, "00_Inbox/s.md", verify=False, two_phase=False)
    assert res["action"] != "failed", res                # trước fix: FileNotFoundError → [Errno 2]
    assert any(w["title"] == "Trang S" for w in res["pages"])


def test_ingest_missing_source_fails_gracefully(tmp_path: Path):
    # Nguồn không tồn tại → trả {action: failed} rõ ràng, KHÔNG ném OSError thô cho worker.
    res = wiki.ingest(tmp_path, "00_Inbox/khong-co.md")
    assert res["action"] == "failed" and "không thấy nguồn" in res["error"]


def test_lint_gate_clean_vault(tmp_path: Path):
    _page(tmp_path, "A", "Trang A trỏ [[B]].")
    _page(tmp_path, "B", "Trang B trỏ lại [[A]].")
    res = wiki.lint_gate([tmp_path])
    assert res["broken"] == [] and res["collisions"] == [] and res["pages"] == 2


def test_lint_gate_flags_broken_link(tmp_path: Path):
    _page(tmp_path, "A", "Trang A trỏ [[Bóng Ma Không Tồn Tại]].")
    res = wiki.lint_gate([tmp_path])
    assert res["broken"] and any("Bóng Ma" in b for b in res["broken"])
    assert res["broken"][0].startswith(f"{tmp_path.name}: ")   # gắn tiền tố tên vault


def test_lint_gate_blocks_unparseable_frontmatter(tmp_path: Path):
    # 1 trang YAML hỏng làm SẬP iter_wiki_pages (search/lint/MCP) — gate phải CHẶN, không fail-open.
    _page(tmp_path, "A", "ổn.")
    (tmp_path / "_Wiki" / "Hỏng.md").write_text(
        "---\naliases: [x]\n- mảnh list sót\n---\nthân\n", encoding="utf-8")
    res = wiki.lint_gate([tmp_path])
    assert res["invalid"] and "Hỏng.md" in res["invalid"][0]


def test_lint_gate_flags_broken_cross_vault_deeplink(tmp_path: Path):
    """Stub radar trỏ obsidian:// sang vault cá nhân; trang đích bị gộp/đổi tên → gate chặn."""
    personal, radar = tmp_path / "vault", tmp_path / "radar"
    _page(personal, "Transformer", "đích.")
    _page(radar, "Ok", "[x](obsidian://open?vault=vault&file=_Wiki/Transformer.md)")
    _page(radar, "Gãy", "[x](obsidian://open?vault=vault&file=_Wiki/Ki%E1%BA%BFn%20tr%C3%BAc.md)")
    # vault ngoài cổng: bỏ qua
    _page(radar, "Lạ", "[x](obsidian://open?vault=khac&file=_Wiki/Z.md)")
    res = wiki.lint_gate([personal, radar])
    assert res["broken"] == ["radar: Gãy → obsidian://vault/_Wiki/Kiến trúc.md"]


def test_casefold_collisions_pure():
    assert wiki._casefold_collisions(["Foo", "Bar"]) == []
    assert wiki._casefold_collisions(["Sức khỏe", "sức khỏe"]) == ["Sức khỏe.md ↔ sức khỏe.md"]
    assert wiki._casefold_collisions(["A", "a", "A"]) == ["A.md ↔ a.md"]   # báo 1 lần/cặp


def test_novel_blocks_drops_duplicate_keeps_new():
    existing = "GraphRAG là retrieval trên đồ thị tri thức. Dùng cho multi-hop."
    add = (
        "GraphRAG là retrieval trên đồ thị tri thức.\n\n"   # trùng nghĩa → bỏ
        "Điểm mới: hỗ trợ streaming ingest."                # mới → giữ
    )
    out = wiki._novel_blocks(existing, add)
    assert "streaming ingest" in out                        # đoạn mới GIỮ
    assert "retrieval trên đồ thị" not in out               # đoạn trùng BỎ


def test_novel_blocks_keeps_paragraph_hiding_one_new_claim():
    # Đoạn 6 câu, 5 câu đã có + 1 câu MỚI: tính theo cả đoạn thì ≥82% từ trùng → bị bỏ, mất
    # câu mới. Xét TỪNG CÂU: còn 1 câu chưa có → giữ đoạn (zero-loss khi gộp trang).
    known = [
        "Mô hình nhúng văn bản biến câu thành vector dày đặc.",
        "Vector dày đặc cho phép tìm kiếm theo độ tương đồng cosine.",
        "Chỉ mục xấp xỉ giúp truy vấn nhanh trên hàng triệu vector.",
        "Chất lượng truy hồi phụ thuộc mạnh vào miền dữ liệu huấn luyện.",
        "Cần chuẩn hoá vector trước khi tính độ tương đồng cosine.",
    ]
    existing = " ".join(known)
    add = " ".join(known[:3] + ["Phương pháp này thất bại với truy vấn phủ định."] + known[3:])
    assert "phủ định" in wiki._novel_blocks(existing, add)
    assert not wiki._novel_blocks(existing, " ".join(known)).strip()   # trùng hết → vẫn bỏ
    # Chỉ còn đường kẻ/heading, không câu mới → noop (trước đây sinh '## Cập nhật' toàn '---').
    assert not wiki._novel_blocks(existing, f"---\n\n## Mục\n\n{known[0]}\n\n---").strip()


def test_merge_keeps_single_related_section(tmp_path: Path):
    # Ca thật (gộp 'In praise of memcached blog post' → Memcached 2026-10-04): '## Liên quan' của
    # trang gộp thành mục THỨ HAI trong '## Cập nhật'. Phải nhập vào mục cũ, bỏ link trùng.
    wiki.write_page(tmp_path, "B", "x.", page_type="concept")
    wiki.write_page(tmp_path, "C", "y.", page_type="concept")
    wiki.write_page(tmp_path, "K", "Khái niệm K rất quan trọng.\n\n## Liên quan\n- [[B]]",
                    page_type="concept")
    wiki.merge_page(tmp_path, "K", "Ý mới hoàn toàn về K.\n\n## Liên quan\n- [[B]]\n- [[C]]")
    body = wiki.load_note(tmp_path / "_Wiki" / "K.md").body
    assert body.count("## Liên quan") == 1 and body.count("[[B]]") == 1 and "[[C]]" in body
    assert "Ý mới hoàn toàn" in body


def test_consolidate_related_drops_empty_update_shell():
    from secondbrain.wiki.text import consolidate_related
    out = consolidate_related(
        "# T\n\nA.\n\n## Liên quan\n- [[X]]\n\n## Cập nhật [2026-10-04]\n\n## Liên quan\n- [[Y]]\n")
    assert out.count("## Liên quan") == 1 and "Cập nhật" not in out
    assert out.index("[[X]]") < out.index("[[Y]]")
    assert consolidate_related("# T\n\n## Liên quan\n- [[X]]\n") == "# T\n\n## Liên quan\n- [[X]]\n"


def test_novel_blocks_protects_numbers_and_formulas():
    # Zero-loss định lượng: đoạn mang SỐ mới / CÔNG THỨC mới luôn giữ dù trùng từ ngữ nhiều.
    existing = "Mô hình đạt độ chính xác cao trên benchmark."
    assert "91.0" in wiki._novel_blocks(existing, existing[:-1] + ": 91.0 hit@1.")
    assert "$L" in wiki._novel_blocks("Mô tả loss.", r"Loss $L = \|v-u\|^2$.")


def test_merge_page_noop_when_fully_duplicate(tmp_path: Path):
    # Chống LẶP (gốc bệnh 6 block): merge nội dung ĐÃ có → noop, KHÔNG dán '## Cập nhật' thừa.
    wiki.write_page(tmp_path, "K", "Khái niệm A. Khái niệm B rất quan trọng.", page_type="concept")
    res = wiki.merge_page(tmp_path, "K", "Khái niệm A. Khái niệm B rất quan trọng.")
    assert res["action"] == "noop"
    assert (tmp_path / "_Wiki" / "K.md").read_text(encoding="utf-8").count("## Cập nhật") == 0


def test_bloated_pages_detects_stacked_updates(tmp_path: Path):
    _page(tmp_path, "Phình",
          "gốc.\n\n## Cập nhật [2026-07-01]\n\nx\n\n## Cập nhật [2026-07-02]\n\ny\n")
    _page(tmp_path, "Sạch", "một block thôi.")
    titles = [t for t, _, _ in wiki.bloated_pages(tmp_path, min_blocks=2)]
    assert "Phình" in titles and "Sạch" not in titles


def test_consolidate_page_rewrites_and_keeps_frontmatter(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Lặp", "gốc dài dòng.\n\n## Cập nhật [d]\n\nlặp lại gốc dài dòng.\n",
          sources="[s1]", source_count=1)
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p, **k: "=== PAGE: Lặp ===\nBản gộp gọn.\n")
    r = wiki.consolidate_page(tmp_path, "Lặp")
    assert r["action"] == "consolidated" and r["split"] == 0
    note = wiki.load_note(tmp_path / "_Wiki" / "Lặp.md")
    assert "Bản gộp gọn" in note.body and note.body.count("## Cập nhật") == 0
    assert note.meta.get("sources") == ["s1"]              # frontmatter GIỮ


def test_consolidate_page_splits_into_linked_notes(tmp_path: Path, monkeypatch):
    # Phình quá → TÁCH: trang chính overwrite + trang con MỚI, nối [[link]] (đủ nhỏ cho model yếu).
    _page(tmp_path, "Big", "khối lớn A.\n\n## Cập nhật [d]\n\nkhối lớn B.\n", sources="[s1]")
    import secondbrain.llm as llm

    out = "=== PAGE: Big ===\nTổng quan. Xem [[Con X]].\n=== PAGE: Con X ===\nChi tiết con X.\n"
    monkeypatch.setattr(llm, "complete", lambda p, **k: out)
    r = wiki.consolidate_page(tmp_path, "Big")
    assert r["split"] == 1 and set(r["pages"]) == {"Big", "Con X"}
    assert (tmp_path / "_Wiki" / "Con X.md").exists()                    # trang con được tạo
    assert "[[Con X]]" in wiki.load_note(tmp_path / "_Wiki" / "Big.md").body


def test_consolidate_page_split_does_not_overwrite_existing(tmp_path: Path, monkeypatch):
    # Trang con TRÙNG tên đã có → KHÔNG đè (link tự resolve), tránh clobber trang khác.
    _page(tmp_path, "Big2", "gốc.\n\n## Cập nhật [d]\n\nlặp.\n")
    _page(tmp_path, "Đã Có", "NỘI DUNG CŨ QUAN TRỌNG")
    import secondbrain.llm as llm

    out = "=== PAGE: Big2 ===\nChính [[Đã Có]].\n=== PAGE: Đã Có ===\nbản mới đè bậy\n"
    monkeypatch.setattr(llm, "complete", lambda p, **k: out)
    wiki.consolidate_page(tmp_path, "Big2")
    assert "NỘI DUNG CŨ QUAN TRỌNG" in wiki.load_note(tmp_path / "_Wiki" / "Đã Có.md").body


def test_load_raw_sources_resolves_wikilink_and_path(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "paper_abc.md").write_text(
        "---\ntags: []\n---\nFACT SỐ 42 từ raw.\n", encoding="utf-8"
    )
    notes = wiki.load_raw_sources(
        tmp_path, ["[[paper_abc|Paper]]", "00_Inbox/paper_abc.md", "missing_x"]
    )
    assert len(notes) == 1                               # dedupe path
    assert "FACT SỐ 42" in notes[0].body


def test_consolidate_page_includes_raw_in_prompt(tmp_path: Path, monkeypatch):
    # Tách/gộp phải nhìn RAW — không chỉ body wiki (WiCER/Karpathy: chống mất fact).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "src1.md").write_text(
        "---\ntags: []\n---\nRAW_UNIQUE_TOKEN benchmark=99.1\n", encoding="utf-8"
    )
    _page(
        tmp_path, "PhìnhRaw",
        "tóm tắt thiếu.\n\n## Cập nhật [d]\n\nlặp.\n",
        sources='["[[src1|Src]]"]',
    )
    import secondbrain.llm as llm

    seen: list[str] = []

    def fake(p, **k):
        seen.append(p)
        return "=== PAGE: PhìnhRaw ===\nGọn có 99.1.\n"

    monkeypatch.setattr(llm, "complete", fake)
    # Tắt WiCER để chỉ 1 call compile — vẫn phải thấy RAW trong prompt.
    r = wiki.consolidate_page(tmp_path, "PhìnhRaw", verify=False)
    assert r["raw_sources"] == 1
    assert "RAW_UNIQUE_TOKEN" in seen[0]
    assert "NGUỒN RAW" in seen[0]


def test_consolidate_page_verify_pins_lost_raw_fact(tmp_path: Path, monkeypatch):
    # WiCER: score thấp → pin fact từ RAW → recompile (giống ingest --verify).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "src2.md").write_text(
        "---\ntags: []\n---\nCông thức quan trọng: E=mc^2 và số 7.77.\n", encoding="utf-8"
    )
    _page(
        tmp_path, "NeedVerify",
        "thiếu số.\n\n## Cập nhật [d]\n\nvẫn thiếu.\n",
        sources='["[[src2]]"]',
    )
    import secondbrain.llm as llm

    calls: list[str] = []

    def fake(p, **k):
        calls.append(p)
        # probe
        if "Sinh 1 câu hỏi kiểm tra" in p:
            return "Số liệu 7.77 là gì?"
        # judge: lần 1 kém, lần 2 đủ
        if "Chấm điểm 1–5" in p:
            return "2" if sum(1 for c in calls if "Chấm điểm" in c) <= 1 else "5"
        # diagnose
        if "Fact nào bị thiếu" in p:
            return "- số liệu 7.77 từ raw\n"
        # compile: lần sau phải thấy fact đã pin
        if "BẮT BUỘC giữ" in p:
            return "=== PAGE: NeedVerify ===\nGiữ số 7.77 sau pin.\n"
        return "=== PAGE: NeedVerify ===\nBản thiếu số.\n"

    monkeypatch.setattr(llm, "complete", fake)
    r = wiki.consolidate_page(tmp_path, "NeedVerify", verify=True)
    assert r["action"] == "consolidated"
    assert r["verify"]["iters"] >= 1
    assert any("7.77" in f for f in r["verify"]["pinned"])
    assert "7.77" in wiki.load_note(tmp_path / "_Wiki" / "NeedVerify.md").body
    # Pin bền: lần sau vẫn còn trong sổ.
    assert any("7.77" in f for f in wiki.get_fact_pins(tmp_path, "NeedVerify"))


def test_fact_pins_persist_and_seed_consolidate(tmp_path: Path, monkeypatch):
    wiki.add_fact_pins(tmp_path, "P", ["fact A bền", "fact B"])
    assert wiki.get_fact_pins(tmp_path, "P") == ["fact A bền", "fact B"]
    wiki.add_fact_pins(tmp_path, "P", ["fact A bền", "fact C"])  # dedupe A
    assert wiki.get_fact_pins(tmp_path, "P") == ["fact A bền", "fact B", "fact C"]

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "s.md").write_text("---\ntags: []\n---\nraw body\n", encoding="utf-8")
    _page(tmp_path, "P", "mỏng.\n", sources='["[[s]]"]')
    import secondbrain.llm as llm

    seen: list[str] = []

    def fake(p, **k):
        seen.append(p)
        if "Sinh 1 câu hỏi" in p:
            return "probe?"
        if "Chấm điểm" in p:
            return "5"
        return "=== PAGE: P ===\nđã có fact A bền.\n"

    monkeypatch.setattr(llm, "complete", fake)
    # Auto WiCER vì có raw; seed pin phải vào prompt compile đầu.
    r = wiki.consolidate_page(tmp_path, "P")  # verify=None → auto
    assert r["verify_enabled"] is True
    assert any("fact A bền" in p for p in seen if "BẮT BUỘC giữ" in p)


def test_thin_pages_detects_overcompressed(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "big.md").write_text(
        "---\ntags: []\n---\n" + ("RAWFACT " * 800), encoding="utf-8"
    )
    _page(tmp_path, "Thin", "ngắn.\n", sources='["[[big]]"]')
    _page(tmp_path, "Fat", "x" * 5000, sources='["[[big]]"]')
    rows = wiki.thin_pages(tmp_path, max_ratio=0.15, min_raw=1000)
    titles = [t for t, *_ in rows]
    assert "Thin" in titles and "Fat" not in titles


def test_enrich_from_raw_adds_missing_formula(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "paper.md").write_text(
        "---\ntags: []\n---\n"
        "Giới thiệu dài dòng không số.\n\n"
        "Công thức quan trọng: $F1 = 2PR/(P+R)$ đạt 0.911 trên 2Wiki.\n\n"
        "Kết luận chung chung.\n",
        encoding="utf-8",
    )
    _page(tmp_path, "Shallow", "Tóm tắt nông, thiếu công thức.\n", sources='["[[paper]]"]')
    r = wiki.enrich_from_raw(tmp_path, "Shallow")
    assert r["added"] > 0
    body = wiki.load_note(tmp_path / "_Wiki" / "Shallow.md").body
    assert "$F1" in body or "0.911" in body


def test_search_raw_prefers_page_sources(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "deep.md").write_text(
        "---\ntags: []\n---\nChi tiết benchmark F1=0.911 và công thức $E=mc^2$.\n",
        encoding="utf-8",
    )
    (inbox / "noise.md").write_text("---\ntags: []\n---\nother stuff\n", encoding="utf-8")
    hits = wiki.search_raw(
        tmp_path, "benchmark F1", k=3, prefer_sources=["[[deep|Deep]]"]
    )
    assert hits and hits[0]["title"] == "deep"
    assert "0.911" in hits[0]["body"]


def test_search_raw_semantic_windows_prefer_relevant_chunk(tmp_path: Path, monkeypatch):
    """Bitter lesson: prefer_sources → cửa sổ cosine, không cắt đầu paper lạc đề."""
    from secondbrain import embeddings

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    # Đoạn đầu lệch chủ đề; khối giữa đủ dài để đứng riêng; đuôi lại lạc đề.
    body = (
        "Intro unrelated padding about cats and weather.\n\n" * 40
        + ("Discount rate gamma equals 0.99 in the RL setup. " * 25 + "\n\n")
        + "More padding about cooking recipes and travel.\n\n" * 20
    )
    (inbox / "rl.md").write_text(f"---\ntags: []\n---\n{body}\n", encoding="utf-8")

    def fake_embed(texts, **k):
        out = []
        for t in texts:
            low = t.lower()
            if "0.99" in low and "discount" in low:
                out.append([1.0, 0.0, 0.0])
            elif "cats" in low or "weather" in low or "cooking" in low:
                out.append([0.0, 1.0, 0.0])
            else:
                out.append([0.9, 0.1, 0.0] if "discount" in low or "gamma" in low
                           else [0.1, 0.1, 0.1])
        return out

    monkeypatch.setattr(embeddings, "embed", fake_embed)
    hits = wiki.search_raw(
        tmp_path, "discount rate gamma", k=3,
        prefer_sources=["[[rl]]"], body_limit=3_000, windows=True,
    )
    assert hits and hits[0]["title"] == "rl"
    assert "0.99" in hits[0]["body"]
    assert "cats and weather" not in hits[0]["body"]
    assert len(hits[0]["body"]) < len(body) // 2
    # windows=False vẫn cắt đầu (hành vi cũ, có padding).
    head = wiki.search_raw(
        tmp_path, "discount rate gamma", k=1,
        prefer_sources=["[[rl]]"], body_limit=200, windows=False,
    )
    assert head and "cats" in head[0]["body"]


def test_search_raw_needle_beats_misleading_cosine(tmp_path: Path, monkeypatch):
    """Số/ID trong câu hỏi → ghim cửa sổ kim dù cosine thích đoạn mở đầu lạc đề."""
    from secondbrain import embeddings

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    body = (
        "OOLONG-Query_212 is a hard long-context coding task used in the paper.\n\n" * 30
        + "Trajectory cost for Qwen3-Coder on OOLONG-Query_212 was exactly $0.38.\n\n"
        + "More discussion of recursive language models without the price.\n\n" * 20
    )
    (inbox / "rlm.md").write_text(f"---\ntags: []\n---\n{body}\n", encoding="utf-8")

    def fake_embed(texts, **k):
        # Cosine cố ý ưu tiên đoạn chỉ nhắc tên task, không có giá.
        return [
            [1.0, 0.0] if "0.38" not in t and "OOLONG" in t else
            [0.2, 0.8] if "0.38" in t else [0.1, 0.1]
            for t in texts
        ]

    monkeypatch.setattr(embeddings, "embed", fake_embed)
    hits = wiki.search_raw(
        tmp_path,
        "Chi phí quỹ đạo Qwen3-Coder trên OOLONG-Query_212 là bao nhiêu?",
        k=3, prefer_sources=["[[rlm]]"], body_limit=3_000, windows=True,
    )
    blob = "\n".join(h["body"] for h in hits)
    assert "$0.38" in blob or "0.38" in blob


def test_answer_factoid_digs_raw_when_wiki_lacks_anchors(tmp_path: Path, monkeypatch):
    """Judge wiki=5 nhưng thiếu ID/số trong câu → vẫn đào RAW (factoid dig)."""
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "price.md").write_text(
        "---\ntags: []\n---\nDGX Spark launch price starts at 4.999 USD.\n",
        encoding="utf-8",
    )
    _page(
        tmp_path, "NVIDIA hardware",
        "Tóm tắt về máy chủ GPU cho huấn luyện mô hình lớn.\n",
        sources='["[[price]]"]',
    )
    import secondbrain.llm as llm

    def fake(p, **k):
        if "Chấm điểm 1–5" in p:
            return "5"
        if "Fact nào bị thiếu" in p:
            return "- 4.999 USD DGX Spark\n"
        return "Giá khởi điểm 4.999 USD. [[NVIDIA hardware]]\n"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(
        tmp_path, "Mức giá khởi điểm của thiết bị Nvidia DGX Spark là bao nhiêu?",
        refine=False,
    )
    assert res["raw_fallback"] is True
    assert any(h["title"] == "price" for h in res.get("raw_pages") or [])
    assert "4.999" in (res.get("answer") or "")


def test_wants_deeper_and_cite_pages_drop_graph():
    assert wiki._wants_deeper("cụ thể hơn đi", history="Improved MeanFlow…")
    assert wiki._wants_deeper("giải thích sâu hơn", "")
    assert not wiki._wants_deeper("Improved MeanFlow là gì?", "")
    pages = [
        {"title": "Improved MeanFlow (iMF)", "snippet": "a", "retrieval_reason": "direct"},
        {"title": "MeanFlow", "snippet": "b", "retrieval_reason": "direct"},
        {"title": "Cosine similarity", "snippet": "noise", "retrieval_reason": "graph_1hop"},
        {"title": "Thuật toán — BM25", "snippet": "noise", "retrieval_reason": "graph_1hop"},
    ]
    cite = wiki._cite_pages(
        pages, [{"title": "paper-imf", "body": "FID 1.72", "path": "00_Inbox/x.md"}],
    )
    titles = [c["title"] for c in cite]
    assert "Improved MeanFlow (iMF)" in titles
    assert "Cosine similarity" not in titles
    assert "Thuật toán — BM25" not in titles
    assert any(t.startswith("RAW:") for t in titles)


def test_answer_raw_fallback_pins_and_merges(tmp_path: Path, monkeypatch):
    # Reactive CEGAR: wiki nông → đào RAW → trả lời + pin fact + merge wiki.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "src.md").write_text(
        "---\ntags: []\n---\nFact quan trọng: số liệu 42.5 và $F1=0.91$.\n",
        encoding="utf-8",
    )
    _page(
        tmp_path, "Nông", "Tóm tắt quá ngắn.\n",
        sources='["[[src]]"]',
    )
    import secondbrain.llm as llm

    def fake(p, **k):
        if "Chấm điểm 1–5" in p:
            return "2"                                 # wiki chưa đủ
        if "Fact nào bị thiếu" in p:
            return "- số liệu 42.5 từ raw\n"
        return "Trả lời từ RAW: 42.5. [[Nông]]\n"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(tmp_path, "Số liệu quan trọng là gì?", refine=True)
    assert res["raw_fallback"] is True
    assert res["wiki_score"] == 2
    assert any(h["title"] == "src" for h in res.get("raw_pages") or [])
    assert "42.5" in (res.get("answer") or "")
    assert res.get("refine", {}).get("pinned")
    # Pin bền + merge vào trang
    assert any("42.5" in f for f in wiki.get_fact_pins(tmp_path, "Nông"))
    body = wiki.load_note(tmp_path / "_Wiki" / "Nông.md").body
    assert "Reactive CEGAR" in body or "42.5" in body


def test_answer_force_raw_on_deeper_followup(tmp_path: Path, monkeypatch):
    # Follow-up ngắn → ép RAW dù judge wiki sẽ cho 5.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "imf.md").write_text(
        "---\ntags: []\n---\niMF đạt FID 1.72 trên ImageNet 256; CFG là conditioning.\n",
        encoding="utf-8",
    )
    _page(
        tmp_path, "Improved MeanFlow (iMF)", "Tóm tắt nông về iMF.\n",
        sources='["[[imf]]"]',
    )
    import secondbrain.llm as llm

    def fake(p, **k):
        if "Chấm điểm 1–5" in p:
            return "5"  # wiki "đủ" — nhưng force_raw vẫn phải đào
        if "Fact nào bị thiếu" in p:
            return "- FID 1.72 ImageNet\n"
        return "Chi tiết: FID 1.72, CFG linh hoạt. [[Improved MeanFlow (iMF)]]\n"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.answer(
        tmp_path, "cụ thể hơn đi",
        history="Bạn: Giải thích Improved MeanFlow\nAI: iMF là…",
        refine=True,
    )
    assert res.get("force_raw") is True
    assert res["raw_fallback"] is True
    assert any("imf" in (h.get("title") or "").lower() for h in res.get("raw_pages") or [])
    assert all(p.get("retrieval_reason") != "graph_1hop" for p in res["pages"])


def test_wiki_read_can_open_raw_source(tmp_path: Path):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    (inbox / "paper.md").write_text("---\ntags: []\n---\nNGUYÊN VĂN RAW.\n", encoding="utf-8")
    _page(tmp_path, "Concept", "tóm tắt.\n", sources='["[[paper]]"]')
    pages = wiki.wiki_read(tmp_path, ["Concept"])
    assert pages and pages[0]["title"] == "Concept"
    assert any(str(lk).startswith("source:") for lk in pages[0]["links"])
    raws = wiki.wiki_read(tmp_path, ["source:00_Inbox/paper.md"])
    assert raws and raws[0].get("raw") and "NGUYÊN VĂN RAW" in raws[0]["body"]


def test_resolve_action_catches_word_reorder_dup(tmp_path: Path):
    # Pipeline đặt tên đảo từ cho CÙNG khái niệm → phải gộp (update), không tách trang trùng.
    _page(tmp_path, "ImageNet Benchmark and Datasets", "về imagenet")
    r = wiki.resolve_action(tmp_path, "ImageNet Datasets and Benchmarks", body="nội dung khác")
    assert r["action"] == "update" and r["target"] == "ImageNet Benchmark and Datasets"


def test_resolve_action_wont_merge_distinct_concepts(tmp_path: Path):
    # False-positive guard: khác TỪ (Generation vs Training), không phải thứ tự → KHÔNG gộp nhầm.
    _page(tmp_path, "Generation-time correction (LLM)", "sửa lúc sinh")
    r = wiki.resolve_action(tmp_path, "Training-time correction (LLM)", body="sửa lúc huấn luyện")
    assert r["action"] == "add"


def test_merge_pages_zero_loss_redirect_and_clean(tmp_path: Path):
    _page(tmp_path, "ImageNet Benchmark and Datasets", "Fact A quan trọng riêng.")
    _page(tmp_path, "ImageNet Datasets and Benchmarks", "Fact B riêng biệt khác.")
    _page(tmp_path, "Ref", "Xem [[ImageNet Datasets and Benchmarks]] để biết thêm.")
    r = wiki.merge_pages(
        tmp_path, "ImageNet Benchmark and Datasets", "ImageNet Datasets and Benchmarks", apply=True
    )
    assert r["redirected"] >= 1
    assert not (tmp_path / "_Wiki" / "ImageNet Datasets and Benchmarks.md").exists()   # drop xoá
    keep = wiki.load_note(tmp_path / "_Wiki" / "ImageNet Benchmark and Datasets.md").body
    assert "Fact A" in keep and "Fact B" in keep                     # zero-loss union
    ref = wiki.load_note(tmp_path / "_Wiki" / "Ref.md").body
    assert "[[ImageNet Benchmark and Datasets]]" in ref              # link redirect
    assert wiki.lint(tmp_path).broken_links == []                    # 0 link gãy sau merge


def test_merge_pages_redirects_every_spelling_and_keeps_old_names_resolvable(tmp_path: Path):
    # Hồi quy (vault thật 2026-09-18): file drop tên 'Q- B' (safe_title đổi ':'), trang khác link
    # '[[Q: B]]' → redirect cũ chỉ bắt đúng tên file → 4 link gãy. Alias drop cũng mất theo.
    _page(tmp_path, "Keep", "Fact A.")
    (tmp_path / "_Wiki" / "Q- B.md").write_text(
        "---\ntype: concept\naliases: [QB]\n---\n=== PAGE: [[Keep]]\n== Tính năng ==\nFact B.\n",
        encoding="utf-8")
    _page(tmp_path, "R1", "Xem [[Q: B|chi tiết]] và [[q- b]].")
    r = wiki.merge_pages(tmp_path, "Keep", "Q- B", apply=True)
    assert r["refs"] == 2 and r["redirected"] == 2
    assert "[[Keep|chi tiết]]" in wiki.load_note(tmp_path / "_Wiki" / "R1.md").body
    keep = wiki.load_note(tmp_path / "_Wiki" / "Keep.md")
    assert {"Q- B", "QB"} <= set(keep.meta["aliases"])               # tên cũ vẫn resolve
    assert "=== PAGE" not in keep.body and "== Tính năng ==" not in keep.body   # artifact bị gỡ
    assert "## Tính năng" in keep.body and "Fact B" in keep.body
    assert wiki.lint(tmp_path).broken_links == []


def test_rename_page_moves_content_and_redirects_every_spelling(tmp_path: Path):
    # Trang 'HyDE (RAG)' thật ra viết về HM-RAG → đổi tên, link theo; tên cũ KHÔNG thành alias.
    _page(tmp_path, "HyDE (RAG)", "# HyDE (RAG)\n\nHM-RAG là RAG đa tác nhân phân cấp.")
    _page(tmp_path, "R", "Xem [[HyDE (RAG)]] và [[hyde (rag)|bản này]].")
    assert wiki.rename_page(tmp_path, "HyDE (RAG)", "HM-RAG", apply=False)["refs"] == 2
    r = wiki.rename_page(tmp_path, "HyDE (RAG)", "HM-RAG", apply=True)
    assert r["redirected"] == 2 and not (tmp_path / "_Wiki" / "HyDE (RAG).md").exists()
    new = wiki.load_note(tmp_path / "_Wiki" / "HM-RAG.md")
    assert new.body.startswith("# HM-RAG") and "đa tác nhân" in new.body
    assert "HyDE (RAG)" not in (new.meta.get("aliases") or [])
    ref = wiki.load_note(tmp_path / "_Wiki" / "R.md").body
    assert "Xem [[HM-RAG]] và [[HM-RAG|bản này]]." in ref
    assert wiki.rename_page(tmp_path, "R", "HM-RAG")["error"].startswith("đã có trang")


def test_rename_and_merge_redirect_cross_vault_deeplinks(tmp_path: Path):
    # Stub radar trỏ obsidian:// sang vault cá nhân; đổi tên/gộp ở vault cá nhân phải kéo theo,
    # không thì stub mở ra trang trống (gate chặn commit).
    personal, radar = tmp_path / "vault", tmp_path / "radar"
    _page(personal, "HyDE (RAG)", "# HyDE (RAG)\n\nHM-RAG.")
    _page(personal, "Keep", "a")
    _page(personal, "Drop", "b")
    _page(radar, "Stub", f"[HyDE (RAG)]({wiki.deeplink('vault', 'HyDE (RAG)')}) · "
                         f"[bản gộp]({wiki.deeplink('vault', 'Drop')})")
    assert wiki.rename_page(personal, "HyDE (RAG)", "HM-RAG")["deeplinks"] == 1   # dry-run đếm
    wiki.rename_page(personal, "HyDE (RAG)", "HM-RAG", apply=True)
    wiki.merge_pages(personal, "Keep", "Drop", apply=True)
    body = wiki.load_note(radar / "_Wiki" / "Stub.md").body
    assert body.endswith(f"[HM-RAG]({wiki.deeplink('vault', 'HM-RAG')}) · "
                         f"[bản gộp]({wiki.deeplink('vault', 'Keep')})")     # nhãn riêng giữ nguyên
    assert wiki.lint_gate([personal, radar])["broken"] == []


def test_merge_pages_dry_run_counts_only(tmp_path: Path):
    _page(tmp_path, "Keep", "a")
    _page(tmp_path, "Drop", "b")
    _page(tmp_path, "R", "trỏ [[Drop]].")
    r = wiki.merge_pages(tmp_path, "Keep", "Drop", apply=False)
    assert r["refs"] == 1 and "redirected" not in r
    assert (tmp_path / "_Wiki" / "Drop.md").exists()                 # dry-run KHÔNG xoá


def test_query_context_search_ranks_before_weak_index_matches(tmp_path: Path, monkeypatch):
    # Hồi quy (RAGAS 2026-09-18): index-first từng đặt trang khớp ÂM TIẾT chung ('ra','định','mới')
    # TRƯỚC kết quả search → trang đúng bị đẩy khỏi top-k (recall trang-gold @5: 50% vs 100%).
    from secondbrain import embeddings as emb

    monkeypatch.setattr(emb, "embed", lambda ts, **kw: [[1.0, 0.0] for _ in ts])  # BM25 quyết
    _page(tmp_path, "Mem0", "Mem0 chọn ADD, UPDATE hay NOOP khi ghi một fact mới vào bộ nhớ.")
    for i in range(6):
        # dòng index khớp 5 âm tiết (ra/quyết/định/ghi/mới) > trang đúng 4 (mem0/ghi/fact/mới),
        # nhưng toàn từ PHỔ BIẾN → BM25 (IDF thấp) vẫn xếp trang đúng lên đầu.
        _page(tmp_path, f"Nhiễu {i}", f"Ra quyết định ghi mới {i}: chủ đề khác hẳn.")
    wiki.rebuild_index(tmp_path)
    res = wiki.query_context(tmp_path, "Mem0 ra quyết định gì khi ghi một fact mới?", k=3)
    assert res["pages"][0]["title"] == "Mem0"
    assert len(res["index_matches"]) >= 6          # index vẫn trả về cho client, chỉ không lấn


def _raw(vault: Path, name: str, body: str, **meta) -> Path:
    inbox = vault / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    fm = "\n".join(f"{k}: {v}" for k, v in {"created": "2026-11-30", **meta}.items())
    f = inbox / f"{name}.md"
    f.write_text(f"---\n{fm}\n---\n# {name}\n\n{body}\n", encoding="utf-8")
    return f


def test_grep_corpus_exact_lines_wiki_first_then_raw(tmp_path: Path):
    # Direct Corpus Interaction: con số/tên riêng mà tìm theo nghĩa hay trượt → grep ra đúng DÒNG.
    _page(tmp_path, "DCI", "Mở đầu.\nĐạt 80.8% trên BrowseComp-Plus.\nKết.")
    _raw(tmp_path, "paper", "Table 2: DCI-Agent-CC reaches 80.8% accuracy.\nOther line.")
    _raw(tmp_path, "khac", "không liên quan")
    res = wiki.grep_corpus(tmp_path, "80.8%")
    assert [h["kind"] for h in res["hits"]] == ["wiki", "raw"]          # wiki trước, raw sau
    assert res["hits"][0]["path"] == "DCI" and res["hits"][0]["line"] == 4
    assert res["hits"][1]["path"].endswith("paper.md") and "Table 2" in res["hits"][1]["text"]
    assert res["files_matched"] == 2
    # path dùng thẳng được cho wiki_read (đọc tiếp ngữ cảnh)
    assert wiki.wiki_read(tmp_path, [res["hits"][1]["path"]])[0]["raw"] is True


def test_grep_corpus_literal_is_not_regex_and_ignores_case(tmp_path: Path):
    _page(tmp_path, "Mẫu", "Công thức g = R_A·R_B^T (x+y) ở đây.")
    assert wiki.grep_corpus(tmp_path, "(X+Y)", scope="wiki")["files_matched"] == 1
    assert wiki.grep_corpus(tmp_path, r"R_[AB]", scope="wiki")["files_matched"] == 0
    assert wiki.grep_corpus(tmp_path, r"R_[AB]", scope="wiki", regex=True)["total_matches"] == 2


def test_grep_corpus_skips_sensitive_and_archived(tmp_path: Path):
    _page(tmp_path, "Cũ", "mật mã XYZQ", status="archived")
    _raw(tmp_path, "kin", "mật mã XYZQ", tags="[confidential]")
    _raw(tmp_path, "mo", "mật mã XYZQ")
    res = wiki.grep_corpus(tmp_path, "xyzq")
    assert [h["path"] for h in res["hits"]] == ["00_Inbox/mo.md"]


def test_grep_corpus_rejects_bad_input_and_caps_hits(tmp_path: Path):
    assert "error" in wiki.grep_corpus(tmp_path, "  ")
    assert "error" in wiki.grep_corpus(tmp_path, "a(", regex=True)
    assert "error" in wiki.grep_corpus(tmp_path, "x", scope="web")
    for i in range(5):
        _page(tmp_path, f"P{i}", "\n".join(f"dòng chung {j}" for j in range(5)))
    res = wiki.grep_corpus(tmp_path, "dòng chung", scope="wiki", max_hits=4)
    assert len(res["hits"]) == 4 and res["truncated"] and res["files_matched"] == 5


def test_query_context_spends_body_budget_on_complementary_pages(tmp_path: Path, monkeypatch):
    # xMemory (NeurIPS 2026): trang gần trùng một trang ĐÃ có thân chỉ trả THẺ, trừ khi nó là bản
    # rộng hơn hẳn (vd chi tiết sau tóm tắt). Thứ tự/`found` không đổi.
    _page(tmp_path, "A tóm tắt", "agent bảo mật " * 30)
    _page(tmp_path, "A gần trùng", "agent bảo mật khác " * 25)
    _page(tmp_path, "A chi tiết", "agent bảo mật chi tiết " * 200)
    _page(tmp_path, "B khác", "chủ đề khác hẳn " * 30)
    order = ["A tóm tắt", "A gần trùng", "A chi tiết", "B khác"]
    vec = {"A tóm tắt": [1.0, 0.0], "A gần trùng": [0.99, 0.14], "A chi tiết": [0.99, 0.14],
           "B khác": [0.0, 1.0]}
    monkeypatch.setattr(wiki, "_page_vectors", lambda v, ps: [vec[p.title] for p in ps])
    monkeypatch.setattr(wiki, "search", lambda v, q, k=8, rerank=False: [
        wiki.SearchHit(title=t, path="", score=1.0, snippet="") for t in order])
    res = wiki.query_context(tmp_path, "agent bảo mật", k=4, full_body=True)
    by = {p["title"]: p for p in res["pages"]}
    assert [p["title"] for p in res["pages"]][:4] == order
    assert by["A gần trùng"].get("near_duplicate_of") == "A tóm tắt"
    assert by["A gần trùng"].get("body_omitted") and "body" not in by["A gần trùng"]
    assert by["A chi tiết"].get("body") and by["B khác"].get("body")
    off = wiki.query_context(tmp_path, "agent bảo mật", k=4, full_body=True, dedupe_bodies=False)
    assert all(p.get("body") for p in off["pages"][:4])


def test_source_numbers_read_latex_thousands_and_comma_lists():
    # 2026-12-06: nguồn viết `98{,}844` (LaTeX) và '1,251,983, 59,480' (danh sách) → lint báo trang
    # ghi 98,844 / 59,480 là 'không có trong nguồn' dù nguồn có. Vẫn bắt được số bịa thật.
    from secondbrain.wiki.maintenance import numbers_missing_from

    src = "tokens $98{,}844$ | splits contain 1,251,983, 59,480, and 179,496 frames"
    assert numbers_missing_from("Dùng 98,844 token; 59,480 khung hình.", src) == []
    assert numbers_missing_from("Đạt 12.34% chính xác.", src) == ["12.34"]
