"""Crawl RSS/Atom → 00_Inbox (lọc AI/IT, dedup link đã thấy, lọc ngày) + enrich tin ngắn."""

from __future__ import annotations

import json
import logging
import random
import re
import time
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


# Feed RSS/Atom MIỄN PHÍ — ưu tiên CÔNG NGHỆ MỚI / REPO HAY / PAPER HAY (bớt tin tức báo chí).
# Đã BỎ nguồn media-news (TechCrunch/VentureBeat/The Register/Smashing) để radar nghiêng về: dự án
# GitHub trending, sản phẩm Show HN, paper arXiv, blog release kỹ thuật của hãng. Tin lệch chủ đề
# còn sót bị _is_relevant() lọc. Sửa/thêm tuỳ ý; hoặc truyền feeds= / file feeds (1 URL/dòng).
DEFAULT_FEEDS: list[str] = [
    # --- PAPER ĐƯỢC CỘNG ĐỒNG BÌNH CHỌN (đặt ĐẦU: paper trùng arXiv thì giữ bản có số 👍) ---
    "https://huggingface.co/api/daily_papers?limit=100",    # JSON, xếp theo 👍
    # --- NGUỒN GỐC: blog của chính lab (thay vì đọc lại qua trang tổng hợp) ---
    "https://openai.com/news/rss.xml",
    "https://deepmind.google/blog/rss.xml",
    "https://research.google/blog/rss/",
    "https://www.microsoft.com/en-us/research/feed/",
    # --- NGƯỜI VIẾT CÓ CHỌN LỌC / PHÂN TÍCH ---
    "https://simonwillison.net/atom/entries/",          # dùng thử model/tool thật
    "https://www.interconnects.ai/feed",                # Nathan Lambert — model mở, post-training
    "https://www.latent.space/feed",                    # Latent Space + AINews
    "https://importai.substack.com/feed",               # Import AI — tuyển paper hằng tuần
    "https://www.quantamagazine.org/feed/",             # khoa học/toán (vẫn qua lọc AI/IT)
    # --- REPO HAY: GitHub Trending (dự án nổi bật trong ngày, RSS cộng đồng) ---
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/all.xml",         # trending mọi ngôn ngữ
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/python.xml",      # trending Python
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml",        # trending Rust
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml",  # trending TypeScript
    # --- CÔNG NGHỆ MỚI: sản phẩm/tool người ta vừa build ---
    "https://hnrss.org/show?points=50&count=50",         # Show HN (≥50đ) — dự án/tool mới ra mắt
    "https://hnrss.org/frontpage?points=100&count=50",    # Hacker News top (≥100đ; lọc lại AI/IT)
    # --- PAPER HAY: arXiv (nghiên cứu mới) ---
    "http://export.arxiv.org/rss/cs.AI",                # AI
    "http://export.arxiv.org/rss/cs.LG",                # machine learning
    "http://export.arxiv.org/rss/cs.CL",                # NLP / ngôn ngữ (LLM)
    "http://export.arxiv.org/rss/cs.CV",                # computer vision
    "http://export.arxiv.org/rss/cs.SE",                # software engineering
    "https://rss.arxiv.org/rss/cs.RO",                  # robotics / physical AI (export.* trả 403)
    # --- Model/phần cứng mới: blog kỹ thuật của hãng (ít PR) ---
    "https://huggingface.co/blog/feed.xml",             # Hugging Face — model/release mới
    "https://developer.nvidia.com/blog/feed/",          # NVIDIA — GPU/CUDA/kỹ thuật
    # --- Robot / Physical AI ---
    "https://spectrum.ieee.org/feeds/topic/robotics.rss",       # IEEE Spectrum Robotics
    "https://www.therobotreport.com/feed/",                     # The Robot Report
    "https://blogs.nvidia.com/blog/category/robotics/feed/",    # NVIDIA robotics (Isaac, Cosmos)
    # --- Bản tin AI hằng ngày (mỗi item = 1 tin đã tuyển; thêm 2026-12-09) ---
    "https://www.aiaffairs.com/feed/",                  # AI Affairs — có toàn văn (content:encoded)
    "https://digestai.news/rss.xml",                    # Digest AI — có thân bài, lẫn tin SEO
    "https://ai.info/rss/daily.xml",                    # ai.info The Daily — 5 tin/ngày
    "https://www.theneuron.ai/feed/",                   # The Neuron — teaser → enrich lấy bài
]


