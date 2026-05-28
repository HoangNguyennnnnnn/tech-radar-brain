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
        result = capture_from_url("https://example.com/rag", tmp_path, save=True, noise_gate=False)

    assert result.title == "RAG Guide"
    assert result.saved_path is not None
    assert (tmp_path / result.saved_path).exists()
    content = (tmp_path / result.saved_path).read_text(encoding="utf-8")
    assert "source: https://example.com/rag" in content
    assert "type/web-capture" in content


def test_capture_from_url_no_save(tmp_path: Path):
    html = "<html><head><title>T</title></head><body><p>body</p></body></html>"
    with patch("secondbrain.capture._fetch_url", return_value=html):
        result = capture_from_url("https://x.com", tmp_path, save=False, noise_gate=False)
    assert result.saved_path is None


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
    # causal extract gọi LLM → mock để tránh
    with patch("secondbrain.causal_extractor.extract_causal_chains", return_value=[]):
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
