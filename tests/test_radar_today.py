"""`sb radar today`: lọc tin thô theo GIỜ ĐĂNG trong khung giờ (0 LLM, 0 mạng).

Khoá lỗi đã gặp 2026-12-22: hỏi "sáng nay có tin gì" mà đọc 'Bảng tin nổi cộm' (chủ đề nhiều ngày,
nightly chạy trễ) → báo tin của 2–3 ngày trước như tin hôm nay.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from secondbrain.radar import today as T

NOW = datetime(2026, 12, 22, 0, 30, tzinfo=UTC)   # = 09:30 giờ Nhật ngày 22/12


def _note(inbox: Path, stem: str, title: str, source: str, published: str, body: str) -> None:
    pub = f'published: "{published}"\n' if published else ""
    inbox.joinpath(f"{stem}.md").write_text(
        f"---\ntype: rss-capture\nsource: {source}\n{pub}---\n\n# {title}\n\n"
        f"> Nguồn: {source}\n\n{body}\n",
        encoding="utf-8",
    )


def _vault(tmp_path: Path) -> Path:
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    # 22/12 08:00 JST — trong khung
    _note(inbox, "2026-12-22_radar_house_vote", "House passes AI chip export bill",
          "https://example.com/house?utm_source=rss", "Mon, 21 Dec 2026 23:00:00 GMT",
          "Key points\nThe House passed the chip export package by a two-thirds majority vote.")
    # cùng chuyện, feed khác, ý chính ngắn hơn → gộp
    _note(inbox, "2026-12-22_radar_house_vote_2", "House passes AI chip export bill today",
          "https://other.net/story", "Mon, 21 Dec 2026 22:30:00 GMT",
          "House passed the chip export package.")
    # 21/12 23:00 JST — hôm qua theo giờ Nhật dù cùng ngày UTC 21/12 → NGOÀI khung
    _note(inbox, "2026-12-21_radar_old", "Yesterday news item about GPUs",
          "https://example.com/old", "Mon, 21 Dec 2026 14:00:00 GMT",
          "Something happened yesterday evening in Tokyo time zone.")
    # arXiv trong khung → chỉ lấy khi all_sources
    _note(inbox, "2026-12-22_radar_paper", "A new paper on diffusion",
          "https://arxiv.org/abs/2612.00001", "Mon, 21 Dec 2026 21:00:00 GMT",
          "We propose a method that is described here at reasonable length.")
    # GitHub không có giờ đăng → chỉ lấy khi include_undated + all_sources
    _note(inbox, "2026-12-22_radar_repo", "owner/repo", "https://github.com/owner/repo", "",
          "An open-source tool for doing something useful with agents.")
    return tmp_path


def test_window_default_is_local_midnight_to_now():
    since, until = T.window(now=NOW)
    assert since == datetime(2026, 12, 21, 15, 0, tzinfo=UTC)   # 00:00 JST
    assert until == NOW


def test_window_date_and_hours():
    s, u = T.window(date="2026-12-21", now=NOW)
    assert (u - s).total_seconds() == 86400
    s, u = T.window(hours=6, now=NOW)
    assert (u - s).total_seconds() == 6 * 3600


def test_filters_by_published_time_and_dedupes(tmp_path):
    v = _vault(tmp_path)
    since, until = T.window(now=NOW)
    items = T.items_in_window(v, since, until, classes=("news",))
    assert [i["slug"] for i in items] == ["2026-12-22_radar_house_vote"]
    it = items[0]
    assert it["dup"] == 1 and it["also"] == 1   # tin trùng feed khác được gộp, không lặp dòng
    assert it["gist"].startswith("The House passed")   # bỏ nhãn 'Key points'
    assert it["domain"] == "example.com"
    assert it["kind"] == "policy"


def test_all_sources_by_default_ranked_technical_first(tmp_path):
    """Hỏi 'hôm nay có gì' phải ra cả paper + repo (trước 2026-12-25 mặc định chỉ có tin tức), và
    tin kỹ thuật đứng trên tin chính sách dù tin chính sách mới hơn."""
    v = _vault(tmp_path)
    since, until = T.window(now=NOW)
    items = T.items_in_window(v, since, until)
    slugs = [i["slug"] for i in items]
    assert set(slugs) == {"2026-12-22_radar_house_vote", "2026-12-22_radar_paper",
                          "2026-12-22_radar_repo"}
    assert slugs[-1] == "2026-12-22_radar_house_vote"          # chính sách xếp cuối
    assert [i["score"] for i in items] == sorted((i["score"] for i in items), reverse=True)
    repo = next(i for i in items if i["slug"] == "2026-12-22_radar_repo")
    assert repo["kind"] == "repo" and repo["dated"] is False    # không giờ đăng → tính ngày nạp
    dated_only = T.items_in_window(v, since, until, include_undated=False)
    assert "2026-12-22_radar_repo" not in {i["slug"] for i in dated_only}


def test_undated_uses_local_midnight_of_capture_day(tmp_path):
    """Tin không giờ đăng nạp ngày 22 (giờ Nhật) phải thuộc 'hôm nay' ngay từ 00:00 giờ Nhật,
    không phải đợi tới 09:00 (00:00 UTC)."""
    v = _vault(tmp_path)
    early = datetime(2026, 12, 21, 21, 30, tzinfo=UTC)   # 06:30 giờ Nhật ngày 22/12
    since, until = T.window(now=early)
    assert "2026-12-22_radar_repo" in {i["slug"] for i in T.items_in_window(v, since, until)}


def test_signal_in_frontmatter_lifts_item(tmp_path):
    v = _vault(tmp_path)
    (v / "00_Inbox" / "2026-12-22_radar_voted.md").write_text(
        '---\ntype: rss-capture\nsource: https://arxiv.org/abs/2612.00002\n'
        'published: "Mon, 21 Dec 2026 21:10:00 GMT"\nsignal: hf 199\nalso: 2\n---\n\n'
        "# A voted paper on agents\n\n> Nguồn: https://arxiv.org/abs/2612.00002\n\n"
        "👍 199 (Hugging Face Daily Papers) · code: https://github.com/x/y — We release a "
        "benchmark for LLM agents with code on GitHub.\n", encoding="utf-8")
    since, until = T.window(now=NOW)
    items = T.items_in_window(v, since, until)
    assert items[0]["slug"] == "2026-12-22_radar_voted"
    assert items[0]["signal"] == "👍 199" and items[0]["also"] == 2
    assert items[0]["gist"].startswith("We release a benchmark")   # bỏ dòng tín hiệu khỏi ý chính


def test_report_markdown_and_empty_hint(tmp_path):
    v = _vault(tmp_path)
    res = T.today_report(v, now=NOW)
    md = res["markdown"]
    assert "Bản tin công nghệ — 2026-12-22" in md
    assert "[[2026-12-22_radar_house_vote]]" in md and "(+1 nguồn)" in md
    assert "## 🔥 Điểm nóng" in md            # khung mẫu Report_TechNews giữ nguyên để điền
    hot = md.split("## 🔥 Điểm nóng")[1].split("## 📈")[0]
    assert "[[2026-12-22_radar_paper]]" in hot and "<điền>" in hot   # điền sẵn tin, chừa 'vì sao'
    assert "### 🧪 Paper (1)" in md and "### 🧰 Repo (1)" in md
    assert md.index("### 🧪 Paper") < md.index("### 🏛️ Kinh doanh và chính sách")
    news = T.today_report(v, now=NOW, all_sources=False)
    assert [i["slug"] for i in news["items"]] == ["2026-12-22_radar_house_vote"]
    empty = T.today_report(v, date="2026-12-01", now=NOW)
    assert empty["items"] == [] and "Chưa có tin nào" in empty["markdown"]


def test_mcp_tool_returns_serializable_items(tmp_path):
    import json

    from secondbrain.mcp_server import _TOOLS, MCPServer

    assert "radar_today" in {t["name"] for t in _TOOLS}
    v = _vault(tmp_path)
    server = MCPServer(vault_path=str(v))
    res = server._dispatch("radar_today", {"date": "2026-12-22"})
    assert res["count"] == 3 and "steps" in res   # mặc định mọi nguồn
    news = server._dispatch("radar_today", {"date": "2026-12-22", "all_sources": False})
    assert news["count"] == 1
    json.dumps(res)                              # dt đã thành chuỗi ISO → gửi qua MCP được
    assert "error" in server._dispatch("radar_today", {"date": "22/12/2026"})
