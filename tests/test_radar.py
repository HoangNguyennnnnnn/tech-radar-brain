"""Test Tech-Radar: crawl RSS (mock fetch) + dedup (không cần LLM/mạng)."""

from __future__ import annotations

from pathlib import Path

import pytest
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


def test_crawl_dedup_works_without_ledger(tmp_path: Path, monkeypatch):
    # .radar_seen.json KHÔNG version (gitignore) → CI checkout mới không có ledger. Dedup vẫn
    # phải đúng nhờ `source:` của tin đã lưu trong 00_Inbox (trước đây CI phải `git add -f`
    # ledger → pull về máy khác luôn conflict).
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    radar._seen_path(tmp_path).unlink()                           # máy/CI mới: mất ledger
    rep2 = radar.crawl(tmp_path, feeds=["http://feed"])
    assert rep2.new_items == 0 and rep2.skipped == 2
    assert sorted(radar._inbox_sources(tmp_path)) == ["https://ex.com/a", "https://ex.com/b"]


def test_seen_ledger_prunes_by_recency_not_alphabet(tmp_path: Path):
    # BUG cũ: sorted(seen)[-5000:] giữ 5000 alphabet-CAO, không phải 5000 gần nhất → link mới
    # alphabet-thấp ('a...') bị prune oan → re-crawl thành note trùng. Fix: giữ theo thứ tự chèn.
    seen: dict[str, None] = {}
    for i in range(4999):
        seen[f"z-old-{i}"] = None            # CŨ, alphabet cao — chèn trước
    for i in range(200):
        seen[f"a-new-{i}"] = None            # MỚI, alphabet thấp — chèn sau (gần đây)
    radar._save_seen(tmp_path, seen)
    kept = radar._load_seen(tmp_path)
    assert len(kept) == 5000
    assert all(f"a-new-{i}" in kept for i in range(200))   # link mới GIỮ (recency), 0 prune oan


def test_radar_feed_failure_isolated(tmp_path: Path, monkeypatch):
    def boom(url, timeout=15):
        if "bad" in url:
            raise OSError("down")
        return _SAMPLE_RSS

    monkeypatch.setattr(capture, "_fetch_url", boom)
    rep = radar.crawl(tmp_path, feeds=["http://bad", "http://good"])
    assert rep.failed_feeds == 1 and rep.new_items == 2        # 1 feed lỗi không chặn feed kia


class _FakeHeaders:
    def get_content_charset(self):
        return "utf-8"


class _FakeResp:
    headers = _FakeHeaders()

    def read(self):
        return b"OK CONTENT"

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_fetch_url_retries_transient_then_succeeds(monkeypatch):
    cap = capture
    n = {"calls": 0}

    def flaky(req, timeout=15):
        n["calls"] += 1
        if n["calls"] < 3:
            raise cap.URLError("tạm sập")           # lỗi tạm → retry
        return _FakeResp()

    monkeypatch.setattr(cap, "urlopen", flaky)
    monkeypatch.setattr(cap.time, "sleep", lambda *_: None)   # khỏi backoff thật
    assert cap._fetch_url("https://ex.com", retries=2) == "OK CONTENT"
    assert n["calls"] == 3                          # thử lại 2 lần rồi mới được


def test_fetch_url_no_retry_on_403(monkeypatch):
    cap = capture
    n = {"calls": 0}

    def forbidden(req, timeout=15):
        n["calls"] += 1
        raise cap.HTTPError("https://ex.com", 403, "Forbidden", {}, None)

    monkeypatch.setattr(cap, "urlopen", forbidden)
    monkeypatch.setattr(cap.time, "sleep", lambda *_: None)
    with pytest.raises(cap.HTTPError):
        cap._fetch_url("https://ex.com", retries=3)
    assert n["calls"] == 1                          # lỗi vĩnh viễn → KHÔNG thử lại


def test_radar_crawl_concurrent_multifeed(tmp_path: Path, monkeypatch):
    rss_a = ('<?xml version="1.0"?><rss version="2.0"><channel><item><title>AI model A</title>'
             "<link>https://a.com/1</link><description>x</description></item></channel></rss>")
    rss_b = ('<?xml version="1.0"?><rss version="2.0"><channel><item><title>GPU chip B</title>'
             "<link>https://b.com/1</link><description>x</description></item></channel></rss>")
    monkeypatch.setattr(capture, "_fetch_url", lambda u, timeout=15: rss_a if "a" in u else rss_b)
    rep = radar.crawl(tmp_path, feeds=["http://feeda", "http://feedb"], concurrency=5)
    assert rep.new_items == 2                        # cả 2 feed (tải song song) đều vào


def test_radar_term_trends_counts_title_terms(tmp_path: Path, monkeypatch):
    rss = ('<?xml version="1.0"?><rss version="2.0"><channel>'
           "<item><title>Large Language Model breakthrough in reasoning</title>"
           "<link>https://ex.com/1</link><description>x</description></item>"
           "<item><title>New Language Model beats GPT benchmark</title>"
           "<link>https://ex.com/2</link><description>y</description></item></channel></rss>")
    monkeypatch.setattr(capture, "_fetch_url", lambda u, timeout=15: rss)
    radar.crawl(tmp_path, feeds=["http://feed"])               # cả 2 tin đều AI/IT
    terms = {t.lower(): c for t, c in radar.term_trends(tmp_path, days=0)}
    assert terms.get("language model", 0) >= 2                 # cụm 2-từ lặp lại được đếm
    assert "the" not in terms and "new" not in terms          # stopword bị loại


def test_radar_is_relevant_ai_it_only():
    assert radar._is_relevant("New LLM beats GPT on benchmark")     # AI
    assert radar._is_relevant("Critical Linux kernel vulnerability") # IT/bảo mật
    assert radar._is_relevant("NVIDIA unveils next-gen GPU")         # phần cứng
    assert not radar._is_relevant("Scientists hunt for dark matter") # vật lý → bỏ
    assert not radar._is_relevant("Germany trains cancelled today")  # 'trains' KHÔNG dính 'ai'
    assert not radar._is_relevant("How to invest when markets move") # tài chính → bỏ


