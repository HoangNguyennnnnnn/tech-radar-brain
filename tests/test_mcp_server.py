"""Test MCP Server — pivot LLM-Wiki surface."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from secondbrain.mcp_server import MCPRequest, MCPResponse, MCPServer


class TestMCPResponse:
    def test_response_to_json(self):
        data = json.loads(MCPResponse(result={"key": "value"}, id=1).to_json())
        assert data["jsonrpc"] == "2.0"
        assert data["result"] == {"key": "value"}
        assert data["id"] == 1
        assert "error" not in data      # JSON-RPC 2.0: success response KHÔNG kèm error

    def test_error_response_to_json(self):
        data = json.loads(MCPResponse(error={"code": -32601, "message": "x"}, id=2).to_json())
        assert data["error"]["code"] == -32601
        assert "result" not in data     # JSON-RPC 2.0: error response KHÔNG kèm result


class TestMCPServer:
    @pytest.fixture
    def server(self, tmp_path: Path):
        return MCPServer(vault_path=tmp_path)

    def test_read_brain_returns_dict(self, server):
        result = server.read_brain("AI orchestration")
        assert isinstance(result, dict)
        assert "context" in result and "entities" in result and "found" in result

    def test_read_brain_finds_note_by_content(self, server, monkeypatch):
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "2026-05-29_Tim_hieu.md").write_text(
            "---\ntags: [type/learning]\nstatus: draft\nconfidence: low\n---\n"
            "# Tim hieu\n\nGraphRAG là kỹ thuật retrieval augmented generation trên graph.",
            encoding="utf-8",
        )
        import secondbrain.embeddings as emb

        def _boom(*a, **k):
            raise RuntimeError("no model")

        monkeypatch.setattr(emb, "embed", _boom)
        result = server.read_brain("GraphRAG retrieval")
        assert result["found"] is True
        assert any("GraphRAG" in c for c in result["context"])

    def test_reflect_to_brain_create_then_update(self, server):
        path = "vault/00_Inbox/test.md"
        res = server.reflect_to_brain("content", note_path=path)
        assert res["path"].replace("\\", "/") == path
        assert res["status"] == "created"
        res = server.reflect_to_brain("updated", note_path=path)
        assert res["status"] == "updated"

    def test_save_learning_injects_wikilinks(self, server, monkeypatch):
        from types import SimpleNamespace

        def mk(t, s):
            return SimpleNamespace(note=SimpleNamespace(title=t), strength=s, similarity=0.9)

        def fake_find_related(note, vault):
            return [mk("GraphRAG", "strong"), mk("Lan man", "weak")]

        import secondbrain.linking as lk

        monkeypatch.setattr(lk, "find_related", fake_find_related)
        res = server.save_learning(question="RAG là gì?", answer="Retrieval.", tags=["domain/ai"])
        # Guardrail: LLM ghi vào _Wiki/, KHÔNG vào lớp raw 00_Inbox.
        assert res["path"].startswith("_Wiki/")
        content = (server.vault_path / res["path"]).read_text(encoding="utf-8")
        assert "## Liên quan" in content
        assert "[[GraphRAG]]" in content
        assert "[[Lan man]]" not in content
        assert res["linked_to"] == ["GraphRAG"]

    def test_reflect_to_brain_rejects_path_outside_vault(self, server):
        res = server.reflect_to_brain("evil", note_path="../../escape.md")
        assert res["status"] == "rejected"
        assert not (server.vault_path.parent.parent / "escape.md").exists()

    def test_wiki_ingest_delegates_under_antigravity(self, server, monkeypatch):
        # SB_MCP_CLIENT hoặc SB_LLM_MODEL=antigravity trong MCP → delegate, không litellm.

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "src.md").write_text(
            "---\ntags: []\n---\n# Src\n\nNội dung nguồn cần tổng hợp.", encoding="utf-8"
        )
        monkeypatch.setenv("SB_MCP_SERVER", "1")
        monkeypatch.setenv("SB_MCP_CLIENT", "cursor")
        res = server.wiki_ingest("00_Inbox/src.md")
        assert res["action"] == "delegate_to_agent"
        assert res["client"] == "Cursor"
        assert "wiki_save" in res["message"]
        assert "Nội dung nguồn cần tổng hợp" in res["source_content"]

    def test_capture_then_ingest_in_one_turn(self, server, monkeypatch):
        # Hồi quy 2026-09-19: Gemini/Antigravity gọi capture_from_url → chỉ lưu 00_Inbox rồi dừng,
        # người dùng phải nói thêm "add hẳn vào wiki" mới ingest. Giờ capture trả luôn ingest.
        from secondbrain import capture
        from secondbrain.capture import CaptureResult

        def fake_capture(url, vault, save=True):
            f = Path(vault) / "00_Inbox" / "2026-09-19_arxiv_221017323_GPTQ.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("---\nsource: https://arxiv.org/abs/2210.17323\nfulltext: false\n---\n"
                         "# GPTQ\n\nAbstract.", encoding="utf-8")
            return CaptureResult("GPTQ", "", url, "00_Inbox/2026-09-19_arxiv_221017323_GPTQ.md")

        monkeypatch.setattr(capture, "capture_from_url", fake_capture)
        monkeypatch.setenv("SB_MCP_SERVER", "1")
        monkeypatch.setenv("SB_MCP_CLIENT", "antigravity")
        res = server.capture_from_url("https://arxiv.org/abs/2210.17323")
        ing = res["ingest"]
        assert res["status"] == "captured" and ing["action"] == "delegate_to_agent"
        assert "không hỏi lại" in res["next_step"]
        # Trích nguồn = link URL GỐC, không [[note thô]] (wiki chỉ link wiki)
        assert ing["cite"] == ("[2026-09-19 arxiv 221017323 GPTQ]"
                               "(https://arxiv.org/abs/2210.17323)")
        assert "QUY TẮC CHẤT LƯỢNG" in ing["message"] and "type=concept|entity" in ing["message"]
        assert "CHỈ có tóm tắt" in ing["message"]                   # fulltext: false → cảnh báo
        assert "web search bản MỞ" in ing["message"]                # + tìm bản mở / kiểm chứng
        only = server.capture_from_url("https://arxiv.org/abs/2210.17323", ingest=False)
        assert "ingest" not in only and "wiki_ingest" in only["next_step"]

    def test_wiki_save_replaces_existing_page_keeping_meta(self, server):
        # Mô tả tool là GHI ĐÈ bằng body đã tích hợp — trước đây thực tế vẫn append (merge_page)
        # nên agent không sửa được trang sai (vd trang GPTQ viết từ abstract).
        from secondbrain import vault_io, wiki

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "a.md").write_text("---\ncreated: x\n---\n# a\n", encoding="utf-8")
        wiki.write_page(server.vault_path, "GPTQ", "Nội dung sai: dùng xấp xỉ Fisher đường chéo.",
                        sources=["00_Inbox/a.md"], page_type="concept",   # dạng đường dẫn cũ
                        aliases=["GPTQ Quantization"])
        pf = server.vault_path / "_Wiki" / "GPTQ.md"
        vault_io.patch_frontmatter(pf, {"summary": "cũ"})
        res = server.wiki_save("GPTQ", "GPTQ dùng Hessian lớp 2XXᵀ, lượng tử cột theo thứ tự cố "
                               "định, cập nhật lười theo khối 128 cột.", sources=["[[b|b]]"])
        note = vault_io.load_note(pf)
        assert res["decision"] == "update" and "Fisher" not in note.body
        # sources = SLUG TRƠN (wiki chỉ link wiki) — kể cả nguồn treo, bỏ cú pháp [[...]]
        assert note.meta["sources"] == ["a", "b"] and note.meta["summary"] == "cũ"
        assert note.meta["aliases"] == ["GPTQ Quantization"] and note.meta["type"] == "concept"
        short = server.wiki_save("GPTQ", "ngắn")                     # nghi gửi thiếu → từ chối
        assert "error" in short and "Hessian" in vault_io.load_note(pf).body

    def test_capture_existing_ingested_source_returns_pages(self, server, monkeypatch):
        # Nguồn ĐÃ capture + đã nạp → không tạo bản trùng, không ingest lại; báo trang đang trích.
        from secondbrain import capture, wiki
        from secondbrain.capture import CaptureResult

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "gptq.md").write_text(
            "---\nsource: x\nwiki_status: ingested\n---\n# GPTQ\n", encoding="utf-8")
        wiki.write_page(server.vault_path, "GPTQ", "thân", sources=["[[gptq|GPTQ paper]]"])
        monkeypatch.setattr(capture, "capture_from_url", lambda u, v, save=True: CaptureResult(
            "GPTQ", "", u, "00_Inbox/gptq.md", duplicate=True))
        res = server.capture_from_url("https://arxiv.org/abs/2210.17323")
        assert res["status"] == "exists" and res["pages"] == ["GPTQ"] and "ingest" not in res

    def test_wiki_save_rejects_unknown_type(self, server):
        assert "error" in server.wiki_save("X", "body", page_type="random")

    def test_wiki_save_url_source_is_captured_and_must_be_reread(self, server, monkeypatch):
        # Vault thật 2026-09-19 (AWQ): agent viết trang từ KÝ ỨC MODEL, để URL arXiv ở sources →
        # không có bản thô để đối chiếu. Nay server tự capture rồi đòi viết lại THEO nguồn.
        from secondbrain import capture, vault_io
        from secondbrain.capture import CaptureResult

        def fake(url, vault, save=True):
            p = Path(vault) / "00_Inbox" / "2026_arxiv_230600978_AWQ.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"---\nsource: {url}\nfulltext: true\n---\n# AWQ\n\nToàn văn.\n",
                         encoding="utf-8")
            return CaptureResult("AWQ", p.read_text(encoding="utf-8"), url,
                                 "00_Inbox/2026_arxiv_230600978_AWQ.md")

        monkeypatch.setattr(capture, "capture_from_url", fake)
        res = server.wiki_save("AWQ (Activation-aware Weight Quantization)",
                               "AWQ giữ 1% kênh trọng số nổi bật theo activation.",
                               sources=["https://arxiv.org/abs/2306.00978"])
        assert res["captured_sources"] == ["2026_arxiv_230600978_AWQ"]
        assert "wiki_read" in res["next_step"]                  # bắt đọc nguồn rồi ghi lại
        srcs = vault_io.load_note(Path(res["page"])).meta["sources"]
        assert srcs == ["2026_arxiv_230600978_AWQ"]            # slug thật, không còn URL

    def test_wiki_save_reports_thin_coverage_vs_source(self, server):
        # Vault thật 2026-09-21: Gemini gói paper PagedAttention (65 KB, 31 mục) vào 1 trang 4 KB
        # — giữ 4/99 số liệu, 0/63 công thức — mà server vẫn báo thành công. Nay server ĐO và bắt
        # làm tiếp: nói rõ còn thiếu số/công thức nào và nên tách bao nhiêu trang.
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        paper = ("---\nsource: https://arxiv.org/abs/1\n---\n# Paper\n\n"
                 + "## 1 Mở đầu\n" + ("nội dung dài. " * 400)
                 + "\n\n## 2 Kết quả\nThông lượng tăng 2.4x so với baseline, PPL giảm 11.92 điểm.\n"
                 + "Bộ nhớ hiệu dụng chỉ 20.4% trong hệ cũ; tiết kiệm 55% cho beam search.\n\n"
                 + "## 3 Công thức\n$Q(w)=\\Delta\\cdot round(w/\\Delta)$ với "
                 + "$\\Delta=max(|w|)$.\n")
        (inbox / "paper.md").write_text(paper, encoding="utf-8")

        thin = server.wiki_save("Paper mỏng", "Một trang sơ sài không có số liệu, chỉ nhắc tên.",
                                sources=["00_Inbox/paper.md"], page_type="concept")
        cov = thin["source_coverage"][0]
        assert cov["thin"] is True and cov["suggested_min_pages"] >= 3
        assert cov["numbers"][0] < cov["numbers"][1] and cov["formulas"][0] == 0
        assert any("20.4%" in f or "2.4x" in f for f in cov["missing_facts"])   # nói RÕ thiếu gì
        assert "TÁCH trang" in thin["next_step"]

        full = server.wiki_save(
            "Paper mỏng",
            "Bản đầy đủ: thông lượng tăng 2.4x, bộ nhớ hiệu dụng 20.4%, beam search tiết kiệm "
            "55%, PPL 11.92. Công thức $Q(w)=\\Delta\\cdot round(w/\\Delta)$ với "
            "$\\Delta=max(|w|)$. " + ("diễn giải thêm. " * 60),
            sources=["00_Inbox/paper.md"], page_type="concept")
        assert full["source_coverage"][0]["formulas"][0] >= 1        # công thức đã vào trang

    def test_wiki_save_nudges_when_big_source_has_too_few_pages(self, server):
        # Ca "NÔNG mà không RỖNG": trang có đủ số chốt của abstract nên KHÔNG `thin`, nhưng 1 trang
        # cho paper 7.400 từ thì phần phương pháp/thí nghiệm mất hết (đo thật: trang AWQ của Gemini
        # — 1 trang, phủ 18/323 số, 5/37 công thức, mà server im lặng vì thin=False).
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "big.md").write_text(
            "---\nsource: https://arxiv.org/abs/2\n---\n# Big\n\n"
            "## Abstract\nPhương pháp đạt tăng tốc 3.2x trên thiết bị biên.\n\n"
            "## Phần thân\n" + ("chi tiết phương pháp và thí nghiệm. " * 500),
            encoding="utf-8")

        res = server.wiki_save("Trang nông", "Phương pháp đạt tăng tốc 3.2x trên thiết bị biên. "
                               + ("diễn giải khá dài cho đủ tỷ lệ thân trang. " * 40),
                               sources=["00_Inbox/big.md"], page_type="concept")
        cov = res["source_coverage"][0]
        assert cov["thin"] is False and cov["under_split"] is True   # đủ số chốt nhưng chưa tách
        assert "CHƯA TÁCH ĐỦ" in res["next_step"] and "wiki_read" in res["next_step"]

    def test_pasted_document_flow_capture_then_split_without_duplication(self, server):
        # Ca ERCF 2026-10-03, đi đúng đường agent: (1) dán tài liệu → capture_text lưu nguồn thô;
        # (2) tách nhiều trang có sources → đo được độ phủ; (3) trang "tổng hợp" chép lại các câu
        # của trang đã tách → server TỪ CHỐI (trước đây Gemini tạo được trang Master Plan như vậy).
        s1 = "Backbone chung trích feature maps ở ba mức khác nhau cho cả hai nhánh mô hình."
        s2 = "Nhánh cục bộ lấy ROI mắt từ các tầng sớm có độ phân giải không gian cao hơn."
        s3 = "Query của cross-attention được điều kiện hoá bởi vector ngữ cảnh khuôn mặt."
        doc = f"# Đặc tả X\n\n## 1. Backbone\n{s1}\n\n## 2. ROI\n{s2}\n\n## 3. Attention\n{s3}\n"
        cap = server.capture_text(doc, ingest=False)
        assert cap["status"] == "captured" and cap["saved_path"].startswith("00_Inbox/")
        assert server.capture_text(doc, ingest=False)["status"] == "exists"   # không bản sao

        src = [cap["saved_path"]]
        for title, body in (("X — Backbone", s1), ("X — ROI", s2), ("X — Attention", s3)):
            r = server.wiki_save(title, f"Phần {title} của mô hình X.\n\n{body}", sources=src,
                                 page_type="concept")
            assert "error" not in r and r["source_coverage"]
        dump = server.wiki_save("X Master Plan", f"Tổng hợp toàn bộ.\n\n{s1}\n{s2}\n{s3}")
        assert dump.get("reason") == "duplicate" and "TRÙNG LẶP" in dump["error"]

    def test_wiki_save_long_unsourced_page_suggests_capture_text(self, server):
        body = "Đoạn nội dung dài do người dùng dán vào cuộc trò chuyện, số {i}. " * 120
        r = server.wiki_save("Ghi chép dài", "\n".join(body.format(i=i) for i in range(1)))
        assert "error" not in r and "capture_text" in r.get("next_step", "")

    def test_wiki_save_refuses_paper_title_in_shouting_caps(self, server):
        # Gemini 3.1 Pro từng đặt tên trang = nguyên tiêu đề paper viết HOA → tên trang vô dụng
        # cho link/alias/tìm kiếm (file 'AWQ- ACTIVATION-AWARE WEIGHT QUANTIZATION FOR…').
        res = server.wiki_save(
            "AWQ: ACTIVATION-AWARE WEIGHT QUANTIZATION FOR ON-DEVICE LLM COMPRESSION",
            "Nội dung đủ dài về lượng tử hoá theo activation.")
        assert "error" in res and "TÊN KHÁI NIỆM" in res["error"]
        assert not list((server.vault_path / "_Wiki").glob("AWQ*"))
        ok = server.wiki_save("AWQ (Activation-aware Weight Quantization)",
                              "Nội dung đủ dài về lượng tử hoá theo activation.")
        assert "error" not in ok

    def test_wiki_ingest_legacy_antigravity_model(self, server, monkeypatch):
        from types import SimpleNamespace

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "src.md").write_text("---\n---\n# S\n\nx", encoding="utf-8")
        import secondbrain.config as cfg

        monkeypatch.setenv("SB_MCP_SERVER", "1")
        monkeypatch.delenv("SB_MCP_CLIENT", raising=False)
        monkeypatch.setattr(cfg, "get_settings", lambda: SimpleNamespace(llm_model="antigravity"))
        res = server.wiki_ingest("00_Inbox/src.md")
        assert res["action"] == "delegate_to_agent"

    def test_delegate_existing_pages_carry_summary_and_outline(self, server, monkeypatch):
        # ĐỐI CHIẾU node: existing_pages phải kèm summary (không phải tên trơ) + có source_outline.
        from types import SimpleNamespace

        from secondbrain import wiki

        wiki.write_page(
            server.vault_path, "GraphRAG", "GraphRAG là retrieval trên đồ thị tri thức.",
            page_type="concept",
        )
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "long.md").write_text(
            "---\ntags: []\n---\n# Tổng quan\n\n" + ("nội dung dài. " * 80)
            + "\n## Neo4j\n\nLà CSDL đồ thị.\n## Cypher\n\nNgôn ngữ truy vấn.",
            encoding="utf-8",
        )
        import secondbrain.config as cfg

        monkeypatch.setenv("SB_MCP_SERVER", "1")
        monkeypatch.setattr(cfg, "get_settings", lambda: SimpleNamespace(llm_model="antigravity"))
        res = server.wiki_ingest("00_Inbox/long.md")
        gr = next(p for p in res["existing_pages"] if p["title"] == "GraphRAG")
        assert "đồ thị" in gr["summary"]                  # có summary để semantic-match
        assert any("Neo4j" in h for h in res["source_outline"])  # dàn ý để phân rã
        assert res["suggested_min_pages"] >= 3            # nguồn dài → ép nhiều trang

    def test_wiki_save_reports_broken_links_with_suggestions(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "GraphRAG", "Đồ thị tri thức.", page_type="concept")
        res = server.wiki_save("Truy hồi", "Liên quan [[GraphRAGG]] và [[Neo4j]].")
        assert "GraphRAGG" in res["broken_links"]          # link lửng được phát hiện
        assert "GraphRAG" in res["link_suggestions"].get("GraphRAGG", [])  # gợi ý ground
        assert "hint" in res

    def test_list_notes_returns_dict(self, server):
        result = server.list_notes("00_Inbox")
        assert isinstance(result, dict)
        assert "folder" in result and "notes" in result

    def test_wiki_lint_returns_dict(self, server):
        result = server.wiki_lint()
        assert isinstance(result, dict)
        assert "total_pages" in result and "orphans" in result

    def test_wiki_dream_returns_dict(self, server):
        result = server.wiki_dream()
        assert isinstance(result, dict)
        assert {"weak_ties", "forgotten_sources", "low_coverage", "hint"} <= result.keys()

    def test_wiki_save_reports_update_decision(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "Mem0", "cũ", page_type="concept")
        res = server.wiki_save("Mem0", "nội dung mới khác hẳn")
        assert res["decision"] == "update"
        assert "note" in res and "auto_linked" in res

    def test_wiki_update_appends_safely(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "A-MEM", "fact gốc.", page_type="concept")
        res = server.wiki_update("A-MEM", "fact bổ sung.")
        assert res["action"] == "merged"
        assert "review_neighbors" in res                  # propagation list
        page = (server.vault_path / "_Wiki" / "A-MEM.md").read_text(encoding="utf-8")
        assert "fact gốc." in page and "fact bổ sung." in page

    def test_wiki_update_flags_contradiction(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "Ver", "v1 năm 2024.", page_type="concept")
        res = server.wiki_update("Ver", "v1 năm 2026.", contradicts="v1 năm 2024.")
        assert res["action"] == "conflict"

    def test_wiki_supersede_overwrites_with_history(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "Price", "Giá 5 đô.", page_type="concept")
        res = server.wiki_supersede("Price", "Giá 5 đô.", "Giá 9 đô.")
        assert res["action"] == "superseded" and "review_neighbors" in res
        page = (server.vault_path / "_Wiki" / "Price.md").read_text(encoding="utf-8")
        assert "Giá 9 đô." in page and "## Đã thay thế (lịch sử)" in page

    def test_wiki_query_returns_dict(self, server):
        result = server.wiki_query("graphrag")
        assert isinstance(result, dict)
        assert "found" in result and "pages" in result

    def test_wiki_read_returns_pages_with_links(self, server):
        """wiki_read (compositional): trả body + 'links' [[RA]] resolve → traversal affordance."""
        from secondbrain import wiki

        # Beta trước: write_page chỉ giữ [[link]] tới trang đã có (chống dangling).
        wiki.write_page(server.vault_path, "Beta", "nội dung Beta", page_type="concept")
        wiki.write_page(server.vault_path, "Alpha", "trỏ [[Beta]] nhé", page_type="concept")
        res = server.wiki_read(["Alpha"])
        assert res["found"] and res["pages"][0]["title"] == "Alpha"
        assert res["pages"][0]["links"] == ["Beta"]

    def test_wiki_read_pages_long_raw_by_offset(self, server):
        # Hồi quy 2026-11-30: paper arXiv 160 KB trả nguyên văn → client MCP chặn ("exceeds
        # maximum allowed tokens"). Thân dài trả theo LÁT, đọc tiếp bằng next_offset, không mất chữ.
        from secondbrain import mcp_server

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        body = "\n".join(f"Dòng {i} của paper dài, có số liệu {i}.5%." for i in range(4000))
        (inbox / "dai.md").write_text(f"---\ncreated: 2026-11-30\n---\n{body}\n", "utf-8")
        got, offset, calls = "", 0, 0
        while True:
            page = server.wiki_read(["00_Inbox/dai.md"], offset)["pages"][0]
            assert len(page["body"]) <= mcp_server._READ_BUDGET
            got += page["body"]
            calls += 1
            if not page.get("truncated"):
                break
            offset = page["next_offset"]
        assert calls > 1 and got.strip() == body.strip()

    def test_wiki_read_shares_budget_across_pages(self, server, monkeypatch):
        from secondbrain import mcp_server, wiki

        monkeypatch.setattr(mcp_server, "_READ_BUDGET", 50)
        wiki.write_page(server.vault_path, "A", "a" * 40, page_type="concept")
        wiki.write_page(server.vault_path, "B", "b" * 40, page_type="concept")
        pages = server.wiki_read(["A", "B"])["pages"]
        assert sum(len(p["body"]) for p in pages) <= 50
        assert pages[-1].get("body_omitted") or pages[-1].get("truncated")

    def test_wiki_ingest_sends_long_source_in_slices(self, server, monkeypatch):
        from secondbrain import mcp_server

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        body = "\n".join(f"Câu {i} trong nguồn rất dài." for i in range(6000))
        (inbox / "dai.md").write_text(f"---\ntags: []\n---\n{body}\n", encoding="utf-8")
        monkeypatch.setenv("SB_MCP_SERVER", "1")
        monkeypatch.setenv("SB_MCP_CLIENT", "cursor")
        res = server.wiki_ingest("00_Inbox/dai.md")
        assert len(res["source_content"]) <= mcp_server._READ_BUDGET
        assert res["source_total_chars"] > res["source_next_offset"] > 0
        assert f"offset={res['source_next_offset']}" in res["message"]

    def test_wiki_grep_tool_via_dispatch(self, server):
        from secondbrain import wiki

        wiki.write_page(server.vault_path, "DCI", "đạt 80.8% trên BrowseComp-Plus",
                        page_type="concept")
        req = MCPRequest(method="tools/call", id=7, params={
            "name": "wiki_grep", "arguments": {"pattern": "80.8%", "scope": "wiki"}})
        data = json.loads(server.handle_request(req).result["content"][0]["text"])
        assert data["hits"][0]["path"] == "DCI" and "instruction" in data
        bad = server._dispatch("wiki_grep", {"pattern": "("  , "regex": True})
        assert "error" in bad

    def test_read_brain_injects_persona(self, server):
        """'AI của [Tên]': _Persona.md được tiêm lên đầu context của read_brain."""
        meta = server.vault_path / "_Wiki" / "_meta"      # persona ở _meta (tách system file)
        meta.mkdir(parents=True, exist_ok=True)
        (meta / "_Persona.md").write_text(
            "---\ntype: persona\n---\n# Hồ sơ\n\nƯu tiên đơn giản, kiểm chứng bằng số liệu.",
            encoding="utf-8",
        )
        result = server.read_brain("bất kỳ")
        assert result["found"] is True
        assert any("persona" in c.lower() or "Hồ sơ" in c for c in result["context"])


class TestMCPRequestHandling:
    @pytest.fixture
    def server(self, tmp_path: Path):
        return MCPServer(vault_path=tmp_path)

    def test_tools_list(self, server):
        req = MCPRequest(jsonrpc="2.0", method="tools/list", params={}, id=1)
        resp = server.handle_request(req)
        names = {t["name"] for t in resp.result["tools"]}
        assert {"read_brain", "save_learning", "wiki_ingest", "wiki_lint"} <= names

    def test_initialize_echoes_client_protocol_version(self, server):
        # Client MCP bản mới gửi protocolVersion mới → server PHẢI echo lại, không thì client
        # ngắt kết nối ngay sau initialize (biểu hiện: "connection timed out").
        req = MCPRequest(jsonrpc="2.0", method="initialize",
                         params={"protocolVersion": "2025-11-25"}, id=1)
        resp = server.handle_request(req)
        assert resp.result["protocolVersion"] == "2025-11-25"

    def test_tools_call_read_brain(self, server):
        req = MCPRequest(
            jsonrpc="2.0", method="tools/call",
            params={"name": "read_brain", "arguments": {"query": "x"}}, id=2,
        )
        resp = server.handle_request(req)
        assert resp.error is None
        assert "content" in resp.result

    def test_read_brain_injects_report_template_for_report_query(self, server):
        # Câu hỏi dạng báo cáo → read_brain/wiki_query kèm 'report_template' → agent điền theo mẫu
        # DÙ gọi read_brain (không riêng wiki_ask). Câu hỏi thường (qa) → KHÔNG nhồi mẫu.
        news = server.read_brain("tổng hợp tin công nghệ gần đây")
        assert news.get("mode") == "news" and "BẢN TIN TỔNG HỢP" in news.get("report_template", "")
        assert "report_hint" in news
        qa = server.read_brain("định nghĩa RAG là gì")
        assert "report_template" not in qa      # câu hỏi thường không nhồi mẫu

    def test_wiki_ask_returns_report_template(self, server):
        # wiki_ask trả MẪU đúng loại (news) + pages để agent tự điền → 'chịu dùng template'.
        req = MCPRequest(
            jsonrpc="2.0", method="tools/call",
            params={"name": "wiki_ask",
                    "arguments": {"question": "tổng hợp tin công nghệ gần đây"}}, id=9,
        )
        resp = server.handle_request(req)
        assert resp.error is None
        payload = json.loads(resp.result["content"][0]["text"])
        assert payload["mode"] == "news"
        assert "BẢN TIN TỔNG HỢP" in payload["report_template"]
        assert "pages" in payload

    def test_tools_self_identify_vault(self, tmp_path):
        # 2 server dùng chung code → mô tả tool PHẢI tự nhận diện vault (radar vs cá nhân).
        from secondbrain.mcp_server import _tools_for
        radar = {t["name"]: t["description"] for t in _tools_for(tmp_path / "radar-vault")}
        personal = {t["name"]: t["description"] for t in _tools_for(tmp_path / "vault")}
        assert "công nghệ" in radar["read_brain"].lower()
        assert "cá nhân" in personal["read_brain"].lower()

    def test_handle_unknown_method(self, server):
        req = MCPRequest(jsonrpc="2.0", method="nope", params={}, id=3)
        resp = server.handle_request(req)
        assert resp.error["code"] == -32601

    def test_handle_unknown_tool(self, server):
        req = MCPRequest(
            jsonrpc="2.0", method="tools/call",
            params={"name": "ghost", "arguments": {}}, id=4,
        )
        resp = server.handle_request(req)
        assert resp.error["code"] == -32601

    def test_legacy_read_brain(self, server):
        req = MCPRequest(jsonrpc="2.0", method="read_brain", params={"query": "x"}, id=5)
        resp = server.handle_request(req)
        assert resp.error is None and resp.id == 5

    def test_notification_returns_no_response(self, server):
        # notifications/initialized (KHÔNG id) → không trả response, KHÔNG sập
        notif = '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        assert server._process_line(notif) is None

    def test_handshake_initialize_notification_then_tools_list(self, server):
        # Regression EOF: sau initialize + notification, tools/list vẫn phải trả đủ tool.
        init = '{"jsonrpc":"2.0","method":"initialize","params":{},"id":1}'
        notif = '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        tools = '{"jsonrpc":"2.0","method":"tools/list","id":2}'
        assert server._process_line(init)
        assert server._process_line(notif) is None
        data = json.loads(server._process_line(tools))
        assert data["id"] == 2 and len(data["result"]["tools"]) == 21   # +radar_focus* (2026-12-18)

    def test_process_line_missing_params_no_crash(self, server):
        # thiếu params/jsonrpc không được TypeError (trước đây MCPRequest(**) sập)
        out = server._process_line('{"method":"tools/list","id":3}')
        assert out is not None and json.loads(out)["id"] == 3


class TestMCPProtocol:
    def test_json_rpc_version(self):
        assert json.loads(MCPResponse(result="t", id=1).to_json())["jsonrpc"] == "2.0"

    def test_request_response_id_matching(self, tmp_path: Path):
        # vault_path=tmp_path: KHÔNG để test ghi log "query" vào vault THẬT (test isolation).
        for tid in [1, "string_id", "uuid-1234"]:
            req = MCPRequest(jsonrpc="2.0", method="read_brain", params={"query": "t"}, id=tid)
            assert MCPServer(vault_path=tmp_path).handle_request(req).id == tid
