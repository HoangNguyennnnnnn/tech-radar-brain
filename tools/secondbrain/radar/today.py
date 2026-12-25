"""Tin trong một khung giờ (mặc định: từ 00:00 hôm nay theo giờ Nhật tới bây giờ) — 0 LLM.

Vì sao cần: "Bảng tin nổi cộm" xếp CHỦ ĐỀ theo độ nóng nhiều ngày, còn nightly trên GitHub hay chạy
trễ. Hỏi "sáng nay có tin gì" mà đọc bảng thì ra tin của 2–3 ngày trước. Hàm này lọc THẲNG tin thô
trong 00_Inbox theo `published` (giờ đăng của nguồn), gộp tin trùng nhiều feed, XẾP THEO ĐIỂM chất
lượng (`radar.score`) và dựng bản nháp theo mẫu `Report_TechNews`: mục "Điểm nóng" điền sẵn các tin
điểm cao nhất, phần còn lại chia theo loại (paper · repo · bản phát hành · bảo mật · kỹ thuật).

Từ 2026-12-25 mặc định lấy MỌI nguồn (trước đây chỉ "tin tức" → hỏi "có gì hay" thì thiếu đúng thứ
người dùng cần nhất: paper và repo). Tin không có `published` (đa số GitHub Trending) tính theo NGÀY
NẠP trong tên file (`YYYY-MM-DD_radar_…`), coi như đăng lúc 00:00 giờ địa phương của ngày đó.
"""

from __future__ import annotations

import re
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

from . import score as _score
from .feeds import _capture_dt, _parse_pub, _raw_record
from .queue import source_class
from .score import same_story as _same_story
from .score import title_words as _title_words

DEFAULT_TZ = "Asia/Tokyo"
TOP_DEFAULT = 10                # số dòng điền sẵn ở mục "Điểm nóng"
SECTION_ROWS = 15               # mỗi nhóm loại tin hiện tối đa bấy nhiêu dòng

# Dòng mở đầu vô nghĩa hay gặp trong tin đã enrich (menu, nhãn) — bỏ khi lấy "ý chính".
_GIST_SKIP = re.compile(
    r"^(key points|branches|tags|open more actions|what you can do|ai at work|skip to|"
    r"share|pass it on|full story|advertisement|subscribe|back to articles|latest commit|"
    r"history|folders and files|repository files navigation|name\b|published\b|update on github|"
    r"upvote\b|arxiv:\S+ announce type|article url|comments url|points:|# comments|"
    r"[👍⭐❤])",
    re.IGNORECASE,
)
# Dòng tín hiệu do crawl chèn ở đầu bài ('👍 90 (Hugging Face Daily Papers) — <abstract>').
_SIGNAL_LEAD = re.compile(r"^(?:👍|⭐|❤)[^—]*—\s*")


def window(
    *, date: str = "", hours: float = 0, tz: str = DEFAULT_TZ, now: datetime | None = None,
) -> tuple[datetime, datetime]:
    """Khung giờ [since, until) theo múi ``tz``, trả về dạng UTC.

    - ``date='YYYY-MM-DD'`` → trọn ngày đó (00:00 → 24:00 giờ địa phương).
    - ``hours=N`` → N giờ gần nhất tính tới ``now``.
    - mặc định → từ 00:00 hôm nay (giờ địa phương) tới ``now``.
    """
    zone = ZoneInfo(tz)
    now_l = (now or datetime.now(UTC)).astimezone(zone)
    if date:
        start = datetime.fromisoformat(date).replace(tzinfo=zone)
        end = start + timedelta(days=1)
    elif hours and hours > 0:
        end = now_l
        start = now_l - timedelta(hours=hours)
    else:
        start = now_l.replace(hour=0, minute=0, second=0, microsecond=0)
        end = now_l
    return start.astimezone(UTC), end.astimezone(UTC)


_BYLINE = re.compile(
    r"^(by\s|published\b|posted\b|updated\b|\w{3,9}\.? \d{1,2}, \d{4}\b)", re.IGNORECASE)