def test_radar_crawl_filters_off_topic(tmp_path: Path, monkeypatch):
    rss = ('<?xml version="1.0"?><rss version="2.0"><channel>'
           "<item><title>New AI model released</title><link>https://ex.com/ai</link>"
           "<description>x</description></item>"
           "<item><title>Dark matter detector breakthrough</title><link>https://ex.com/sci</link>"
           "<description>physics</description></item></channel></rss>")
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: rss)
    rep = radar.crawl(tmp_path, feeds=["http://feed"])              # mặc định lọc AI/IT
    assert rep.new_items == 1 and rep.off_topic == 1               # chỉ giữ tin AI, bỏ vật lý
    f = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md")))
    assert "AI model" in f.read_text(encoding="utf-8")


def test_radar_load_feeds_default_and_file(tmp_path: Path):
    assert radar.load_feeds(None) == radar.DEFAULT_FEEDS
    f = tmp_path / "feeds.txt"
    f.write_text("# comment\nhttps://a.com/rss\n\nhttps://b.com/rss\n", encoding="utf-8")
    assert radar.load_feeds(f) == ["https://a.com/rss", "https://b.com/rss"]


_RSS_DATED = """<?xml version="1.0"?><rss version="2.0"><channel>
<item><title>Dated AI news</title><link>https://ex.com/d</link>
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
    res = radar.synthesize_notes(tmp_path, limit=10, analyze=False, link=False)  # --no-analyze
    assert res["mode"] == "raw" and res["notes"] == 2
    notes = list((tmp_path / "_Wiki").glob("Radar — *.md"))
    assert len(notes) == 2                                     # note thô, mỗi tin 1 file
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


def test_radar_enrich_inbox_fills_thin(tmp_path: Path, monkeypatch):
    thin_rss = ('<?xml version="1.0"?><rss version="2.0"><channel><item><title>Thin</title>'
                "<link>https://ex.com/a</link><description></description></item></channel></rss>")

    def fake(url, timeout=15):
        if "ex.com/a" in url:
            return "<html><body><p>" + "Nội dung đầy đủ của bài báo. " * 20 + "</p></body></html>"
        return thin_rss

    monkeypatch.setattr(capture, "_fetch_url", fake)
    radar.crawl(tmp_path, feeds=["http://feed"], topic_filter=False)  # KHÔNG enrich → note rỗng
    res = radar.enrich_inbox(tmp_path, min_len=100, sleep_sec=0)
    assert res["enriched"] == 1                                # đã bù nội dung
    f = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md")))
    assert "Nội dung đầy đủ" in f.read_text(encoding="utf-8")


def test_radar_crawl_enrich_fetches_article(tmp_path: Path, monkeypatch):
    rss = ('<?xml version="1.0"?><rss version="2.0"><channel><item><title>Thin</title>'
           "<link>https://ex.com/a</link><description></description></item></channel></rss>")

    def fake_fetch(url, timeout=15):
        if "ex.com/a" in url:
            return "<html><body><p>Full article content fetched from page.</p></body></html>"
        return rss

    monkeypatch.setattr(capture, "_fetch_url", fake_fetch)
    radar.crawl(tmp_path, feeds=["http://feed"], enrich=True, enrich_min=50, topic_filter=False)
    f = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md")))
    assert "Full article content" in f.read_text(encoding="utf-8")  # đã fetch bài báo bù nội dung


def _teaser_rss(link: str) -> str:
    teaser = "Tuning each open model for inference can take weeks of manual work " * 5 + "…"
    return (f'<?xml version="1.0"?><rss version="2.0"><channel><item><title>Teaser AI</title>'
            f"<link>{link}</link><description>{teaser}</description></item></channel></rss>")


def test_radar_crawl_enrich_fetches_teaser_and_keeps_long_article(tmp_path: Path, monkeypatch):
    article = "<html><body><p>" + "Full NIM tuning sentence. " * 1000 + "END</p></body></html>"

    def fake(url, timeout=15):
        return article if "ex.com/nim" in url else _teaser_rss("https://ex.com/nim")

    monkeypatch.setattr(capture, "_fetch_url", fake)
    radar.crawl(tmp_path, feeds=["http://feed"], enrich=True)        # teaser > enrich_min vẫn fetch
    text = next(iter((tmp_path / "00_Inbox").glob("*_radar_*.md"))).read_text(encoding="utf-8")
    assert "END" in text                                    # bài > 15.000 ký tự không bị cắt


def test_radar_crawl_teaser_rule_skips_arxiv(tmp_path: Path, monkeypatch):
    calls: list[str] = []

    def fake(url, timeout=15):
        calls.append(url)
        return _teaser_rss("https://arxiv.org/abs/2612.00001")

    monkeypatch.setattr(capture, "_fetch_url", fake)
    radar.crawl(tmp_path, feeds=["http://feed"], enrich=True)
    assert calls == ["http://feed"]                                 # không fetch trang abs arXiv


def test_radar_enrich_inbox_refetches_legacy_capped(tmp_path: Path, monkeypatch):
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    cut = ("Long article sentence that was cut by the old cap. " * 400)[:15_000]
    (inbox / "2026-12-06_radar_Long.md").write_text(
        f"---\nsource: https://ex.com/long\n---\n# Long\n\n> Nguồn: https://ex.com/long\n\n{cut}\n",
        encoding="utf-8")
    full = "<html><body><p>" + "Long article sentence. " * 1200 + "THE END</p></body></html>"
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: full)
    res = radar.enrich_inbox(tmp_path, sleep_sec=0)
    assert res["enriched"] == 1
    assert "THE END" in (inbox / "2026-12-06_radar_Long.md").read_text(encoding="utf-8")


_LLM_CLUSTERS = """### Phần cứng AI tăng tốc
BÀI: 1
LOẠI: nghiên cứu
ĐIỂM CHÍNH:
- Điểm chính một về phần cứng AI và suy luận.
- Điểm chính hai mạch lạc, đầy đủ.
CHI TIẾT:
Bản tổng hợp đầy đủ nhiều câu về bối cảnh, diễn biến và chip suy luận thế hệ mới cho hạ tầng AI.

