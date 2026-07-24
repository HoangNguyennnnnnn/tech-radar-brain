"""Tech-Radar — tự hút tin công nghệ/AI (RSS) → 00_Inbox → gom note 2 lớp theo chủ đề.

Vòng lặp đêm (GitHub Action):
  1. `radar.crawl()`  — fetch các feed RSS/Atom MIỄN PHÍ → lưu tin MỚI vào 00_Inbox (0 LLM).
     Chống lặp bằng ledger link đã thấy (`_Wiki/_meta/.radar_seen.json`) → mỗi tin chỉ nạp 1 lần.
  2. `radar.synthesize_notes()` — Gemini GOM tin thành chủ đề 2 lớp: note TÓM TẮT (Điểm chính)
     ↔ note CHI TIẾT (kho tích luỹ). CHỈ thông tin, không ý tưởng KD.

Hợp pháp + $0: chỉ dùng RSS/Atom (kênh feed công khai), KHÔNG scrape HTML thẳng.
"""

from __future__ import annotations

import json
import logging
import os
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
    # --- REPO HAY: GitHub Trending (dự án nổi bật trong ngày, RSS cộng đồng) ---
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/all.xml",         # trending mọi ngôn ngữ
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/python.xml",      # trending Python
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml",        # trending Rust
    "https://mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml",  # trending TypeScript
    # --- CÔNG NGHỆ MỚI: sản phẩm/tool người ta vừa build ---
    "https://hnrss.org/show?points=50",                 # Show HN (≥50đ) — dự án/tool mới ra mắt
    "https://hnrss.org/frontpage?points=100",           # Hacker News top (≥100đ; lọc lại AI/IT)
    # --- PAPER HAY: arXiv (nghiên cứu mới) ---
    "http://export.arxiv.org/rss/cs.AI",                # AI
    "http://export.arxiv.org/rss/cs.LG",                # machine learning
    "http://export.arxiv.org/rss/cs.CL",                # NLP / ngôn ngữ (LLM)
    "http://export.arxiv.org/rss/cs.CV",                # computer vision
    "http://export.arxiv.org/rss/cs.SE",                # software engineering
    # --- Model/phần cứng mới: blog kỹ thuật của hãng (ít PR) ---
    "https://huggingface.co/blog/feed.xml",             # Hugging Face — model/release mới
    "https://developer.nvidia.com/blog/feed/",          # NVIDIA — GPU/CUDA/kỹ thuật
]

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
    "blockchain", "crypto", "startups?",
]
_TOPIC_RE = re.compile(r"\b(?:" + "|".join(_TOPIC_TERMS) + r")\b", re.IGNORECASE)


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


def _fetch_feeds(feeds: list[str], concurrency: int) -> list[tuple[str, str | None]]:
    """Tải XML các feed SONG SONG (mỗi feed 1 domain → lịch sự, an toàn) → [(url, xml|None)].

    Học MediaCrawler: crawl đồng thời có kiểm soát. Feed lỗi → (url, None), không chặn feed khác.
    ``concurrency`` ≤ 1 hoặc ≤ 1 feed → chạy tuần tự.
    """
    from . import capture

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
    from . import capture

    feeds = feeds if feeds is not None else list(DEFAULT_FEEDS)
    seen: dict[str, None] = _load_seen(vault) if dedup else {}
    cutoff = datetime.now(UTC) - timedelta(days=days) if days and days > 0 else None
    rep = RadarReport(feeds=len(feeds))
    for _url, xml_text in _fetch_feeds(feeds, concurrency):   # tải feed song song, xử lý tuần tự
        if xml_text is None:                          # feed lỗi (đã log trong _fetch_feeds)
            rep.failed_feeds += 1
            continue
        items = capture._parse_feed(xml_text)
        items.sort(key=lambda it: _parse_pub(it.get("published", "")) or _MIN_DT, reverse=True)
        kept = 0
        for item in items:
            if max_items and kept >= max_items:   # max_items ≤ 0 → không giới hạn số tin/feed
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
            if enrich and len(summary) < enrich_min and link.startswith("http"):
                try:                                          # tin thiếu nội dung → lấy từ bài báo
                    _, full = capture._strip_html(capture._fetch_url(link, timeout=10))
                    if len(full) > len(summary):
                        summary = full[:15000]                # lấy gần như toàn bài, không cắt cụt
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
            "summary": prose[:8000],          # gần như đầy đủ (tin đã enrich) cho AI phân tích sâu
            "source": str(post.get("source", "")),
            "published": pub,
            "file": f.stem,                   # để topic note trỏ [[raw]] về tin gốc (truy nguồn)
            "_dt": _parse_pub(pub) or datetime.fromtimestamp(f.stat().st_mtime, tz=UTC),
        })
    out.sort(key=lambda r: r["_dt"], reverse=True)
    for r in out:
        r.pop("_dt", None)
    return out if limit <= 0 else out[:limit]   # limit ≤ 0 → lấy TẤT CẢ (không giới hạn)