def _gist(summary: str, limit: int = 220, title: str = "") -> str:
    """Câu đầu có nghĩa của tin, cắt ``limit`` ký tự. Bỏ nhãn 'Key points', menu, dòng bảng của
    trang GitHub, dòng tín hiệu, dòng tác giả/ngày và dòng chỉ lặp lại tiêu đề. Ưu tiên dòng là
    một CÂU (≥ 8 từ); không có thì lấy dòng đủ dài đầu tiên."""
    tw = _title_words(title)
    fallback = ""
    for ln in summary.splitlines():
        s = _SIGNAL_LEAD.sub("", ln.strip().lstrip("-*• ").strip())
        s = re.sub(r"^Abstract:\s*", "", s)
        if len(s) < 30 or s.startswith("|") or _GIST_SKIP.match(s) or _BYLINE.match(s):
            continue
        words = _title_words(s)
        if tw and words and len(words & tw) / len(words) >= 0.8:     # chỉ lặp lại tiêu đề
            continue
        cut = s if len(s) <= limit else s[: limit - 1].rstrip() + "…"
        if len(s.split()) >= 8:
            return cut
        fallback = fallback or cut
    return fallback


def _domain(url: str) -> str:
    host = urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def items_in_window(
    vault: str | Path,
    since: datetime,
    until: datetime,
    *,
    classes: tuple[str, ...] = (),
    include_undated: bool = True,
    tz: str = DEFAULT_TZ,
) -> list[dict]:
    """Tin thô có giờ đăng trong [since, until) → list ĐIỂM CAO TRƯỚC, đã gộp trùng.

    Mỗi phần tử: title, gist, source, domain, cls, kind, score, signal (chữ), also (số nguồn khác
    cùng đưa), published (gốc), dt (UTC), slug, dup (số bản trùng đã gộp vào), dated (False = chỉ
    có ngày nạp). ``classes`` rỗng = mọi nguồn; ``("news",)`` = chỉ tin tức như trước.
    """
    inbox = Path(vault) / "00_Inbox"
    zone = ZoneInfo(tz)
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
            cap = _capture_dt(f.stem)
            if cap is None:
                continue
            # ngày nạp → 00:00 giờ ĐỊA PHƯƠNG của ngày đó (file đặt tên theo giờ địa phương)
            dt = cap.replace(tzinfo=zone).astimezone(UTC)
        if not (since <= dt < until):
            continue
        src = rec["source"].split("?")[0].rstrip("/")
        if src and src in seen_src:
            continue
        seen_src.add(src)
        base = _score.explain(rec["title"], rec["summary"], rec["source"], signal=rec["signal"])
        item = {
            "title": rec["title"],
            "gist": _gist(rec["summary"], title=rec["title"]),
            "source": rec["source"],
            "domain": _domain(rec["source"]),
            "cls": cls,
            "kind": base["kind"],
            "score": base["score"],
            "signal": _score.signal_text(*base["signal"]),
            "also": max(rec["also"], max(_score.listed_sources(rec["summary"]) - 1, 0)),
            "published": rec["published"],
            "dt": dt,
            "slug": f.stem,
            "dup": 0,
            "dated": dated,
        }
        item["_words"] = _title_words(rec["title"])
        item["_raw"] = (rec["title"], rec["summary"], rec["source"], rec["signal"])
        # paper không gộp theo tiêu đề (tiêu đề paper khác nhau vài từ vẫn là paper khác)
        same = [] if cls == "arxiv" else [
            k for k, old in enumerate(picked)
            if old["cls"] != "arxiv" and _same_story(old["_words"], item["_words"], min_shared=2)]
        if not same:
            picked.append(item)
            continue
        # Cùng chuyện từ feed khác: giữ bản điểm cao hơn (hoà → ý chính dài hơn), đếm nguồn. Tin
        # khớp NHIỀU dòng đã có (tiêu đề ngắn của bài gốc nối hai bài dài) → gộp tất cả làm một.
        group = [picked[k] for k in same] + [item]
        keep = max(group, key=lambda g: (g["score"], len(g["gist"])))
        keep["dup"] = sum(g["dup"] for g in group) + len(group) - 1
        keep["also"] = max(g["also"] for g in group)
        picked = [p for k, p in enumerate(picked) if k not in same] + [keep]
    for it in picked:
        it["also"] = max(it["also"], it["dup"])
        title, summary, source, signal = it.pop("_raw")
        it["score"] = _score.score_item(title, summary, source, signal=signal, also=it["also"])
        it.pop("_words", None)
    picked.sort(key=lambda r: (r["score"], r["dt"]), reverse=True)
    return picked