# Trần RIÊNG theo nguồn (khớp chuỗi con trong URL feed), áp cùng --max: lấy số NHỎ hơn.
# Đo 2026-12-23: arXiv 300 + DigestAI 50 trên 401 tin, trong khi kho chỉ có 10/41 paper được bình
# chọn trên HF đã tới lượt crawl. Feed arXiv không có tín hiệu chất lượng (50 tin đầu = tình cờ) →
# giảm; phần chất lượng lấy từ HF.
FEED_CAPS: dict[str, int] = {
    "arxiv.org/rss": 25,
    "digestai.news": 15,        # tổng hợp tự động, lẫn tin SEO
    "aiaffairs.com": 10,
    "huggingface.co/api/daily_papers": 40,
}

HF_MIN_UPVOTES = 5              # dưới ngưỡng thì chưa phải tín hiệu; mai đủ phiếu sẽ được lấy


def _feed_cap(url: str, max_items: int) -> int:
    """Trần tin của feed. ``max_items`` ≤ 0 (không giới hạn) → vẫn giữ trần riêng nếu có."""
    cap = next((n for frag, n in FEED_CAPS.items() if frag in url), 0)
    limits = [n for n in (cap, max_items) if n > 0]
    return min(limits) if limits else 0


def _parse_hf_daily(text: str) -> list[dict]:
    """JSON Hugging Face Daily Papers → item như _parse_feed, NHIỀU 👍 TRƯỚC. JSON hỏng → [].

    Link quy về arxiv.org/abs/<id> để dedup được với feed arXiv.
    """
    try:
        rows = json.loads(text)
    except ValueError as e:
        logger.warning(f"HF daily papers JSON lỗi: {e}")
        return []
    out: list[tuple[int, dict]] = []
    for row in rows if isinstance(rows, list) else []:
        paper = row.get("paper") or {}
        pid, title = paper.get("id"), (row.get("title") or paper.get("title") or "").strip()
        votes = int(paper.get("upvotes") or 0)
        if not pid or not title or votes < HF_MIN_UPVOTES:
            continue
        extra = f"👍 {votes} (Hugging Face Daily Papers)"
        if repo := paper.get("githubRepo"):
            extra += f" · code: {repo}"
        out.append((votes, {
            "title": " ".join(title.split()),
            "link": f"https://arxiv.org/abs/{pid}",
            "summary": f"{extra} — {paper.get('summary') or row.get('summary') or ''}",
            # ngày LÊN BẢNG, không phải ngày nộp: paper cũ vừa nổi vẫn là tin mới
            "published": paper.get("submittedOnDailyAt") or row.get("publishedAt") or "",
        }))
    out.sort(key=lambda t: t[0], reverse=True)
    return [item for _, item in out]


# Lọc chủ đề: CHỈ giữ tin AI / IT (phần mềm, hạ tầng, bảo mật, phần cứng máy tính). Khớp theo
# RANH GIỚI TỪ (\b) để 'ai' KHÔNG dính 'trains'/'available'… (chống false-positive). 0 LLM.
_TOPIC_TERMS = [
    r"a\.?i", "agi", "ml", "llms?", "genai", "gpt", "chatgpt", "openai", "anthropic",
    "claude", "gemini", "llama", "mistral", "deepmind", "deepseek", "huggingface",
    "machine learning", "deep learning", "neural", "transformers?", "diffusion",
    "generative", "multimodal", "nlp", "computer vision", "reinforcement learning",
    "embeddings?", "inference", r"fine-?tun\w*", r"pre-?train\w*", "benchmark", "datasets?",
    "agents?", "agentic", "rag", "models?", "chatbot",
    "software", "hardware", "developers?", "programming", "programmer", "coding",
    "code", "codebase", "apis?", "sdk", "framework", "library", "compiler", r"open-?source",
    "javascript", "typescript", "python", "rust", "golang", "kotlin", "webassembly",
    "cloud", "aws", "azure", "kubernetes", "docker", "container", "serverless",
    "database", "server", "linux", "unix", "windows", "macos", "android", "ios",
    "browser", "frontend", "backend", "devops", "saas",
    "cybersecurity", "infosec", "security", "hackers?", "hacking", "malware",
    "ransomware", "phishing", "spyware", "botnet", "encryption", r"cryptograph\w*",
    r"vulnerabilit\w+", "zero-day", "exploits?", r"breach\w*", "ddos", "firewall",
    "nvidia", "amd", "intel", "arm", "tsmc", "gpus?", "tpu", "cpu", "npu",
    "chips?", "silicon", "semiconductors?", "datacenter", "data center", r"supercomput\w+",
    r"quantum comput\w+", "robots?", "robotics", "autonomous", "automation",
    "humanoids?", "embodied", "physical ai", "vla",
    "blockchain", "crypto", "startups?",
]