def enrich_inbox(
    vault: str | Path, *, min_len: int = 400, max_chars: int = 15000,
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

    from . import capture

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
        if not force and len(prose) >= min_len:    # đã đủ nội dung → bỏ qua (trừ khi --force)
            continue
        res["checked"] += 1
        src = str(post.get("source", ""))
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


_NOTES_PROMPT = """Bạn là biên tập viên tin công nghệ/AI người Việt, xây "bộ não" giúp người đọc \
NẮM THÔNG TIN nhanh và chính xác. CHỈ tổng hợp THÔNG TIN — KHÔNG gợi ý ý tưởng kinh doanh, KHÔNG \
lời khuyên hay chiến lược. Dưới đây là các tin (đánh số, phần lớn tiếng Anh).

NHIỆM VỤ: GOM tin liên quan thành các CHỦ ĐỀ (tự quyết số lượng; tin lẻ đứng riêng được, nhiều tin \
cùng mảng gộp 1 chủ đề, 1 tin có thể ở >1 chủ đề). Mỗi chủ đề viết TIẾNG VIỆT, mở đầu \
'### <Tên chủ đề>', mỗi nhãn xuống dòng riêng (nội dung có thể nhiều dòng / nhiều gạch đầu dòng):

### <Tên chủ đề ngắn, cụ thể>
BÀI: <số thứ tự các tin thuộc chủ đề, vd 2, 5, 9>
LOẠI: <thông tin|xu hướng|vấn đề|nghiên cứu>
TỪ KHOÁ: <3–6 tên riêng/công nghệ NGẮN nổi bật trong chủ đề, cách nhau dấu phẩy — vd: OpenAI, \
Claude Code, AI Agent, GhostApproval. Dùng làm alias nối wiki-link giữa các trang>
ĐIỂM CHÍNH:
- <3–6 gạch đầu dòng CÔ ĐỌNG NHẤT: ý cốt lõi, số liệu, tên công ty/sản phẩm — đủ để nắm tin ngay \
mà chưa cần đọc thêm>
CHI TIẾT:
<bản tổng hợp ĐẦY ĐỦ, mạch lạc (nhiều đoạn / gạch đầu dòng) cho người muốn hiểu sâu: bối cảnh, \
diễn biến, số liệu, các bên liên quan, công nghệ/sản phẩm cụ thể, điều đáng theo dõi tiếp>

ĐIỂM CHÍNH = bản RÚT GỌN; CHI TIẾT = bản ĐẦY ĐỦ của cùng chủ đề. Chỉ dựa trên tin, KHÔNG bịa số \
liệu/tên riêng, KHÔNG đưa ý tưởng hay lời khuyên kinh doanh.

{digest}
"""

_KINDS = {"thông tin", "xu hướng", "vấn đề", "nghiên cứu"}
_EMPTY = {"", "—", "-", "–", "none", "n/a", "không", "không có"}
_CLUSTER_LABELS = {
    "BÀI": "articles", "LOẠI": "kind",
    # cả 2 chính tả — LLM hay tự "chuẩn hoá" KHOÁ → KHÓA dù prompt viết KHOÁ
    "TỪ KHOÁ": "keywords", "TỪ KHÓA": "keywords",
    "ĐIỂM CHÍNH": "points", "CHI TIẾT": "detail",
}
_PROSE_KEYS = ("points", "detail")
# Hậu tố tên trang chi tiết: 'Radar — X' (tóm tắt) ↔ 'Radar — X (chi tiết)' (bản đầy đủ).
_DETAIL_SUFFIX = " (chi tiết)"
# Cổng ngữ nghĩa cho auto-wikilink radar: cosine(ngữ cảnh ↔ tiêu đề trang đích) phải ≥ mức
# này mới link — alias radar là cụm ĐA NGHĨA ('tiện ích', 'giao thông'…) nên khớp chuỗi thuần
# link bừa; không đạt/offline → KHÔNG link (precision-first). Hiệu chỉnh 2026-07-18 trên
# phân bố thật 530 ứng viên (median 0.44, p75 0.52): 0.50 giữ ~31% link sạch, cắt dải
# lẫn-lộn 0.40–0.50 (vd 'sách ML→trang NVIDIA' 0.25, 'SpaceX→trang ANM' 0.20 đều chết).
_LINK_GATE = 0.50


def _parse_clusters(text: str, n_articles: int) -> list[dict]:
    """Tách output LLM dạng khối '### <chủ đề>\\nBÀI:..\\nĐIỂM CHÍNH:..' → list cluster.

    Giữ NGUYÊN xuống dòng/gạch đầu dòng của các trường văn xuôi (points = tóm tắt, detail = đầy đủ)
    để note trình bày mạch lạc. AI tự quyết số cluster → wiki là lớp tổng hợp, không phải 1:1.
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
            raw[_CLUSTER_LABELS[fm.group(1)]] = fm.group(2).strip()   # giữ xuống dòng/bullet
        arts = [int(x) for x in re.findall(r"\d+", raw.get("articles", ""))]
        arts = [a for a in dict.fromkeys(arts) if 1 <= a <= n_articles][:15]
        if not raw.get("points") and not raw.get("detail") and not arts:
            continue
        kind = next((k for k in _KINDS if k in raw.get("kind", "").lower()), "thông tin")
        # Cắt title dài theo RANH GIỚI TỪ (không title[:80] thô — từng đẻ tên cụt kiểu
        # '…mô hình ngôn ngữ lớn (L' thành tên file vĩnh viễn). Ngoặc mở không đóng → bỏ luôn.
        if len(title) > 80:
            title = title[:80].rsplit(" ", 1)[0].rstrip(" ,;:-–(").strip()
        cluster = {"title": title, "articles": arts, "kind": kind}
        for key in _PROSE_KEYS:
            val = raw.get(key, "").strip()
            cluster[key] = "" if val.lower() in _EMPTY else val
        kws = [k.strip() for k in re.split(r"[,;·]", raw.get("keywords", "")) if k.strip()]
        cluster["keywords"] = [
            k for k in dict.fromkeys(kws) if 3 <= len(k) <= 40 and k.lower() not in _EMPTY
        ][:8]
        out.append(cluster)
    return out


_KIND_BADGE = {
    "thông tin": "📄 Thông tin", "xu hướng": "📈 Xu hướng",
    "vấn đề": "⚠️ Vấn đề", "nghiên cứu": "🔬 Nghiên cứu",
}


def _cite(r: dict) -> str:
    """1 dòng nguồn trong '## Nguồn': [[raw|tiêu đề]] · link · ngày → truy nguồn được."""
    cite = f"- [[{r['file']}|{r['title']}]]"
    if r.get("source"):
        cite += f" · [link]({r['source']})"
    if r.get("published"):
        cite += f" · 📅 {r['published']}"
    return cite


# LLM khi gom tin hay TỰ BỊA link tham chiếu trong body: [[Tin 28]] / [[Bài 5]] (số thứ tự
# trong digest) hoặc [[arXiv:2606.24051v1]] (ID thấy trong tin). Đó KHÔNG phải trang wiki nào →
# lint báo broken, và mỗi nightly regenerate lại tái tạo. Chuẩn hoá NGAY khi sinh về [[raw-slug]]
# THẬT (truy nguyên được) — root-cause fix thay vì vá tay từng nightly.
_REF_NUM_RE = re.compile(r"\[\[\s*(?:Tin|Bài)\s+(\d+)\s*\]\]", re.IGNORECASE)
_REF_ARXIV_RE = re.compile(r"\[\[\s*ar[Xx]iv:\s*(\d{4}\.\d{4,5})(?:v\d+)?\s*\]\]")


def _relink_inline_sources(
    text: str, *, batch: list[dict] | None = None, arxiv_pool: list[dict] | None = None,
) -> str:
    """Sửa link nội-dòng LLM tự bịa → [[raw-slug]] thật (0 LLM, deterministic).

    ``batch`` (sinh mới): [[Tin N]] map theo SỐ THỨ TỰ digest → file note raw. ``batch=None``
    (backfill trang cũ): mất ngữ cảnh số → BỎ [[..]] (giữ chữ 'nguồn', hết dangling).
    ``arxiv_pool`` (mặc định = batch): [[arXiv:ID]] map bằng tìm ID trong title/summary/source/file
    của record. Không map được → bỏ link (giữ 'arXiv:ID' dạng chữ). An toàn: chỉ đụng 2 mẫu này.
    """
    if not text or "[[" not in text:
        return text
    pool = arxiv_pool if arxiv_pool is not None else (batch or [])

    def _num(m: re.Match) -> str:
        n = int(m.group(1))
        if batch and 1 <= n <= len(batch):
            return f"[[{batch[n - 1]['file']}|nguồn]]"
        return "nguồn"

    def _arx(m: re.Match) -> str:
        aid = m.group(1)
        for r in pool:
            hay = f"{r.get('file', '')} {r.get('title', '')} {r.get('summary', '')} " \
                  f"{r.get('source', '')}"
            if aid in hay:
                return f"[[{r['file']}|arXiv:{aid}]]"
        return f"arXiv:{aid}"

    return _REF_ARXIV_RE.sub(_arx, _REF_NUM_RE.sub(_num, text))


def relink_pages(vault: str | Path, *, apply: bool = False) -> dict:
    """Backfill 0 LLM: dọn link [[Tin N]]/[[arXiv:ID]] còn sót trong MỌI trang radar → [[raw-slug]]
    (arXiv map toàn kho) hoặc bỏ link. Trả {pages, links, applied}. DRY-RUN nếu apply=False.
    """
    from . import wiki

    pool = _recent_radar_records(vault, 0)          # toàn bộ raw để map arXiv
    pages = links = 0
    for f in sorted(wiki.wiki_dir(vault).glob("Radar — *.md")):
        text = f.read_text(encoding="utf-8")
        n_ref = len(_REF_NUM_RE.findall(text)) + len(_REF_ARXIV_RE.findall(text))
        if not n_ref:
            continue
        new = _relink_inline_sources(text, batch=None, arxiv_pool=pool)
        if new != text:
            pages += 1
            links += n_ref
            if apply:
                tmp = f.with_suffix(".md.tmp")
                tmp.write_text(new, encoding="utf-8")
                os.replace(tmp, f)                   # ghi-tạm-rồi-thay: không mất file nếu đứt
    return {"pages": pages, "links": links, "applied": apply}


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


def _merged_cites(fp: Path, srcs: list[dict]) -> tuple[list[str], str]:
    """Cites cho 1 note = nguồn mới + GỘP nguồn cũ còn trong file (giữ lịch sử chủ đề, dedup).

    Trả (danh sách dòng cite, 'add'|'update'). Dùng chung cho cả note tóm tắt lẫn note chi tiết
    → chủ đề tái xuất được cập nhật, tin cũ không rơi mất.
    """
    import re

    cites = [_cite(r) for r in srcs]
    seen = {r["file"] for r in srcs}
    action = "add"
    if fp.exists():
        action = "update"
        old = fp.read_text(encoding="utf-8")
        for m in re.finditer(r"^- \[\[(\d{4}-\d{2}-\d{2}_radar_[^\]|]+)\|.*$", old, re.M):
            if m.group(1) not in seen:
                seen.add(m.group(1))
                cites.append(m.group(0))
    return cites, action


def _merge_aliases(fp: Path, new: list[str]) -> list[str]:
    """Alias mới GỘP với alias cũ trong file (note bị rewrite mỗi update → không mất từ khoá)."""
    old: list[str] = []
    if fp.exists():
        import frontmatter

        try:
            a = frontmatter.load(fp).get("aliases") or []
            old = [str(x) for x in (a if isinstance(a, list) else [a])]
        except Exception:  # noqa: BLE001 — frontmatter hỏng → coi như chưa có alias
            old = []
    return list(dict.fromkeys([*old, *new]))[:10]


def _upsert_summary_note(
    wdir: Path, stem: str, detail_stem: str | None, c: dict, srcs: list[dict], today: str,
) -> str:
    """Note TÓM TẮT: chắt lọc ý chính nhất (LOẠI + Điểm chính), link sang bản chi tiết + nguồn.

    KHÔNG có mục ý tưởng/chiến lược — đúng yêu cầu "chỉ thông tin". Trả 'add'|'update'.
    `keywords` của chủ đề → frontmatter `aliases` (CHỈ note tóm tắt, tránh nhập nhằng với bản
    chi tiết) — nền cho cascade auto-wikilink nối từ khoá giữa các trang (kiểu Wikipedia).
    """
    fp = wdir / f"{stem}.md"
    kind = c["kind"]
    cites, action = _merged_cites(fp, srcs)
    aliases = _merge_aliases(fp, c.get("keywords") or [])
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    note = "🔄 Cập nhật" if action == "update" else "🆕 Mới"
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-summary]",
        *([f"aliases: {json.dumps(aliases, ensure_ascii=False)}"] if aliases else []),
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {c['title']}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 {note} {today}",
    ]
    if c.get("points"):
        lines += ["", "## Điểm chính", "", c["points"]]
    else:
        lines += ["", "_(chưa tổng hợp — xem nguồn bên dưới)_"]
    if detail_stem:                          # có bản chi tiết → link sang để đọc đầy đủ
        lines += ["", "## Chi tiết", "",
                  f"📖 Đọc bản đầy đủ: [[{detail_stem}|{c['title']} — chi tiết]]"]
    lines += ["", f"## Nguồn ({len(cites)})", *cites]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return action


def _extract_section(text: str, header: str) -> str:
    """Lấy phần thân dưới `header` (## …) đến heading `## ` kế tiếp. Không có → ''."""
    out, grab = [], False
    for ln in text.splitlines():
        if ln.strip() == header:
            grab = True
            continue
        if grab and ln.startswith("## "):
            break
        if grab:
            out.append(ln)
    return "\n".join(out).strip()


_DETAIL_MERGE_PROMPT = """Bạn đang CẬP NHẬT một note tổng hợp tin công nghệ. TÍCH HỢP thông tin \
MỚI vào bản CŨ theo nguyên tắc:
- GIỮ LẠI toàn bộ ý / sự kiện / số liệu / tên riêng của bản CŨ (TUYỆT ĐỐI không bỏ bớt).
- THÊM thông tin mới; trùng thì gộp, không lặp lại.
- CHỈ thông tin (không ý tưởng kinh doanh). Tiếng Việt, gạch đầu dòng gọn, giữ mọi [[nguồn]].

# BẢN CŨ (phải giữ HẾT)
{old}

# THÔNG TIN MỚI (thêm vào)
{new}

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):"""


def _integrate_detail(old: str, new: str, today: str) -> str:
    """Gộp detail cũ + mới KHÔNG mất thông tin. LLM tích hợp; guard zero-loss → UNION nếu nghi ngờ.

    WiCER-lite: bản gộp PHẢI không ngắn hơn đáng kể bản cũ (vì phải chứa cũ + thêm mới). LLM lỗi
    hoặc rút ngắn bất thường (dấu hiệu rơi fact) → giữ NGUYÊN bản cũ và nối phần mới → 0 mất mát.
    """
    old, new = (old or "").strip(), (new or "").strip()
    if not old:
        return new
    if not new:
        return old
    from . import llm

    try:
        merged = llm.complete(_DETAIL_MERGE_PROMPT.format(old=old, new=new), task="cheap").strip()
    except Exception:  # noqa: BLE001 — LLM lỗi → union, không mất gì
        merged = ""
    if len(merged) < 0.9 * len(old):
        return f"{old}\n\n**🔄 Bổ sung {today}:**\n{new}"
    return merged


# Detail = kho tích luỹ → có thể phình theo thời gian. Vượt ngưỡng → dồn phần CŨ (đầu) sang trang
# lưu trữ (zero-loss). Chọn 16k ký tự: đủ rộng cho chủ đề nóng nhiều tháng, vẫn mở nhanh trong
# Obsidian. SOTA "khi nào tách": note nên atomic/đọc-được — summary luôn atomic, detail cắt đuôi cũ.
_DETAIL_MAX_CHARS = 16000


def _roll_detail_archive(
    wdir: Path, detail_stem: str, body: str, today: str,
) -> tuple[str, str | None]:
    """Detail quá dài → TÁCH phần cũ (đầu) sang '… — lưu trữ (chi tiết)', giữ phần mới (cuối).

    Zero-loss: KHÔNG xoá gì — chỉ DI CHUYỂN phần cũ + để lại link cấu trúc. Trang lưu trữ
    ``status: archived`` + đuôi ``(chi tiết)`` → rời retrieval/khớp-chủ-đề/bảng nổi cộm/autolink
    (như mọi archived). Không có ranh giới đoạn an toàn → trả nguyên body (không cắt giữa câu).
    Trả ``(body_để_ghi, archive_stem|None)`` — archive_stem luôn trả nếu kho đã có (giữ link).
    """
    base = (
        detail_stem[: -len(_DETAIL_SUFFIX)] if detail_stem.endswith(_DETAIL_SUFFIX) else detail_stem
    )
    arch_stem = f"{base} — lưu trữ{_DETAIL_SUFFIX}"
    fp = wdir / f"{arch_stem}.md"
    exists = fp.exists()
    keep_link = arch_stem if exists else None
    if len(body) <= _DETAIL_MAX_CHARS:
        return body, keep_link
    keep = int(_DETAIL_MAX_CHARS * 0.6)          # giữ ~60% ĐUÔI (tin mới nhất) ở bản chính
    cut = len(body) - keep
    nl = body.find("\n\n", cut)                  # ranh giới đoạn gần nhất SAU điểm cắt
    if nl == -1 or nl < 200 or nl > len(body) - 300:
        return body, keep_link                   # không có ranh giới an toàn → giữ nguyên
    old_part, recent = body[:nl].strip(), body[nl:].strip()
    if not old_part or not recent:
        return body, keep_link
    prior = (
        _extract_section(fp.read_text(encoding="utf-8"), "## Tổng hợp đầy đủ (lưu trữ)")
        if exists else ""
    )
    merged = f"{prior}\n\n{old_part}".strip() if prior else old_part
    title = base.replace("Radar — ", "")
    lines = [
        "---", "type: note",
        "tags: [type/radar, domain/tech, radar-detail, radar-archive]",
        f"updated: {today}", "status: archived", "---", "",
        f"# {title} — Chi tiết (lưu trữ)", "",
        f"> 📦 Kho phần CŨ của [[{detail_stem}|bản chi tiết]] — dồn khi trang dài (giữ đủ, 0 mất).",
        "", "## Tổng hợp đầy đủ (lưu trữ)", "", merged, "",
    ]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return recent, arch_stem


def _write_detail_note(
    wdir: Path, detail_stem: str, summary_stem: str, c: dict, srcs: list[dict], today: str,
) -> None:
    """Note CHI TIẾT = KHO TÍCH LUỸ: khi cập nhật, TÍCH HỢP mới vào cũ (không ghi đè) → không mất
    thông tin. Vẫn chỉ thông tin, link về tóm tắt, gộp nguồn cũ như tóm tắt. Quá dài → dồn phần cũ
    sang trang lưu trữ ([[_roll_detail_archive]]) để bản chính gọn (zero-loss).
    """
    fp = wdir / f"{detail_stem}.md"
    kind = c["kind"]
    cites, action = _merged_cites(fp, srcs)
    new_detail = c.get("detail") or c.get("points") or "_(mở nguồn bên dưới để đọc)_"
    body = new_detail
    if action == "update":                       # đã có bản cũ → TÍCH HỢP thay vì ghi đè
        old_detail = _extract_section(fp.read_text(encoding="utf-8"), "## Tổng hợp đầy đủ")
        body = _integrate_detail(old_detail, new_detail, today)
    body, arch_stem = _roll_detail_archive(wdir, detail_stem, body, today)
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-detail]",
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {c['title']} — Chi tiết", "",
        f"> 📋 Bản chi tiết · tóm tắt nhanh: [[{summary_stem}]] · {len(cites)} nguồn · 🗓 {today}",
        *([f"> 📦 Phần cũ dồn vào [[{arch_stem}|kho lưu trữ]] cho gọn."] if arch_stem else []),
        "", "## Tổng hợp đầy đủ", "", body,
        "", f"## Nguồn ({len(cites)})", *cites,
    ]
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _topic_notes(vault: str | Path):
    """Yield (path, post) cho mọi topic note radar trong _Wiki (bỏ bảng/raw)."""
    import frontmatter

    from . import wiki

    for f in sorted(wiki.wiki_dir(vault).glob("Radar — *.md")):
        yield f, frontmatter.load(f)


