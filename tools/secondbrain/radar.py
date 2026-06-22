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
            "file": f.stem,                   # để topic note trỏ [[raw]] về tin gốc (truy nguồn)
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


_NOTES_PROMPT = """Bạn là biên tập viên công nghệ người Việt, xây "bộ não" tri thức. Dưới đây là \
các tin (đánh số, phần lớn tiếng Anh). NHIỆM VỤ: GOM tin liên quan thành các CHỦ ĐỀ rồi viết note \
tổng hợp cho mỗi chủ đề — KHÔNG chép lại từng tin.

TỰ QUYẾT số lượng note: tin lẻ có thể đứng riêng; nhiều tin cùng mảng gộp 1 note; 1 tin có thể \
xuất hiện ở >1 chủ đề nếu hợp lý. Phủ hết các tin đáng chú ý.

Với MỖI chủ đề, xuất 1 KHỐI bằng TIẾNG VIỆT, mở đầu bằng '### <Tên chủ đề ngắn>', mỗi nhãn 1 dòng:

### <Tên chủ đề ngắn, cụ thể>
BÀI: <số thứ tự các tin thuộc chủ đề, vd 2, 5, 9>
LOẠI: <thông tin|vấn đề|xu hướng|cơ hội>
TỔNG HỢP: <4–8 câu: bức tranh chung qua các tin này, điểm chung/khác biệt, diễn biến, liên hệ>
Ý NGHĨA: <vì sao đáng chú ý / hệ quả>
CƠ HỘI: <ý tưởng kinh doanh/sản phẩm cụ thể CHỈ khi LOẠI=cơ hội; nếu không ghi '—'>

Chỉ dựa trên tin, KHÔNG bịa số liệu/tên riêng.

{digest}
"""

_KINDS = {"thông tin", "vấn đề", "xu hướng", "cơ hội"}
_EMPTY = {"", "—", "-", "–", "none", "n/a", "không", "không có"}
_CLUSTER_LABELS = {
    "BÀI": "articles", "LOẠI": "kind", "TỔNG HỢP": "synthesis",
    "Ý NGHĨA": "significance", "CƠ HỘI": "idea",
}


def _parse_clusters(text: str, n_articles: int) -> list[dict]:
    """Tách output LLM dạng khối '### <chủ đề>\\nBÀI:..\\nTỔNG HỢP:..' → list cluster.

    Mỗi cluster: {title, articles:[int đã lọc 1..n], kind, synthesis, significance, idea}.
    AI tự quyết số cluster (gộp/tách tuỳ ý) → wiki là lớp tổng hợp, không phải bản sao 1:1.
    """
    import re

    labels = "|".join(map(re.escape, _CLUSTER_LABELS))
    block_re = re.compile(r"(?ms)^\s*#{1,6}\s+(.+?)\s*$\n(.*?)(?=^\s*#{1,6}\s+|\Z)")
    field_re = re.compile(rf"(?ms)^\s*({labels})\s*[:：]\s*(.*?)(?=^\s*(?:{labels})\s*[:：]|\Z)")
    out: list[dict] = []
    for bm in block_re.finditer(text):
        title = bm.group(1).strip().strip("*").strip()
        if not title or title.upper() in _CLUSTER_LABELS:
            continue
        raw: dict[str, str] = {}
        for fm in field_re.finditer(bm.group(2)):
            raw[_CLUSTER_LABELS[fm.group(1)]] = " ".join(fm.group(2).split())
        arts = [int(x) for x in re.findall(r"\d+", raw.get("articles", ""))]
        arts = [a for a in dict.fromkeys(arts) if 1 <= a <= n_articles][:12]
        if not raw.get("synthesis") and not arts:
            continue
        kind = next((k for k in _KINDS if k in raw.get("kind", "").lower()), "thông tin")
        idea = raw.get("idea", "").strip()
        out.append({
            "title": title[:80],
            "articles": arts,
            "kind": kind,
            "synthesis": raw.get("synthesis", "").strip(),
            "significance": raw.get("significance", "").strip(),
            "idea": "" if idea.lower() in _EMPTY else idea,
        })
    return out