### Mô hình mã nguồn mở
BÀI: 2
LOẠI: thông tin
ĐIỂM CHÍNH:
- Mô hình mã nguồn mở vượt benchmark.
CHI TIẾT: —
"""


def test_radar_notes_cluster_into_topic_notes(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: _LLM_CLUSTERS)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["mode"] == "llm" and res["notes"] == 2          # 2 chủ đề (AI tự gom), không 1:1
    notes = {
        p.name: p.read_text(encoding="utf-8")
        for p in (tmp_path / "_Wiki").glob("Radar — *.md")
    }
    blob = "".join(notes.values())
    assert "## Điểm chính" in blob and "## Tổng hợp đầy đủ" in blob   # 2 lớp: tóm tắt + chi tiết
    assert "## Nguồn" in blob and "[[" in blob and "_radar_" in blob   # truy nguồn [[raw]]
    assert "chiến lược kinh doanh" not in blob                 # CHỈ thông tin, KHÔNG ý tưởng KD
    # chủ đề có CHI TIẾT → note tóm tắt link sang note '(chi tiết)' riêng
    assert any("(chi tiết)" in k for k in notes)
    summ = next(v for k, v in notes.items() if "Phần cứng" in k and "(chi tiết)" not in k)
    assert "## Chi tiết" in summ and "(chi tiết)" in summ      # tóm tắt trỏ sang bản đầy đủ
    info = next(v for k, v in notes.items() if "mã nguồn mở" in k)
    assert "## Tổng hợp đầy đủ" not in info        # CHI TIẾT '—' → không có note chi tiết


def test_radar_notes_llm_fail_keeps_existing(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])

    def boom(*a, **k):
        raise RuntimeError("503 ServiceUnavailable")

    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", boom)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)   # analyze mặc định, LLM lỗi
    assert "error" in res and res["notes"] == 0                    # KHÔNG clobber bằng note thô
    assert not list((tmp_path / "_Wiki").glob("Radar — *.md"))     # giữ nguyên (không tạo note rác)


_RSS_NEW_CHIP = """<?xml version="1.0"?>
<rss version="2.0"><channel>
<item><title>AI chip maker ships inference card</title><link>https://ex.com/c</link>
<description>New AI inference hardware card ships.</description>
<pubDate>Mon, 22 Jun 2026 10:00:00 GMT</pubDate></item>
</channel></rss>"""

_ONE_CLUSTER = """### Phần cứng AI tăng tốc
BÀI: 1
LOẠI: thông tin
ĐIỂM CHÍNH:
- Card suy luận mới được giao.
CHI TIẾT: —
"""


def test_radar_topic_note_updates_on_rerun(tmp_path: Path, monkeypatch):
    """Chạy lại KHÔNG gom lại tin đã tổng hợp (gốc của chủ đề trùng mỗi đêm); chỉ tin MỚI cùng chủ
    đề mới cập nhật note cũ — nguồn gộp dedup, không nhân đôi."""
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    prompts: list[str] = []

    def fake(prompt, *a, **k):
        prompts.append(prompt)
        return _LLM_CLUSTERS if len(prompts) == 1 else _ONE_CLUSTER

    monkeypatch.setattr(llm, "complete", fake)
    radar.synthesize_notes(tmp_path, limit=10, link=False)
    res2 = radar.synthesize_notes(tmp_path, limit=10, link=False)   # chạy lại, không tin mới
    assert res2["mode"] == "idle" and len(prompts) == 1           # KHÔNG gọi LLM, KHÔNG gom lặp
    _mock_fetch(monkeypatch, _RSS_NEW_CHIP)
    radar.crawl(tmp_path, feeds=["http://feed"])                  # 1 tin mới cùng chủ đề
    res3 = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert "ships inference card" in prompts[-1]
    assert "raises 100M" not in prompts[-1]                       # tin cũ KHÔNG bị gửi lại
    assert res3["updated"] >= 1                                   # chủ đề cũ được CẬP NHẬT
    note = (tmp_path / "_Wiki" / "Radar — Phần cứng AI tăng tốc.md").read_text(encoding="utf-8")
    assert note.count("- [[") == 2                     # 1 nguồn cũ + 1 mới, không nhân đôi


def test_radar_trending_built(tmp_path: Path, monkeypatch):
    _mock_fetch(monkeypatch)
    radar.crawl(tmp_path, feeds=["http://feed"])
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: _LLM_CLUSTERS)
    radar.synthesize_notes(tmp_path, limit=10, link=False)
    trending = tmp_path / "_Wiki" / "Bảng tin nổi cộm.md"
    assert trending.exists()
    assert "nổi cộm" in trending.read_text(encoding="utf-8")


def test_radar_parse_clusters_structured():
    clusters = radar._parse_clusters(_LLM_CLUSTERS, 2)
    assert len(clusters) == 2
    assert clusters[0]["title"].startswith("Phần cứng")
    assert clusters[0]["articles"] == [1] and clusters[0]["kind"] == "nghiên cứu"
    assert "\n- " in clusters[0]["points"]                     # GIỮ gạch đầu dòng (mạch lạc)
    assert clusters[0]["detail"]                               # có bản chi tiết đầy đủ
    assert clusters[1]["kind"] == "thông tin"
    assert clusters[1]["detail"] == ""                         # '—' → rỗng (không có note chi tiết)


def test_radar_decay_archives_and_forgets_cold(tmp_path: Path):
    import datetime as _dt
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    today = _dt.date.today()
    (wdir / "Radar — Nóng.md").write_text(
        "---\ntype: note\ntags: [type/radar, radar-kind/xu-hướng]\n"
        f"updated: {today.isoformat()}\nsource_count: 4\nstatus: draft\n---\n# Nóng\n",
        encoding="utf-8",
    )
    old = (today - _dt.timedelta(days=100)).isoformat()
    (wdir / "Radar — Nguội.md").write_text(
        "---\ntype: note\ntags: [type/radar, radar-kind/thông-tin]\n"
        f"updated: {old}\nsource_count: 9\nstatus: draft\n---\n# Nguội\n",
        encoding="utf-8",
    )
    assert radar._archive_cold_topics(tmp_path, today.isoformat(), archive_days=60) == 1
    assert "archived" in (wdir / "Radar — Nguội.md").read_text(encoding="utf-8")
    radar._build_trending_topics(tmp_path, today.isoformat(), decay_days=21)
    board = (wdir / "Bảng tin nổi cộm.md").read_text(encoding="utf-8")
    assert "Nóng" in board and "Nguội" not in board            # nguội bị quên dù nhiều nguồn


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
    rep = radar.crawl(tmp_path, feeds=["http://feed"], days=7, topic_filter=False)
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
    radar.crawl(tmp_path, feeds=["http://feed"], topic_filter=False)   # không lọc ngày/chủ đề
    recs = radar._recent_radar_records(tmp_path, 5)
    assert recs[0]["title"] == "Mới" and recs[-1]["title"] == "Cũ"  # mới nhất lên đầu


def test_relink_inline_maps_num_and_arxiv_with_batch():
    """Sinh mới: [[Tin N]] → file theo số digest; [[arXiv:ID]] → file chứa ID; ngoài phạm vi bỏ."""
    batch = [
        {"file": "2026-06-24_radar_ABACUS", "title": "ABACUS unified model",
         "summary": "arXiv:2606.23835v1 ...", "source": "http://a"},
        {"file": "2026-06-24_radar_DriveStack", "title": "DriveStack-VLA",
         "summary": "no id here", "source": "http://b"},
    ]
    txt = "Bài A [[Tin 1]] và [[Bài 2]]; xem [[arXiv:2606.23835v1]]; lạc [[Tin 9]]."
    out = radar._relink_inline_sources(txt, batch=batch)
    assert "[[2026-06-24_radar_ABACUS|nguồn]]" in out          # Tin 1 → file 1
    assert "[[2026-06-24_radar_DriveStack|nguồn]]" in out      # Bài 2 → file 2
    assert "[[2026-06-24_radar_ABACUS|arXiv:2606.23835]]" in out  # arXiv khớp summary file 1
    assert "[[Tin 9]]" not in out and "nguồn" in out           # ngoài phạm vi → bỏ link
    assert "[[" in out and "[[Tin" not in out                  # không còn ref bịa


def test_relink_backfill_drops_unmapped_num_keeps_arxiv():
    """Backfill (batch=None): số mất ngữ cảnh → bỏ link; arXiv vẫn map qua pool toàn kho."""
    pool = [{"file": "2026-07-03_radar_Foo", "title": "Foo", "summary": "id arXiv:2607.00001",
             "source": ""}]
    txt = "Ref [[Tin 5]] và [[arXiv:2607.00001]] và [[arXiv:9999.99999]]."
    out = radar._relink_inline_sources(txt, batch=None, arxiv_pool=pool)
    assert "[[Tin 5]]" not in out                              # số → bỏ link
    assert "[[2026-07-03_radar_Foo|arXiv:2607.00001]]" in out  # arXiv map được
    assert "arXiv:9999.99999" in out and "[[arXiv:9999" not in out  # không map → chữ thường


def test_relink_pages_backfill_counts_and_writes(tmp_path: Path):
    """relink_pages quét trang radar, sửa link bịa, đếm đúng; apply=False không ghi."""
    from secondbrain import wiki

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "2026-07-03_radar_Foo.md").write_text(
        '---\ntype: note\nsource: http://x\npublished: "2026-07-03"\n---\n'
        "# Foo\n\narXiv:2607.00001\n",
        encoding="utf-8")
    wd = wiki.wiki_dir(tmp_path)
    wd.mkdir(parents=True, exist_ok=True)
    page = wd / "Radar — Test (chi tiết).md"
    page.write_text("---\ntype: note\n---\n# Test\n\nÝ A [[Tin 3]], ID [[arXiv:2607.00001]].\n",
                    encoding="utf-8")
    dry = radar.relink_pages(tmp_path, apply=False)
    assert dry["pages"] == 1 and dry["links"] == 2 and dry["applied"] is False
    assert "[[Tin 3]]" in page.read_text(encoding="utf-8")     # DRY-RUN: chưa ghi
    radar.relink_pages(tmp_path, apply=True)
    body = page.read_text(encoding="utf-8")
    assert "[[Tin 3]]" not in body                             # đã bỏ link số
    assert "[[2026-07-03_radar_Foo|arXiv:2607.00001]]" in body  # arXiv map raw


def _fake_vec(text: str) -> list[float]:
    """Vector 3D giả (0 gọi model) cho test khớp/gộp chủ đề — theo từ khoá."""
    t = text.lower()
    if "y tế" in t or "health" in t:
        return [1.0, 0.0, 0.0]
    if "chip" in t or "bán dẫn" in t:
        return [0.0, 1.0, 0.0]
    return [0.0, 0.0, 1.0]


def test_match_existing_topic_reuses_title(monkeypatch):
    # Chủ đề tái xuất (đổi chữ tiêu đề) phải KHỚP về note cũ → không tạo trùng.
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts: [_fake_vec(t) for t in ts])
    index = [("AI trong Y tế", _fake_vec("y tế")), ("Chip bán dẫn", _fake_vec("chip"))]
    assert radar._match_existing_topic("Ứng dụng AI Y tế", "bệnh viện", index) == "AI trong Y tế"
    assert radar._match_existing_topic("Trí tuệ bầy đàn", "swarm", index) is None   # khác → tạo mới


def test_match_existing_topic_registers_topics_created_in_same_run(monkeypatch):
    # Gốc 160 cặp trùng radar: chủ đề MỚI tạo trong lượt chạy không vào index → lô sau đặt tên
    # hơi khác là tạo trang thứ hai. register=True: chủ đề mới vào index ngay khi tạo.
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts: [_fake_vec(t) for t in ts])
    index: list = []
    assert radar._match_existing_topic("Hệ sinh thái AI Agent", "y tế", index,
                                       register=True) is None                # mới → đăng ký
    assert radar._match_existing_topic("Hệ sinh thái Agent AI", "y tế", index,
                                       register=True) == "Hệ sinh thái AI Agent"
    assert radar._match_existing_topic("X", "y tế", []) is None     # không register: như cũ


def test_integrate_detail_zero_loss_on_llm_error(monkeypatch):
    # LLM lỗi khi tích hợp → UNION giữ nguyên cũ + nối mới, KHÔNG mất thông tin.
    import secondbrain.llm as llm

    def boom(*a, **k):
        raise RuntimeError("503")

    monkeypatch.setattr(llm, "complete", boom)
    out = radar._integrate_detail("- Fact cũ A\n- Fact cũ B", "- Fact mới C", "2026-07-02")
    assert "Fact cũ A" in out and "Fact cũ B" in out and "Fact mới C" in out


def test_integrate_detail_union_when_llm_drops(monkeypatch):
    # LLM rút ngắn bất thường (dấu hiệu rơi fact) → guard chuyển sang UNION giữ cũ.
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "- ngắn cụt")
    old = "- Fact A dài dòng\n- Fact B dài dòng\n- Fact C dài dòng\n- Fact D dài dòng"
    out = radar._integrate_detail(old, "- Fact mới E", "2026-07-02")
    assert "Fact A" in out and "Fact D" in out and "Fact mới E" in out


def test_integrate_detail_keeps_good_llm_merge(monkeypatch):
    # LLM gộp tử tế (đủ dài, giữ cũ + thêm mới) → dùng bản gộp.
    import secondbrain.llm as llm
    # (không chứa số lạ: cổng số liệu sẽ — đúng — từ chối bản gộp có số không có ở cũ ∪ mới)
    good = "- Fact A\n- Fact B\n- Fact mới C — bản gộp đủ dài vượt guard độ dài của bản cũ"
    monkeypatch.setattr(llm, "complete", lambda *a, **k: good)
    assert radar._integrate_detail("- Fact A\n- Fact B", "- Fact mới C", "2026-07-02") == good


def test_roll_detail_archive_splits_large_zero_loss(tmp_path: Path):
    """Detail vượt ngưỡng → phần CŨ dồn sang '… — lưu trữ (chi tiết)', bản chính gọn; 0 mất chữ."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    detail_stem = "Radar — Chủ đề nóng (chi tiết)"
    body = "\n\n".join(f"- Fact số {i} nội dung đủ dài để chiếm chỗ." for i in range(700))
    assert len(body) > radar._DETAIL_MAX_CHARS
    kept, arch_stem = radar._roll_detail_archive(wdir, detail_stem, body, "2026-07-23")
    assert arch_stem == "Radar — Chủ đề nóng — lưu trữ (chi tiết)"
    assert len(kept) < len(body)                              # bản chính đã gọn lại
    arch = (wdir / f"{arch_stem}.md").read_text(encoding="utf-8")
    assert "status: archived" in arch                         # rời retrieval như mọi archived
    joined = kept + "\n" + arch                               # ZERO-LOSS: fact còn ở (chính ∪ kho)
    for i in range(600):
        assert f"Fact số {i} " in joined


