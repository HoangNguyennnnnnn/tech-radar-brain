"""Nguồn tin: API có sẵn TÍN HIỆU cộng đồng, nguồn dự phòng, và sổ theo dõi để bot TỰ CHỈNH.

Ba việc, đều 0 LLM:

1. **Nguồn có tín hiệu** — ngoài RSS, đọc thẳng JSON của nơi cộng đồng đã xếp hạng sẵn:
   Hugging Face Daily Papers (👍), model đang nổi trên Hugging Face (❤), repo GitHub MỚI nhiều
   sao nhất tuần (⭐). Tin đi kèm con số → `radar.score` xếp hạng được.
2. **Nguồn dự phòng** — arXiv có hai máy chủ RSS (`rss.arxiv.org`, `export.arxiv.org`); cái này
   rỗng/lỗi thì thử cái kia (25/12/2026: export.* rỗng cả 5 mục trong khi rss.* có 155 tin).
3. **Tự chỉnh** — mỗi lượt crawl ghi NỐI một dòng/nguồn vào sổ `_meta/radar_sources.tsv`
   (`merge=union`, không có file state máy). Từ sổ đó:
   • trần của nguồn có trần riêng = số "tin tốt" nguồn đó thật sự có mỗi ngày (×1,25), kẹp trong
     [⅕ trần gốc, 2× trần gốc] → nguồn nhiều tin hay được nới, nguồn toàn tin thường tự co lại;
   • nguồn lỗi/rỗng nhiều ngày liền hiện lên bảng;
   • trang web hay cho tin tốt (đến qua Hacker News) mà chưa theo dõi trực tiếp → dò RSS của nó,
     thêm vào `_meta/radar_feeds.txt` (mỗi lượt tối đa 1 nguồn); nguồn tự thêm mà 3 tuần không có
     tin tốt → tự bỏ.
"""

from __future__ import annotations

import json
import logging
import math
import re
from collections import defaultdict
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urljoin, urlparse

from .score import GOOD_SCORE, domain

logger = logging.getLogger("secondbrain.radar")

SOURCES_LOG = "radar_sources.tsv"
EXTRA_FEEDS = "radar_feeds.txt"
HF_MIN_UPVOTES = 5              # dưới ngưỡng thì chưa phải tín hiệu; mai đủ phiếu sẽ được lấy
EXTRA_FEED_CAP = 5              # nguồn tự thêm: mỗi lượt tối đa 5 tin
MAX_EXTRA_FEEDS = 12


# ── 1. Nguồn JSON có tín hiệu ────────────────────────────────────────────────────────────────────
_SINCE = re.compile(r"\{since(\d+)\}")


def expand_url(url: str, today: date | None = None) -> str:
    """``{sinceN}`` trong URL nguồn → ngày cách đây N hôm, vd ``created:>{since7}`` = "repo tạo
    trong tuần này". URL gốc (chưa điền) vẫn là khoá của nguồn trong bảng và sổ theo dõi."""
    base = today or datetime.now(UTC).date()
    return _SINCE.sub(lambda m: (base - timedelta(days=int(m.group(1)))).isoformat(), url)


def _rows(text: str, what: str) -> list[dict]:
    try:
        data = json.loads(text)
    except ValueError as e:
        logger.warning(f"{what} JSON lỗi: {e}")
        return []
    if isinstance(data, dict):
        data = data.get("items") or []
    return [r for r in data if isinstance(r, dict)] if isinstance(data, list) else []


def _parse_hf_daily(text: str) -> list[dict]:
    """JSON Hugging Face Daily Papers → item như _parse_feed, NHIỀU 👍 TRƯỚC. JSON hỏng → [].

    Link quy về arxiv.org/abs/<id> để dedup được với feed arXiv.
    """
    out: list[tuple[int, dict]] = []
    for row in _rows(text, "HF daily papers"):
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
            "signal": f"hf {votes}",
            "on_topic": True,
        }))
    out.sort(key=lambda t: t[0], reverse=True)
    return [item for _, item in out]