_KIND_BADGE = {
    "thông tin": "📄 Thông tin", "vấn đề": "⚠️ Vấn đề",
    "xu hướng": "📈 Xu hướng", "cơ hội": "💡 Cơ hội",
}


def _cite(r: dict) -> str:
    """1 dòng nguồn trong '## Nguồn': [[raw|tiêu đề]] · link · ngày → truy nguồn được."""
    cite = f"- [[{r['file']}|{r['title']}]]"
    if r.get("source"):
        cite += f" · [link]({r['source']})"
    if r.get("published"):
        cite += f" · 📅 {r['published']}"
    return cite


def _render_raw_note(rec: dict, today: str) -> str:
    """Fallback offline/không-LLM: note thô 1 tin (giữ thông tin, chưa tổng hợp)."""
    src, pub = rec["source"], rec["published"]
    lines = [
        "---", "type: note", "tags: [type/radar, domain/tech]",
        f"source: {src}", f'published: "{pub}"' if pub else "published:",
        f"updated: {today}", "status: draft", "---", "",
        f"# {rec['title']}", "",
        f"> 📰 [Nguồn]({src})" + (f" · 📅 Đăng: {pub}" if pub else ""), "",
        "## Tóm tắt", "", rec["summary"] or "_(mở link nguồn để đọc đầy đủ)_", "",
        "_(chưa phân tích — cần GEMINI_API_KEY hợp lệ rồi chạy `sb radar notes`)_",
    ]
    return "\n".join(lines) + "\n"


def _upsert_topic_note(wdir: Path, stem: str, c: dict, srcs: list[dict], today: str) -> str:
    """Ghi/CẬP NHẬT 1 topic note. Chủ đề đã có → GỘP nguồn cũ + làm mới tổng hợp + bump ngày.

    → wiki "sống": tin cũ không bị bỏ, chủ đề tái xuất được cập nhật thay vì tạo trùng.
    Trả 'add' (mới) hoặc 'update' (đã tồn tại).
    """
    import re

    fp = wdir / f"{stem}.md"
    kind = c["kind"]
    cites = [_cite(r) for r in srcs]
    seen = {r["file"] for r in srcs}
    action = "add"
    if fp.exists():                          # gộp nguồn cũ (giữ tin lịch sử của chủ đề)
        action = "update"
        old = fp.read_text(encoding="utf-8")
        for m in re.finditer(r"^- \[\[(\d{4}-\d{2}-\d{2}_radar_[^\]|]+)\|.*$", old, re.M):
            if m.group(1) not in seen:
                seen.add(m.group(1))
                cites.append(m.group(0))
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    note = "🔄 Cập nhật" if action == "update" else "🆕 Mới"
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}]",
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {c['title']}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 {note} {today}", "",
        "## Tổng hợp", "", c["synthesis"] or "_(chưa có)_",
    ]
    if c["significance"]:
        lines += ["", "## Vì sao đáng chú ý", "", c["significance"]]
    if c["idea"] and kind == "cơ hội":
        lines += ["", "## 💡 Cơ hội kinh doanh", "", c["idea"]]
    lines += ["", f"## Nguồn ({len(cites)})", *cites]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return action


