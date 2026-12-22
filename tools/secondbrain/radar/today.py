"""Tin trong một khung giờ (mặc định: từ 00:00 hôm nay theo giờ Nhật tới bây giờ) — 0 LLM.

Vì sao cần: "Bảng tin nổi cộm" xếp CHỦ ĐỀ theo độ nóng nhiều ngày, còn nightly trên GitHub hay chạy
trễ. Hỏi "sáng nay có tin gì" mà đọc bảng thì ra tin của 2–3 ngày trước. Hàm này lọc THẲNG tin thô
trong 00_Inbox theo `published` (giờ đăng của nguồn), gộp tin trùng nhiều feed, và dựng bản nháp
theo mẫu `Report_TechNews` để người (hoặc agent) điền phần "vì sao quan trọng".

Tin không có `published` (đa số GitHub Trending) không có giờ đăng thật → mặc định bỏ; bật
``include_undated`` thì lấy theo NGÀY NẠP trong tên file (`YYYY-MM-DD_radar_…`).
"""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

from .feeds import _capture_dt, _parse_pub, _raw_record
from .queue import source_class

DEFAULT_TZ = "Asia/Tokyo"

# Dòng mở đầu vô nghĩa hay gặp trong tin đã enrich (menu, nhãn) — bỏ khi lấy "ý chính".
_GIST_SKIP = re.compile(
    r"^(key points|branches|tags|open more actions|what you can do|ai at work|skip to|"
    r"share|pass it on|full story|advertisement|subscribe)\b",
    re.IGNORECASE,
)
_WORD = re.compile(r"[a-z0-9\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff]+")


def window(
    *, date: str = "", hours: float = 0, tz: str = DEFAULT_TZ, now: datetime | None = None,
) -> tuple[datetime, datetime]:
    """Khung giờ [since, until) theo múi ``tz``, trả về dạng UTC.

    - ``date='YYYY-MM-DD'`` → trọn ngày đó (00:00 → 24:00 giờ địa phương).
    - ``hours=N`` → N giờ gần nhất tính tới ``now``.
    - mặc định → từ 00:00 hôm nay (giờ địa phương) tới ``now``.
    """
    zone = ZoneInfo(tz)
    now_l = (now or datetime.now(timezone.utc)).astimezone(zone)
    if date:
        start = datetime.fromisoformat(date).replace(tzinfo=zone)
        end = start + timedelta(days=1)
    elif hours and hours > 0:
        end = now_l
        start = now_l - timedelta(hours=hours)
    else:
        start = now_l.replace(hour=0, minute=0, second=0, microsecond=0)
        end = now_l
    return start.astimezone(timezone.utc), end.astimezone(timezone.utc)


def _gist(summary: str, limit: int = 220) -> str:
    """Câu đầu có nghĩa của tin (bỏ nhãn 'Key points', menu…), cắt ``limit`` ký tự."""
    for ln in summary.splitlines():
        s = ln.strip().lstrip("-*• ").strip()
        if len(s) < 30 or _GIST_SKIP.match(s):
            continue
        return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"
    return ""


_STOP = {"a", "an", "the", "to", "of", "in", "on", "for", "and", "with", "by", "as", "at",
         "is", "are", "its", "from", "new", "today", "says", "report", "reportedly"}


def _title_words(title: str) -> frozenset[str]:
    """Tập từ có nghĩa của tiêu đề (bỏ hoa thường, dấu câu, từ đệm) để so tin trùng."""
    return frozenset(w for w in _WORD.findall(title.lower()) if w not in _STOP and len(w) > 1)


def _same_story(a: frozenset[str], b: frozenset[str], thr: float = 0.7) -> bool:
    """Hai tiêu đề kể cùng chuyện: trùng từ ≥ ``thr`` so với tiêu đề NGẮN hơn."""
    if not a or not b:
        return False
    return len(a & b) / min(len(a), len(b)) >= thr


def _domain(url: str) -> str:
    host = urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def items_in_window(
    vault: str | Path,
    since: datetime,
    until: datetime,
    *,
    classes: tuple[str, ...] = ("news",),
    include_undated: bool = False,
) -> list[dict]:
    """Tin thô có giờ đăng trong [since, until) → list mới trước, đã gộp trùng.

    Mỗi phần tử: title, gist, source, domain, cls, published (gốc), dt (UTC), slug, dup (số nguồn
    trùng đã gộp vào), dated (False = chỉ có ngày nạp).
    """
    inbox = Path(vault) / "00_Inbox"
    picked: list[dict] = []
    seen_src: set[str] = set()
    for f in sorted(inbox.glob("*_radar_*.md")):
        try:
            rec = _raw_record(f)
        except Exception:   # note hỏng frontmatter → bỏ qua, không làm đổ cả báo cáo
            continue
        cls = source_class(rec["source"])
        if classes and cls not in classes:
            continue
        dt = _parse_pub(rec["published"])
        dated = dt is not None
        if not dated:
            if not include_undated:
                continue
            dt = _capture_dt(f.stem)
            if dt is None:
                continue
        if not (since <= dt < until):
            continue
        src = rec["source"].split("?")[0].rstrip("/")
        if src and src in seen_src:
            continue
        seen_src.add(src)
        item = {
            "title": rec["title"],
            "gist": _gist(rec["summary"]),
            "source": rec["source"],
            "domain": _domain(rec["source"]),
            "cls": cls,
            "published": rec["published"],
            "dt": dt,
            "slug": f.stem,
            "dup": 0,
            "dated": dated,
        }
        item["_words"] = _title_words(rec["title"])
        j = next((k for k, old in enumerate(picked)
                  if _same_story(old["_words"], item["_words"])), None)
        if j is None:
            picked.append(item)
        else:   # cùng chuyện từ feed khác: giữ bản có ý chính dài hơn, đếm số nguồn
            old = picked[j]
            keep = item if len(item["gist"]) > len(old["gist"]) else old
            keep["dup"] = old["dup"] + 1
            picked[j] = keep
    for it in picked:
        it.pop("_words", None)
    out = picked
    out.sort(key=lambda r: r["dt"], reverse=True)
    return out


