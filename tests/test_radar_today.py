"""`sb radar today`: lọc tin thô theo GIỜ ĐĂNG trong khung giờ (0 LLM, 0 mạng).

Khoá lỗi đã gặp 2026-12-22: hỏi "sáng nay có tin gì" mà đọc 'Bảng tin nổi cộm' (chủ đề nhiều ngày,
nightly chạy trễ) → báo tin của 2–3 ngày trước như tin hôm nay.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from secondbrain.radar import today as T

NOW = datetime(2026, 12, 22, 0, 30, tzinfo=timezone.utc)   # = 09:30 giờ Nhật ngày 22/12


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
    assert since == datetime(2026, 12, 21, 15, 0, tzinfo=timezone.utc)   # 00:00 JST
    assert until == NOW


def test_window_date_and_hours():
    s, u = T.window(date="2026-12-21", now=NOW)
    assert (u - s).total_seconds() == 86400
    s, u = T.window(hours=6, now=NOW)
    assert (u - s).total_seconds() == 6 * 3600


def test_filters_by_published_time_and_dedupes(tmp_path):
    v = _vault(tmp_path)
    since, until = T.window(now=NOW)
    items = T.items_in_window(v, since, until)
    assert [i["slug"] for i in items] == ["2026-12-22_radar_house_vote"]
    it = items[0]
    assert it["dup"] == 1                       # tin trùng feed khác được gộp, không lặp dòng
    assert it["gist"].startswith("The House passed")   # bỏ nhãn 'Key points'
    assert it["domain"] == "example.com"


def test_sources_and_undated_are_opt_in(tmp_path):
    v = _vault(tmp_path)
    since, until = T.window(now=NOW)
    slugs = {i["slug"] for i in T.items_in_window(v, since, until, classes=())}
    assert "2026-12-22_radar_paper" in slugs and "2026-12-22_radar_repo" not in slugs
    slugs = {i["slug"] for i in T.items_in_window(
        v, since, until, classes=(), include_undated=True)}
    assert "2026-12-22_radar_repo" in slugs     # ngày nạp 22/12 00:00 UTC nằm trong khung


def test_report_markdown_and_empty_hint(tmp_path):
    v = _vault(tmp_path)
    res = T.today_report(v, now=NOW)
    md = res["markdown"]
    assert "Bản tin công nghệ — 2026-12-22" in md
    assert "[[2026-12-22_radar_house_vote]]" in md and "(+1 nguồn)" in md
    assert "## 🔥 Điểm nóng" in md            # khung mẫu Report_TechNews giữ nguyên để điền
    empty = T.today_report(v, date="2026-12-01", now=NOW)
    assert empty["items"] == [] and "Chưa có tin nào" in empty["markdown"]


def test_mcp_tool_returns_serializable_items(tmp_path):
    import json

    from secondbrain.mcp_server import _TOOLS, MCPServer

    assert "radar_today" in {t["name"] for t in _TOOLS}
    v = _vault(tmp_path)
    server = MCPServer(vault_path=str(v))
    res = server._dispatch("radar_today", {"date": "2026-12-22"})
    assert res["count"] == 1 and "steps" in res
    json.dumps(res)                              # dt đã thành chuỗi ISO → gửi qua MCP được
    assert "error" in server._dispatch("radar_today", {"date": "22/12/2026"})
