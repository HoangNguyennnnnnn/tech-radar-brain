"""Chấm điểm từng tin + chọn theo điểm khi crawl (0 LLM, 0 mạng).

Khoá các lỗi đo được trên radar-vault 17–25/12/2026:
  • crawl lấy "N tin đầu feed" → tin hay đứng sau trong feed bị cắt, tin gọi vốn/kiện tụng lọt;
  • hỏi "có gì hay" thì bản tin chỉ có tin tức, thiếu paper và repo, xếp theo giờ chứ không theo
    chất lượng (bỏ sót Rattle dù kho có từ 19/12);
  • 5 feed arXiv ở export.arxiv.org rỗng cả ngày trong khi rss.arxiv.org có tin.
"""

from __future__ import annotations

import json
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from secondbrain import capture, radar
from secondbrain.radar import score as S
from secondbrain.radar import sources as X

NOW = datetime.now(UTC)
DAY = NOW.strftime("%a, %d %b %Y %H:%M:%S GMT")


def _rss(*items: tuple[str, str, str]) -> str:
    """(tiêu đề, link, mô tả) → RSS, mọi tin đăng hôm nay."""
    body = "".join(
        f"<item><title>{t}</title><link>{link}</link><description>{d}</description>"
        f"<pubDate>{DAY}</pubDate></item>" for t, link, d in items)
    return f'<?xml version="1.0"?><rss version="2.0"><channel>{body}</channel></rss>'


def _titles(vault: Path) -> set[str]:
    out = set()
    for f in (vault / "00_Inbox").glob("*_radar_*.md"):
        out.add(next(ln[2:] for ln in f.read_text(encoding="utf-8").splitlines()
                     if ln.startswith("# ")))
    return out


# ── Loại tin + điểm ──────────────────────────────────────────────────────────────────────────────
def test_kind_from_source_and_title():
    assert S.kind_of("Any title", "", "https://arxiv.org/abs/2612.1") == "paper"
    assert S.kind_of("owner/repo", "", "https://github.com/owner/repo") == "repo"
    assert S.kind_of("Mistral releases two open-weight models", "", "https://x.com/a") == "release"
    assert S.kind_of("4k malicious agent skills deliver a Windows infostealer", "",
                     "https://research.jfrog.com/p") == "security"
    assert S.kind_of("Cyera raises $1 billion at a $20 billion valuation", "",
                     "https://aiaffairs.com/a") == "industry"
    assert S.kind_of("Senate sends combined chip export bill to the House", "",
                     "https://aiaffairs.com/b") == "policy"
    # thảo luận trên HN không phải "bản phát hành" dù có chữ 'adds'
    assert S.kind_of("Tell HN: Opus adds safeguards", "",
                     "https://news.ycombinator.com/x") == "other"


def test_technical_release_is_not_mistaken_for_business():
    # có cả 'launches' lẫn 'IPO': tiêu đề nói về sản phẩm → KHÔNG được rơi vào nhóm bị hạn mức
    assert S.kind_of("OpenAI launches Skydive, a voice-controlled interface",
                     "", "https://digestai.news/a") == "release"
    assert S.kind_of("DeepSeek opens 3FS vnext storage code under MIT licence",
                     "", "https://aiaffairs.com/c") == "release"


def test_score_orders_real_examples():
    """Thứ tự mong muốn trên ví dụ thật: bài gốc của lab > tin kỹ thuật ở trang tổng hợp > paper
    arXiv không tín hiệu > tin chính sách."""
    primary = S.score_item("Introducing Diffusers.js: local image generation in your browser",
                           "JavaScript library runs diffusion models locally on WebGPU kernels.",
                           "https://huggingface.co/blog/diffusersjs")
    agg_tech = S.score_item("Anthropic releases Rattle, a verified Rust-like language",
                            "Rust-like language with a verified compiler to x86-64 Linux.",
                            "https://digestai.news/story/rattle", also=1)
    raw_paper = S.score_item("A study of something", "We study a problem.",
                             "https://arxiv.org/abs/2612.00001")
    policy = S.score_item("Senate sends combined chip export bill to the House", "",
                          "https://aiaffairs.com/b")
    assert primary > agg_tech > raw_paper > policy
    assert primary >= S.GOOD_SCORE and agg_tech >= S.GOOD_SCORE
    assert raw_paper < S.GOOD_SCORE and policy < 0