def _build_trending_topics(
    vault: str | Path, topics: list[tuple[str, str, int]], today: str,
) -> None:
    """Trang 'Bảng tin nổi cộm': topic note xếp theo SỐ NGUỒN (nóng) + tin vấn đề/cơ hội.

    Ghi đè mỗi lần chạy → luôn là ảnh chụp HIỆN TẠI (tin mới đẩy chủ đề lên đầu).
    """
    from . import wiki

    hot = sorted(topics, key=lambda x: x[2], reverse=True)
    lines = [
        "---", "type: moc", "tags: [type/radar-trending]", f"updated: {today}", "---", "",
        f"# Bảng tin nổi cộm ({today})", "",
        "> Tự tổng hợp từ tin sát ngày. Chủ đề nhiều nguồn = đang nóng.", "",
        "## 🔥 Chủ đề theo độ nóng", "",
    ]
    lines += [f"- [[{s}]] — {n} nguồn · *{k}*" for s, k, n in hot] or ["_(chưa đủ dữ liệu)_"]
    pains = [(s, k) for s, k, _ in topics if k in {"vấn đề", "cơ hội"}]
    lines += ["", "## ⚠️ Vấn đề / cơ hội đang nổi", ""]
    lines += [f"- [[{s}]] — *{k}*" for s, k in sorted(pains)] or ["_(không có)_"]
    (wiki.wiki_dir(vault) / "Bảng tin nổi cộm.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def synthesize_notes(
    vault: str | Path, *, limit: int = 25, analyze: bool = True, link: bool = True
) -> dict:
    """Đọc tin radar gần đây → AI GOM thành topic note tổng hợp (tự quyết số lượng). 1 call LLM.

    Có LLM: cluster → mỗi chủ đề 1 note (tổng hợp + nguồn truy vết [[raw]]). Chủ đề tái xuất được
    CẬP NHẬT (gộp nguồn cũ + làm mới tổng hợp) thay vì tạo trùng → wiki luôn mới, tin cũ bồi đắp.
    Trang 'Bảng tin nổi cộm' chụp chủ đề nóng. ``link`` → cosine nối topic note tương tự (0 LLM).
    Offline/quota → fallback note thô 1 tin (giữ thông tin).
    """
    from . import capture, wiki

    recs = _recent_radar_records(vault, limit)
    if not recs:
        return {"error": "chưa có tin radar — chạy `sb radar crawl` trước"}
    clusters: list[dict] = []
    mode = "raw"
    if analyze:
        digest = "\n".join(
            f"{i + 1}. {r['title']} — {r['summary'][:500]}" for i, r in enumerate(recs)
        )
        try:
            from . import llm
            raw = llm.complete(_NOTES_PROMPT.format(digest=digest))
            clusters = _parse_clusters(raw, len(recs))
            mode = "llm" if clusters else "raw"
        except Exception as e:  # noqa: BLE001 — quota/offline → fallback note thô
            logger.warning(f"radar notes: LLM lỗi ({e}) → note thô")
    today = date.today().isoformat()
    wdir = wiki.wiki_dir(vault)
    wdir.mkdir(parents=True, exist_ok=True)
    created: list[str] = []
    updated = 0
    if mode == "llm":                         # gom chủ đề → topic note (upsert: mới/cập nhật)
        topics_meta: list[tuple[str, str, int]] = []
        for c in clusters:
            stem = wiki.safe_title(f"Radar — {c['title']}")
            srcs = [recs[i - 1] for i in c["articles"]]
            if _upsert_topic_note(wdir, stem, c, srcs, today) == "update":
                updated += 1
            created.append(stem)
            topics_meta.append((stem, c["kind"], len(srcs)))
        _build_trending_topics(vault, topics_meta, today)
    else:                                     # fallback: note thô 1 tin (giữ thông tin)
        for r in recs:
            stem = wiki.safe_title(f"Radar — {capture._slugify(r['title'], 50)}")
            (wdir / f"{stem}.md").write_text(_render_raw_note(r, today), "utf-8")
            created.append(stem)
    wiki.rebuild_index(vault)
    wiki.log_event(vault, "radar", f"{len(created)} note", f"→ mode={mode} · {updated} cập nhật")
    linked = 0
    if link and mode == "llm":                # nối topic note tương tự (cosine); offline → bỏ
        for t in created:
            try:
                linked += len(wiki.evolve_neighbors(vault, t))
            except Exception:  # noqa: BLE001 — không có model/offline → không nối, không sập
                break
    return {
        "notes": len(created), "mode": mode, "updated": updated,
        "linked": linked, "titles": created,
    }