# Bản đóng gói lại của model có sẵn (lượng tử hoá, gỡ kiểm duyệt, gộp LoRA…): đo 25/12/2026, 7/10
# "model mới nổi" là GGUF/Uncensored của cùng 2 model gốc → bỏ, chỉ giữ bản GỐC của tác giả.
_MODEL_REPACK = re.compile(
    r"gguf|ggml|awq|gptq|exl[23]|mlx|onnx|quant|[-_.](?:4|8)bit|bnb|fp8|imatrix|uncensored|"
    r"abliterat|heretic|[-_.]lora\b|merge[d]?\b|[-_.]gsq\b|[-_.]rco\b", re.IGNORECASE)
_MODEL_REPACKERS = ("unsloth", "bartowski", "mradermacher", "thebloke", "lmstudio-community",
                    "mlx-community", "quantfactory", "second-state")

# Repo "mới nhiều sao" lẫn rác câu sao (crack, cheat, jailbreak, nội dung người lớn) — đo cùng ngày:
# 6/30 repo đầu bảng thuộc loại này.
_REPO_JUNK = re.compile(
    r"download|crack(?:ed)?\b|keygen|cheats?\b|aimbot|unlock(?:er|ed)?\b|activator|girlfriend|"
    r"nsfw|uncensored|jailbreak|exploit host|\bmod apk|license key|serial key|fairplay|permasign|"
    r"giveaway|premium (?:unlocked|free)|wallet drain|\bcasino\b|\bbetting\b", re.IGNORECASE)


def _parse_hf_models(text: str) -> list[dict]:
    """JSON `huggingface.co/api/models?sort=trendingScore` → model ĐANG NỔI, nổi nhất trước.

    ``published`` = ngày tạo repo model → bộ lọc ``--days`` của crawl tự bỏ model cũ còn nổi
    (chỉ giữ model MỚI ra trong tuần). Bỏ bản đóng gói lại (GGUF, uncensored…)."""
    out: list[tuple[float, dict]] = []
    for row in _rows(text, "HF models"):
        mid = str(row.get("id") or row.get("modelId") or "").strip()
        if not mid or row.get("private"):
            continue
        if _MODEL_REPACK.search(mid) or mid.split("/")[0].lower() in _MODEL_REPACKERS:
            continue
        likes, downloads = int(row.get("likes") or 0), int(row.get("downloads") or 0)
        trend = float(row.get("trendingScore") or 0)
        task = row.get("pipeline_tag") or "model"
        tags = [t for t in (row.get("tags") or []) if isinstance(t, str) and ":" not in t][:8]
        out.append((trend, {
            "title": f"{mid} — model {task} đang nổi trên Hugging Face",
            "link": f"https://huggingface.co/{mid}",
            "summary": (f"❤ {likes} · {downloads} lượt tải · điểm trending {trend:g} "
                        f"(Hugging Face) · loại: {task}"
                        + (f" · thẻ: {', '.join(tags)}" if tags else "")),
            "published": row.get("createdAt") or "",
            "signal": f"likes {likes}",
            "on_topic": True,
        }))
    out.sort(key=lambda t: t[0], reverse=True)
    return [item for _, item in out]


def _parse_github_repos(text: str) -> list[dict]:
    """JSON GitHub Search (repo tạo trong tuần, nhiều ⭐ nhất) → item, nhiều sao trước.

    Bắt dự án mới ngay ngày đầu (vd anthropics/rattle 17/12/2026 — kho chỉ thấy sau 2 ngày qua
    Hacker News). Bỏ fork, repo không mô tả và rác câu sao. KHÔNG gắn ``on_topic``: vẫn phải qua
    bộ lọc AI/IT của crawl như tin thường."""
    out: list[tuple[int, dict]] = []
    for row in _rows(text, "GitHub search"):
        name, url = row.get("full_name"), row.get("html_url")
        if not name or not url or row.get("fork") or row.get("archived"):
            continue
        stars = int(row.get("stargazers_count") or 0)
        lang = row.get("language") or ""
        topics = ", ".join((row.get("topics") or [])[:6])
        desc = " ".join(str(row.get("description") or "").split())
        if not desc or _REPO_JUNK.search(f"{name} {desc} {topics}"):
            continue
        head = f"⭐ {stars} (repo tạo {str(row.get('created_at') or '')[:10]})"
        out.append((stars, {
            "title": str(name),
            "link": str(url),
            "summary": head + (f" · {lang}" if lang else "")
                       + (f" · chủ đề: {topics}" if topics else "") + f" — {desc}",
            "published": row.get("created_at") or "",
            "signal": f"stars {stars}",
        }))
    out.sort(key=lambda t: t[0], reverse=True)
    return [item for _, item in out]