def _kind_from_post(post) -> str:
    """Đọc loại tin từ tag radar-kind/<kind> trong frontmatter."""
    tags = post.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    for t in tags:
        if str(t).startswith("radar-kind/"):
            return str(t).split("/", 1)[1].replace("-", " ")
    return "thông tin"


def _age_days(post, today_dt: date) -> int:
    """Số ngày kể từ lần cập nhật cuối (updated). Không đọc được → 0 (coi như mới)."""
    try:
        return (today_dt - date.fromisoformat(str(post.get("updated", "")))).days
    except ValueError:
        return 0


def _archive_cold_topics(vault: str | Path, today: str, *, archive_days: int = 60) -> int:
    """Topic note quá ``archive_days`` không có tin mới → status: archived.

    Trang archived rời khỏi bảng nổi cộm + bị lint/dream bỏ qua → wiki không phình tin nguội.
    """
    import frontmatter

    today_dt = date.fromisoformat(today)
    n = 0
    for f, post in _topic_notes(vault):
        if str(post.get("status")) == "archived":
            continue
        if _age_days(post, today_dt) > archive_days:
            post["status"] = "archived"
            f.write_text(frontmatter.dumps(post), encoding="utf-8")
            n += 1
    return n


# Học từ "comment word cloud" của MediaCrawler — phân tích ĐỊNH LƯỢNG 0-LLM: đếm tần suất từ khoá/
# cụm 2-từ trong tiêu đề tin gần đây → thấy nhanh thuật ngữ/sản phẩm đang nổi, bổ trợ note LLM.
_TERM_STOP = set(
    "the a an of to in and or is are was were be been for on at by with as that this it its from "
    "which who what when where how why new using use used via can could will would your you we our "
    "they them his her into out up down over under more most some any all not no but if then than "
    "also about after before report study show shows say says first best top make made get one two "
    "high low big small amid toward across against between within without per under above".split()
)
_TERM_RE = re.compile(r"[A-Za-z][A-Za-z0-9.+#-]{1,}")