def test_roll_detail_archive_noop_when_small(tmp_path: Path):
    """Dưới ngưỡng + chưa có kho → trả nguyên body, KHÔNG tạo trang lưu trữ."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    body = "- một dòng ngắn\n\n- dòng nữa"
    kept, arch_stem = radar._roll_detail_archive(wdir, "Radar — X (chi tiết)", body, "2026-07-23")
    assert kept == body and arch_stem is None
    assert not list(wdir.glob("*lưu trữ*"))


def test_roll_detail_archive_keeps_intact_without_boundary(tmp_path: Path):
    """Trên ngưỡng nhưng 1 khối liền (0 ranh giới đoạn) → giữ nguyên, KHÔNG cắt giữa câu."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    body = "x" * (radar._DETAIL_MAX_CHARS + 500)
    kept, arch_stem = radar._roll_detail_archive(wdir, "Radar — Z (chi tiết)", body, "2026-07-23")
    assert kept == body and arch_stem is None


def test_roll_detail_archive_accumulates_across_rolls(tmp_path: Path):
    """Dồn lần 2 → NỐI vào kho cũ (không đè) → giữ cả nội dung dồn lần 1."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    detail_stem = "Radar — Y (chi tiết)"
    body1 = "\n\n".join(f"- lần một fact {i} dài dài dài dài dài dài." for i in range(600))
    radar._roll_detail_archive(wdir, detail_stem, body1, "2026-07-20")
    body2 = "\n\n".join(f"- lần hai fact {i} dài dài dài dài dài dài." for i in range(600))
    radar._roll_detail_archive(wdir, detail_stem, body2, "2026-07-23")
    arch = (wdir / "Radar — Y — lưu trữ (chi tiết).md").read_text(encoding="utf-8")
    assert "lần một fact 0 " in arch and "lần hai fact 0 " in arch   # cả 2 đợt dồn còn nguyên


def test_topic_dupes_finds_near_duplicates(tmp_path: Path, monkeypatch):
    # 2 note gần trùng nghĩa → 1 cặp đề xuất gộp; note nhiều nguồn hơn được GIỮ.
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)

    def _note(name: str, sc: int) -> None:
        (wdir / f"{name}.md").write_text(
            f"---\ntype: note\nstatus: draft\nsource_count: {sc}\nupdated: 2026-07-01\n---\n"
            f"# {name}\n\nnội dung\n", encoding="utf-8",
        )

    _note("Radar — AI trong Y tế A", 5)
    _note("Radar — AI trong Y tế B", 2)
    _note("Radar — Chip bán dẫn", 3)
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts: [_fake_vec(t) for t in ts])
    dupes = radar.topic_dupes(tmp_path, threshold=0.85)
    assert len(dupes) == 1
    assert dupes[0]["keep"] == "Radar — AI trong Y tế A"   # 5 nguồn > 2 → giữ
    assert dupes[0]["drop"] == "Radar — AI trong Y tế B"


_LLM_CLUSTERS_KW = """### Kỷ nguyên AI Agent
BÀI: 1
LOẠI: xu hướng
TỪ KHOÁ: AI Agent, Prime Intellect, Claude Code, x
ĐIỂM CHÍNH:
- Prime Intellect gọi vốn cho hạ tầng AI Agent.
CHI TIẾT: —
"""


def test_parse_clusters_extracts_keywords():
    """TỪ KHOÁ → cluster['keywords'] (tách phẩy, bỏ quá ngắn, dedup) — nền alias wiki-link."""
    c = radar._parse_clusters(_LLM_CLUSTERS_KW, 1)[0]
    assert c["keywords"] == ["AI Agent", "Prime Intellect", "Claude Code"]   # 'x' quá ngắn → bỏ


def test_parse_clusters_strips_prompt_placeholder_brackets():
    """LLM chép nguyên mẫu '### <Tên chủ đề>' → tên trang '<…>' (đã gặp ở radar-vault 2026-09)."""
    text = _LLM_CLUSTERS_KW.replace("### ", "### **<", 1).replace("\n", ">**\n", 1)
    assert radar._parse_clusters(text, 1)[0]["title"] == \
        radar._parse_clusters(_LLM_CLUSTERS_KW, 1)[0]["title"]


def test_parse_clusters_accepts_khoa_spelling_variant():
    """LLM hay tự đổi 'TỪ KHOÁ' → 'TỪ KHÓA' (chính tả khác) — parser phải nhận cả hai."""
    text = _LLM_CLUSTERS_KW.replace("TỪ KHOÁ:", "TỪ KHÓA:")
    c = radar._parse_clusters(text, 1)[0]
    assert c["keywords"] == ["AI Agent", "Prime Intellect", "Claude Code"]


def test_summary_note_writes_and_merges_aliases(tmp_path: Path):
    """keywords → frontmatter aliases; update sau GỘP alias cũ (note bị rewrite mỗi lần)."""
    import frontmatter
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    c1 = {"title": "Chủ đề X", "kind": "thông tin", "points": "- a", "keywords": ["OpenAI"]}
    radar._upsert_summary_note(wdir, "Radar — Chủ đề X", None, c1, [], "2026-07-18")
    c2 = {**c1, "keywords": ["GPT-5"]}
    radar._upsert_summary_note(wdir, "Radar — Chủ đề X", None, c2, [], "2026-07-19")
    post = frontmatter.load(wdir / "Radar — Chủ đề X.md")
    assert post["aliases"] == ["OpenAI", "GPT-5"]              # union, không mất alias cũ


def _mk_topic(
    wdir: Path, title: str, points: str, detail: str, srcs: list[dict], kind: str = "thông tin",
) -> str:
    """Dựng 1 chủ đề radar THẬT (tóm tắt + chi tiết) qua chính writer sản xuất."""
    stem = f"Radar — {title}"
    detail_stem = f"{stem} (chi tiết)"
    c = {"title": title, "kind": kind, "points": points, "detail": detail}
    radar._upsert_summary_note(wdir, stem, detail_stem, c, srcs, "2026-07-10")
    radar._write_detail_note(wdir, detail_stem, stem, c, srcs, "2026-07-10")
    return stem


def _src(slug: str, title: str) -> dict:
    return {"file": slug, "title": title, "source": f"http://ex/{slug}", "published": "2026-07-01"}


def test_merge_topics_unions_zero_loss_and_redirects(tmp_path: Path):
    """GỘP chủ đề: union Điểm chính + nguồn + chi tiết (0 mất) + redirect [[link]] + xoá drop."""
    import frontmatter
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    keep = _mk_topic(
        wdir, "AI trong Y tế", "- điểm A\n- điểm chung", "Chi tiết A dài.",
        [_src("2026-07-01_radar_a", "Bài A"), _src("2026-07-01_radar_shared", "Bài chung")])
    drop_title = "Y tế ứng dụng AI"
    # Body chi tiết của DROP có [[link]] TỰ TRỎ chính nó — sau khi hút vào keep phải được
    # redirect sang keep, KHÔNG để trỏ trang đã xoá (từng gây 1 broken link thật).
    drop = _mk_topic(
        wdir, drop_title, "- điểm chung\n- điểm C",
        f"Chi tiết C dài, xem [[Radar — {drop_title}|ứng dụng]].",
        [_src("2026-07-01_radar_shared", "Bài chung"), _src("2026-07-01_radar_c", "Bài C")])
    # Trang trỏ tới DROP (cả bản tóm tắt lẫn chi tiết) + 1 topic DÀI HƠN để test biên (không nuốt).
    (wdir / "Radar — Tổng quan.md").write_text(
        "---\ntype: note\ntags: [type/radar, radar-summary]\nstatus: draft\nupdated: 2026-07-10\n"
        f"---\n# Tổng quan\n\n## Liên quan\n- [[{drop}]]\n- [[{drop} (chi tiết)|đọc]]\n"
        f"- [[{drop} mở rộng]]\n", encoding="utf-8")   # 'mở rộng' = topic khác, KHÔNG được đổi

    res = radar.merge_topics(tmp_path, keep, drop, apply=True)

    ktxt = (wdir / f"{keep}.md").read_text(encoding="utf-8")
    assert "- điểm A" in ktxt and "- điểm chung" in ktxt and "- điểm C" in ktxt   # union bullet
    assert ktxt.count("- điểm chung") == 1                                        # không nhân đôi
    assert "2026-07-01_radar_c" in ktxt and "2026-07-01_radar_a" in ktxt          # union nguồn
    assert frontmatter.load(wdir / f"{keep}.md")["source_count"] == 3             # a + shared + c
    kdet = (wdir / f"{keep} (chi tiết).md").read_text(encoding="utf-8")
    assert "Chi tiết A dài." in kdet and "Chi tiết C dài" in kdet                 # union chi tiết
    assert f"[[{drop}" not in kdet                    # link tự-trỏ trong body drop → redirect keep
    assert f"[[{keep}|ứng dụng]]" in kdet             # đã trỏ về keep (không broken)
    assert not (wdir / f"{drop}.md").exists()                                     # xoá bản trùng
    assert not (wdir / f"{drop} (chi tiết).md").exists()
    tq = (wdir / "Radar — Tổng quan.md").read_text(encoding="utf-8")
    assert f"[[{keep}]]" in tq and f"[[{keep} (chi tiết)|đọc]]" in tq             # redirect
    assert f"[[{drop}]]" not in tq
    assert f"[[{drop} mở rộng]]" in tq          # biên: tiêu đề DÀI hơn KHÔNG bị redirect nuốt
    assert res["sources_added"] == 1 and res["points_added"] == 1


def test_merge_topics_invariant_no_dangling_refs(tmp_path: Path):
    """CHỐNG TÁI PHÁT (cả LỚP lỗi): sau merge KHÔNG còn [[drop]] treo — kiểm bằng BẤT BIẾN
    (dangling_after==0) + lint().broken_links==[], KHÔNG string-match (test cũ string-match nên
    vault gãy vẫn xanh; chỉ lint trên dữ liệu thật mới lộ). Fail trên code redirect-trước-ghi."""
    from secondbrain import wiki
    wdir = tmp_path / "_Wiki"
    inbox = tmp_path / "00_Inbox"
    wdir.mkdir(parents=True)
    inbox.mkdir(parents=True)
    for slug in ("2026-07-01_radar_a", "2026-07-01_radar_b"):   # nguồn raw → cite không treo
        (inbox / f"{slug}.md").write_text(
            f"---\ntype: note\nstatus: draft\n---\n# {slug}\nnội dung\n", encoding="utf-8")
    keep = _mk_topic(wdir, "Alpha", "- a1", "Thân Alpha.", [_src("2026-07-01_radar_a", "A")])
    dt = "Beta"
    drop = _mk_topic(                            # self-link CẢ 2 lớp trong body (bẫy ordering-bug)
        wdir, dt, "- b1",
        f"Thân Beta, dẫn [[Radar — {dt}|x]] và [[Radar — {dt} (chi tiết)|y]].",
        [_src("2026-07-01_radar_b", "B")])
    (wdir / "Radar — Mục lục.md").write_text(    # trang ngoài trỏ drop (cả tóm tắt + chi tiết)
        "---\ntype: note\ntags: [type/radar]\nstatus: draft\nupdated: 2026-07-10\n---\n"
        f"# Mục lục\n\n## Liên quan\n- [[{drop}]]\n- [[{drop} (chi tiết)]]\n", encoding="utf-8")

    res = radar.merge_topics(tmp_path, keep, drop, apply=True)

    assert res["dangling_after"] == 0                      # tự-kiểm hậu điều kiện của merge
    assert radar._count_topic_refs(wdir, drop) == 0        # 0 tham chiếu [[drop]] còn sót
    assert wiki.lint(tmp_path).broken_links == []          # BẤT BIẾN THẬT: vault 0 link gãy


def test_merge_topics_dry_run_writes_nothing(tmp_path: Path):
    """DRY-RUN (mặc định): đếm blast radius nhưng KHÔNG ghi/xoá gì."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    keep = _mk_topic(wdir, "Chủ đề K", "- k1", "det K", [_src("2026-07-01_radar_k", "K")])
    drop = _mk_topic(wdir, "Chủ đề D", "- d1", "det D", [_src("2026-07-01_radar_d", "D")])
    res = radar.merge_topics(tmp_path, keep, drop, apply=False)
    assert res["applied"] is False
    assert res["sources_added"] == 1 and res["files_deleted"] == 2   # đếm đúng
    assert (wdir / f"{drop}.md").exists()                            # nhưng KHÔNG xoá
    assert "- d1" not in (wdir / f"{keep}.md").read_text(encoding="utf-8")   # KHÔNG ghi


