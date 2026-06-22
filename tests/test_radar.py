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


_RSS_DATED = """<?xml version="1.0"?><rss version="2.0"><channel>
<item><title>Dated tech news</title><link>https://ex.com/d</link>
<description>x</description><pubDate>Mon, 22 Jun 2026 10:00:00 GMT</pubDate></item>
</channel></rss>"""


def test_radar_crawl_captures_published_date(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: _RSS_DATED)
    radar.crawl(tmp_path, feeds=["http://feed"])
    f = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md")))
    txt = f.read_text(encoding="utf-8")
    assert "published:" in txt and "22 Jun 2026" in txt          # ngày đăng vào frontmatter
    recs = radar._recent_radar_records(tmp_path, 5)
    assert recs[0]["published"] and recs[0]["source"] == "https://ex.com/d"


def test_radar_notes_creates_per_item_files_with_source(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])

    def _raise(*a, **k):
        raise RuntimeError("quota")

    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", _raise)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)  # quota lỗi → note thô vẫn ra
    assert res["mode"] == "raw" and res["notes"] == 2
    notes = list((tmp_path / "_Wiki").glob("Radar — *.md"))
    assert len(notes) == 2                                     # NHIỀU note, mỗi tin 1 file
    txt = notes[0].read_text(encoding="utf-8")
    assert "source:" in txt and "https://ex.com" in txt        # ghi rõ nguồn


_RSS_ENCODED = """<?xml version="1.0"?>
<rss xmlns:content="http://purl.org/rss/1.0/modules/content/" version="2.0"><channel>
<item><title>WordPress style</title><link>https://ex.com/w</link>
<description>short teaser</description>
<content:encoded>FULL article body with much more detail here and there.</content:encoded></item>
</channel></rss>"""


def test_parse_feed_prefers_content_encoded():
    items = capture._parse_feed(_RSS_ENCODED)
    assert items and "FULL article body" in items[0]["summary"]   # lấy bản dài, không phải teaser


def test_radar_crawl_enrich_fetches_article(tmp_path: Path, monkeypatch):
    rss = ('<?xml version="1.0"?><rss version="2.0"><channel><item><title>Thin</title>'
           "<link>https://ex.com/a</link><description></description></item></channel></rss>")

    def fake_fetch(url, timeout=15):
        if "ex.com/a" in url:
            return "<html><body><p>Full article content fetched from page.</p></body></html>"
        return rss

    monkeypatch.setattr(capture, "_fetch_url", fake_fetch)
    radar.crawl(tmp_path, feeds=["http://feed"], enrich=True, enrich_min=50)
    f = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md")))
    assert "Full article content" in f.read_text(encoding="utf-8")  # đã fetch bài báo bù nội dung


def test_radar_notes_attaches_llm_analysis(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(
        llm, "complete",
        lambda *a, **k: (
            "1| TÓM TẮT: Tin một bằng tiếng Việt. || VẤN ĐỀ: Nỗi đau A || Ý TƯỞNG: Sản phẩm A\n"
            "2| TÓM TẮT: Tin hai bằng tiếng Việt. || VẤN ĐỀ: Nỗi đau B || Ý TƯỞNG: Sản phẩm B"
        ),
    )
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["mode"] == "llm" and res["notes"] == 2
    blob = "".join(p.read_text(encoding="utf-8") for p in (tmp_path / "_Wiki").glob("Radar — *.md"))
    assert "Ý tưởng kinh doanh" in blob and "Sản phẩm A" in blob   # phân tích VI vào note
    assert "tiếng Việt" in blob                                    # tóm tắt được dịch sang VI


def test_radar_parse_note_analyses_structured():
    parsed = radar._parse_note_analyses(
        "1| TÓM TẮT: Bản tóm tắt. || VẤN ĐỀ: Vấn đề X || Ý TƯỞNG: Ý tưởng Y"
    )
    assert parsed[1] == {"summary": "Bản tóm tắt.", "problem": "Vấn đề X", "idea": "Ý tưởng Y"}