def _term_tokens(text: str) -> list[str]:
    return [w for w in _TERM_RE.findall(text) if w.lower() not in _TERM_STOP and len(w) > 1]


def term_trends(
    vault: str | Path, *, days: int = 14, top: int = 25, limit: int = 0, min_count: int = 2,
) -> list[tuple[str, int]]:
    """Tần suất từ khoá + cụm 2-từ trong TIÊU ĐỀ tin radar ≤ ``days`` ngày → [(thuật ngữ, số lần)].

    'Word cloud' bản chữ, 0 LLM — học từ MediaCrawler: thấy ĐỊNH LƯỢNG thuật ngữ/sản phẩm đang nổi,
    bổ trợ cho tổng hợp ĐỊNH TÍNH của LLM. Bỏ stopword + thuật ngữ hiếm (< ``min_count``). Giữ dạng
    chữ hay gặp nhất (LLM/GPT/NVIDIA không bị lowercase mất nghĩa).
    """
    from collections import Counter

    cutoff = datetime.now(UTC) - timedelta(days=days) if days and days > 0 else None
    freq: Counter = Counter()
    surface: dict[str, Counter] = {}
    for r in _recent_radar_records(vault, limit):
        dt = _parse_pub(r.get("published", ""))
        if cutoff and dt and dt < cutoff:
            continue
        toks = _term_tokens(r["title"])
        grams = list(toks) + [f"{a} {b}" for a, b in zip(toks, toks[1:], strict=False)]
        for g in grams:
            key = g.lower()
            freq[key] += 1
            surface.setdefault(key, Counter())[g] += 1
    ranked = [
        (surface[k].most_common(1)[0][0], c) for k, c in freq.most_common() if c >= min_count
    ]
    return ranked[:top]


