"""Nguồn tin chất lượng: HF Daily Papers (theo 👍), trần riêng từng nguồn, bảng sức khoẻ nguồn."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from secondbrain import capture, radar

HF = "https://huggingface.co/api/daily_papers?limit=100"
NOW = datetime.now(UTC)


def _hf(*rows: tuple[str, int]) -> str:
    return json.dumps([
        {"title": f"Paper {pid}", "publishedAt": "2020-01-01T00:00:00Z",
         "paper": {"id": pid, "upvotes": v, "summary": "An LLM agent method. " * 20,
                   "submittedOnDailyAt": NOW.isoformat(), "githubRepo": "https://github.com/x/y"}}
        for pid, v in rows])


def _rss(n: int, base: str) -> str:
    day = NOW.strftime("%a, %d %b %Y %H:%M:%S GMT")
    items = "".join(
        f"<item><title>LLM item number {i} {base[-4:]}</title><link>{base}/{i}</link>"
        f"<description>{'AI model text ' * 30}</description><pubDate>{day}</pubDate></item>"
        for i in range(n))
    return f'<?xml version="1.0"?><rss version="2.0"><channel>{items}</channel></rss>'


def _notes(vault: Path) -> list[str]:
    return [f.read_text(encoding="utf-8") for f in (vault / "00_Inbox").glob("*_radar_*.md")]


def test_hf_sorted_by_votes_and_filtered():
    items = radar._parse_hf_daily(_hf(("1.1", 7), ("1.2", 90), ("1.3", 2)))
    assert [i["link"] for i in items] == ["https://arxiv.org/abs/1.2", "https://arxiv.org/abs/1.1"]
    assert "👍 90" in items[0]["summary"] and "github.com/x/y" in items[0]["summary"]


def test_hf_bad_json_is_empty():
    assert radar._parse_hf_daily("<html>") == [] and radar._parse_hf_daily('{"error": 1}') == []


def test_hf_wins_over_same_arxiv_paper_and_old_paper_kept(tmp_path: Path, monkeypatch):
    arxiv = "http://export.arxiv.org/rss/cs.AI"
    pages = {HF: _hf(("0", 50)), arxiv: _rss(2, "https://arxiv.org/abs")}
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: pages[url])
    rep = radar.crawl(tmp_path, feeds=[HF, arxiv], days=7)   # nộp 2020 nhưng vừa lên bảng → giữ
    assert rep.new_items == 2 and rep.skipped == 1
    assert sum("👍 50" in n for n in _notes(tmp_path)) == 1


def test_caps_per_source():
    assert radar._feed_cap("http://export.arxiv.org/rss/cs.AI", 50) == 10
    assert radar._feed_cap("https://rss.arxiv.org/rss/cs.RO", 50) == 15   # khoá riêng khớp trước
    assert radar._feed_cap("https://rss.arxiv.org/rss/cs.RO", 10) == 10
    assert radar._feed_cap("https://digestai.news/rss.xml", 0) == 15
    assert radar._feed_cap("https://openai.com/news/rss.xml", 50) == 50


def test_report_shows_cut_and_dead_feeds(tmp_path: Path, monkeypatch):
    def fetch(url, timeout=15):
        if "dead" in url:
            raise OSError("down")
        return _rss(20, "https://digestai.news/story")

    monkeypatch.setattr(capture, "_fetch_url", fetch)
    rep = radar.crawl(tmp_path, feeds=["https://digestai.news/rss.xml", "https://dead.example/f"])
    st = rep.per_feed["https://digestai.news/rss.xml"]
    assert (st["items"], st["new"], st["dropped"]) == (20, 15, 5)
    table = radar.feed_table(rep)
    assert "| digestai.news/rss.xml | ✅ | 20 | 15 | 5 |" in table
    assert "dead.example/f | ⚠️ lỗi" in table