def test_community_signal_and_corroboration_raise_score():
    base = S.score_item("Paper X", "An LLM method.", "https://arxiv.org/abs/1")
    voted = S.score_item("Paper X", "👍 90 (Hugging Face Daily Papers) — An LLM method.",
                         "https://arxiv.org/abs/1")
    assert voted > base + 2
    assert S.parse_signal("hn 135", "") == ("hn", 135)            # frontmatter thắng
    assert S.parse_signal("", "x\nPoints: 135\n# Comments: 7") == ("hn", 135)
    assert S.parse_signal("", "⭐ 2,400 (repo tạo 2026-12-19)") == ("stars", 2400)
    one = S.score_item("T releases tool", "", "https://digestai.news/a", also=1)
    many = S.score_item("T releases tool", "", "https://digestai.news/a", also=7)
    assert many > one > S.score_item("T releases tool", "", "https://digestai.news/a")
    assert S.explain("Ask HN: what now?", "Points: 900", "https://news.ycombinator.com/i")[
        "parts"]["cộng đồng"] <= 1.75                             # bàn tán đông chỉ tính nửa
    # paper có 👍 không còn bị coi là "paper thô": cùng tầng với tin cộng đồng đã xếp hạng
    assert S.explain("Paper X", "", "https://arxiv.org/abs/1", signal="hf 60")["tier"] == "arxiv"
    assert S.explain("Paper X", "", "https://arxiv.org/abs/1", signal="hf 60")[
        "parts"]["nguồn"] == S.TIER_WEIGHT["community"]


def test_count_also_uses_other_domains_and_listed_sources():
    items = [
        {"title": "Anthropic releases Rattle, a verified Rust-like language",
         "source": "https://digestai.news/x", "summary": "t\nSources: a.com , b.com , c.com"},
        {"title": "Anthropic releases Rattle language", "source": "https://aiaffairs.com/y",
         "summary": ""},
        {"title": "Gemini", "source": "https://blog.google/z", "summary": ""},
        {"title": "Gemini Titanium found flaws", "source": "https://digestai.news/q",
         "summary": ""},
    ]
    S.count_also(items)
    assert [i["also"] for i in items] == [2, 1, 0, 0]     # tiêu đề 1 từ không kéo tin khác về


# ── Crawl chọn theo điểm ─────────────────────────────────────────────────────────────────────────
def test_crawl_keeps_best_items_not_first_items(tmp_path: Path, monkeypatch):
    """Trần 15 của DigestAI: 15 tin SEO đứng TRƯỚC trong feed, tin kỹ thuật đứng CUỐI → tin kỹ thuật
    phải được giữ, tin kém nhất bị cắt."""
    filler = [(f"Company number {i} comments on AI adoption", f"https://digestai.news/f{i}",
               "AI adoption text.") for i in range(15)]
    gem = ("Voyage AI releases ilogs LLM compression tool for agent logs",
           "https://digestai.news/gem",
           "Open-source Python CLI on GitHub: a pruned Qwen model compresses logs 10x on one GPU.")
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: _rss(*filler, gem))
    rep = radar.crawl(tmp_path, feeds=["https://digestai.news/rss.xml"], days=7)
    st = rep.per_feed["https://digestai.news/rss.xml"]
    assert (st["new"], st["dropped"]) == (15, 1) and st["good"] == 1
    assert gem[0] in _titles(tmp_path)
    # cách cũ (--no-rank): cắt theo thứ tự feed → mất đúng tin hay
    old = tmp_path / "old"
    radar.crawl(old, feeds=["https://digestai.news/rss.xml"], days=7, rank=False)
    assert gem[0] not in _titles(old)


