"""Test Tech-Radar: crawl RSS (mock fetch) + dedup + brief stub (không cần LLM/mạng)."""

from __future__ import annotations

import datetime
from pathlib import Path

from secondbrain import capture, radar

# pubDate cố định → _recent_radar_records sort ổn định (AI chip mới hơn → là tin số 1).
_SAMPLE_RSS = """<?xml version="1.0"?>
<rss version="2.0"><channel>
<item><title>AI chip startup raises 100M</title><link>https://ex.com/a</link>
<description>New AI hardware accelerates inference.</description>
<pubDate>Sun, 21 Jun 2026 10:00:00 GMT</pubDate></item>
<item><title>Open-source LLM beats GPT on benchmark</title><link>https://ex.com/b</link>
<description>Community model news.</description>
<pubDate>Sat, 20 Jun 2026 10:00:00 GMT</pubDate></item>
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


_LLM_BLOCKS = """### 1
LOẠI: cơ hội
TÓM TẮT: Tin một bằng tiếng Việt về phần cứng AI.
PHÂN TÍCH: Đây là phân tích sâu nhiều câu về bối cảnh. Nó giải thích vì sao quan trọng. \
Nó nêu hệ quả và ai hưởng lợi. Nó chỉ ra điểm cần theo dõi tiếp.
CHỦ ĐỀ: phần cứng AI, suy luận
LIÊN QUAN: 2
CƠ HỘI: Sản phẩm tăng tốc suy luận cho đội nhỏ.

### 2
LOẠI: thông tin
TÓM TẮT: Tin hai bằng tiếng Việt về mô hình mã nguồn mở.
PHÂN TÍCH: Phân tích sâu cho tin hai với bối cảnh và hệ quả rõ ràng cho cộng đồng. \
Có nhiều câu để note không bị quá ngắn.
CHỦ ĐỀ: mã nguồn mở, LLM
LIÊN QUAN: 1
CƠ HỘI: —
"""


def test_radar_notes_attaches_llm_analysis(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: _LLM_BLOCKS)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["mode"] == "llm" and res["notes"] == 2
    notes = {
        p.name: p.read_text(encoding="utf-8")
        for p in (tmp_path / "_Wiki").glob("Radar — *.md")
    }
    blob = "".join(notes.values())
    assert "## Phân tích" in blob and "phân tích sâu" in blob       # phân tích SÂU vào note
    assert "## 💡 Cơ hội kinh doanh" in blob                        # tin 'cơ hội' có ý tưởng
    # tin 'thông tin' KHÔNG bị ép ý tưởng kinh doanh
    info_note = next(v for k, v in notes.items() if "Open-source" in k)
    assert "Cơ hội kinh doanh" not in info_note
    assert "## Liên quan" in blob                                   # wikilink GIỮA các tin


def test_radar_notes_cross_link_between_items(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: _LLM_BLOCKS)
    radar.synthesize_notes(tmp_path, limit=10, link=False)
    notes = {
        p.name: p.read_text(encoding="utf-8")
        for p in (tmp_path / "_Wiki").glob("Radar — *.md")
    }
    # tin 1 (LIÊN QUAN: 2) phải có [[<stem tin 2>]]
    n1 = next(v for k, v in notes.items() if "AI_chip" in k)
    assert "[[Radar — " in n1 and "Open-source" in n1


def test_radar_theme_hub_and_trending_built(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: _LLM_BLOCKS)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["hubs"] >= 1
    assert list((tmp_path / "_Wiki").glob("Chủ đề — *.md"))         # hub chủ đề
    assert (tmp_path / "_Wiki" / "Bảng tin nổi cộm.md").exists()    # bảng nổi cộm


def test_radar_parse_note_analyses_structured():
    parsed = radar._parse_note_analyses(_LLM_BLOCKS)
    assert parsed[1]["kind"] == "cơ hội" and parsed[1]["idea"]
    assert parsed[1]["topics"] == ["phần cứng AI", "suy luận"]
    assert parsed[1]["related"] == [2]
    assert "phân tích sâu" in parsed[1]["analysis"]
    assert parsed[2]["kind"] == "thông tin" and parsed[2]["idea"] == ""   # '—' → không ý tưởng


def test_radar_crawl_filters_stale_by_days(tmp_path: Path, monkeypatch):
    import datetime as _dt
    from email.utils import format_datetime
    now = _dt.datetime.now(_dt.UTC)
    fresh = format_datetime(now - _dt.timedelta(days=1))           # đăng hôm qua → giữ
    old = format_datetime(now - _dt.timedelta(days=400))           # >1 năm → lọc
    rss = (
        '<?xml version="1.0"?><rss version="2.0"><channel>'
        f"<item><title>Tin moi</title><link>https://ex.com/new</link>"
        f"<description>x</description><pubDate>{fresh}</pubDate></item>"
        f"<item><title>Tin cu</title><link>https://ex.com/old</link>"
        f"<description>y</description><pubDate>{old}</pubDate></item>"
        "</channel></rss>"
    )
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: rss)
    rep = radar.crawl(tmp_path, feeds=["http://feed"], days=7)
    assert rep.new_items == 1 and rep.stale == 1                    # tin cũ bị lọc
    files = list((tmp_path / "00_Inbox").glob("*_radar_*.md"))
    assert len(files) == 1 and "new" in files[0].read_text(encoding="utf-8")


def test_radar_records_sorted_by_published(tmp_path: Path, monkeypatch):
    rss = """<?xml version="1.0"?><rss version="2.0"><channel>
<item><title>Cũ</title><link>https://ex.com/a</link><description>a</description>
<pubDate>Tue, 19 May 2026 10:00:00 GMT</pubDate></item>
<item><title>Mới</title><link>https://ex.com/b</link><description>b</description>
<pubDate>Sun, 21 Jun 2026 10:00:00 GMT</pubDate></item>
</channel></rss>"""
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: rss)
    radar.crawl(tmp_path, feeds=["http://feed"])                    # không lọc ngày
    recs = radar._recent_radar_records(tmp_path, 5)
    assert recs[0]["title"] == "Mới" and recs[-1]["title"] == "Cũ"  # mới nhất lên đầu