def test_merge_topics_guards_bad_input(tmp_path: Path):
    """keep==drop hoặc trang không tồn tại → error, không sập."""
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    _mk_topic(wdir, "Chỉ mình", "- x", "d", [_src("2026-07-01_radar_x", "X")])
    assert "error" in radar.merge_topics(tmp_path, "Radar — Chỉ mình", "Radar — Chỉ mình")
    assert "error" in radar.merge_topics(tmp_path, "Radar — Chỉ mình", "Radar — Vắng mặt")


def test_title_aliases_brands_not_vietnamese_caps():
    """Tên riêng Latin được nhặt; từ Việt không dấu viết hoa ('Thay') KHÔNG bị vơ vào."""
    a = radar._title_aliases("Radar — OpenAI Thay đổi Chiến lược Sản phẩm Tiêu dùng")
    assert "OpenAI" in a and all("Thay" not in x for x in a)
    b = radar._title_aliases("Radar — Kỷ nguyên AI Agent & Ứng dụng di động tự trị")
    assert "Kỷ nguyên AI Agent" in b and "Ứng dụng di động tự trị" in b


def test_backfill_aliases_drops_generic_terms(tmp_path: Path):
    """Cụm tiếng Việt PHỔ THÔNG (df cao) bị loại; tên riêng Latin giữ — chống link rác."""
    import frontmatter
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)

    def _note(name: str, body: str, tags: str = "[type/radar, radar-summary]") -> None:
        (wdir / f"{name}.md").write_text(
            f"---\ntype: note\ntags: {tags}\nupdated: 2026-07-01\nstatus: draft\n---\n"
            f"# {name}\n\n{body}\n", encoding="utf-8",
        )

    # 'chi phí' xuất hiện ở MỌI body (generic); 'NVIDIA' chỉ 1 body (tên riêng, hiếm).
    _note("Radar — Chi phí, NVIDIA tăng tốc", "bàn về chi phí và NVIDIA.")
    for i in range(5):
        _note(f"Radar — Chủ đề {i}", f"nói về chi phí vận hành số {i}.",
              tags="[type/radar, radar-detail]")
    assert radar.backfill_aliases(tmp_path) == 1
    post = frontmatter.load(wdir / "Radar — Chi phí, NVIDIA tăng tốc.md")
    aliases = post["aliases"]
    assert "NVIDIA" in aliases                                 # tên riêng → giữ
    assert "Chi phí" not in aliases                            # df 6/6 body → từ vựng chung, loại