def test_offtech_only_big_stories(tmp_path: Path, monkeypatch):
    """Kinh doanh/chính sách: chỉ nhận chuyện ≥2 nguồn khác cùng đưa, tối đa ``offtech_max``."""
    pages = {
        "https://digestai.news/rss.xml": _rss(
            ("Lutnick testifies on Nvidia chip diversion", "https://digestai.news/big",
             "Hearing text about AI chips.\nSources: a.com , b.com , c.com , d.com"),
            ("Small startup raises $5 million for AI marketing", "https://digestai.news/small",
             "Funding text about AI."),
            ("Mistral releases open-weight models", "https://digestai.news/tech",
             "Model weights.")),
    }
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: pages[url])
    rep = radar.crawl(tmp_path, feeds=list(pages), days=7)
    got = _titles(tmp_path)
    assert "Lutnick testifies on Nvidia chip diversion" in got       # chuyện lớn: được nhận
    assert "Small startup raises $5 million for AI marketing" not in got
    assert "Mistral releases open-weight models" in got
    assert rep.offtech == 1 and rep.per_feed["https://digestai.news/rss.xml"]["offtech"] == 1
    none = tmp_path / "none"
    radar.crawl(none, feeds=list(pages), days=7, offtech_max=0)      # --offtech 0 → bỏ hết
    assert "Lutnick testifies on Nvidia chip diversion" not in _titles(none)


def test_signal_and_also_saved_in_frontmatter(tmp_path: Path, monkeypatch):
    """Điểm HN nằm trong mô tả feed; enrich thay mô tả bằng bài gốc → phải giữ ở frontmatter."""
    feed = _rss(("Show HN: Inferrax, Rust LLM engine", "https://example.dev/inferrax",
                 "Article URL: https://example.dev/inferrax\nPoints: 317\n# Comments: 80"))

    def fetch(url, timeout=15):
        if "hnrss" in url:
            return feed
        return "<html><body>" + "Rust engine details. " * 40 + "</body></html>"

    monkeypatch.setattr(capture, "_fetch_url", fetch)
    radar.crawl(tmp_path, feeds=["https://hnrss.org/show"], days=7, enrich=True)
    note = next((tmp_path / "00_Inbox").glob("*_radar_*.md"))
    text = note.read_text(encoding="utf-8")
    assert "signal: hn 317" in text and "Rust engine details." in text
    rec = radar._raw_record(note)
    assert rec["signal"] == "hn 317" and rec["also"] == 0


# ── Nguồn JSON có tín hiệu + nguồn dự phòng ──────────────────────────────────────────────────────
def test_hf_models_drop_repacks_and_sort_by_trend():
    rows = [
        {"id": "unsloth/Big-30B-GGUF", "likes": 900, "trendingScore": 500,
         "createdAt": NOW.isoformat()},
        {"id": "nvidia/Cascade-3", "likes": 1037, "downloads": 16410, "trendingScore": 758,
         "createdAt": NOW.isoformat(), "pipeline_tag": "text-generation", "tags": ["safetensors"]},
        {"id": "lab/Small-1", "likes": 20, "trendingScore": 30, "createdAt": NOW.isoformat()},
        {"id": "x/Big-Uncensored", "likes": 50, "trendingScore": 900, "createdAt": NOW.isoformat()},
    ]
    items = radar._parse_hf_models(json.dumps(rows))
    assert [i["link"] for i in items] == [
        "https://huggingface.co/nvidia/Cascade-3", "https://huggingface.co/lab/Small-1"]
    assert items[0]["signal"] == "likes 1037" and "❤ 1037" in items[0]["summary"]
    assert radar._parse_hf_models("<html>") == []


def test_github_repos_drop_forks_junk_and_undescribed():
    rows = {"items": [
        {"full_name": "a/tool", "html_url": "https://github.com/a/tool", "stargazers_count": 900,
         "description": "Rust CLI for agents", "language": "Rust", "created_at": NOW.isoformat(),
         "topics": ["cli"]},
        {"full_name": "b/fork", "html_url": "https://github.com/b/fork", "stargazers_count": 9000,
         "description": "x", "fork": True},
        {"full_name": "c/game-crack-download", "html_url": "https://github.com/c/g",
         "stargazers_count": 5000, "description": "Free download cracked"},
        {"full_name": "d/empty", "html_url": "https://github.com/d/empty", "stargazers_count": 400,
         "description": None},
    ]}
    items = radar._parse_github_repos(json.dumps(rows))
    assert [i["title"] for i in items] == ["a/tool"]
    assert items[0]["signal"] == "stars 900" and items[0]["summary"].startswith("⭐ 900")