def _build_trending_topics(
    vault: str | Path, today: str, *, decay_days: int = 21, half_life: float = 10.0,
) -> None:
    """Bảng nổi cộm: quét MỌI topic note, tính độ nóng GIẢM DẦN theo tuổi (decay).

    Điểm = source_count · 0.5^(tuổi/half_life). Chủ đề quá ``decay_days`` không có tin mới rơi
    khỏi bảng (bị 'quên'); archived bỏ qua. Ghi đè mỗi lần = ảnh chụp HIỆN TẠI.
    """
    from . import wiki

    today_dt = date.fromisoformat(today)
    rows = []   # (stem, kind, source_count, age, score)
    for f, post in _topic_notes(vault):
        if str(post.get("status")) == "archived" or f.stem.endswith(_DETAIL_SUFFIX):
            continue                         # bỏ archived + note chi tiết (chỉ xếp note tóm tắt)
        age = _age_days(post, today_dt)
        if age > decay_days:                 # nguội → quên khỏi bảng
            continue
        sc = int(post.get("source_count", 1) or 1)
        rows.append((f.stem, _kind_from_post(post), sc, age, sc * 0.5 ** (age / half_life)))
    rows.sort(key=lambda r: r[4], reverse=True)
    lines = [
        "---", "type: moc", "tags: [type/radar-trending]", f"updated: {today}", "---", "",
        f"# Bảng tin nổi cộm ({today})", "",
        "> Nhiều nguồn + mới = nóng. Lâu không có tin mới sẽ mờ dần rồi rơi khỏi bảng (decay).", "",
        "## 🔥 Chủ đề đang nóng", "",
    ]
    lines += [
        f"- [[{s}]] — {sc} nguồn · {'mới hôm nay' if age == 0 else f'{age} ngày trước'} · *{k}*"
        for s, k, sc, age, _ in rows
    ] or ["_(chưa đủ dữ liệu)_"]
    pains = [(s, k) for s, k, _, _, _ in rows if k in {"vấn đề", "xu hướng"}]
    lines += ["", "## ⚠️ Vấn đề & xu hướng đáng chú ý", ""]
    lines += [f"- [[{s}]] — *{k}*" for s, k in sorted(pains)] or ["_(không có)_"]
    terms = term_trends(vault, days=decay_days, top=25)   # word-cloud bản chữ (định lượng, 0 LLM)
    if terms:
        lines += ["", f"## 🔤 Từ khoá nổi bật ({decay_days} ngày · định lượng, 0 LLM)", ""]
        lines += [f"- **{t}** · {c}×" for t, c in terms]
    (wiki.wiki_dir(vault) / "Bảng tin nổi cộm.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


# ≥ ngưỡng → coi là CÙNG chủ đề (khớp về note cũ, không tạo trùng). NÂNG 0.82→0.86 (2026-07-23):
# QC thấy cluster tin OpenAI bị hút vào chủ đề 'Thiết bị Phần cứng AI' (cosine ~0.83, cùng "vùng
# công nghệ" nhưng KHÁC chủ đề) → Điểm chính lạc đề. 0.86 ngặt hơn: thà thêm 1 chủ đề mới còn hơn
# trộn sai (dedupe/merge dọn trùng sau được, chứ trộn sai thì fact lạc vĩnh viễn trong note cũ).
_TOPIC_MATCH_THRESHOLD = 0.86


def _summary_topic_texts(wdir: Path) -> tuple[list[tuple[str, str, int, str]], list[str]]:
    """Đọc mọi note TÓM TẮT radar (bỏ detail/archived) → (metas, texts) để embed.

    metas = [(stem, title, source_count, updated)]; texts song song để `embeddings.embed`.
    """
    import frontmatter

    metas: list[tuple[str, str, int, str]] = []
    texts: list[str] = []
    for f in sorted(wdir.glob("Radar — *.md")):
        if f.stem.endswith(_DETAIL_SUFFIX):
            continue
        try:
            post = frontmatter.load(f)
        except Exception:  # noqa: BLE001 — file hỏng → bỏ qua
            continue
        if str(post.get("status")) == "archived":
            continue
        title = next(
            (ln.lstrip("# ").strip() for ln in post.content.splitlines() if ln.startswith("# ")),
            f.stem,
        )
        sc = int(post.get("source_count") or 0)
        metas.append((f.stem, title, sc, str(post.get("updated") or "")))
        texts.append(f"{title}\n{post.content[:400]}")
    return metas, texts


def _brandish(tok: str) -> bool:
    """Token dạng TÊN RIÊNG Latin: OpenAI/NVIDIA/GPT-5/GhostApproval — không vơ từ tiếng
    Việt không dấu viết hoa ('Thay', 'Trang'…)."""
    import re

    return bool(re.fullmatch(r"[A-Z][A-Za-z0-9.-]*", tok)) and (
        tok.isupper() or any(ch.isdigit() for ch in tok)
        or bool(re.search(r"[a-z][A-Z]|\.[A-Za-z]", tok))
    )


def _title_aliases(title: str) -> list[str]:
    """Alias 0-LLM từ tiêu đề chủ đề: cụm tách theo dấu câu + tên riêng Latin (OpenAI, NVIDIA…).

    Fallback cho trang CŨ chưa có TỪ KHOÁ từ LLM.
    """
    import re

    base = title.removeprefix("Radar — ").strip()
    parts = [p.strip(" .") for p in re.split(r"\s*[&,;:–—-]\s+|\s+và\s+", base)]

    ents, run = [], []
    for tok in re.split(r"\s+", base):
        if _brandish(tok):
            run.append(tok)
        else:
            if run:
                ents.append(" ".join(run))
            run = []
    if run:
        ents.append(" ".join(run))
    out = [a for a in dict.fromkeys([*parts, *ents]) if 4 <= len(a) <= 40 and a != base]
    return out[:8]


def backfill_aliases(vault: str | Path) -> int:
    """Bổ sung `aliases` 0-LLM cho note tóm tắt CHƯA có — nền cascade auto-wikilink.

    Chủ đề tái xuất sẽ được LLM cấp TỪ KHOÁ xịn hơn (gộp thêm qua _merge_aliases); hàm này
    chỉ phủ trang cũ/nguội chưa từng có alias. Hai van chống link rác: bỏ alias PHỔ THÔNG
    (xuất hiện ở >25% thân trang — 'mô hình', 'học máy'… là từ vựng chung, không phải tên
    riêng) và alias bị ≥3 trang tranh nhau (từ-loại-chủ-đề như 'An ninh mạng' → nhập nhằng
    vô vọng, chỉ spam gray). Idempotent; trả số trang đã bổ sung.
    """
    from collections import Counter

    import frontmatter

    from . import wiki

    entries: list[tuple[Path, object, list[str]]] = []
    bodies: list[str] = []
    for fp in sorted(wiki.wiki_dir(vault).glob("*.md")):
        try:
            post = frontmatter.load(fp)
        except Exception:  # noqa: BLE001 — frontmatter hỏng → bỏ qua trang đó
            continue
        bodies.append(post.content.lower())
        tags = [str(t) for t in (post.get("tags") or [])]
        if "radar-summary" in tags and not post.get("aliases"):
            entries.append((fp, post, _title_aliases(fp.stem)))
    # 2 mức ngưỡng: tên riêng Latin (NVIDIA, AI Chip…) rộng tay 25%; cụm tiếng Việt thuần
    # ngặt ~8% — QC thực tế cho thấy 'chi phí'/'thiết kế' lọt cap 25% mà vẫn là từ vựng chung.
    df_cap_brand = max(3, len(bodies) // 4)
    df_cap_plain = max(3, len(bodies) // 12)
    claimed = Counter(a.lower() for _, _, cands in entries for a in dict.fromkeys(cands))
    n = 0
    for fp, post, cands in entries:
        keep = []
        for a in cands:
            if claimed[a.lower()] >= 3:
                continue
            cap = df_cap_brand if any(_brandish(t) for t in a.split()) else df_cap_plain
            if sum(1 for b in bodies if a.lower() in b) <= cap:
                keep.append(a)
        if not keep:
            continue
        post["aliases"] = keep
        fp.write_text(frontmatter.dumps(post), encoding="utf-8")
        n += 1
    return n


def prune_generic_links(vault: str | Path, *, min_df: int = 4, apply: bool = False) -> dict:
    """DỌN link SAI do alias PHỔ THÔNG (0 LLM). DRY-RUN mặc định.

    Gốc bệnh: 1 trang tin lẻ nhận từ khoá CHUNG ('AI Agent', 'NVIDIA', 'An ninh mạng') làm alias →
    cascade autolink nối MỌI lần nhắc từ đó về đúng trang tin lẻ (bấm 'AI Agent' ra 1 tin lạc).
    Hàm này: (1) gỡ alias xuất hiện ở ≥`min_df` thân trang khỏi frontmatter, (2) unlink
    ``[[Radar — X|từ-chung]]`` → chữ thường (giữ link Nguồn/Chi tiết/Liên quan). Trả thống kê.
    """
    import re as _re

    import frontmatter

    from . import wiki

    wdir = wiki.wiki_dir(vault)
    posts: list[tuple[Path, object]] = []
    bodies: list[str] = []
    for fp in sorted(wdir.glob("*.md")):
        if fp.stem.startswith("_") or fp.stem.endswith(_DETAIL_SUFFIX):
            continue
        try:
            post = frontmatter.load(fp)
        except Exception:  # noqa: BLE001 — frontmatter hỏng → bỏ trang đó
            continue
        posts.append((fp, post))
        bodies.append(post.content.lower())

    alias_terms = {str(a).strip() for _, post in posts for a in (post.get("aliases") or [])}
    df = {t: sum(1 for b in bodies if t.lower() in b) for t in alias_terms if t}
    generic = {t.lower() for t, d in df.items() if d >= min_df}

    link_pat = _re.compile(r"\[\[(Radar — [^\]|]+?)(?:\|([^\]]+))?\]\]")
    rep = {"min_df": min_df, "generic_aliases": len(generic), "pages_changed": 0,
           "aliases_removed": 0, "links_unlinked": 0, "examples": [], "applied": apply}

    def _unlink(m):
        target, label = m.group(1), (m.group(2) or m.group(1))
        if target.endswith(_DETAIL_SUFFIX):            # link sang bản chi tiết → giữ
            return m.group(0)
        if label.strip().lower() in generic:
            rep["links_unlinked"] += 1
            if len(rep["examples"]) < 12:
                rep["examples"].append(f"[[{target[:34]}|{label}]] → {label}")
            return label
        return m.group(0)

    for fp, post in posts:
        new_body = link_pat.sub(_unlink, post.content)
        aliases = list(post.get("aliases") or [])
        kept = [a for a in aliases if str(a).strip().lower() not in generic]
        removed = len(aliases) - len(kept)

        if removed or new_body != post.content:
            rep["pages_changed"] += 1
            rep["aliases_removed"] += removed
            if apply:
                if removed:
                    post["aliases"] = kept
                post.content = new_body
                fp.write_text(frontmatter.dumps(post), encoding="utf-8")

    if apply:
        wiki.rebuild_index(vault)
    return rep


def _existing_summary_index(wdir: Path) -> list[tuple[str, list[float]]]:
    """[(title, vector)] cho mọi chủ đề đã có → khớp chủ đề tái xuất về ĐÚNG note (chống trùng)."""
    from . import embeddings

    metas, texts = _summary_topic_texts(wdir)
    if not texts:
        return []
    try:
        vecs = embeddings.embed(texts)
    except Exception:  # noqa: BLE001 — offline/không model → bỏ khớp (vẫn tạo theo tiêu đề LLM)
        return []
    return [(m[1], v) for m, v in zip(metas, vecs, strict=False)]


def _match_existing_topic(
    title: str, points: str | None, index: list[tuple[str, list[float]]],
    *, threshold: float = _TOPIC_MATCH_THRESHOLD,
) -> str | None:
    """Khớp cluster (title + points) với chủ đề đã có (cosine). Trả TITLE cũ nếu ≥ threshold."""
    if not index:
        return None
    from . import embeddings

    try:
        qv = embeddings.embed([f"{title}\n{(points or '')[:400]}"])[0]
    except Exception:  # noqa: BLE001
        return None
    best_t, best_s = None, 0.0
    for t, v in index:
        s = embeddings.cosine(qv, v)
        if s > best_s:
            best_t, best_s = t, s
    return best_t if best_s >= threshold else None


def topic_dupes(vault: str | Path, *, threshold: float = 0.85) -> list[dict]:
    """Cặp note TÓM TẮT radar TRÙNG NGHĨA (cosine ≥ threshold) → đề xuất gộp (0 LLM, DRY-RUN).

    'keep' = note nhiều nguồn hơn (tie: mới hơn) — giữ; 'drop' = bản trùng nên gộp vào keep.
    """
    from . import embeddings, wiki

    wdir = wiki.wiki_dir(vault)
    metas, texts = _summary_topic_texts(wdir)
    if len(texts) < 2:
        return []
    try:
        vecs = embeddings.embed(texts)
    except Exception:  # noqa: BLE001
        return []
    out: list[dict] = []
    for i in range(len(metas)):
        for j in range(i + 1, len(metas)):
            s = embeddings.cosine(vecs[i], vecs[j])
            if s >= threshold:
                a, b = metas[i], metas[j]
                keep, drop = (a, b) if (a[2], a[3]) >= (b[2], b[3]) else (b, a)
                out.append({
                    "score": round(s, 3),
                    "keep": keep[1], "keep_stem": keep[0],
                    "drop": drop[1], "drop_stem": drop[0],
                })
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


# ── Gộp chủ đề trùng nghĩa (nửa còn thiếu của `dedupe`: DETECT → APPLY) ─────────
# `topic_dupes` chỉ PHÁT HIỆN; đây là bước GỘP: deterministic, zero-loss, 0 LLM. Union Điểm
# chính + nguồn + chi tiết (cả 2 lớp summary+detail), redirect [[link]] khắp vault, xoá bản
# trùng. Trùng near-dup còn lại nhẹ (nightly `radar notes` chat-lọc lại). Đối xứng recipe tay
# của commit 266ec15 nhưng có TEST + 1 lệnh → an toàn lặp lại mỗi vòng dedup.
_CITE_KEY_RE = re.compile(r"^- \[\[([^\]|]+)")


def _stemify(name: str) -> str:
    """Chấp nhận tên chủ đề có/không tiền tố 'Radar — ' → stem file chuẩn."""
    name = name.strip()
    return name if name.startswith("Radar — ") else f"Radar — {name}"


def _section_after(text: str, prefix: str) -> list[str]:
    """Dòng non-empty dưới heading BẮT ĐẦU bằng `prefix` (## …) tới '## ' kế. [] nếu không có.

    Khớp theo prefix (không exact) để bắt cả '## Nguồn (5)' lẫn '## Điểm chính'.
    """
    out, grab = [], False
    for ln in text.splitlines():
        if not grab and ln.strip().startswith(prefix):
            grab = True
            continue
        if grab and ln.startswith("## "):
            break
        if grab and ln.strip():
            out.append(ln.rstrip())
    return out


def _union_lines(base: list[str], extra: list[str]) -> list[str]:
    """base + dòng trong extra CHƯA có (dedup nguyên văn, giữ thứ tự) → zero-loss."""
    seen = set(base)
    out = list(base)
    for ln in extra:
        if ln not in seen:
            seen.add(ln)
            out.append(ln)
    return out


def _union_cites(base: list[str], extra: list[str]) -> list[str]:
    """Union cite theo raw-slug ([[slug|…]]); dòng không parse được → dedup nguyên văn."""
    def key(ln: str) -> str:
        m = _CITE_KEY_RE.match(ln)
        return m.group(1) if m else ln
    seen = {key(ln) for ln in base}
    out = list(base)
    for ln in extra:
        k = key(ln)
        if k not in seen:
            seen.add(k)
            out.append(ln)
    return out


def _read_aliases(fp: Path) -> list[str]:
    if not fp.exists():
        return []
    import frontmatter
    try:
        a = frontmatter.load(fp).get("aliases") or []
        return [str(x) for x in (a if isinstance(a, list) else [a])]
    except Exception:  # noqa: BLE001 — frontmatter hỏng → coi như chưa có alias
        return []


def _topic_ref_pat(stem: str) -> re.Pattern:
    """Regex khớp [[stem]] / [[stem|…]] / [[stem (chi tiết)…]]. MỘT NGUỒN SỰ THẬT dùng chung cho
    redirect VÀ kiểm-dangling → bộ đếm không bao giờ lệch bộ sửa.

    Lookahead (?=]]|\\||\\ \\(chi tiết\\)) chặn over-match tiêu đề DÀI hơn (vd 'Radar — AI' KHÔNG
    nuốt 'Radar — AI trong Y tế'); cùng tiền tố stem phủ cả trang tóm tắt lẫn '(chi tiết)'.
    """
    return re.compile(r"\[\[" + re.escape(stem) + r"(?=\]\]|\||\ \(chi tiết\))")


def _redirect_links(
    wdir: Path, drop_stem: str, keep_stem: str, *, skip: set[str], apply: bool
) -> int:
    """Đổi mọi tham chiếu [[drop_stem…]] → keep_stem khắp _Wiki (trả số link đã đổi)."""
    pat = _topic_ref_pat(drop_stem)
    repl = "[[" + keep_stem
    count = 0
    for f in wdir.glob("*.md"):
        if f.stem in skip:
            continue
        txt = f.read_text(encoding="utf-8")
        new, n = pat.subn(repl, txt)
        if n:
            count += n
            if apply:
                f.write_text(new, encoding="utf-8")
    return count


def _count_topic_refs(wdir: Path, stem: str) -> int:
    """Đếm [[stem…]] còn sót trong _Wiki (glob non-recursive → BỎ _meta/log.md = audit '← [[drop]]',
    KHÔNG phải link gãy). Sau merge, bất biến = 0; >0 ⇒ redirect sót ⇒ BÁO HIỆU bug."""
    pat = _topic_ref_pat(stem)
    return sum(len(pat.findall(f.read_text(encoding="utf-8"))) for f in wdir.glob("*.md"))


def _build_summary(
    *, title: str, kind: str, detail_stem: str | None, points: list[str],
    cites: list[str], rel: list[str], aliases: list[str], today: str,
) -> str:
    """Dựng lại note TÓM TẮT (khớp layout `_upsert_summary_note`) với các section ĐÃ union."""
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-summary]",
        *([f"aliases: {json.dumps(aliases, ensure_ascii=False)}"] if aliases else []),
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {title}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 🔄 Cập nhật {today}",
        "", "## Điểm chính", "", *(points or ["_(chưa tổng hợp — xem nguồn bên dưới)_"]),
    ]
    if detail_stem:
        lines += ["", "## Chi tiết", "",
                  f"📖 Đọc bản đầy đủ: [[{detail_stem}|{title} — chi tiết]]"]
    lines += ["", f"## Nguồn ({len(cites)})", *cites]
    if rel:
        lines += ["", "## Liên quan", *rel]
    return "\n".join(lines) + "\n"


def _build_detail(
    *, title: str, kind: str, summary_stem: str, body: str, cites: list[str], today: str,
) -> str:
    """Dựng lại note CHI TIẾT (khớp layout `_write_detail_note`) với body+nguồn đã union."""
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-detail]",
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {title} — Chi tiết", "",
        f"> 📋 Bản chi tiết · tóm tắt nhanh: [[{summary_stem}]] · {len(cites)} nguồn · 🗓 {today}",
        "", "## Tổng hợp đầy đủ", "", body,
        "", f"## Nguồn ({len(cites)})", *cites,
    ]
    return "\n".join(lines) + "\n"