_TOPIC_RE = re.compile(r"\b(?:" + "|".join(_TOPIC_TERMS) + r")\b", re.IGNORECASE)

# Raw phải giữ ĐỦ bài như capture._capture_web_page. Trần cũ 15.000 cắt giữa câu bài 23 KB
# 'The bitter lesson for agent memory' (2026-12-06). ponytail: trần này chỉ chặn trang rác khổng
# lồ; bài thật dài hơn → nâng trần.
_ARTICLE_MAX = 200_000
_LEGACY_CAP = 15_000

# Feed chỉ đưa ĐOẠN MỞ ĐẦU ('…', '[...]', 'Continue reading', 'appeared first on') dù dài > 200 ký
# tự — feed NVIDIA từng làm bài NIM Tuning chỉ còn 400 ký tự trong raw.
_TEASER_TAIL = re.compile(
    r"…|\.\.\.|\[(?:…|\.\.\.)\]|continue reading|read more|appeared first on", re.IGNORECASE)


def _looks_truncated(text: str, link: str = "") -> bool:
    """Tóm tắt chỉ là đoạn mở đầu → cần lấy bài gốc. arXiv bỏ qua: feed đã có abstract đầy đủ,
    còn trang abs toàn menu điều hướng."""
    if "arxiv.org/" in link:
        return False
    return bool(_TEASER_TAIL.search(text.rstrip()[-200:]))


def _is_relevant(*texts: str) -> bool:
    """True nếu tiêu đề/tóm tắt có ÍT NHẤT 1 từ khoá AI/IT → giữ; không có → tin lệch chủ đề, bỏ."""
    return bool(_TOPIC_RE.search(" ".join(t for t in texts if t)))


def _seen_path(vault: str | Path) -> Path:
    return Path(vault) / "_Wiki" / "_meta" / ".radar_seen.json"


def _load_seen(vault: str | Path) -> dict[str, None]:
    """Ledger link đã thấy — dict GIỮ THỨ TỰ chèn (recency) để prune đúng '5000 gần nhất'."""
    p = _seen_path(vault)
    if not p.exists():
        return {}
    try:
        return dict.fromkeys(json.loads(p.read_text(encoding="utf-8")))
    except Exception as e:  # noqa: BLE001 — ledger hỏng → coi như rỗng, không sập
        logger.warning(f"radar seen ledger lỗi: {e}")
        return {}


_SOURCE_LINE = re.compile(r"^source:[ \t]*(\S+)[ \t]*$", re.M)


def _inbox_sources(vault: str | Path) -> list[str]:
    """Link gốc (`source:`) của mọi tin radar ĐÃ lưu trong 00_Inbox, theo thứ tự ngày (tên file).

    Dedup không phụ thuộc ledger: `.radar_seen.json` là state máy, KHÔNG version (gitignore) →
    CI checkout mới / máy khác vẫn không nạp lại tin cũ. Ledger chỉ còn là cache nhanh.
    """
    out: list[str] = []
    for f in sorted((Path(vault) / "00_Inbox").glob("*_radar_*.md")):
        try:
            head = f.read_text(encoding="utf-8")[:1500]      # frontmatter nằm đầu file
        except OSError:
            continue
        if m := _SOURCE_LINE.search(head):
            out.append(m.group(1))
    return out


