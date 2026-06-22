"""Tech-Radar — tự hút tin công nghệ/AI (RSS) → 00_Inbox → tổng hợp 'Brief cơ hội'.

Vòng lặp đêm (GitHub Action):
  1. `radar.crawl()`  — fetch các feed RSS/Atom MIỄN PHÍ → lưu tin MỚI vào 00_Inbox (0 LLM).
     Chống lặp bằng ledger link đã thấy (`_Wiki/_meta/.radar_seen.json`) → mỗi tin chỉ nạp 1 lần.
  2. `radar.synthesize_brief()` — Gemini đọc tin gần đây → sinh trang wiki 'Radar Brief — <date>'
     (xu hướng + vấn đề mới phát sinh + ý tưởng kinh doanh). Không có key → stub liệt kê tin thô.

Hợp pháp + $0: chỉ dùng RSS/Atom (kênh feed công khai), KHÔNG scrape HTML thẳng.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

logger = logging.getLogger("secondbrain.radar")

# Mốc "rất cũ" để tin KHÔNG đọc được ngày tháng xếp xuống cuối khi sort theo ngày.
_MIN_DT = datetime.min.replace(tzinfo=UTC)


def _parse_pub(s: str) -> datetime | None:
    """Ngày đăng (RFC822 'Mon, 22 Jun 2026 14:00:00 +0200' hoặc ISO) → datetime UTC. Lỗi → None."""
    s = (s or "").strip().strip('"')
    if not s:
        return None
    dt: datetime | None = None
    try:
        dt = parsedate_to_datetime(s)              # RFC822/2822 (đa số RSS/Atom)
    except (TypeError, ValueError, IndexError):
        try:
            dt = datetime.fromisoformat(s.replace("Z", "+00:00"))   # ISO 8601 dự phòng
        except ValueError:
            return None
    if dt is None:
        return None
    if dt.tzinfo is None:                          # naive → coi như UTC
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)

# Feed RSS/Atom MIỄN PHÍ, chất lượng cao — công nghệ tổng hợp + AI + nghiên cứu.
# Sửa/thêm tuỳ ý; hoặc truyền feeds= / file feeds (1 URL mỗi dòng) cho crawl().
DEFAULT_FEEDS: list[str] = [
    "https://hnrss.org/frontpage?points=100",           # Hacker News (≥100 điểm → bớt nhiễu)
    "https://techcrunch.com/feed/",                     # TechCrunch (công nghệ/startup)
    "https://venturebeat.com/category/ai/feed/",        # VentureBeat — AI
    "https://www.technologyreview.com/feed/",           # MIT Technology Review
    "http://export.arxiv.org/rss/cs.AI",                # arXiv cs.AI (nghiên cứu)
    "http://export.arxiv.org/rss/cs.LG",                # arXiv cs.LG (machine learning)
    "https://huggingface.co/blog/feed.xml",             # Hugging Face blog
    "https://www.theregister.com/headlines.atom",       # The Register (enterprise tech)
]


def _seen_path(vault: str | Path) -> Path:
    return Path(vault) / "_Wiki" / "_meta" / ".radar_seen.json"


def _load_seen(vault: str | Path) -> set[str]:
    p = _seen_path(vault)
    if not p.exists():
        return set()
    try:
        return set(json.loads(p.read_text(encoding="utf-8")))
    except Exception as e:  # noqa: BLE001 — ledger hỏng → coi như rỗng, không sập
        logger.warning(f"radar seen ledger lỗi: {e}")
        return set()


def _save_seen(vault: str | Path, seen: set[str]) -> None:
    p = _seen_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    # giữ tối đa 5000 link gần nhất → ledger không phình vô hạn
    p.write_text(json.dumps(sorted(seen)[-5000:], ensure_ascii=False), encoding="utf-8")


def load_feeds(feeds_file: str | Path | None) -> list[str]:
    """Đọc danh sách feed từ file (1 URL/dòng, bỏ dòng trống + dòng '#'). None → DEFAULT_FEEDS."""
    if not feeds_file:
        return list(DEFAULT_FEEDS)
    lines = Path(feeds_file).read_text(encoding="utf-8").splitlines()
    urls = [ln.strip() for ln in lines if ln.strip() and not ln.lstrip().startswith("#")]
    return urls or list(DEFAULT_FEEDS)


@dataclass
class RadarReport:
    feeds: int = 0
    new_items: int = 0
    skipped: int = 0           # đã thấy trước đó (dedup)
    stale: int = 0             # quá cũ so với --days (lọc tin lỗi thời)
    failed_feeds: int = 0
    titles: list[str] = field(default_factory=list)


def crawl(
    vault: str | Path, *, feeds: list[str] | None = None,
    max_items: int = 15, dedup: bool = True, enrich: bool = False, enrich_min: int = 200,
    days: int | None = None,
) -> RadarReport:
    """Fetch feeds → lưu tin MỚI vào 00_Inbox (tag `radar`). 0 LLM. Dedup theo link đã thấy.

    ``days``: chỉ giữ tin đăng trong N ngày gần đây (crawl SÁT NGÀY, bỏ tin lỗi thời evergreen
    mà feed kẹp vào). Tin không đọc được ngày → vẫn giữ. ``None``/≤0 = không lọc.
    Mỗi feed lấy tin MỚI NHẤT trước (sort theo ngày đăng) rồi mới cắt ``max_items``.

    ``enrich``: feed nào tóm tắt < ``enrich_min`` ký tự (HN/HF chỉ có tiêu đề) → tự fetch bài báo
    lấy nội dung thật. Graceful: paywall/timeout/chặn → giữ tóm tắt gốc, không sập.
    """
    from . import capture

    feeds = feeds if feeds is not None else list(DEFAULT_FEEDS)
    seen = _load_seen(vault) if dedup else set()
    cutoff = datetime.now(UTC) - timedelta(days=days) if days and days > 0 else None
    rep = RadarReport(feeds=len(feeds))
    for feed_url in feeds:
        try:
            xml_text = capture._fetch_url(feed_url)
        except Exception as e:  # noqa: BLE001 — 1 feed lỗi không chặn các feed khác
            logger.warning(f"radar feed lỗi {feed_url}: {e}")
            rep.failed_feeds += 1
            continue
        items = capture._parse_feed(xml_text)
        items.sort(key=lambda it: _parse_pub(it.get("published", "")) or _MIN_DT, reverse=True)
        kept = 0
        for item in items:
            if kept >= max_items:
                break
            link = item.get("link") or ""
            key = link or item["title"]
            if dedup and key in seen:
                rep.skipped += 1
                continue
            pub_dt = _parse_pub(item.get("published", ""))
            if cutoff and pub_dt and pub_dt < cutoff:        # tin quá cũ → bỏ (giữ tin sát ngày)
                rep.stale += 1
                continue
            _, summary = capture._strip_html(item.get("summary", ""))
            if enrich and len(summary) < enrich_min and link.startswith("http"):
                try:                                          # tin thiếu nội dung → lấy từ bài báo
                    _, full = capture._strip_html(capture._fetch_url(link, timeout=8))
                    if len(full) > len(summary):
                        summary = full[:2000]
                except Exception:  # noqa: BLE001 — paywall/timeout/chặn → giữ summary gốc
                    pass
            pub = (item.get("published") or "").replace('"', "'").strip()
            head = f"> Nguồn: {link}" + (f" · 📅 {pub}" if pub else "")
            body = f"{head}\n\n{summary}"
            content = capture._build_note(
                item["title"], body, source=link, tags=["type/rss-capture", "radar"],
                extra_meta={"published": f'"{pub}"'} if pub else None,
            )
            fname = f"{date.today().isoformat()}_radar_{capture._slugify(item['title'], 30)}.md"
            capture._save(content, fname, Path(vault))
            seen.add(key)
            rep.new_items += 1
            rep.titles.append(item["title"])
            kept += 1
    if dedup:
        _save_seen(vault, seen)
    return rep


def _recent_radar_records(vault: str | Path, limit: int) -> list[dict]:
    """Tin radar MỚI NHẤT theo NGÀY ĐĂNG → dict {title, summary, source, published}. 0 LLM.

    Sort theo ngày đăng (không phải mtime) → note luôn ưu tiên tin sát ngày; tin lỗi thời
    còn sót trong inbox bị đẩy xuống cuối, rơi khỏi ``limit``.
    """
    import frontmatter

    inbox = Path(vault) / "00_Inbox"
    out: list[dict] = []
    for f in inbox.glob("*_radar_*.md"):
        post = frontmatter.load(f)
        lines = post.content.splitlines()
        title = next((ln.lstrip("# ").strip() for ln in lines if ln.strip()), f.stem)
        prose = "\n".join(
            ln for ln in lines if ln.strip() and not ln.lstrip().startswith(("#", ">"))
        ).strip()
        pub = str(post.get("published", ""))
        out.append({
            "title": title,
            "summary": prose[:800],
            "source": str(post.get("source", "")),
            "published": pub,
            "_dt": _parse_pub(pub) or datetime.fromtimestamp(f.stat().st_mtime, tz=UTC),
        })
    out.sort(key=lambda r: r["_dt"], reverse=True)
    for r in out:
        r.pop("_dt", None)
    return out[:limit]


_BRIEF_PROMPT = """Bạn là nhà phân tích cơ hội công nghệ. Dưới đây là tin công nghệ/AI mới nhất \
(tiêu đề + tóm tắt). Chỉ dựa trên các tin này (KHÔNG bịa), viết một bản brief tiếng Việt, markdown:

## Xu hướng nổi bật
3–5 gạch đầu dòng: điều gì đang tăng tốc / lặp lại nhiều nguồn.

## Vấn đề / nỗi đau mới phát sinh
3–5 gạch đầu dòng: pain point hoặc rủi ro chưa được giải quyết tốt.

## Ý tưởng kinh doanh
3–5 ý, mỗi ý 2–3 dòng: **Vấn đề giải quyết** · **Giải pháp** · **Khách hàng** · **Vì sao bây giờ**.

Ngắn gọn, cụ thể, ưu tiên ý khả thi cho cá nhân/đội nhỏ.

--- TIN ---
{digest}
"""


def synthesize_brief(vault: str | Path, *, limit: int = 40) -> dict:
    """Đọc tin radar gần đây → LLM sinh 1 trang 'Radar Brief — <date>' (status draft).

    Không có LLM/key → vẫn tạo trang stub liệt kê tin thô để người tự đọc (không sập).
    """
    from . import wiki

    recs = _recent_radar_records(vault, limit)
    if not recs:
        return {"error": "chưa có tin radar — chạy `sb radar crawl` trước"}
    digest = "\n".join(f"- {r['title']}: {r['summary']}" for r in recs)
    try:
        from . import llm
        out = llm.complete(_BRIEF_PROMPT.format(digest=digest))
        mode = "llm"
    except Exception as e:  # noqa: BLE001 — chưa cấu hình key / offline → stub
        logger.warning(f"radar brief: LLM lỗi ({e}) → stub")
        out = (
            "> [!note] LLM chưa cấu hình — đây là danh sách tin thô để bạn tự đọc.\n\n"
            + "\n".join(f"- **{r['title']}** — {r['summary']}" for r in recs)
        )
        mode = "stub"
    title = f"Radar Brief — {date.today().isoformat()}"
    res = wiki.save_page(vault, title, out)        # type=note, status=draft (chờ người duyệt)
    return {"title": title, "items": len(recs), "mode": mode, "action": res.get("action")}


_NOTES_PROMPT = """Bạn là nhà phân tích công nghệ người Việt. Phân tích theo phương pháp TÍN HIỆU, \
viết SÂU và CỤ THỂ — KHÔNG ép mọi tin thành ý tưởng kinh doanh (nhiều tin chỉ là thông tin).