def _write_topic(wdir: Path, title: str, *, aliases=None, body: str = "") -> None:
    import frontmatter
    post = frontmatter.Post(body, aliases=aliases or [], tags=["type/radar"])
    (wdir / f"{title}.md").write_text(frontmatter.dumps(post), encoding="utf-8")


def test_radar_prune_generic_links_unlinks_and_purges(tmp_path: Path):
    """Alias PHỔ THÔNG ('AI Agent', df≥4) → gỡ khỏi frontmatter + unlink [[X|AI Agent]], nhưng
    GIỮ link Liên quan/Chi tiết. Đây là fix 'bấm khái niệm ra 1 tin lạc' trong radar."""
    import frontmatter
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    _write_topic(wdir, "Radar — Sự cố X", aliases=["AI Agent"], body="Trang về AI Agent tấn công.")
    _write_topic(wdir, "Radar — Chủ đề B", body="Bàn về AI Agent hôm nay.")
    _write_topic(wdir, "Radar — Chủ đề C", body="Thêm AI Agent nữa nhé.")
    _write_topic(
        wdir, "Radar — Chủ đề D",
        body=("Sự bùng nổ [[Radar — Sự cố X|AI Agent]] gây lo ngại.\n"
              "## Liên quan\n- [[Radar — Chủ đề C]]\n"
              "Đọc: [[Radar — Sự cố X (chi tiết)|chi tiết]]"),
    )

    rep = radar.prune_generic_links(tmp_path, min_df=4, apply=True)

    assert rep["links_unlinked"] == 1
    assert rep["aliases_removed"] == 1
    assert "AI Agent" not in (frontmatter.load(wdir / "Radar — Sự cố X.md").get("aliases") or [])
    d = (wdir / "Radar — Chủ đề D.md").read_text(encoding="utf-8")
    assert "[[Radar — Sự cố X|AI Agent]]" not in d          # link sai đã gỡ
    assert "AI Agent" in d                                   # chữ vẫn còn (unlink, không xoá)
    assert "[[Radar — Chủ đề C]]" in d                       # Liên quan → GIỮ
    assert "(chi tiết)|chi tiết]]" in d                      # Chi tiết → GIỮ