_JSON_SOURCES = (
    ("/api/daily_papers", _parse_hf_daily),
    ("huggingface.co/api/models", _parse_hf_models),
    ("api.github.com/search/repositories", _parse_github_repos),
)


def parse_source(url: str, text: str) -> list[dict] | None:
    """Nguồn JSON đã biết → danh sách item ĐÃ XẾP theo tín hiệu. Không phải nguồn JSON → None
    (để crawl đọc như RSS/Atom)."""
    for frag, fn in _JSON_SOURCES:
        if frag in url:
            return fn(text)
    return None


# ── 2. Nguồn dự phòng ────────────────────────────────────────────────────────────────────────────
_ARXIV_RSS = re.compile(r"^https?://(rss|export)\.arxiv\.org/rss/(\S+)$")


def mirror_of(url: str) -> str | None:
    """Máy chủ RSS còn lại của arXiv cho cùng chuyên mục; nguồn khác → None."""
    m = _ARXIV_RSS.match(url)
    if not m:
        return None
    host, cat = m.groups()
    return (f"http://export.arxiv.org/rss/{cat}" if host == "rss"
            else f"https://rss.arxiv.org/rss/{cat}")


# ── 3. Sổ theo dõi nguồn + tự chỉnh trần ─────────────────────────────────────────────────────────
def _meta(vault: str | Path, name: str) -> Path:
    from .. import wiki

    return wiki.meta_dir(vault) / name


def log_run(vault: str | Path, per_feed: dict[str, dict], today: str | None = None) -> int:
    """Ghi NỐI kết quả 1 lượt crawl: ngày · nguồn · trạng thái · mục · lưu · tin tốt · bị cắt."""
    if not per_feed:
        return 0
    today = today or date.today().isoformat()
    p = _meta(vault, SOURCES_LOG)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        for url, st in per_feed.items():
            fh.write(f"{today}\t{url}\t{st.get('status', '')}\t{st.get('items', 0)}\t"
                     f"{st.get('new', 0)}\t{st.get('good', 0)}\t{st.get('dropped', 0)}\n")
    return len(per_feed)


def read_log(vault: str | Path) -> list[dict]:
    p = _meta(vault, SOURCES_LOG)
    if not p.exists():
        return []
    rows: list[dict] = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        parts = ln.split("\t")
        if len(parts) != 7:
            continue
        try:
            rows.append({"date": date.fromisoformat(parts[0]), "url": parts[1], "status": parts[2],
                         "items": int(parts[3]), "new": int(parts[4]), "good": int(parts[5]),
                         "dropped": int(parts[6])})
        except ValueError:
            continue
    return rows