def test_since_placeholder_expands_but_key_stays(tmp_path: Path, monkeypatch):
    url = "https://api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300"
    assert X.expand_url(url, date(2026, 12, 25)).endswith("created:%3E2026-12-18+stars:%3E300")
    asked: list[str] = []

    def fetch(u, timeout=15):
        asked.append(u)
        return json.dumps({"items": []})

    monkeypatch.setattr(capture, "_fetch_url", fetch)
    rep = radar.crawl(tmp_path, feeds=[url])
    assert "{since7}" not in asked[0] and url in rep.per_feed      # khoá bảng nguồn = URL gốc


def test_arxiv_falls_back_to_other_host_when_empty(tmp_path: Path, monkeypatch):
    main = "https://rss.arxiv.org/rss/cs.AI"
    assert radar.mirror_of(main) == "http://export.arxiv.org/rss/cs.AI"
    assert radar.mirror_of("http://export.arxiv.org/rss/cs.AI") == main
    assert radar.mirror_of("https://openai.com/news/rss.xml") is None
    empty = '<?xml version="1.0"?><rss version="2.0"><channel></channel></rss>'
    pages = {main: empty,
             "http://export.arxiv.org/rss/cs.AI": _rss(
                 ("An LLM agent benchmark", "https://arxiv.org/abs/2612.1",
                  "We release a benchmark."))}
    monkeypatch.setattr(capture, "_fetch_url", lambda url, timeout=15: pages[url])
    rep = radar.crawl(tmp_path, feeds=[main], days=7)
    st = rep.per_feed[main]
    assert rep.new_items == 1 and st["status"] == "ok" and st["via"] == "export.arxiv.org"
    assert "(qua export.arxiv.org)" in radar.feed_table(rep)


def test_feed_error_and_failed_mirror_is_still_an_error(tmp_path: Path, monkeypatch):
    def boom(url, timeout=15):
        raise OSError("down")

    monkeypatch.setattr(capture, "_fetch_url", boom)
    url = "https://rss.arxiv.org/rss/cs.AI"
    rep = radar.crawl(tmp_path, feeds=[url])
    assert rep.failed_feeds == 1 and rep.per_feed[url]["status"] == "lỗi"


# ── Tự chỉnh: sổ nguồn → trần, nguồn tự thêm / tự bỏ ─────────────────────────────────────────────
def _log(vault: Path, url: str, days_good: list[int], today: date, status: str = "ok") -> None:
    for i, g in enumerate(days_good):
        d = today - timedelta(days=len(days_good) - 1 - i)
        X.log_run(vault, {url: {"status": status, "items": 50, "new": 10, "good": g, "dropped": 0}},
                  d.isoformat())


def test_tuned_caps_follow_good_supply_within_bounds(tmp_path: Path):
    today = date(2026, 12, 25)
    hf, arxiv, digest, fresh = "https://hf/api/daily_papers", "https://rss.arxiv.org/rss/cs.AI", \
        "https://digestai.news/rss.xml", "https://new.example/feed"
    _log(tmp_path, hf, [70, 72, 74], today)          # nhiều tin tốt → nới, nhưng ≤ 2× gốc
    _log(tmp_path, arxiv, [0, 0, 1, 0], today)       # gần như không có tin tốt → co về sàn
    _log(tmp_path, digest, [10, 12, 11], today)      # ~11/ngày → ⌈1,25×11⌉ = 14
    _log(tmp_path, fresh, [9, 9], today)             # mới 2 ngày dữ liệu → chưa chỉnh
    caps = X.tuned_caps(tmp_path, {hf: 40, arxiv: 25, digest: 15, fresh: 10}, today=today)
    assert caps == {hf: 80, arxiv: 5, digest: 14}
    assert radar._feed_cap(arxiv, 50, caps) == 5 and radar._feed_cap(arxiv, 50) == 10
    assert radar._feed_cap(hf, 50, caps) == 50       # --max vẫn là trần trên cùng


def test_same_day_runs_count_once_and_failures_make_a_streak(tmp_path: Path):
    today = date(2026, 12, 25)
    url = "https://digestai.news/rss.xml"
    for g in (12, 3):               # CI rồi chạy tay cùng ngày: lượt sau chỉ còn phần thừa
        X.log_run(tmp_path, {url: {"status": "ok", "items": 60, "new": 5, "good": g, "dropped": 0}},
                  today.isoformat())
    assert X.supply(tmp_path, today=today)[url]["good_per_day"] == 12
    dead = "https://dead.example/feed"
    _log(tmp_path, dead, [0, 0, 0], today, status="lỗi")
    s = X.supply(tmp_path, today=today)[dead]
    assert s["fail_days"] == 3 and s["last_ok"] is None
    text = X.render_tuning(tmp_path, [url, dead], {url: 15}, {}, today=today)
    assert "dead.example/feed — 3 ngày" in text
    assert "| digestai.news/rss.xml | 12.0 | 15 | 15 |" in text