def test_radar_prune_dry_run_writes_nothing(tmp_path: Path):
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    _write_topic(wdir, "Radar — Sự cố X", aliases=["AI Agent"], body="Chỉ 1 body có AI Agent.")
    before = (wdir / "Radar — Sự cố X.md").read_text(encoding="utf-8")
    rep = radar.prune_generic_links(tmp_path, min_df=4, apply=False)   # df=1 < 4 → không 'chung'
    assert rep["aliases_removed"] == 0 and rep["links_unlinked"] == 0
    assert (wdir / "Radar — Sự cố X.md").read_text(encoding="utf-8") == before


def test_build_alias_index_df_filters_generic_alias(tmp_path: Path):
    """df-filter (chống-tái-diễn): alias KHÔNG-phải-tiêu-đề xuất hiện nhiều thân trang → loại khỏi
    automaton; TIÊU ĐỀ luôn giữ (vault cá nhân nối bằng tên nên không hồi quy)."""
    from secondbrain import wikilink
    wdir = tmp_path / "_Wiki"
    wdir.mkdir(parents=True)
    for i in range(12):
        _write_topic(wdir, f"Radar — Topic {i}", body="Nội dung có AI Agent ở đây.")
    _write_topic(wdir, "Radar — Sự cố Y", aliases=["AI Agent"], body="Sự cố về AI Agent.")

    idx = wikilink.build_alias_index(tmp_path)
    assert wikilink._norm("AI Agent") not in idx.alias_pages       # alias chung → df-filter loại
    assert wikilink._norm("Radar — Sự cố Y") in idx.alias_pages    # tiêu đề → luôn giữ