def supply(vault: str | Path, *, today: date | None = None, window: int = 14) -> dict[str, dict]:
    """Mỗi nguồn trong ``window`` ngày: số ngày có dữ liệu, tin tốt/ngày, số NGÀY liền lỗi/rỗng.

    Nhiều lượt cùng ngày (CI + chạy tay) → lấy lượt có nhiều tin tốt nhất của ngày đó (lượt sau
    chỉ còn thấy phần thừa)."""
    today = today or date.today()
    per_day: dict[str, dict[date, dict]] = defaultdict(dict)
    for r in read_log(vault):
        if (today - r["date"]).days > window or r["date"] > today:
            continue
        cur = per_day[r["url"]].get(r["date"])
        ok = r["status"] == "ok"
        if cur is None:
            per_day[r["url"]][r["date"]] = {"good": r["good"], "new": r["new"], "ok": ok}
        else:
            cur["good"] = max(cur["good"], r["good"])
            cur["new"] += r["new"]
            cur["ok"] = cur["ok"] or ok
    out: dict[str, dict] = {}
    for url, days in per_day.items():
        ordered = sorted(days.items())
        ok_days = [d for d, v in ordered if v["ok"]]
        streak = 0
        for _, v in reversed(ordered):
            if v["ok"]:
                break
            streak += 1
        out[url] = {
            "days": len(ok_days),
            "good_per_day": (sum(v["good"] for _, v in ordered if v["ok"]) / len(ok_days)
                             if ok_days else 0.0),
            "saved": sum(v["new"] for _, v in ordered),
            "fail_days": streak,
            "last_ok": ok_days[-1] if ok_days else None,
            "first": ordered[0][0],
        }
    return out


