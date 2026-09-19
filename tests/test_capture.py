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
