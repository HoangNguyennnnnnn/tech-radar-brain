"""Tests cho capture.py (Phase 17 — Passive Capture)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain.capture import (
    _parse_feed,
    _slugify,
    _strip_html,
    capture_from_commit,
    capture_from_rss,
    capture_from_transcript,
    capture_from_url,
)

# ── _strip_html ───────────────────────────────────────────────────────────────

def test_strip_html_extracts_title_and_text():
    html = "<html><head><title>My Page</title></head><body><p>Hello world</p></body></html>"
    title, text = _strip_html(html)
    assert title == "My Page"
    assert "Hello world" in text


def test_strip_html_skips_script_style():
    html = (
        "<body><p>Keep this</p><script>alert('drop')</script>"
        "<style>.x{color:red}</style></body>"
    )
    _, text = _strip_html(html)
    assert "Keep this" in text
    assert "alert" not in text
    assert "color:red" not in text


# ── _slugify ──────────────────────────────────────────────────────────────────

def test_slugify_removes_special_chars():
    assert _slugify("Hello, World! 2026") == "Hello_World_2026"


def test_slugify_fallback_empty():
    assert _slugify("!@#$") == "capture"


# ── capture_from_url ──────────────────────────────────────────────────────────

def test_capture_from_url_saves_note(tmp_path: Path):
    html = "<html><head><title>RAG Guide</title></head><body><p>RAG is great</p></body></html>"
    with patch("secondbrain.capture._fetch_url", return_value=html):
        result = capture_from_url("https://example.com/rag", tmp_path, save=True)

    assert result.title == "RAG Guide"
    assert result.saved_path is not None
    assert (tmp_path / result.saved_path).exists()
    content = (tmp_path / result.saved_path).read_text(encoding="utf-8")
    assert "source: https://example.com/rag" in content
    assert "type/web-capture" in content            # tag facet giữ nguyên (Obsidian nav + mcp)
    assert "type: web-capture" in content           # field type THỐNG NHẤT (trích từ tag type/)


def test_capture_from_url_no_save(tmp_path: Path):
    html = "<html><head><title>T</title></head><body><p>body</p></body></html>"
    with patch("secondbrain.capture._fetch_url", return_value=html):
        result = capture_from_url("https://x.com", tmp_path, save=False)
    assert result.saved_path is None


def test_capture_no_silent_overwrite(tmp_path: Path):
    # Hai capture cùng title/ngày KHÔNG được đè nhau → file thứ 2 có hậu tố _2.
    html = "<html><head><title>Same</title></head><body><p>v1</p></body></html>"
    with patch("secondbrain.capture._fetch_url", return_value=html):
        r1 = capture_from_url("https://a.com", tmp_path, save=True)
        r2 = capture_from_url("https://b.com", tmp_path, save=True)
    assert r1.saved_path != r2.saved_path
    assert (tmp_path / r1.saved_path).exists() and (tmp_path / r2.saved_path).exists()


def test_unique_path_treats_case_variants_as_taken(tmp_path: Path, monkeypatch):
    # CI Linux từng lưu 2 tin '…_Without_AI.md' / '…_without_AI.md' → trên Windows chồng lên nhau.
    from secondbrain.capture import _unique_path

    (tmp_path / "2026-09-12_radar_Show_HN_Without_AI.md").write_text("a", encoding="utf-8")
    monkeypatch.setattr(Path, "exists", lambda self: self.parent.is_dir() and self.name in {
        p.name for p in self.parent.iterdir()})          # giả lập FS PHÂN BIỆT hoa/thường (Linux)
    got = _unique_path(tmp_path / "2026-09-12_radar_Show_HN_without_AI.md")
    assert got.name == "2026-09-12_radar_Show_HN_without_AI_2.md"


def test_capture_gist_uses_raw_and_comments(tmp_path: Path):
    # GitHub gist: phải lấy RAW + comment qua API, KHÔNG strip HTML đầy chrome.
    def fake_fetch(url, timeout=15):
        if url.endswith("/raw"):
            return "# LLM Wiki\n\nNội dung gist sạch và đầy đủ."
        if "api.github.com" in url:
            return '[{"user":{"login":"alice"},"created_at":"2026-04-04","body":"hay quá"}]'
        return "<html><body>Sign in · Star 5000 · Download ZIP · chrome rác</body></html>"

    with patch("secondbrain.capture._fetch_url", side_effect=fake_fetch):
        res = capture_from_url(
            "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f",
            tmp_path, save=True,
        )
    content = (tmp_path / res.saved_path).read_text(encoding="utf-8")
    assert "Nội dung gist sạch" in content        # raw, không phải chrome
    assert "chrome rác" not in content
    assert "## Comments (1)" in content
    assert "alice" in content and "hay quá" in content
    assert "type/gist" in content


def test_fetch_url_rejects_non_http_scheme():
    import pytest
    from secondbrain.capture import _fetch_url

    with pytest.raises(ValueError, match="scheme"):
        _fetch_url("file:///etc/passwd")


# ── capture_from_commit ───────────────────────────────────────────────────────

def test_capture_from_commit_creates_decision_note(tmp_path: Path):
    result = capture_from_commit("feat: add noise gate\n\nReduces graph noise", tmp_path, repo="sb")
    assert result.saved_path is not None
    content = (tmp_path / result.saved_path).read_text(encoding="utf-8")
    assert "type/decision" in content
    assert "feat: add noise gate" in content


# ── _parse_feed ───────────────────────────────────────────────────────────────

def test_parse_feed_rss():
    xml = """<?xml version="1.0"?>
    <rss><channel>
      <item><title>Article 1</title><link>https://a.com/1</link>
        <description>Summary 1</description></item>
      <item><title>Article 2</title><link>https://a.com/2</link>
        <description>Summary 2</description></item>
    </channel></rss>"""
    items = _parse_feed(xml)
    assert len(items) == 2
    assert items[0]["title"] == "Article 1"
    assert items[0]["link"] == "https://a.com/1"


def test_parse_feed_invalid_xml_returns_empty():
    assert _parse_feed("not xml at all <<<") == []


def test_parse_feed_atom_prefers_alternate_link(tmp_path):
    # Atom entry NHIỀU <link>: phải lấy rel="alternate" (trang bài), KHÔNG để pdf/self ĐÈ lên.
    xml = """<?xml version="1.0"?>
    <feed xmlns="http://www.w3.org/2005/Atom">
      <entry><title>Paper</title>
        <link href="https://arxiv.org/abs/2607.1" rel="alternate"/>
        <link href="https://arxiv.org/pdf/2607.1" rel="related" title="pdf"/>
        <summary>abc</summary></entry>
    </feed>"""
    items = _parse_feed(xml)
    assert items[0]["link"] == "https://arxiv.org/abs/2607.1"


# ── capture_from_rss ──────────────────────────────────────────────────────────

def test_capture_from_rss_saves_items(tmp_path: Path):
    xml = """<?xml version="1.0"?>
    <rss><channel>
      <item><title>News A</title><link>https://n.com/a</link>
        <description>Body A</description></item>
    </channel></rss>"""
    with patch("secondbrain.capture._fetch_url", return_value=xml):
        results = capture_from_rss(["https://feed.com/rss"], tmp_path)
    assert len(results) == 1
    assert results[0].title == "News A"
    assert results[0].saved_path is not None


# ── capture_from_transcript ───────────────────────────────────────────────────

def test_capture_from_transcript_saves_meeting(tmp_path: Path):
    # Pivot LLM-Wiki: transcript lưu raw vào 00_Inbox, không còn causal extract (0 LLM).
    result = capture_from_transcript(
        "We decided to use Neo4j because of graph traversal.",
        tmp_path,
        title="Sprint Planning",
    )
    assert result.saved_path is not None
    content = (tmp_path / result.saved_path).read_text(encoding="utf-8")
    assert "type/meeting" in content
    assert "Sprint Planning" in content
    assert "Transcript" in content


_ARXIV_ABS = """<html><head><title>[2210.17323] GPTQ</title>
<meta name="citation_title" content="GPTQ: Accurate Post-Training Quantization" />
<meta name="citation_author" content="Frantar, Elias" />
<meta name="citation_author" content="Alistarh, Dan" />
<meta name="citation_date" content="2022/10/31" />
<meta name="citation_abstract" content="We propose GPTQ, a one-shot weight quantization method." />
</head><body><table><tr><td class="tablecell comments mathjax">ICLR 2023</td></tr></table>
<blockquote class="abstract">Abstract: We propose GPTQ...</blockquote></body></html>"""
_ARXIV_HTML = r"""<html><body><article>
<h1 class="ltx_title ltx_title_document">GPTQ</h1>
<div class="ltx_abstract"><p>We propose GPTQ (trùng abstract)</p></div>
<section><h2 class="ltx_title ltx_title_section"><span class="ltx_tag">3</span>Background</h2>
<h5 class="ltx_title ltx_title_paragraph">Optimal Brain Quantization.</h5>
<p>The Hessian is
<math alttext="\mathbf{H}_{F}=2\mathbf{X}_{F}\mathbf{X}_{F}^{\top}"><mi>H</mi></math>
and GPTQ quantizes all rows in the same order.</p>""" + "<p>Lazy batch updates. </p>" * 120 + """
</section><section class="ltx_bibliography"><p>Frantar et al. 2022. Optimal Brain Compression.</p>
</section></article></body></html>"""


def test_capture_arxiv_gets_full_text_not_just_abstract(tmp_path: Path):
    # Hồi quy 2026-09-19: capture /abs/ chỉ lưu abstract + menu → ingest GPTQ mất cả phương pháp.
    def fake(url, timeout=15):
        return _ARXIV_ABS if "/abs/" in url else _ARXIV_HTML

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        r = capture_from_url("https://arxiv.org/pdf/2210.17323v2", tmp_path, save=True)
    assert r.title == "GPTQ: Accurate Post-Training Quantization"
    assert r.saved_path.startswith("00_Inbox/") and "_arxiv_221017323_" in r.saved_path
    c = r.content
    assert 'arxiv: "2210.17323"' in c and '"Elias Frantar", "Dan Alistarh"' in c
    assert "fulltext: true" in c and "Elias Frantar, Dan Alistarh · 2022-10-31 · ICLR 2023" in c
    assert "## 3 Background" in c and "#### Optimal Brain Quantization." in c
    assert r"$\mathbf{H}_{F}=2\mathbf{X}_{F}\mathbf{X}_{F}^{\top}$" in c     # công thức giữ LaTeX
    # bỏ tài liệu tham khảo + abstract lặp lại trong HTML
    assert "Optimal Brain Compression" not in c and "trùng abstract" not in c


def test_capture_same_source_twice_reuses_note(tmp_path: Path):
    # Chống nguồn thô TRÙNG: capture lại cùng URL (khác scheme/'/' cuối) → dùng lại note cũ.
    html = "<html><head><title>RAG Guide</title></head><body><p>RAG is great</p></body></html>"
    with patch("secondbrain.capture._fetch_url", return_value=html):
        r1 = capture_from_url("https://example.com/rag", tmp_path, save=True)
        r2 = capture_from_url("http://www.example.com/rag/", tmp_path, save=True)
    assert r2.duplicate and r2.saved_path == r1.saved_path and r2.title == "RAG Guide"
    assert len(list((tmp_path / "00_Inbox").glob("*.md"))) == 1


def test_capture_arxiv_upgrades_abstract_only_note_in_place(tmp_path: Path):
    # Note arXiv cũ chỉ có abstract (capture kiểu cũ) → capture lại = nâng cấp TOÀN VĂN tại chỗ,
    # giữ tên file để [[trích nguồn]] trong wiki không gãy.
    old = tmp_path / "00_Inbox" / "2026-09-19_221017323_GPTQ.md"
    old.parent.mkdir(parents=True)
    old.write_text("---\nsource: https://arxiv.org/abs/2210.17323\n---\n# GPTQ\n\nabstract",
                   encoding="utf-8")

    def fake(url, timeout=15):
        return _ARXIV_ABS if "/abs/" in url else _ARXIV_HTML

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        r = capture_from_url("https://arxiv.org/pdf/2210.17323v2", tmp_path, save=True)
    assert r.upgraded and r.saved_path == "00_Inbox/2026-09-19_221017323_GPTQ.md"
    assert "fulltext: true" in old.read_text(encoding="utf-8")
    assert len(list(old.parent.glob("*.md"))) == 1
    with patch("secondbrain.capture._fetch_url", side_effect=fake):   # lần 3: đã đủ → dùng lại
        assert capture_from_url("https://arxiv.org/abs/2210.17323", tmp_path, save=True).duplicate


def test_capture_arxiv_without_full_text_warns(tmp_path: Path):
    from urllib.error import HTTPError

    def fake(url, timeout=15):
        if "/html/" in url:
            raise HTTPError(url, 404, "no html", None, None)
        return _ARXIV_ABS

    with patch("secondbrain.capture._fetch_url", side_effect=fake), \
            patch("secondbrain.capture._fetch_bytes", side_effect=OSError("offline")):
        r = capture_from_url("https://arxiv.org/abs/2210.17323", tmp_path, save=False)
    assert "fulltext: false" in r.content and "⚠️ Chưa lấy được TOÀN VĂN" in r.content
    assert "We propose GPTQ, a one-shot weight quantization method." in r.content


# ── capture_from_text (nội dung NGƯỜI DÙNG DÁN) ─────────────────────────────────────

def test_capture_text_saves_verbatim_and_dedupes_by_content(tmp_path: Path):
    # Ca 2026-10-03: văn bản dán vào chat không có đường vào 00_Inbox → agent ghi thẳng wiki với
    # sources: [] → không đo được trang tách đã bỏ sót gì. Nay lưu NGUYÊN VĂN thành nguồn thô.
    from secondbrain.capture import capture_from_text

    doc = "# Đặc tả ERCF\n\nCông thức $$\\hat g=f_\\theta(I,b_L,b_R).$$\n\nMục 2 giữ nguyên."
    a = capture_from_text(doc, tmp_path)
    saved = (tmp_path / a.saved_path).read_text(encoding="utf-8")
    assert a.saved_path.startswith("00_Inbox/") and not a.duplicate
    assert "$$\\hat g=f_\\theta(I,b_L,b_R).$$" in saved and "Mục 2 giữ nguyên." in saved
    assert saved.count("# Đặc tả ERCF") == 1            # heading đầu thành H1, không lặp 2 lần
    assert "type: text-capture" in saved

    # Dán lại (khác khoảng trắng, khác tiêu đề) → dùng lại note cũ, KHÔNG đẻ bản sao trong Inbox.
    b = capture_from_text(doc.replace("Mục 2", "Mục   2"), tmp_path, title="Tên khác")
    assert b.duplicate and b.saved_path == a.saved_path
    assert len(list((tmp_path / "00_Inbox").glob("*.md"))) == 1


def test_capture_text_rejects_empty(tmp_path: Path):
    import pytest
    from secondbrain.capture import capture_from_text

    with pytest.raises(ValueError):
        capture_from_text("   \n  ", tmp_path)


# ── Paper NGOÀI arXiv / PDF / paywall (2026-12-05) ──────────────────────────────────────────

_FULL = "Method section. " * 300                         # > _FULLTEXT_MIN → coi là toàn văn
_LANDING = """<html><head><title>ACM DL</title>
<meta content="Reliable Gaze Refinement" name="citation_title">
<meta name='citation_author' content='Nguyen, An'>
<meta name="citation_doi" content="10.1145/123.456">
<meta name="citation_conference_title" content="CHI 2026">
<meta name="citation_abstract" content="We refine gaze with geometry.">
{pdf}</head><body><p>Abstract: We refine gaze with geometry.</p></body></html>"""


def _no_lookup(url, *a, **k):
    raise OSError("offline")                              # Semantic Scholar / arXiv API không mạng


def test_meta_tags_any_attribute_order():
    from secondbrain.capture import _meta_tags

    html = _LANDING.format(pdf="")
    assert _meta_tags(html, "citation_title") == ["Reliable Gaze Refinement"]   # content trước
    assert _meta_tags(html, "citation_author") == ["Nguyen, An"]                # nháy đơn


def test_paper_landing_page_fetches_publisher_pdf(tmp_path: Path):
    # Trang publisher chỉ có abstract → theo citation_pdf_url lấy TOÀN VĂN.
    html = _LANDING.format(pdf='<meta name="citation_pdf_url" content="https://dl.acm.org/x.pdf">')

    def fake(url, *a, **k):
        return html if "doi/10" in url else _no_lookup(url)

    with patch("secondbrain.capture._fetch_url", side_effect=fake), \
            patch("secondbrain.capture._fetch_bytes", return_value=b"%PDF-1.7 ..."), \
            patch("secondbrain.office.extract_text", return_value=_FULL):
        r = capture_from_url("https://dl.acm.org/doi/10.1145/123.456", tmp_path, save=True)
    c = r.content
    assert r.title == "Reliable Gaze Refinement" and "fulltext: true" in c
    assert "## Toàn văn (PDF publisher)" in c and "Method section." in c
    assert "An Nguyen" not in c and "Nguyen, An" in c and "doi: 10.1145/123.456" in c
    assert "type/paper" in c and "_paper_Reliable_Gaze" in r.saved_path


def test_paper_landing_uses_arxiv_version_found_by_lookup(tmp_path: Path):
    # Publisher không PDF mở → Semantic Scholar cho arXiv id → toàn văn arXiv; `landing:` = URL gốc.
    html = _LANDING.format(pdf="")
    s2 = '{"title": "Reliable Gaze Refinement", "externalIds": {"ArXiv": "2210.17323"}}'

    def fake(url, *a, **k):
        if "semanticscholar" in url:
            return s2
        if "arxiv.org/abs/" in url:
            return _ARXIV_ABS
        if "arxiv.org/html/" in url:
            return _ARXIV_HTML
        return html

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        r = capture_from_url("https://dl.acm.org/doi/10.1145/123.456", tmp_path, save=True)
    assert "fulltext: true" in r.content and 'arxiv: "2210.17323"' in r.content
    assert "landing: https://dl.acm.org/doi/10.1145/123.456" in r.content
    # Capture lại bằng URL arXiv hoặc URL publisher → CÙNG note, không đẻ bản trùng.
    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        assert capture_from_url("https://arxiv.org/abs/2210.17323", tmp_path).duplicate
        assert capture_from_url("https://dl.acm.org/doi/10.1145/123.456", tmp_path).duplicate
    assert len(list((tmp_path / "00_Inbox").glob("*.md"))) == 1


def test_paywalled_paper_marked_abstract_only(tmp_path: Path):
    html = _LANDING.format(pdf='<meta name="citation_pdf_url" content="https://pub.com/x.pdf">')

    def fake(url, *a, **k):
        return html if "pub.com/doi" in url else _no_lookup(url)

    login = b"<html>Access through your institution</html>"   # PDF đòi đăng nhập → trả HTML
    with patch("secondbrain.capture._fetch_url", side_effect=fake), \
            patch("secondbrain.capture._fetch_bytes", return_value=login):
        r = capture_from_url("https://pub.com/doi/1", tmp_path, save=False)
    c = r.content
    assert "fulltext: false" in c and "access: abstract-only" in c
    assert "We refine gaze with geometry." in c and "CHỈ có trang tóm tắt" in c


def test_direct_pdf_link_extracts_text_not_binary(tmp_path: Path):
    with patch("secondbrain.capture._fetch_bytes", return_value=b"%PDF-1.5 bin"), \
            patch("secondbrain.office.extract_text", return_value="Deep Paper Title\n" + _FULL):
        r = capture_from_url("https://example.org/papers/deep.pdf", tmp_path, save=True)
    assert r.title == "Deep Paper Title" and "fulltext: true" in r.content
    assert "type/pdf" in r.content and "%PDF" not in r.content


def test_alphaxiv_and_hf_papers_resolve_to_arxiv(tmp_path: Path):
    def fake(url, *a, **k):
        assert "arxiv.org/" in url and "alphaxiv" not in url   # đi thẳng arXiv, không bóc mirror
        return _ARXIV_ABS if "/abs/" in url else _ARXIV_HTML

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        r = capture_from_url("https://www.alphaxiv.org/abs/2210.17323", tmp_path, save=True)
        assert "fulltext: true" in r.content
        assert capture_from_url("https://huggingface.co/papers/2210.17323", tmp_path).duplicate


def test_paywalled_article_flagged_but_long_article_not(tmp_path: Path):
    short = "<html><title>News</title><body><article><p>Opening paragraph about chips.</p>" \
            "<p>Subscribe to continue reading.</p></article></body></html>"
    long_ = short.replace("Opening paragraph about chips.", "Full story. " * 2000)
    with patch("secondbrain.capture._fetch_url", return_value=short):
        r = capture_from_url("https://news.com/a", tmp_path, save=False)
    assert "access: paywalled" in r.content and "PHẦN ĐẦU" in r.content
    with patch("secondbrain.capture._fetch_url", return_value=long_):
        r = capture_from_url("https://news.com/b", tmp_path, save=False)
    assert "paywalled" not in r.content and "fulltext:" not in r.content


def test_upgrade_abstract_only_sweep_keeps_filename_and_created(tmp_path: Path):
    # A-MEM/Mem0 2026-07: lưu từ trang /abs/ kiểu cũ (~6 KB, không cờ fulltext) → quét nâng cấp.
    from secondbrain.capture import upgrade_abstract_only

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    old = inbox / "2026-07-01_AMEM.md"
    old.write_text("---\ncreated: 2026-07-01\nsource: https://arxiv.org/abs/2210.17323\n---\n"
                   "# A-MEM\n\nabstract only", encoding="utf-8")
    (inbox / "wiki.md").write_text("---\nsource: https://en.wikipedia.org/wiki/X\n---\n# X\n\nok",
                                   encoding="utf-8")
    # Tin RSS của crawler radar: chỉ-tóm-tắt là CỐ Ý → quét không đụng (radar-vault có ~19.600 tin).
    (inbox / "rss.md").write_text("---\nsource: https://arxiv.org/abs/2607.12986\ntags:\n"
                                  "- type/rss-capture\n---\n# Y\n\nabstract", encoding="utf-8")

    def fake(url, *a, **k):
        return _ARXIV_ABS if "/abs/" in url else _ARXIV_HTML

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        dry = upgrade_abstract_only(tmp_path)
        assert [r["action"] for r in dry] == ["would_upgrade"]           # wikipedia không bị đụng
        assert "abstract only" in old.read_text(encoding="utf-8")         # DRY-RUN không ghi
        done = upgrade_abstract_only(tmp_path, apply=True)
    text = old.read_text(encoding="utf-8")
    assert done[0]["action"] == "upgraded" and "fulltext: true" in text
    assert "created: 2026-07-01" in text and len(list(inbox.glob("*.md"))) == 3
    # Note thô = dữ liệu người dùng → bản cũ nằm trong .trash, không mất chữ.
    backup = tmp_path / ".trash" / "2026-07-01_AMEM.abstract-only.md"
    assert "abstract only" in backup.read_text(encoding="utf-8")


def test_mcp_capture_paywalled_returns_verify_required(tmp_path: Path):
    from secondbrain.capture import CaptureResult
    from secondbrain.mcp_server import MCPServer

    server = MCPServer(vault_path=tmp_path)
    res = CaptureResult("Paper X", "---\nfulltext: false\naccess: abstract-only\n---\n# X\n",
                        "https://pub.com/x", None)
    out = server._after_capture(res, ingest=False)
    assert out["fulltext"] is False and "web search" in out["verify_required"]
    assert "Chưa kiểm chứng" in out["verify_required"]


def test_meta_tags_unquoted_attributes():
    # ACL Anthology viết `<meta content="…" name=citation_title>` (không nháy quanh tên).
    from secondbrain.capture import _meta_tags

    html = ('<meta content="ICL Paper" name=citation_title>'
            '<meta name=citation_pdf_url content=x.pdf>')
    assert _meta_tags(html, "citation_title") == ["ICL Paper"]
    assert _meta_tags(html, "citation_pdf_url") == ["x.pdf"]


def test_bot_blocked_publisher_falls_back_to_doi_lookup(tmp_path: Path):
    # ACM/IEEE trả 403 cho trình tải tự động → URL có DOI → Semantic Scholar → bản arXiv.
    from urllib.error import HTTPError

    s2 = '{"title": "GPTQ: Accurate Post-Training Quantization", "externalIds": ' \
         '{"ArXiv": "2210.17323"}}'

    def fake(url, *a, **k):
        if "dl.acm.org" in url:
            raise HTTPError(url, 403, "Forbidden", None, None)
        if "semanticscholar" in url:
            return s2
        return _ARXIV_ABS if "/abs/" in url else _ARXIV_HTML

    with patch("secondbrain.capture._fetch_url", side_effect=fake):
        r = capture_from_url("https://dl.acm.org/doi/10.1145/3586183.3606763", tmp_path,
                             save=False)
    assert "fulltext: true" in r.content and "doi: 10.1145/3586183.3606763" in r.content


def test_bot_blocked_without_open_copy_explains(tmp_path: Path):
    from urllib.error import HTTPError

    import pytest

    def fake(url, *a, **k):
        if "semanticscholar" in url:
            return '{"title": "Closed Paper", "externalIds": {}}'
        raise HTTPError(url, 403, "Forbidden", None, None)

    with patch("secondbrain.capture._fetch_url", side_effect=fake), \
            pytest.raises(ValueError, match="không có bản mở"):
        capture_from_url("https://dl.acm.org/doi/10.1145/1.2", tmp_path, save=False)


def test_html_tables_become_markdown_keeping_rows_and_columns():
    # Bảng bóc phẳng = chuỗi số không nhãn → LLM bỏ gần hết (Mem0 22%, A-MEM 7% số đo vào fact).
    # Giữ hàng/cột: colspan lặp ô, rowspan mang ô xuống; bảng lồng trong ô → chữ; LaTeXML dùng
    # <table class="ltx_equation"> căn CÔNG THỨC → 1 dòng chữ, không phải bảng.
    from secondbrain.capture import _strip_html

    html = (
        "<p>Intro</p><table><tr><th>Method</th><th colspan=2>Latency</th></tr>"
        "<tr><td rowspan=2>RAG</td><td>0.281</td><td>0.823</td></tr>"
        "<tr><td>0.251</td><td>0.710</td></tr>"
        "<tr><td><table><tr><td>chunk</td></tr><tr><td>size</td></tr></table></td>"
        "<td>1</td><td>2</td></tr></table>"
        '<table class="ltx_equation ltx_eqn_table"><tr><td>$m_i=x$</td><td>(1)</td></tr></table>'
    )
    text = _strip_html(html)[1]
    assert "| Method | Latency | Latency |" in text
    assert "| RAG | 0.281 | 0.823 |" in text and "| RAG | 0.251 | 0.710 |" in text
    assert "| chunk / size | 1 | 2 |" in text
    assert "$m_i=x$ (1)" in text and "| $m_i=x$" not in text


def test_upgrade_refresh_recaptures_only_when_more_table_rows(tmp_path: Path):
    # Note paper đã toàn văn nhưng bảng bị dẹt (trước 2026-12-05) → refresh chỉ ghi khi bản mới giữ
    # NHIỀU dòng bảng hơn; bản cũ vào .trash/*.pre-tables.md; không thêm được gì → giữ nguyên.
    from secondbrain.capture import CaptureResult, upgrade_abstract_only

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    head = ("---\ncreated: 2026-07-01\nsource: https://arxiv.org/abs/2504.19413\n"
            "fulltext: true\n---\n")
    flat = inbox / "mem0.md"
    flat.write_text(head + "# Mem0\n\nRAG 1 128 0.281 0.823\n" + "x" * 30000, encoding="utf-8")
    fresh = CaptureResult("Mem0", head.replace("2026-07-01", "2026-12-05")
                          + "# Mem0\n\n| RAG | 1 | 128 | 0.281 |\n|---|---|---|---|\n",
                          "https://arxiv.org/abs/2504.19413", None)
    with patch("secondbrain.capture._capture_new", return_value=fresh):
        assert upgrade_abstract_only(tmp_path, apply=True) == []          # mặc định: không đụng
        rows = upgrade_abstract_only(tmp_path, apply=True, refresh=True)
        assert [r["action"] for r in rows] == ["upgraded"]
        assert upgrade_abstract_only(tmp_path, refresh=True)[0]["action"] == "unchanged"
    text = flat.read_text(encoding="utf-8")
    assert "| RAG | 1 | 128 | 0.281 |" in text and "created: 2026-07-01" in text
    assert "RAG 1 128" in (tmp_path / ".trash" / "mem0.pre-tables.md").read_text(encoding="utf-8")