def tuned_caps(
    vault: str | Path, base_caps: dict[str, int], *, today: date | None = None,
    window: int = 14, min_days: int = 3,
) -> dict[str, int]:
    """Trần tự chỉnh cho các nguồn CÓ trần riêng (``base_caps``: url → trần gốc).

    trần = ⌈1,25 × tin tốt/ngày⌉, kẹp trong [max(3, gốc//5), 2×gốc]. Chưa đủ ``min_days`` ngày dữ
    liệu → giữ trần gốc. Nguồn không có trần riêng (blog của lab…) không bị đụng tới."""
    sup = supply(vault, today=today, window=window)
    out: dict[str, int] = {}
    for url, base in base_caps.items():
        s = sup.get(url)
        if base <= 0 or not s or s["days"] < min_days:
            continue
        lo, hi = max(3, base // 5), base * 2
        out[url] = min(hi, max(lo, math.ceil(s["good_per_day"] * 1.25)))
    return out


# ── Nguồn tự thêm / tự bỏ ────────────────────────────────────────────────────────────────────────
# Tên miền chung chung: một trang ở đây hay không nói gì về cả tên miền → không dò RSS.
_GENERIC_HOSTS = (
    "github.com", "github.io", "arxiv.org", "news.ycombinator.com", "twitter.com", "x.com",
    "youtube.com", "youtu.be", "medium.com", "substack.com", "reddit.com", "wikipedia.org",
    "google.com", "apple.com", "linkedin.com", "facebook.com", "vercel.app", "netlify.app",
    "pages.dev", "notion.site", "huggingface.co", "gitlab.com", "bsky.app", "mastodon.social",
)
_FEED_LINK = re.compile(
    r"<link\b[^>]*\btype=[\"']application/(?:rss|atom)\+xml[\"'][^>]*>", re.IGNORECASE)
_HREF = re.compile(r"\bhref=[\"']([^\"']+)[\"']", re.IGNORECASE)
_COMMON_FEED_PATHS = ("/feed", "/rss.xml", "/atom.xml", "/feed.xml", "/index.xml", "/rss")


def _site(host: str) -> str:
    """Tên miền gốc thô (2 nhãn cuối): 'developer.nvidia.com' và 'blogs.nvidia.com' cùng nhà."""
    parts = host.split(".")
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def extra_feeds(vault: str | Path) -> list[str]:
    """Nguồn bot tự thêm (1 URL/dòng, phần sau '#' là ghi chú) trong `_meta/radar_feeds.txt`."""
    p = _meta(vault, EXTRA_FEEDS)
    if not p.exists():
        return []
    out: list[str] = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        url = ln.split("#", 1)[0].strip()
        if url.startswith("http") and url not in out:
            out.append(url)
    return out


def find_feed(site_url: str, fetch) -> str | None:
    """Dò RSS/Atom của một trang: thẻ <link rel=alternate> ở trang chủ, rồi các đường dẫn quen.

    Chỉ nhận feed đọc được ≥3 mục có tiêu đề + link. ``fetch(url) -> str`` (ném lỗi khi hỏng)."""
    from .. import capture

    def _valid(url: str) -> bool:
        try:
            items = capture._parse_feed(fetch(url))
        except Exception:  # noqa: BLE001 — feed hỏng/không có → thử đường khác
            return False
        return sum(1 for it in items if it.get("title") and it.get("link")) >= 3

    try:
        html = fetch(site_url)
    except Exception:  # noqa: BLE001
        html = ""
    cands: list[str] = []
    for tag in _FEED_LINK.findall(html or "")[:5]:
        if m := _HREF.search(tag):
            cands.append(urljoin(site_url, m.group(1)))
    cands += [urljoin(site_url, p) for p in _COMMON_FEED_PATHS]
    for url in dict.fromkeys(cands):
        if urlparse(url).scheme in ("http", "https") and _valid(url):
            return url
    return None


def candidate_sites(
    vault: str | Path, feeds: list[str], *, today: date | None = None, window: int = 14,
    min_good: int = 3, min_days: int = 2,
) -> list[dict]:
    """Trang web cho ≥ ``min_good`` tin tốt trong ≥ ``min_days`` ngày khác nhau (``window`` ngày
    gần đây) mà CHƯA có nguồn nào theo dõi trực tiếp → ứng viên nguồn mới, nhiều tin tốt trước."""
    from .feeds import _raw_record
    from .queue import capture_date
    from .score import score_item

    today = today or date.today()
    covered = {_site(domain(u)) for u in feeds}
    stat: dict[str, dict] = defaultdict(lambda: {"good": 0, "days": set(), "titles": []})
    for f in sorted((Path(vault) / "00_Inbox").glob("*_radar_*.md")):
        d = capture_date(f.stem)
        if d is None or not (0 <= (today - d).days <= window):
            continue
        try:
            rec = _raw_record(f)
        except Exception:  # noqa: BLE001 — note hỏng → bỏ qua
            continue
        host = domain(rec["source"])
        if not host or _site(host) in covered or any(
                host == g or host.endswith("." + g) for g in _GENERIC_HOSTS):
            continue
        if score_item(rec["title"], rec["summary"], rec["source"],
                      signal=rec.get("signal", ""), also=rec.get("also", 0)) < GOOD_SCORE:
            continue
        s = stat[host]
        s["good"] += 1
        s["days"].add(d)
        s["titles"].append(rec["title"])
    out = [{"host": h, "good": s["good"], "days": len(s["days"]), "titles": s["titles"][:3]}
           for h, s in stat.items() if s["good"] >= min_good and len(s["days"]) >= min_days]
    out.sort(key=lambda r: (-r["good"], r["host"]))
    return out


_NO_RSS = re.compile(r"^#\s*không-có-rss\s+(\S+)")


def _public_host(host: str) -> bool:
    """Tên miền phân giải ra địa chỉ CÔNG KHAI (không phải mạng nội bộ / loopback)? Bot tự dò RSS
    theo tên miền lấy từ nội dung tin — không được để một tin trỏ nó vào máy trong mạng riêng."""
    import ipaddress
    import socket

    try:
        infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
    except OSError:
        return False
    try:
        return bool(infos) and all(ipaddress.ip_address(i[4][0]).is_global for i in infos)
    except ValueError:
        return False


def evolve_feeds(
    vault: str | Path, feeds: list[str], *, fetch=None, today: date | None = None,
    max_add: int = 1, drop_after_days: int = 21,
) -> dict:
    """Một bước TỰ CHỈNH danh sách nguồn (gọi sau crawl): bỏ nguồn tự thêm không còn tin tốt,
    thêm tối đa ``max_add`` nguồn mới dò được RSS. Trả {'added', 'dropped', 'candidates'} và ghi
    `_meta/radar_feeds.txt`. Không bao giờ đụng nguồn mặc định (``feeds``).

    ``fetch`` (test truyền vào) bỏ trống → tải thật, và chỉ dò tên miền công khai."""
    from .. import capture

    today = today or date.today()
    public = (lambda h: True) if fetch else _public_host
    fetch = fetch or (lambda u: capture._fetch_url(u, timeout=8, retries=0))
    p = _meta(vault, EXTRA_FEEDS)
    lines = p.read_text(encoding="utf-8").splitlines() if p.exists() else []
    before = list(lines)
    extra = extra_feeds(vault)
    sup = supply(vault, today=today, window=drop_after_days)
    dropped = [u for u in extra
               if (s := sup.get(u)) and (today - s["first"]).days >= drop_after_days - 1
               and s["good_per_day"] == 0]
    if dropped:
        lines = [ln for ln in lines if ln.split("#", 1)[0].strip() not in dropped]
        extra = [u for u in extra if u not in dropped]
    cands = candidate_sites(vault, list(feeds) + extra, today=today)
    tried = {m.group(1) for ln in lines if (m := _NO_RSS.match(ln.strip()))}
    added: list[str] = []
    for c in cands:
        if len(added) >= max_add or len(extra) + len(added) >= MAX_EXTRA_FEEDS:
            break
        if c["host"] in tried or not public(c["host"]):
            continue
        feed = find_feed(f"https://{c['host']}/", fetch)
        if feed and feed not in feeds and feed not in extra:
            lines.append(f"{feed}  # tự thêm {today.isoformat()}: {c['good']} tin tốt/"
                         f"{c['days']} ngày từ {c['host']}")
            added.append(feed)
        elif not feed:                       # ghi nhớ để không dò lại mỗi đêm
            lines.append(f"# không-có-rss {c['host']} (dò {today.isoformat()})")
    if lines != before:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return {"added": added, "dropped": dropped, "candidates": cands}


def _name(url: str) -> str:
    return re.sub(r"^https?://(www\.)?", "", url)


def render_tuning(
    vault: str | Path, feeds: list[str], base_caps: dict[str, int], caps: dict[str, int], *,
    today: date | None = None, evolved: dict | None = None,
) -> str:
    """Phần 'bot tự chỉnh' nối vào `docs/radar-sources.md`: trần tự chỉnh, nguồn chết nhiều
    ngày, nguồn tự thêm/bỏ, ứng viên nguồn mới."""
    today = today or date.today()
    sup = supply(vault, today=today)
    name = _name
    lines = ["", "## Bot tự chỉnh (14 ngày gần nhất)", "",
             "| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |",
             "|---|--:|--:|--:|"]
    for url, base in base_caps.items():
        s = sup.get(url)
        gpd = f"{s['good_per_day']:.1f}" if s and s["days"] else "chưa đủ dữ liệu"
        lines.append(f"| {name(url)} | {gpd} | {base} | {caps.get(url, base)} |")
    dead = [(u, s) for u, s in sup.items() if s["fail_days"] >= 3 and u in feeds]
    if dead:
        lines += ["", "**Nguồn lỗi/rỗng ≥ 3 ngày liền** (kiểm tra hoặc thay):", ""]
        lines += [f"- {name(u)} — {s['fail_days']} ngày, lần cuối đọc được: "
                  f"{s['last_ok'] or 'chưa lần nào'}" for u, s in sorted(dead)]
    extra = extra_feeds(vault)
    if extra:
        lines += ["", "**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):", ""]
        lines += [f"- {name(u)}" for u in extra]
    if evolved:
        if evolved.get("added"):
            lines += ["", "**Vừa thêm:** " + ", ".join(name(u) for u in evolved["added"])]
        if evolved.get("dropped"):
            lines += ["", "**Vừa bỏ (3 tuần không có tin tốt):** "
                      + ", ".join(name(u) for u in evolved["dropped"])]
        cands = [c for c in evolved.get("candidates", [])][:8]
        if cands:
            lines += ["", "**Trang hay cho tin tốt mà chưa theo dõi trực tiếp:**", ""]
            lines += [f"- {c['host']} — {c['good']} tin tốt / {c['days']} ngày" for c in cands]
    return "\n".join(lines) + "\n"