def _cell(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def render(
    items: list[dict], since: datetime, until: datetime, *, tz: str = DEFAULT_TZ,
) -> str:
    """Bản nháp markdown theo khung `Report_TechNews`: bảng tin trong khung giờ (đã điền) +
    các mục phân tích để trống cho người/agent điền (0 LLM, không đoán tầm quan trọng)."""
    zone = ZoneInfo(tz)
    s_l, u_l = since.astimezone(zone), until.astimezone(zone)
    label = tz.split("/")[-1]
    counts: dict[str, int] = {}
    for it in items:
        counts[it["cls"]] = counts.get(it["cls"], 0) + 1
    count_txt = " · ".join(f"{k} {v}" for k, v in sorted(counts.items())) or "0"
    lines = [
        "---",
        "type: report",
        f"created: {u_l:%Y-%m-%d}",
        "tags: [type/report, report/news]",
        "status: draft",
        "confidence: low",
        "---",
        "",
        f"# Bản tin công nghệ — {u_l:%Y-%m-%d}",
        "",
        f"> Khung giờ: **{s_l:%Y-%m-%d %H:%M} → {u_l:%Y-%m-%d %H:%M}** ({label}) · lọc theo giờ "
        f"đăng `published` · {len(items)} tin ({count_txt}) · 0 LLM",
        "",
        "> [!tldr] Bức tranh chung",
        "> <điền: 2–3 câu — chủ đề nào nổi nhất trong khung giờ này>",
        "",
        "## 🗞️ Tin trong khung giờ (mới trước)",
        "| # | Tin | Ý chính | Nguồn | Giờ đăng | Tin thô |",
        "|:--:|---|---|---|:--:|---|",
    ]
    if not items:
        lines.append("| – | Chưa có tin nào trong khung giờ này | Nightly chưa chạy, hoặc chưa "
                     "`git pull` / `sb radar crawl` | – | – | – |")
    for i, it in enumerate(items, 1):
        when = it["dt"].astimezone(zone).strftime("%m-%d %H:%M") if it["dated"] else "(ngày nạp)"
        more = f" (+{it['dup']} nguồn)" if it["dup"] else ""
        lines.append(
            f"| {i} | {_cell(it['title'])} | {_cell(it['gist'])} | "
            f"[{_cell(it['domain'])}]({it['source']}){more} | {when} | [[{it['slug']}]] |"
        )
    lines += [
        "",
        "## 🔥 Điểm nóng",
        "| # | Tin | Có gì mới | Vì sao quan trọng | Tác động | Nguồn | Ngày |",
        "|:--:|---|---|---|:--:|---|:--:|",
        "| 1 | <chọn từ bảng trên> | | | 🔴/🟡/🟢 | | |",
        "",
        "> Tác động: 🔴 lớn · 🟡 vừa · 🟢 nhỏ",
        "",
        "## 📈 Xu hướng nổi lên",
        "| Xu hướng | Tín hiệu (các tin liên quan) | Hàm ý |",
        "|---|---|---|",
        "| | | |",
        "",
        "## 👀 Đáng theo dõi",
        "| Việc / sự kiện | Vì sao để mắt | Mốc thời gian |",
        "|---|---|:--:|",
        "| | | |",
        "",
        "## 🔗 Liên quan",
        "- [[Bảng tin nổi cộm]]",
        "",
    ]
    return "\n".join(lines)


def today_report(
    vault: str | Path,
    *,
    date: str = "",
    hours: float = 0,
    tz: str = DEFAULT_TZ,
    all_sources: bool = False,
    include_undated: bool = False,
    now: datetime | None = None,
) -> dict:
    """Gói cho CLI/MCP: {since, until, items, markdown}. ``all_sources`` = cả arXiv + GitHub."""
    since, until = window(date=date, hours=hours, tz=tz, now=now)
    classes: tuple[str, ...] = () if all_sources else ("news",)
    items = items_in_window(
        vault, since, until, classes=classes, include_undated=include_undated)
    return {
        "since": since.isoformat(),
        "until": until.isoformat(),
        "tz": tz,
        "items": items,
        "markdown": render(items, since, until, tz=tz),
    }