def _save_seen(vault: str | Path, seen: dict[str, None]) -> None:
    p = _seen_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    # Giữ 5000 link THÊM GẦN ĐÂY NHẤT (theo thứ tự chèn dict), KHÔNG theo bảng chữ cái: link mới
    # có alphabet thấp (vd 'a...') từng bị sorted()[-5000:] prune oan → re-crawl thành note trùng.
    p.write_text(json.dumps(list(seen)[-5000:], ensure_ascii=False), encoding="utf-8")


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
    off_topic: int = 0         # không phải AI/IT → bỏ (lọc chủ đề)
    failed_feeds: int = 0
    titles: list[str] = field(default_factory=list)
    # url → {status: ok|lỗi|rỗng, items: mục trong feed, new: tin lưu, dropped: chưa xét vì trần}
    per_feed: dict[str, dict] = field(default_factory=dict)


def feed_table(rep: RadarReport) -> str:
    """Bảng markdown sức khoẻ TỪNG nguồn của lượt crawl — feed chết/bị cắt nhiều lộ ra ngay."""
    lines = [f"# Radar — nguồn tin (lượt crawl {date.today().isoformat()})", "",
             "| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Chưa xét vì chạm trần |",
             "|---|:--:|--:|--:|--:|"]
    for url, r in rep.per_feed.items():
        mark = "✅" if r["status"] == "ok" else f"⚠️ {r['status']}"
        name = re.sub(r"^https?://(www\.)?", "", url)
        lines.append(f"| {name} | {mark} | {r['items']} | {r['new']} | {r['dropped']} |")
    return "\n".join(lines) + "\n"


def _fetch_feeds(feeds: list[str], concurrency: int) -> list[tuple[str, str | None]]:
    """Tải XML các feed SONG SONG (mỗi feed 1 domain → lịch sự, an toàn) → [(url, xml|None)].

    Học MediaCrawler: crawl đồng thời có kiểm soát. Feed lỗi → (url, None), không chặn feed khác.
    ``concurrency`` ≤ 1 hoặc ≤ 1 feed → chạy tuần tự.
    """
    from .. import capture

    def _one(u: str) -> tuple[str, str | None]:
        try:
            return u, capture._fetch_url(u)
        except Exception as e:  # noqa: BLE001 — 1 feed lỗi không chặn feed khác
            logger.warning(f"radar feed lỗi {u}: {e}")
            return u, None

    if concurrency <= 1 or len(feeds) <= 1:
        return [_one(u) for u in feeds]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=min(concurrency, len(feeds))) as ex:
        return list(ex.map(_one, feeds))