def _good_note(vault: Path, stem: str, title: str, source: str) -> None:
    inbox = vault / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    inbox.joinpath(f"{stem}.md").write_text(
        f"---\ntype: rss-capture\nsource: {source}\nsignal: hn 400\n---\n\n# {title}\n\n"
        f"> Nguồn: {source}\n\nOpen-source Rust compiler and runtime released on GitHub.\n",
        encoding="utf-8")


def test_bot_adds_site_that_keeps_giving_good_items_then_drops_it(tmp_path: Path):
    today = date(2026, 12, 25)
    for i, d in enumerate(("2026-12-21", "2026-12-23", "2026-12-24")):
        _good_note(tmp_path, f"{d}_radar_post{i}", f"Blog releases tool {i}",
                   f"https://goodblog.dev/posts/{i}")
    _good_note(tmp_path, "2026-12-24_radar_one", "One-off releases tool", "https://oneoff.io/p")
    _good_note(tmp_path, "2026-12-24_radar_gh", "a/b releases tool", "https://github.com/a/b")
    feeds = ["https://openai.com/news/rss.xml"]
    cands = radar.candidate_sites(tmp_path, feeds, today=today)
    # 3 tin tốt / 3 ngày khác nhau; oneoff chỉ 1 tin; github.com là tên miền chung chung
    assert [c["host"] for c in cands] == ["goodblog.dev"]

    feed_xml = _rss(*[(f"Post {i}", f"https://goodblog.dev/posts/{i}", "text") for i in range(3)])
    site = {"https://goodblog.dev/": '<html><head><link rel="alternate" '
            'type="application/rss+xml" href="/feed.xml"></head></html>',
            "https://goodblog.dev/feed.xml": feed_xml}

    def fetch(u):
        if u not in site:
            raise OSError("404")
        return site[u]

    res = radar.evolve_feeds(tmp_path, feeds, fetch=fetch, today=today)
    assert res["added"] == ["https://goodblog.dev/feed.xml"]
    assert radar.extra_feeds(tmp_path) == ["https://goodblog.dev/feed.xml"]
    # lượt sau: đã theo dõi → không thêm lần nữa
    assert radar.evolve_feeds(tmp_path, feeds, fetch=fetch, today=today)["added"] == []
    # 3 tuần liền nguồn tự thêm không có tin tốt nào → tự bỏ; nguồn mặc định không bao giờ bị đụng
    later = today + timedelta(days=30)
    _log(tmp_path, "https://goodblog.dev/feed.xml", [0] * 21, later)
    _log(tmp_path, feeds[0], [0] * 21, later)
    res = radar.evolve_feeds(tmp_path, feeds, fetch=fetch, today=later)
    assert res["dropped"] == ["https://goodblog.dev/feed.xml"] and radar.extra_feeds(tmp_path) == []


def test_site_without_feed_is_remembered_not_reprobed(tmp_path: Path):
    today = date(2026, 12, 25)
    for i, d in enumerate(("2026-12-22", "2026-12-23", "2026-12-24")):
        _good_note(tmp_path, f"{d}_radar_n{i}", f"Lab releases model {i}", f"https://norss.ai/n/{i}")
    calls: list[str] = []

    def fetch(u):
        calls.append(u)
        raise OSError("no feed")

    assert radar.evolve_feeds(tmp_path, [], fetch=fetch, today=today)["added"] == []
    n = len(calls)
    assert n > 0 and radar.extra_feeds(tmp_path) == []
    radar.evolve_feeds(tmp_path, [], fetch=fetch, today=today)
    assert len(calls) == n                                         # không dò lại mỗi đêm


def test_find_feed_requires_real_items():
    pages = {"https://s.dev/": "<html></html>",
             "https://s.dev/feed": "<rss><channel></channel></rss>"}

    def fetch(u):
        if u not in pages:
            raise OSError("404")
        return pages[u]

    assert radar.find_feed("https://s.dev/", fetch) is None       # feed rỗng không tính