Dưới đây là các tin (đánh số). Với MỖI tin, xuất 1 KHỐI bằng TIẾNG VIỆT, mở đầu bằng '### <số>', \
mỗi nhãn 1 dòng, GIỮ NGUYÊN nhãn:

### <số>
LOẠI: <thông tin|vấn đề|xu hướng|cơ hội>
TÓM TẮT: <2–3 câu thuật lại tin, trung thực>
PHÂN TÍCH: <4–6 câu đào sâu: bối cảnh, vì sao quan trọng, hệ quả/tác động, ai hưởng lợi hay chịu \
thiệt, điểm đáng theo dõi tiếp>
CHỦ ĐỀ: <1–3 chủ đề ngắn, phân tách bằng dấu phẩy; TÁI DÙNG giữa các tin cùng mảng>
LIÊN QUAN: <số thứ tự các tin KHÁC liên quan, vd '2, 5'; không có thì ghi '—'>
CƠ HỘI: <ý tưởng kinh doanh/sản phẩm cụ thể CHỈ khi LOẠI=cơ hội; nếu không ghi '—'>

Chỉ dựa trên tin, KHÔNG bịa số liệu/tên riêng. Đủ 6 nhãn cho mỗi tin.

{digest}
"""

_KINDS = {"thông tin", "vấn đề", "xu hướng", "cơ hội"}
_EMPTY = {"", "—", "-", "–", "none", "n/a", "không", "không có"}
_LABEL_KEY = {
    "LOẠI": "kind", "TÓM TẮT": "summary", "PHÂN TÍCH": "analysis",
    "CHỦ ĐỀ": "topics", "LIÊN QUAN": "related", "CƠ HỘI": "idea",
}


def _parse_note_analyses(text: str) -> dict[int, dict]:
    """Tách output LLM dạng khối '### <số>\\nLOẠI:..\\nPHÂN TÍCH:..' → {index: {kind,analysis,...}}.

    Trích từng nhãn tới nhãn kế (giá trị nhiều dòng OK). ``topics``/``related`` → list,
    ``idea`` rỗng/'—' → "" (tin không có cơ hội). ``kind`` chuẩn hoá về 1 trong _KINDS.
    """
    import re

    labels = "|".join(map(re.escape, _LABEL_KEY))
    out: dict[int, dict] = {}
    block_re = re.compile(
        r"(?ms)^\s*#{0,3}\s*(\d+)\s*[).:]?\s*\n(.*?)(?=^\s*#{0,3}\s*\d+\s*[).:]?\s*\n|\Z)"
    )
    field_re = re.compile(rf"(?ms)^\s*({labels})\s*[:：]\s*(.*?)(?=^\s*(?:{labels})\s*[:：]|\Z)")
    for bm in block_re.finditer(text):
        raw: dict[str, str] = {}
        for fm in field_re.finditer(bm.group(2)):
            raw[_LABEL_KEY[fm.group(1)]] = " ".join(fm.group(2).split())   # gộp xuống dòng
        if not raw:
            continue
        kind = next((k for k in _KINDS if k in raw.get("kind", "").lower()), "thông tin")
        idea = raw.get("idea", "").strip()
        topics = [t.strip() for t in re.split(r"[,;/]", raw.get("topics", "")) if t.strip()]
        out[int(bm.group(1))] = {
            "kind": kind,
            "summary": raw.get("summary", "").strip(),
            "analysis": raw.get("analysis", "").strip(),
            "topics": topics[:3],
            "related": [int(x) for x in re.findall(r"\d+", raw.get("related", ""))][:5],
            "idea": "" if idea.lower() in _EMPTY else idea,
        }
    return out


_KIND_BADGE = {
    "thông tin": "📄 Thông tin", "vấn đề": "⚠️ Vấn đề",
    "xu hướng": "📈 Xu hướng", "cơ hội": "💡 Cơ hội",
}


def _theme_title(topic: str) -> str:
    """Tên trang hub chủ đề (cũng là đích `[[wikilink]]`)."""
    from . import wiki

    return wiki.safe_title(f"Chủ đề — {topic.strip()}")


def _render_note(
    rec: dict, analysis: dict | None, today: str, related: list[str] | None = None,
) -> str:
    src, pub = rec["source"], rec["published"]
    a = analysis or {}
    related = related or []
    summary = a.get("summary") or rec["summary"] or (
        "_(feed không kèm tóm tắt — mở link nguồn để đọc đầy đủ)_"
    )
    kind = a.get("kind") or "thông tin"
    deep = a.get("analysis", "").strip()
    idea = a.get("idea", "").strip()
    topics = a.get("topics") or []
    lines = [
        "---",
        "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}]",
        f"source: {src}",
        f'published: "{pub}"' if pub else "published:",
        f"updated: {today}",
        "status: draft",
        "---",
        "",
        f"# {rec['title']}",
        "",
        f"> 📰 [Nguồn]({src})" + (f" · 📅 Đăng: {pub}" if pub else "")
        + f" · {_KIND_BADGE.get(kind, '📄 Thông tin')}",
        "",
        "## Tóm tắt",
        "",
        summary,
    ]
    if deep:                               # phần phân tích SÂU — phần thịt của note
        lines += ["", "## Phân tích", "", deep]
    if idea and kind == "cơ hội":          # CHỈ tin 'cơ hội' mới gắn ý tưởng KD
        lines += ["", "## 💡 Cơ hội kinh doanh", "", idea]
    if not analysis:
        lines += ["", "_(chưa phân tích — cần GEMINI_API_KEY hợp lệ rồi chạy `sb radar notes`)_"]
    if related:                            # wikilink GIỮA CÁC TIN (LLM chọn, nối thêm cosine sau)
        lines += ["", "## Liên quan", *[f"- [[{s}]]" for s in related]]
    if topics:                             # chủ đề → wikilink hub (nối tin cùng mảng)
        chips = " · ".join(f"[[{_theme_title(t)}|{t}]]" for t in topics)
        lines += ["", f"**Chủ đề:** {chips}"]
    return "\n".join(lines) + "\n"


def _build_theme_hubs(vault: str | Path, note_topics: dict[str, list[str]], today: str) -> int:
    """Mỗi chủ đề → 1 trang hub `Chủ đề — X` liệt kê tin liên quan (tích luỹ qua các lần chạy).

    Nhiều tin trỏ về 1 hub ⇒ backlink dày ⇒ chủ đề ĐANG NÓNG. Trả số hub đã ghi.
    """
    import re

    from . import wiki

    wdir = wiki.wiki_dir(vault)
    hubs: dict[str, dict] = {}
    for note, topics in note_topics.items():
        for t in topics:
            info = hubs.setdefault(_theme_title(t), {"display": t, "articles": set()})
            info["articles"].add(note)
    for stem, info in hubs.items():
        fp = wdir / f"{stem}.md"
        prev: set[str] = set()
        if fp.exists():                       # tích luỹ tin cũ → backlink phản ánh độ nóng dồn lại
            prev = set(re.findall(r"\[\[(Radar — [^\]|]+)", fp.read_text("utf-8")))
        arts = sorted(prev | info["articles"])
        body = [
            "---", "type: moc", "tags: [type/radar-theme]",
            f"updated: {today}", "status: draft", "---", "",
            f"# {info['display']}", "",
            "> 🧭 Chủ đề radar — tin liên quan tự gom. Backlink càng nhiều ⇒ càng nóng.", "",
            f"## Tin liên quan ({len(arts)})", "",
            *[f"- [[{a}]]" for a in arts],
        ]
        fp.write_text("\n".join(body) + "\n", encoding="utf-8")
    return len(hubs)


def _build_trending(
    vault: str | Path, note_topics: dict[str, list[str]],
    note_kind: dict[str, str], today: str,
) -> None:
    """Trang ảnh chụp 'Đang nổi cộm': chủ đề theo số tin + danh sách tin vấn đề/cơ hội."""
    from collections import Counter

    from . import wiki

    cnt: Counter[str] = Counter()
    disp: dict[str, str] = {}
    for topics in note_topics.values():
        for t in topics:
            stem = _theme_title(t)
            cnt[stem] += 1
            disp[stem] = t
    lines = [
        "---", "type: moc", "tags: [type/radar-trending]", f"updated: {today}", "---", "",
        f"# Bảng tin nổi cộm ({today})", "",
        "> Tự tổng hợp từ tin sát ngày. Chủ đề nhiều tin = đang nóng.", "",
        "## 🔥 Chủ đề nổi cộm", "",
    ]
    lines += (
        [f"- **{disp[s]}** — {c} tin · [[{s}]]" for s, c in cnt.most_common(10)]
        or ["_(chưa đủ dữ liệu)_"]
    )
    pains = [n for n, k in note_kind.items() if k in {"vấn đề", "cơ hội"}]
    lines += ["", "## ⚠️ Vấn đề / cơ hội đang nổi", ""]
    lines += [f"- [[{n}]] — *{note_kind[n]}*" for n in sorted(pains)] or ["_(không có)_"]
    (wiki.wiki_dir(vault) / "Bảng tin nổi cộm.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def synthesize_notes(
    vault: str | Path, *, limit: int = 10, analyze: bool = True, link: bool = True
) -> dict:
    """Tạo NHIỀU note (mỗi tin 1 file, ghi rõ nguồn + ngày đăng) trong _Wiki. 1 call LLM (batch).

    Mỗi tin được PHÂN LOẠI (thông tin/vấn đề/xu hướng/cơ hội) + 'vì sao đáng chú ý'; chỉ tin
    'cơ hội' mới gắn ý tưởng KD. Quota/offline → note vẫn ra (thiếu phân tích).
    Sau khi tạo: (1) hub `Chủ đề — X` gom tin cùng mảng, (2) trang 'Bảng tin nổi cộm' chụp chủ đề
    nóng + tin vấn đề, (3) ``link`` → cosine nối tin tương tự (evolve_neighbors, 0 LLM).
    """
    from . import capture, wiki

    recs = _recent_radar_records(vault, limit)
    if not recs:
        return {"error": "chưa có tin radar — chạy `sb radar crawl` trước"}
    analyses: dict[int, dict] = {}
    mode = "raw"
    if analyze:
        digest = "\n".join(
            f"{i + 1}. {r['title']} — {r['summary'][:600]}" for i, r in enumerate(recs)
        )
        try:
            from . import llm
            analyses = _parse_note_analyses(llm.complete(_NOTES_PROMPT.format(digest=digest)))
            mode = "llm" if analyses else "raw"
        except Exception as e:  # noqa: BLE001 — quota/offline → note thô, không phân tích
            logger.warning(f"radar notes: LLM lỗi ({e}) → note thô")
    today = date.today().isoformat()
    wdir = wiki.wiki_dir(vault)
    wdir.mkdir(parents=True, exist_ok=True)
    stems = [wiki.safe_title(f"Radar — {capture._slugify(r['title'], 50)}") for r in recs]
    created: list[str] = []
    note_topics: dict[str, list[str]] = {}
    note_kind: dict[str, str] = {}
    for i, r in enumerate(recs):
        a = analyses.get(i + 1)
        related = [                                  # LLM chỉ tin liên quan → wikilink giữa các tin
            stems[n - 1] for n in (a.get("related", []) if a else [])
            if 1 <= n <= len(stems) and n != i + 1
        ]
        fname = stems[i]
        (wdir / f"{fname}.md").write_text(_render_note(r, a, today, related), "utf-8")
        created.append(fname)
        if a:
            note_topics[fname] = a.get("topics") or []
            note_kind[fname] = a.get("kind") or "thông tin"
    hubs = 0
    if mode == "llm":                         # có phân tích → dựng hub chủ đề + bảng nổi cộm
        hubs = _build_theme_hubs(vault, note_topics, today)
        _build_trending(vault, note_topics, note_kind, today)
    wiki.rebuild_index(vault)
    wiki.log_event(vault, "radar", f"{len(created)} note", f"→ mode={mode} · {hubs} hub chủ đề")
    linked = 0
    if link:                                  # nối tin liên quan (cosine, 0 LLM); offline → bỏ qua
        for t in created:
            try:
                linked += len(wiki.evolve_neighbors(vault, t))
            except Exception:  # noqa: BLE001 — không có model/offline → không nối, không sập
                break
    return {
        "notes": len(created), "mode": mode, "hubs": hubs, "linked": linked, "titles": created,
    }