def crawl(
    vault: str | Path, *, feeds: list[str] | None = None,
    max_items: int = 15, dedup: bool = True, enrich: bool = False, enrich_min: int = 200,
    days: int | None = None, topic_filter: bool = True, concurrency: int = 5,
) -> RadarReport:
    """Fetch feeds → lưu tin MỚI vào 00_Inbox (tag `radar`). 0 LLM. Dedup theo link đã thấy.

    ``days``: chỉ giữ tin đăng trong N ngày gần đây (crawl SÁT NGÀY, bỏ tin lỗi thời evergreen
    mà feed kẹp vào). Tin không đọc được ngày → vẫn giữ. ``None``/≤0 = không lọc.
    Mỗi feed lấy tin MỚI NHẤT trước (sort theo ngày đăng) rồi mới cắt ``max_items``.

    ``topic_filter``: CHỈ giữ tin AI/IT (``_is_relevant``) — bỏ tin khoa học/chính trị/tài chính
    lệch chủ đề. Tắt bằng ``topic_filter=False`` nếu muốn lấy tất cả.

    ``enrich``: feed nào tóm tắt < ``enrich_min`` ký tự (HN/HF chỉ có tiêu đề) → tự fetch bài báo
    lấy nội dung thật. Graceful: paywall/timeout/chặn → giữ tóm tắt gốc, không sập.
    """
    from .. import capture

    feeds = feeds if feeds is not None else list(DEFAULT_FEEDS)
    seen: dict[str, None] = (
        {**dict.fromkeys(_inbox_sources(vault)), **_load_seen(vault)} if dedup else {})
    cutoff = datetime.now(UTC) - timedelta(days=days) if days and days > 0 else None
    rep = RadarReport(feeds=len(feeds))
    for _url, xml_text in _fetch_feeds(feeds, concurrency):   # tải feed song song, xử lý tuần tự
        if xml_text is None:                          # feed lỗi (đã log trong _fetch_feeds)
            rep.failed_feeds += 1
            rep.per_feed[_url] = {"status": "lỗi", "items": 0, "new": 0, "dropped": 0}
            continue
        if "/api/daily_papers" in _url:
            items = _parse_hf_daily(xml_text)     # đã xếp theo 👍 — KHÔNG xếp lại theo ngày
        else:
            items = capture._parse_feed(xml_text)
            items.sort(key=lambda it: _parse_pub(it.get("published", "")) or _MIN_DT, reverse=True)
        cap = _feed_cap(_url, max_items)
        stat = {"status": "ok" if items else "rỗng", "items": len(items), "new": 0, "dropped": 0}
        rep.per_feed[_url] = stat
        kept = 0
        for item in items:
            if cap and kept >= cap:               # 0 = không giới hạn; đếm phần chưa xét rồi dừng
                stat["dropped"] = sum(
                    1 for it in items[items.index(item):]
                    if not (dedup and (it.get("link") or it["title"]) in seen))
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
            if topic_filter and not _is_relevant(item["title"], summary):   # chỉ giữ AI/IT
                rep.off_topic += 1
                continue
            thin = len(summary) < enrich_min or _looks_truncated(summary, link)
            if enrich and thin and link.startswith("http"):
                try:                                          # tin thiếu nội dung → lấy từ bài báo
                    _, full = capture._strip_html(capture._fetch_url(link, timeout=10))
                    if len(full) > len(summary):
                        summary = full[:_ARTICLE_MAX]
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
            seen[key] = None
            rep.new_items += 1
            rep.titles.append(item["title"])
            kept += 1
            stat["new"] += 1
    if dedup:
        _save_seen(vault, seen)
    return rep


_CAPTURE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_radar_")


def _capture_dt(stem: str) -> datetime | None:
    """Ngày NẠP tin, đọc từ tên file `YYYY-MM-DD_radar_…` (crawl đặt tên theo ngày chạy).

    Thay cho mtime làm ngày dự phòng: mtime KHÔNG ổn định — CI checkout mới thì mọi file có mtime
    = lúc chạy. Đo radar-vault 2026-12-02: 1.699 tin GitHub Trending không có `published` → rơi về
    mtime → luôn "mới nhất" → chiếm trọn lô tổng hợp đêm nào cũng vậy (gom lại tới 15 lần dưới tên
    chủ đề khác nhau), còn 19.095 paper arXiv có ngày thật thì gần như không bao giờ được chọn.
    """
    m = _CAPTURE_RE.match(stem)
    if not m:
        return None
    try:
        return datetime.fromisoformat(m.group(1)).replace(tzinfo=UTC)
    except ValueError:
        return None


def _raw_record(f: Path) -> dict:
    """1 tin radar thô → {title, summary, source, published, file, _dt} (0 LLM).

    ``_dt`` = ngày đăng; thiếu → ngày nạp trong tên file; thiếu nốt → rất cũ. KHÔNG dùng mtime.
    """
    import frontmatter

    post = frontmatter.load(f)
    lines = post.content.splitlines()
    title = next((ln.lstrip("# ").strip() for ln in lines if ln.strip()), f.stem)
    prose = "\n".join(
        ln for ln in lines if ln.strip() and not ln.lstrip().startswith(("#", ">"))
    ).strip()
    pub = str(post.get("published", "") or "")
    return {
        "title": title,
        "summary": prose[:8000],          # gần như đầy đủ (tin đã enrich) cho AI phân tích sâu
        "source": str(post.get("source", "") or ""),
        "published": pub,
        "file": f.stem,                   # để topic note trỏ [[raw]] về tin gốc (truy nguồn)
        "_dt": _parse_pub(pub) or _capture_dt(f.stem) or _MIN_DT,
    }