def merge_topics(
    vault: str | Path, keep: str, drop: str, *, apply: bool = False,
) -> dict:
    """GỘP chủ đề `drop` vào `keep` (zero-loss, 0 LLM). Bổ trợ `topic_dupes` (detect→apply).

    Union Điểm chính + nguồn + chi tiết ở CẢ hai lớp (tóm tắt + '(chi tiết)') vào trang keep,
    redirect mọi [[link]] trỏ drop → keep khắp _Wiki, rồi xoá 2 file của drop. `apply=False`
    (mặc định) = DRY-RUN chỉ đếm. Trả report để kiểm chứng zero-loss.
    """
    import frontmatter

    from . import wiki

    wdir = wiki.wiki_dir(vault)
    keep_stem, drop_stem = _stemify(keep), _stemify(drop)
    if keep_stem == drop_stem:
        return {"error": "keep và drop trùng nhau"}
    keep_fp, drop_fp = wdir / f"{keep_stem}.md", wdir / f"{drop_stem}.md"
    if not keep_fp.exists():
        return {"error": f"không thấy trang giữ: {keep_stem}"}
    if not drop_fp.exists():
        return {"error": f"không thấy trang gộp: {drop_stem}"}

    today = date.today().isoformat()
    keep_txt, drop_txt = keep_fp.read_text("utf-8"), drop_fp.read_text("utf-8")
    keep_post = frontmatter.load(keep_fp)
    title = str(keep_post.get("title") or keep_stem.replace("Radar — ", "", 1))
    kind = _kind_from_post(keep_post)

    # 1) Union các section của TÓM TẮT.
    keep_pts = _section_after(keep_txt, "## Điểm chính")
    merged_pts = _union_lines(keep_pts, _section_after(drop_txt, "## Điểm chính"))
    keep_cites = _section_after(keep_txt, "## Nguồn")
    merged_cites = _union_cites(keep_cites, _section_after(drop_txt, "## Nguồn"))
    # Liên quan: union, BỎ mọi link tự trỏ keep/drop (khỏi self-loop sau khi gộp).
    def _no_self(lines: list[str]) -> list[str]:
        return [ln for ln in lines if keep_stem not in ln and drop_stem not in ln]
    merged_rel = _union_lines(
        _no_self(_section_after(keep_txt, "## Liên quan")),
        _no_self(_section_after(drop_txt, "## Liên quan")),
    )
    aliases = list(dict.fromkeys([*_read_aliases(keep_fp), *_read_aliases(drop_fp)]))[:10]

    # 2) Union lớp CHI TIẾT (nếu có).
    keep_det_fp = wdir / f"{keep_stem}{_DETAIL_SUFFIX}.md"
    drop_det_fp = wdir / f"{drop_stem}{_DETAIL_SUFFIX}.md"
    detail_stem = f"{keep_stem}{_DETAIL_SUFFIX}" if (
        keep_det_fp.exists() or drop_det_fp.exists()) else None
    det_body = ""
    det_cites: list[str] = []
    if detail_stem:
        keep_det = keep_det_fp.read_text("utf-8") if keep_det_fp.exists() else ""
        drop_det = drop_det_fp.read_text("utf-8") if drop_det_fp.exists() else ""
        keep_body_lines = _section_after(keep_det, "## Tổng hợp đầy đủ")
        merged_body = _union_lines(keep_body_lines, _section_after(drop_det, "## Tổng hợp đầy đủ"))
        det_body = "\n".join(merged_body) or "_(mở nguồn bên dưới để đọc)_"
        det_cites = _union_cites(
            _section_after(keep_det, "## Nguồn"), _section_after(drop_det, "## Nguồn"))

    # 3) Report; DRY-RUN → ước lượng redirect (bỏ 2 file drop sắp xoá) rồi trả sớm, KHÔNG ghi.
    report = {
        "keep": keep_stem, "drop": drop_stem,
        "points_added": len(merged_pts) - len(keep_pts),
        "sources_added": len(merged_cites) - len(keep_cites),
        "files_deleted": 1 + int(drop_det_fp.exists()),
        "applied": apply,
    }
    if not apply:
        skip = {drop_stem, f"{drop_stem}{_DETAIL_SUFFIX}"}
        report["links_redirected"] = _redirect_links(
            wdir, drop_stem, keep_stem, skip=skip, apply=False)
        return report

    # 4) Ghi keep (tóm tắt + chi tiết) rồi xoá drop.
    keep_fp.write_text(_build_summary(
        title=title, kind=kind, detail_stem=detail_stem, points=merged_pts,
        cites=merged_cites, rel=merged_rel, aliases=aliases, today=today), "utf-8")
    if detail_stem:
        keep_det_fp.write_text(_build_detail(
            title=title, kind=kind, summary_stem=keep_stem, body=det_body,
            cites=det_cites, today=today), "utf-8")
    drop_fp.unlink(missing_ok=True)
    drop_det_fp.unlink(missing_ok=True)
    # 5) Redirect SAU KHI ghi+xoá: quét MỌI file còn lại — kể cả keep vừa HÚT body drop (có thể
    # chứa [[drop|…]] tự-trỏ) → keep. drop đã xoá nên khỏi skip; nếu redirect trước bước 4 thì
    # link tự-trỏ trong body drop lọt vào keep sẽ TRỎ trang đã xoá (broken). (root-cause fix.)
    report["links_redirected"] = _redirect_links(wdir, drop_stem, keep_stem, skip=set(), apply=True)
    # 6) Redirect [[drop]]→[[keep]] trên chính trang keep có thể tạo SELF-LINK (body drop từng
    # tự-trỏ). Gỡ self + dangling còn sót — khớp sanitize của wiki.write_page.
    ctx = wiki.build_link_sanitize_ctx(vault)
    for stem in (keep_stem, *( [detail_stem] if detail_stem else [] )):
        fp = wdir / f"{stem}.md"
        if not fp.exists():
            continue
        post = frontmatter.load(fp)
        cleaned = wiki.sanitize_wikilinks(
            post.content, page_title=stem,
            allowed=ctx.allowed | {keep_stem, *( [detail_stem] if detail_stem else [] )},
            alias_map=ctx.alias_map,
        )
        if cleaned != post.content:
            post.content = cleaned
            fp.write_text(frontmatter.dumps(post), encoding="utf-8")
    # BẤT BIẾN hậu điều kiện: sau merge KHÔNG còn tham chiếu [[drop]] nào (drop đã xoá). Tự kiểm
    # → nếu >0 (ordering-bug tái phát / dạng link regex chưa phủ) thì BÁO ĐỘNG NGAY, không ship
    # âm thầm vault gãy. Đây là lưới an toàn cho CẢ LỚP lỗi 'thao tác cấu trúc để lại link treo'.
    report["dangling_after"] = _count_topic_refs(wdir, drop_stem)
    if report["dangling_after"]:
        logger.warning(
            "radar merge: %d tham chiếu [[%s]] CÒN SÓT sau redirect — vault có link treo, "
            "chạy `sb wiki lint` + `sb radar relink --apply` để dọn (redirect có lỗ hổng).",
            report["dangling_after"], drop_stem,
        )
    wiki.rebuild_index(vault)
    wiki.log_event(vault, "radar", "merge", f"[[{keep_stem}]] ← [[{drop_stem}]]")
    return report