def test_integrate_detail_rejects_merge_that_invents_numbers(monkeypatch):
    # "Useful Memories Become Faulty…" (NeurIPS 2026): LLM gộp đi gộp lại → bóp méo dần. Bản gộp
    # đủ dài nhưng có số ĐO không có ở cũ ∪ mới → không tin, dùng union.
    import secondbrain.llm as llm
    old = "- Model X đạt 71.2% trên MMLU, giá 0.5$ mỗi triệu token, ra mắt tháng này"
    bad = old.replace("71.2%", "74.6%") + "\n- Model Y thêm vào, tăng 12% tốc độ suy luận nhanh"
    monkeypatch.setattr(llm, "complete", lambda *a, **k: bad)
    out = radar._integrate_detail(old, "- Model Y tăng 12% tốc độ", "2026-11-30")
    assert "74.6%" not in out and "71.2%" in out and "Bổ sung 2026-11-30" in out


def test_integrate_detail_rejects_merge_that_drops_old_numbers(monkeypatch):
    import secondbrain.llm as llm
    old = "- Bản A: 3.5B tham số\n- Bản B: 7.1B tham số"
    drop = "- Bản A: 3.5B tham số, nhỏ gọn hơn nhiều\n- Bản C: mới ra mắt hôm nay, rất tốt"
    monkeypatch.setattr(llm, "complete", lambda *a, **k: drop)
    out = radar._integrate_detail(old, "- Bản C: mới ra mắt", "2026-11-30")
    assert "7.1B" in out and "Bản C" in out


def test_integrate_detail_keeps_merge_with_same_numbers(monkeypatch):
    import secondbrain.llm as llm
    old = "- Model X đạt 71,2% trên MMLU"                         # dấu phẩy thập phân kiểu Việt
    good = "- Model X đạt 71.2% trên MMLU\n- Model Y nhanh hơn 12% — bản gộp đủ dài, đủ số"
    monkeypatch.setattr(llm, "complete", lambda *a, **k: good)
    assert radar._integrate_detail(old, "- Model Y nhanh hơn 12%", "2026-11-30") == good