def _recent_radar_records(vault: str | Path, limit: int) -> list[dict]:
    """Tin radar MỚI NHẤT theo NGÀY ĐĂNG → dict {title, summary, source, published}. 0 LLM.

    Sort theo ngày đăng (thiếu → ngày nạp trong tên file, KHÔNG phải mtime) → tin lỗi thời còn sót
    trong inbox bị đẩy xuống cuối. Dùng cho thống kê (term_trends, relink). Tổng hợp chủ đề KHÔNG
    chọn tin theo hàm này nữa mà theo hàng đợi trạng thái (`radar.queue.queue_records`).
    """
    inbox = Path(vault) / "00_Inbox"
    out = [_raw_record(f) for f in inbox.glob("*_radar_*.md")]
    out.sort(key=lambda r: r["_dt"], reverse=True)
    for r in out:
        r.pop("_dt", None)
    return out if limit <= 0 else out[:limit]   # limit ≤ 0 → lấy TẤT CẢ (không giới hạn)


def enrich_inbox(
    vault: str | Path, *, min_len: int = 400, max_chars: int = _ARTICLE_MAX,
    timeout: int = 12, limit: int | None = None, force: bool = False, sleep_sec: float = 0.5,
) -> dict:
    """Bù nội dung: tin radar nào nội dung < ``min_len`` → fetch lại TRANG GỐC lấy nội dung đầy đủ.

    Ghi đè phần thân note trong 00_Inbox (giữ frontmatter + tiêu đề + dòng Nguồn). Chỉ cập nhật khi
    nội dung mới DÀI HƠN (không làm tệ đi). ``force``: fetch lại MỌI tin (kể cả đã dài) để làm sạch
    nội dung cũ lẫn nav/menu. Graceful: fetch lỗi → giữ nguyên. Trả số đã bù/lỗi.

    ``sleep_sec``: nghỉ ngẫu nhiên 0..sleep_sec giây GIỮA các lần fetch (học MediaCrawler) → lịch
    sự, đỡ bị rate-limit/chặn. 0 = không nghỉ (test).
    """
    import frontmatter

    from .. import capture

    inbox = Path(vault) / "00_Inbox"
    files = sorted(inbox.glob("*_radar_*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    if limit:
        files = files[:limit]
    res = {"checked": 0, "enriched": 0, "failed": 0}
    for f in files:
        post = frontmatter.load(f)
        lines = post.content.splitlines()
        prose = "\n".join(
            ln for ln in lines
            if ln.strip() and not ln.startswith("#") and not ln.lstrip().startswith(">")
        ).strip()
        src = str(post.get("source", ""))
        head_i = next((i for i, ln in enumerate(lines) if ln.lstrip().startswith(">")), 0)
        stored = "\n".join(lines[head_i + 1:]).strip()
        legacy_cut = _LEGACY_CAP - 300 <= len(stored) <= _LEGACY_CAP   # bị trần cũ cắt cụt
        if not force and len(prose) >= min_len and not legacy_cut \
                and not _looks_truncated(prose, src):   # đã đủ nội dung → bỏ qua
            continue
        res["checked"] += 1
        if not src.startswith("http"):
            continue
        if sleep_sec > 0:                          # lịch sự: giãn cách giữa các lần fetch
            time.sleep(random.uniform(0, sleep_sec))
        try:
            _, full = capture._strip_html(capture._fetch_url(src, timeout=timeout))
        except Exception as e:  # noqa: BLE001 — paywall/timeout/chặn → giữ nguyên
            res["failed"] += 1
            logger.warning(f"radar enrich lỗi {src}: {e}")
            continue
        full = full.strip()[:max_chars]
        if len(full) < 200:                        # fetch ra gần rỗng → giữ nguyên
            continue
        if not force and len(full) <= len(prose):  # không dài hơn → không ghi đè
            continue
        title_line = next((ln for ln in lines if ln.startswith("# ")), f"# {f.stem}")
        head_line = next((ln for ln in lines if ln.lstrip().startswith(">")), "")
        parts = [title_line, ""] + ([head_line, ""] if head_line else []) + [full]
        post.content = "\n".join(parts).strip() + "\n"
        f.write_text(frontmatter.dumps(post), encoding="utf-8")
        res["enriched"] += 1
    return res
