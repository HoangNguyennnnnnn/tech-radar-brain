"""Test Tech-Radar: crawl RSS (mock fetch) + dedup + brief stub (không cần LLM/mạng)."""

from __future__ import annotations

import datetime
from pathlib import Path

from secondbrain import capture, radar

_SAMPLE_RSS = """<?xml version="1.0"?>
<rss version="2.0"><channel>
<item><title>AI chip startup raises 100M</title><link>https://ex.com/a</link>
<description>New AI hardware accelerates inference.</description></item>
<item><title>Open-source LLM beats GPT on benchmark</title><link>https://ex.com/b</link>
<description>Community model news.</description></item>
</channel></rss>"""


def _mock_fetch(monkeypatch, xml: str = _SAMPLE_RSS) -> None:
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: xml)


def test_radar_crawl_saves_new_items(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    rep = radar.crawl(tmp_path, feeds=["http://feed"], max_items=10)
    assert rep.new_items == 2
    files = list((tmp_path / "00_Inbox").glob("*_radar_*.md"))
    assert len(files) == 2
    assert any("type/rss-capture" in f.read_text(encoding="utf-8") for f in files)


def test_radar_crawl_dedup_skips_seen(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    rep2 = radar.crawl(tmp_path, feeds=["http://feed"])        # lần 2 → đã thấy hết
    assert rep2.new_items == 0 and rep2.skipped == 2
    assert len(list((tmp_path / "00_Inbox").glob("*_radar_*.md"))) == 2   # không nạp lại


def test_radar_feed_failure_isolated(tmp_path: Path, monkeypatch):
    def boom(url, timeout=15):
        if "bad" in url:
            raise OSError("down")
        return _SAMPLE_RSS

    monkeypatch.setattr(capture, "_fetch_url", boom)
    rep = radar.crawl(tmp_path, feeds=["http://bad", "http://good"])
    assert rep.failed_feeds == 1 and rep.new_items == 2        # 1 feed lỗi không chặn feed kia


def test_radar_brief_stub_without_llm(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])

    def _raise(*a, **k):
        raise RuntimeError("no key")

    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", _raise)
    res = radar.synthesize_brief(tmp_path)
    assert res["mode"] == "stub" and res["items"] == 2
    page = tmp_path / "_Wiki" / f"Radar Brief — {datetime.date.today().isoformat()}.md"
    assert page.exists()


def test_radar_load_feeds_default_and_file(tmp_path: Path):
    assert radar.load_feeds(None) == radar.DEFAULT_FEEDS
    f = tmp_path / "feeds.txt"
    f.write_text("# comment\nhttps://a.com/rss\n\nhttps://b.com/rss\n", encoding="utf-8")
    assert radar.load_feeds(f) == ["https://a.com/rss", "https://b.com/rss"]
