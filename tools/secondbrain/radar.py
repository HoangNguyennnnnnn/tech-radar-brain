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
from datetime import date
from pathlib import Path

logger = logging.getLogger("secondbrain.radar")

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
    failed_feeds: int = 0
    titles: list[str] = field(default_factory=list)


def crawl(
    vault: str | Path, *, feeds: list[str] | None = None,
    max_items: int = 15, dedup: bool = True, enrich: bool = False, enrich_min: int = 200,
) -> RadarReport:
    """Fetch feeds → lưu tin MỚI vào 00_Inbox (tag `radar`). 0 LLM. Dedup theo link đã thấy.

    ``enrich``: feed nào tóm tắt < ``enrich_min`` ký tự (HN/HF chỉ có tiêu đề) → tự fetch bài báo
    lấy nội dung thật. Graceful: paywall/timeout/chặn → giữ tóm tắt gốc, không sập.
    """
    from . import capture

    feeds = feeds if feeds is not None else list(DEFAULT_FEEDS)
    seen = _load_seen(vault) if dedup else set()
    rep = RadarReport(feeds=len(feeds))
    for feed_url in feeds:
        try:
            xml_text = capture._fetch_url(feed_url)
        except Exception as e:  # noqa: BLE001 — 1 feed lỗi không chặn các feed khác
            logger.warning(f"radar feed lỗi {feed_url}: {e}")
            rep.failed_feeds += 1
            continue
        for item in capture._parse_feed(xml_text)[:max_items]:
            link = item.get("link") or ""
            key = link or item["title"]
            if dedup and key in seen:
                rep.skipped += 1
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
    if dedup:
        _save_seen(vault, seen)
    return rep