def _cell(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def _impact(score: float) -> str:
    """Gợi ý mức tác động theo điểm (người/agent sửa lại khi đọc tin)."""
    return "🔴" if score >= 7.5 else "🟡" if score >= 6 else "🟢"


def _signals(it: dict) -> str:
    parts = [it["signal"]] if it.get("signal") else []
    if it.get("also"):
        parts.append(f"+{it['also']} nguồn")
    return " · ".join(parts)


# Thứ tự các nhóm trong bản tin: kỹ thuật trước, kinh doanh/chính sách cuối (và ít).
_SECTIONS = (
    ("paper", "🧪 Paper"),
    ("repo", "🧰 Repo"),
    ("release", "🚀 Model và bản phát hành"),
    ("security", "🛡️ Bảo mật"),
    ("technique", "🔧 Kỹ thuật"),
    ("other", "📰 Khác"),
    ("offtech", "🏛️ Kinh doanh và chính sách"),
)


def _group(it: dict) -> str:
    return "offtech" if it["kind"] in _score.OFFTECH else it["kind"]


def pick_top(items: list[dict], top: int = TOP_DEFAULT, max_offtech: int = 1) -> list[dict]:
    """``top`` tin điểm cao nhất cho mục 'Điểm nóng'. Mỗi loại tin chiếm tối đa NỬA số dòng (ngày
    nhiều paper được bình chọn thì repo/bản phát hành/bảo mật vẫn có chỗ); tin ngoài kỹ thuật tối
    đa ``max_offtech``."""
    out: list[dict] = []
    used: dict[str, int] = {}
    per_kind = max(2, top // 2)
    for it in items:                      # items đã xếp điểm cao trước
        g = _group(it)
        if used.get(g, 0) >= (max_offtech if g == "offtech" else per_kind):
            continue
        used[g] = used.get(g, 0) + 1
        out.append(it)
        if len(out) >= top:
            break
    return out


def render(
    items: list[dict], since: datetime, until: datetime, *, tz: str = DEFAULT_TZ,
    top: int = TOP_DEFAULT,
) -> str:
    """Bản nháp markdown theo khung `Report_TechNews` (0 LLM): 'Điểm nóng' điền sẵn ``top`` tin
    điểm cao nhất + tín hiệu đo được; cột 'Vì sao quan trọng' và mục Xu hướng/Đáng theo dõi để
    người/agent viết (máy không đoán ý nghĩa). Sau đó là toàn bộ tin chia theo loại."""
    zone = ZoneInfo(tz)
    s_l, u_l = since.astimezone(zone), until.astimezone(zone)
    label = tz.split("/")[-1]
    counts: dict[str, int] = {}
    for it in items:
        counts[_group(it)] = counts.get(_group(it), 0) + 1
    names = dict(_SECTIONS)
    count_txt = " · ".join(
        f"{names[k].split(' ', 1)[1]} {counts[k]}" for k, _ in _SECTIONS if counts.get(k)) or "0"

    def when(it: dict) -> str:
        return it["dt"].astimezone(zone).strftime("%m-%d %H:%M") if it["dated"] else "(ngày nạp)"

    def src(it: dict) -> str:
        more = f" (+{it['dup']} nguồn)" if it["dup"] else ""
        return f"[{_cell(it['domain'])}]({it['source']}){more}"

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
        f"đăng `published` · {len(items)} tin ({count_txt}) · xếp theo điểm chất lượng · 0 LLM",
        "",
        "> [!tldr] Bức tranh chung",
        "> <điền: 2–3 câu — chủ đề nào nổi nhất trong khung giờ này>",
        "",
        "## 🔥 Điểm nóng",
        "| # | Tin | Có gì mới | Vì sao quan trọng | Tác động | Nguồn | Ngày |",
        "|:--:|---|---|---|:--:|---|:--:|",
    ]
    hot = pick_top(items, top)
    if not items:
        lines.append("| – | Chưa có tin nào trong khung giờ này | Nightly chưa chạy, hoặc chưa "
                     "`git pull` / `sb radar crawl` | – | – | – | – |")
    for i, it in enumerate(hot, 1):
        sig = _signals(it)
        why = f"<điền> · tín hiệu: {sig}" if sig else "<điền>"
        lines.append(
            f"| {i} | {_cell(it['title'])} · [[{it['slug']}]] | {_cell(it['gist'])} | {why} | "
            f"{_impact(it['score'])} | {src(it)} | {when(it)} |")
    lines += [
        "",
        "> Tác động: 🔴 lớn · 🟡 vừa · 🟢 nhỏ — máy gợi ý theo điểm (nguồn gốc, loại tin, 👍/⭐/"
        "điểm HN, số nguồn cùng đưa); đọc tin rồi sửa lại.",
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
        "## 🗞️ Tin trong khung giờ (điểm cao trước)",
    ]
    for key, title in _SECTIONS:
        rows = [it for it in items if _group(it) == key]
        if not rows:
            continue
        lines += ["", f"### {title} ({len(rows)})",
                  "| Điểm | Tin | Ý chính | Tín hiệu | Nguồn | Giờ đăng | Tin thô |",
                  "|--:|---|---|---|---|:--:|---|"]
        for it in rows[:SECTION_ROWS]:
            lines.append(
                f"| {it['score']:.1f} | {_cell(it['title'])} | {_cell(it['gist'])} | "
                f"{_signals(it)} | {src(it)} | {when(it)} | [[{it['slug']}]] |")
        if len(rows) > SECTION_ROWS:
            lines.append(f"| | … còn {len(rows) - SECTION_ROWS} tin điểm thấp hơn | | | | | |")
    by_dom: dict[str, int] = {}
    for it in items:
        by_dom[it["domain"]] = by_dom.get(it["domain"], 0) + 1
    lines += ["", "## 📚 Nguồn đã dùng", "| Nguồn | Số tin trong khung giờ |", "|---|--:|"]
    lines += [f"| {_cell(d)} | {n} |"
              for d, n in sorted(by_dom.items(), key=lambda kv: (-kv[1], kv[0]))[:12]]
    lines += ["", "## 🔗 Liên quan", "- [[Bảng tin nổi cộm]]", ""]
    return "\n".join(lines)


def today_report(
    vault: str | Path,
    *,
    date: str = "",
    hours: float = 0,
    tz: str = DEFAULT_TZ,
    all_sources: bool = True,
    include_undated: bool = True,
    top: int = TOP_DEFAULT,
    now: datetime | None = None,
) -> dict:
    """Gói cho CLI/MCP: {since, until, items, markdown}. ``all_sources=False`` = chỉ tin tức
    (bỏ arXiv + GitHub) như bản cũ."""
    since, until = window(date=date, hours=hours, tz=tz, now=now)
    classes: tuple[str, ...] = () if all_sources else ("news",)
    items = items_in_window(
        vault, since, until, classes=classes, include_undated=include_undated, tz=tz)
    return {
        "since": since.isoformat(),
        "until": until.isoformat(),
        "tz": tz,
        "items": items,
        "markdown": render(items, since, until, tz=tz, top=top),
    }