def synthesize_notes(
    vault: str | Path, *, limit: int = 40, analyze: bool = True, link: bool = True,
    decay_days: int = 21, archive_days: int = 60, batch_size: int = 60,
) -> dict:
    """Đọc tin radar gần đây → AI GOM thành topic note (CHỈ thông tin, không ý tưởng KD).

    HAI LỚP mỗi chủ đề: note TÓM TẮT 'Radar — X' (chắt lọc Điểm chính) link sang note CHI TIẾT
    'Radar — X (chi tiết)' (bản tổng hợp đầy đủ). Cả hai do AI quản lý trong _Wiki.
    Phân tích theo LÔ ``batch_size`` tin/lần gọi (tránh 1 prompt quá lớn rớt mạng) → phủ HẾT tin;
    chủ đề trùng giữa các lô được UPSERT gộp lại; chủ đề tái xuất CẬP NHẬT thay vì tạo trùng.
    ``decay_days`` chủ đề nguội rơi khỏi 'Bảng tin nổi cộm'; ``archive_days`` quá lâu → archived.
    Offline/quota → fallback note thô 1 tin (giữ thông tin).
    """
    from . import capture, wiki

    recs = _recent_radar_records(vault, limit)
    if not recs:
        return {"error": "chưa có tin radar — chạy `sb radar crawl` trước"}
    today = date.today().isoformat()
    wdir = wiki.wiki_dir(vault)
    wdir.mkdir(parents=True, exist_ok=True)
    created: list[str] = []
    updated = archived = 0
    mode = "raw"
    if analyze:
        from . import llm
        seen: set[str] = set()
        existing_index = _existing_summary_index(wdir)   # chủ đề đã có → khớp về, không tạo trùng
        for start in range(0, len(recs), max(batch_size, 1)):   # chia lô → tránh call quá lớn
            batch = recs[start:start + max(batch_size, 1)]
            # ~1500 ký tự/tin: đủ để AI gom + phân tích; ≤60 tin gọn trong 1 lần gọi nên chủ đề
            # KHÔNG bị tách trùng giữa các lô (full nội dung vẫn nằm ở 00_Inbox).
            digest = "\n".join(
                f"{i + 1}. {r['title']} — {r['summary'][:1500]}" for i, r in enumerate(batch)
            )
            try:
                clusters = _parse_clusters(
                    llm.complete(_NOTES_PROMPT.format(digest=digest), task="cheap"), len(batch)
                )
            except Exception as e:  # noqa: BLE001 — lô lỗi không chặn lô khác
                logger.warning(f"radar notes: lô {start // max(batch_size, 1)} lỗi ({e})")
                continue
            for c in clusters:
                canon = _match_existing_topic(c["title"], c.get("points"), existing_index)
                if canon:                        # tái xuất → gắn về note cũ (không tạo trùng)
                    c = {**c, "title": canon}
                # Chuẩn hoá link LLM tự bịa ([[Tin N]]/[[arXiv:ID]]) → [[raw-slug]] NGAY khi sinh
                c = {**c,
                     "points": _relink_inline_sources(c.get("points"), batch=batch),
                     "detail": _relink_inline_sources(c.get("detail"), batch=batch)}
                # canonical_title: ngăn case-collision (LLM tạo 'Radar — X' rồi 'Radar — x')
                stem = wiki.canonical_title(vault, wiki.safe_title(f"Radar — {c['title']}"))
                srcs = [batch[i - 1] for i in c["articles"]]
                detail_stem = (
                    wiki.canonical_title(
                        vault, wiki.safe_title(f"Radar — {c['title']}{_DETAIL_SUFFIX}"))
                    if c.get("detail") else None
                )
                if _upsert_summary_note(wdir, stem, detail_stem, c, srcs, today) == "update":
                    updated += 1
                if detail_stem:             # bản chi tiết đi kèm (note tóm tắt link sang)
                    _write_detail_note(wdir, detail_stem, stem, c, srcs, today)
                if stem not in seen:        # chủ đề trùng giữa các lô → đã gộp, không đếm lại
                    seen.add(stem)
                    created.append(stem)
        mode = "llm" if created else "raw"
    if mode == "llm":                         # có phân tích → decay + bảng nổi cộm
        archived = _archive_cold_topics(vault, today, archive_days=archive_days)
        _build_trending_topics(vault, today, decay_days=decay_days)
        relink_pages(vault, apply=True)       # dọn link bịa còn sót ở trang KHÔNG regenerate lô này
    elif not analyze:                         # --no-analyze: chủ ý lấy note thô 1 tin/file
        for r in recs:
            stem = wiki.safe_title(f"Radar — {capture._slugify(r['title'], 50)}")
            (wdir / f"{stem}.md").write_text(_render_raw_note(r, today), "utf-8")
            created.append(stem)
    else:                                     # analyze=True nhưng LLM lỗi toàn bộ lô (vd 503)
        logger.warning("radar notes: mọi lô LLM lỗi → GIỮ topic note cũ, không tạo note thô")
        wiki.log_event(vault, "radar", "0 note", "→ LLM tạm lỗi, giữ note cũ")
        return {
            "error": "LLM tạm lỗi (vd 503 quá tải) — giữ note cũ, thử lại sau",
            "mode": "raw", "notes": 0, "updated": 0, "archived": 0, "linked": 0, "titles": [],
        }
    wiki.rebuild_index(vault)
    wiki.log_event(
        vault, "radar", f"{len(created)} note",
        f"→ mode={mode} · {updated} cập nhật · {archived} archived",
    )
    linked = 0
    if link and mode == "llm":                # nối topic note tương tự (cosine); offline → bỏ
        for t in created:
            try:
                linked += len(wiki.evolve_neighbors(vault, t))
            except Exception:  # noqa: BLE001 — không có model/offline → không nối, không sập
                break
    wikilinks = 0
    if link and mode == "llm":                # từ khoá → [[link]] kiểu Wikipedia (0 LLM)
        try:
            from . import wikilink

            backfill_aliases(vault)           # trang cũ chưa có alias → suy từ tiêu đề
            wikilinks = wikilink.run(
                vault, apply=True, review=False, gate=_LINK_GATE,
            )["links"]
        except Exception as e:  # noqa: BLE001 — thiếu dep/model → bỏ qua, không chặn notes
            logger.warning(f"radar autolink bỏ qua ({e})")
    return {
        "notes": len(created), "mode": mode, "updated": updated, "archived": archived,
        "linked": linked, "wikilinks": wikilinks, "titles": created,
    }