def _recent_radar_records(vault: str | Path, limit: int) -> list[dict]:
    """Tin radar mới nhất (theo mtime) → dict {title, summary, source, published}. 0 LLM."""
    import frontmatter

    inbox = Path(vault) / "00_Inbox"
    files = sorted(inbox.glob("*_radar_*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    out: list[dict] = []
    for f in files[:limit]:
        post = frontmatter.load(f)
        lines = post.content.splitlines()
        title = next((ln.lstrip("# ").strip() for ln in lines if ln.strip()), f.stem)
        prose = "\n".join(
            ln for ln in lines if ln.strip() and not ln.lstrip().startswith(("#", ">"))
        ).strip()
        out.append({
            "title": title,
            "summary": prose[:800],
            "source": str(post.get("source", "")),
            "published": str(post.get("published", "")),
        })
    return out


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


_NOTES_PROMPT = """Bạn là biên tập viên công nghệ người Việt. Dưới đây là các tin (đánh số), \
phần lớn bằng tiếng Anh. Với MỖI tin, viết ĐÚNG 1 DÒNG bằng TIẾNG VIỆT theo mẫu (3 phần, \
ngăn bằng dấu '||', GIỮ NGUYÊN nhãn):
<số>| TÓM TẮT: <2–3 câu tiếng Việt tóm tắt bài báo, trung thực> || VẤN ĐỀ: <nỗi đau/khoảng \
trống tin hé lộ> || Ý TƯỞNG: <một ý tưởng kinh doanh/sản phẩm cụ thể cho cá nhân hoặc đội nhỏ>
Chỉ dựa trên tin, KHÔNG bịa số liệu/tên riêng. Mỗi tin đúng 1 dòng, không thêm dòng nào khác.

{digest}
"""

_FIELDS = (("TÓM TẮT", "summary"), ("VẤN ĐỀ", "problem"), ("Ý TƯỞNG", "idea"))


def _parse_note_analyses(text: str) -> dict[int, dict[str, str]]:
    """Tách output LLM '<số>| TÓM TẮT:.. || VẤN ĐỀ:.. || Ý TƯỞNG:..' → {index: {field: text}}.

    Linh hoạt: chấp nhận thiếu nhãn (gán theo thứ tự) và dấu phân cách đầu dòng khác nhau.
    """
    import re

    out: dict[int, dict[str, str]] = {}
    for line in text.splitlines():
        m = re.match(r"\s*(\d+)\s*[|.)\-:]\s*(.+)", line)
        if not m:
            continue
        parts = [p.strip() for p in m.group(2).split("||") if p.strip()]
        rec: dict[str, str] = {}
        for j, part in enumerate(parts):
            key = _FIELDS[j][1] if j < len(_FIELDS) else None
            for label, fkey in _FIELDS:           # nhãn tường minh thắng thứ tự
                mm = re.match(rf"\s*{label}\s*[:：]\s*(.+)", part, re.IGNORECASE)
                if mm:
                    key, part = fkey, mm.group(1).strip()
                    break
            if key:
                rec[key] = part
        if rec:
            out[int(m.group(1))] = rec
    return out


def _render_note(rec: dict, analysis: dict[str, str] | None, today: str) -> str:
    src, pub = rec["source"], rec["published"]
    analysis = analysis or {}
    summary = analysis.get("summary") or rec["summary"] or (
        "_(feed không kèm tóm tắt — mở link nguồn để đọc đầy đủ)_"
    )
    problem, idea = analysis.get("problem", "").strip(), analysis.get("idea", "").strip()
    if problem or idea:
        block = []
        if problem:
            block.append(f"**🎯 Vấn đề / nỗi đau:** {problem}")
        if idea:
            block.append(f"**💡 Ý tưởng kinh doanh:** {idea}")
        analysis_md = "\n\n".join(block)
    else:
        analysis_md = "_(chưa phân tích — cần GEMINI_API_KEY hợp lệ rồi chạy lại `sb radar notes`)_"
    lines = [
        "---",
        "type: note",
        "tags: [type/radar, domain/tech]",
        f"source: {src}",
        f'published: "{pub}"' if pub else "published:",
        f"updated: {today}",
        "status: draft",
        "---",
        "",
        f"# {rec['title']}",
        "",
        f"> 📰 [Nguồn]({src})" + (f" · 📅 Đăng: {pub}" if pub else ""),
        "",
        "## Tóm tắt bài báo",
        "",
        summary,
        "",
        "## Vấn đề & ý tưởng kinh doanh",
        "",
        analysis_md,
    ]
    return "\n".join(lines) + "\n"


def synthesize_notes(
    vault: str | Path, *, limit: int = 10, analyze: bool = True, link: bool = True
) -> dict:
    """Tạo NHIỀU note (mỗi tin 1 file, ghi rõ nguồn + ngày đăng) trong _Wiki. 1 call LLM (batch).

    LLM thêm 1 dòng 'vấn đề >> ý tưởng KD' mỗi tin. Quota/offline → note vẫn ra (thiếu phân tích).
    ``link``: sau khi tạo, tự nối các tin LIÊN QUAN bằng cosine (evolve_neighbors, 0 LLM) → graph
    radar gom cụm theo chủ đề.
    """
    from . import capture, wiki

    recs = _recent_radar_records(vault, limit)
    if not recs:
        return {"error": "chưa có tin radar — chạy `sb radar crawl` trước"}
    analyses: dict[int, str] = {}
    mode = "raw"
    if analyze:
        digest = "\n".join(
            f"{i + 1}. {r['title']} — {r['summary'][:400]}" for i, r in enumerate(recs)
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
    created: list[str] = []
    for i, r in enumerate(recs):
        fname = wiki.safe_title(f"Radar — {capture._slugify(r['title'], 50)}")
        (wdir / f"{fname}.md").write_text(_render_note(r, analyses.get(i + 1), today), "utf-8")
        created.append(fname)
    wiki.rebuild_index(vault)
    wiki.log_event(vault, "radar", f"{len(created)} note", f"→ mode={mode}")
    linked = 0
    if link:                                  # nối tin liên quan (cosine, 0 LLM); offline → bỏ qua
        for t in created:
            try:
                linked += len(wiki.evolve_neighbors(vault, t))
            except Exception:  # noqa: BLE001 — không có model/offline → không nối, không sập
                break
    return {"notes": len(created), "mode": mode, "linked": linked, "titles": created}
