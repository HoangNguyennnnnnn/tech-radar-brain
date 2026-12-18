"""Tiêu điểm radar theo mục tiêu — áp ý tưởng ACORN (NeurIPS 2026) vào tin hằng ngày.

ACORN: AI chấm điểm mọi mẫu (không bao giờ đúng 100%), người chỉ duyệt được ít → dồn lượt duyệt
vào mẫu làm KẾT LUẬN cần chốt bớt bất định nhất (Target EIG), không vào mẫu điểm cao nhất
(max-score chọn trùng lặp: cần 125–175 lượt duyệt mỗi loài so với 50–75). Áp sang radar:

  mẫu            tin thô trong cửa sổ ngày (00_Inbox/*_radar_*)
  điểm liên tục  độ gần tin ↔ từng MỤC TIÊU (embedding), chuẩn hoá z theo mục tiêu trên kho tham
                 chiếu 14 ngày — không chia 🔴/🟡/🟢
  mục tiêu       do NGƯỜI viết: giả thuyết trên 'Bảng giả thuyết' (trọng số theo trạng thái) +
                 _meta/problem-seeds.md + _meta/focus-targets.md
  hiệu chỉnh     2 phân phối Normal (liên quan / không) trên z → log Bayes factor; CHỈ học từ nhãn
                 của người (phản hồi + tin tự capture) — 'tách rời' như ACORN: không học từ chính
                 lựa chọn của nó, không học từ nhãn LLM
  kết luận       P(có ≥1 tin đổi quyết định về mục tiêu t trong cửa sổ) = 1 − Π(1 − q_it)
  chọn tin       tham lam theo F(S) = Σ_t w_t·[1 − Π_{j∈S}(1 − q_jt)]: giá trị kỳ vọng GẶP tin đổi
                 quyết định, lợi ích giảm dần trong cùng mục tiêu → không chọn trùng chuyện.
                 Khác Target EIG gốc (giảm entropy của 'loài có/không'): tin phải ĐỌC mới dùng được,
                 nên đo xác suất gặp được tin thay vì độ chắc của 'có/không'.
  dừng           lợi ích biên < ngưỡng → báo 'hôm nay chỉ có n tin đáng đọc'
  khám phá       1 suất ngẫu nhiên ngoài mục tiêu — chống buồng vang (lỗi độc lập, như Agreement
                 Trap: bốc ngẫu nhiên không chung điểm mù với bộ lọc)

Ponytail: chưa dùng tin 'đã xem mà không lưu' làm nhãn âm ngầm (cần log tin đã hiện) — chỉ nhãn âm
tường minh, và nhãn âm chỉ loại tin khỏi lần chọn sau.
"""

from __future__ import annotations

import datetime as _dt
import json
import math
import random
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

PAGE_TITLE = "Tiêu điểm radar"
WATCH_FILE = "focus-targets.md"         # _Wiki/_meta/focus-targets.md — mối quan tâm theo dõi
FEEDBACK_FILE = "focus-feedback.jsonl"  # _Wiki/_meta/focus-feedback.jsonl — nhãn của người
CACHE = ".focus.embcache.json"
STATUS_WEIGHT = {"đang-thử": 1.0, "đề-xuất": 0.6, "xác-nhận": 0.3}   # bác-bỏ → bỏ
SEED_WEIGHT = WATCH_WEIGHT = 0.8
PRIOR_MU1, PRIOR_SD1, PRIOR_K = 4.0, 1.5, 3.0   # tin liên quan ~ N(4, 1.5²) trên thang z
DAILY_RATE = 0.3       # kỳ vọng số tin đổi quyết định / mục tiêu / ngày (đặt prior π)
REF_DAYS, REF_CAP = 14, 600   # 600 mẫu đủ cho trung vị/MAD; embedding CPU ~10 tin/giây
# Lợi ích biên tối thiểu (× trọng số lớn nhất). Dưới mức này là nhiễu nền: tin khớp nhất của một
# mục tiêu KHÔNG có tin liên quan thường vẫn cho q ~0,05–0,15.
EPS = 0.15
_UI_JUNK = ("Skip to content", "Navigation Menu", "Branches Tags", "Open more actions menu",
            "Your Privacy Choices")
_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2})_")
_ARXIV = re.compile(r"(\d{4}\.\d{4,5})")


@dataclass
class Item:
    slug: str
    title: str
    url: str
    date: str
    text: str
    manual: bool = False


@dataclass
class Target:
    title: str
    kind: str          # hypothesis | seed | watch
    text: str
    weight: float


@dataclass
class Scored:
    items: list[Item]
    targets: list[Target]
    q: object                      # ndarray (n_items, n_targets)
    vecs: object                   # ndarray item vectors (cho chống trùng)
    calib: dict = field(default_factory=dict)


# ── 1. Đọc dữ liệu ───────────────────────────────────────────────────────────────────────────────
def _inbox(vault: str | Path) -> Path:
    return Path(vault) / "00_Inbox"


def _read_item(path: Path) -> Item | None:
    m = _DATE.match(path.name)
    if not m:
        return None
    try:
        raw = path.read_text(encoding="utf-8", errors="ignore")[:6000]
    except OSError:
        return None
    meta: dict = {}
    body = raw
    if raw.startswith("---"):
        parts = raw.split("\n---", 1)
        if len(parts) == 2:
            import yaml

            try:
                meta = yaml.safe_load(parts[0][3:]) or {}
            except yaml.YAMLError:
                meta = {}
            body = parts[1].split("\n", 1)[1] if "\n" in parts[1] else ""
    title, rest = path.stem[11:].replace("_", " "), []
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("# ") and title == path.stem[11:].replace("_", " "):
            title = s[2:].strip()
        elif s and not s.startswith((">", "#", "---", *_UI_JUNK)) and s.count("|") < 2:
            rest.append(s)          # bỏ bảng (danh sách file GitHub) và chữ giao diện trang
        if sum(len(x) for x in rest) > 450:
            break
    url = str(meta.get("source") or "")
    if not url.startswith("http"):
        url = ""
    excerpt = " ".join(rest)[:400]     # tiêu đề + đoạn đầu: đủ ý, embedding nhanh gấp đôi bản 800
    return Item(slug=path.stem, title=title, url=url, date=m.group(1),
                text=f"{title}. {excerpt}"[:500], manual="_radar_" not in path.name)


class Inbox:
    """00_Inbox đọc theo ngày, có cache — tiêu điểm/backtest hỏi lặp nhiều cửa sổ chồng nhau."""

    def __init__(self, vault: str | Path):
        self.root = _inbox(vault)
        self._by_date: dict[str, list[Path]] = {}
        for p in self.root.glob("*.md") if self.root.exists() else []:
            m = _DATE.match(p.name)
            if m:
                self._by_date.setdefault(m.group(1), []).append(p)
        self._cache: dict[Path, Item | None] = {}

    def _get(self, path: Path) -> Item | None:
        if path not in self._cache:
            self._cache[path] = _read_item(path)
        return self._cache[path]

    def between(self, start: _dt.date, end: _dt.date, *, radar: bool = True) -> list[Item]:
        """Tin có ngày trong [start, end]; radar=True: tin crawl, False: tin bạn tự capture."""
        lo, hi = start.isoformat(), end.isoformat()
        out = []
        for d in sorted(k for k in self._by_date if lo <= k <= hi):
            for p in sorted(self._by_date[d]):
                if ("_radar_" in p.name) == radar and (it := self._get(p)):
                    out.append(it)
        return out

    def manual(self) -> list[Item]:
        """Tin bạn TỰ capture (không qua crawl) = nhãn dương ngầm: bạn thấy đáng giữ."""
        return self.between(_dt.date(2000, 1, 1), _dt.date(2999, 1, 1), radar=False)

    def note(self, slug: str) -> Item | None:
        path = self.root / f"{slug}.md"
        return self._get(path) if path.exists() else None


def items_between(vault: str | Path, start: _dt.date, end: _dt.date, *,
                  radar: bool = True) -> list[Item]:
    return Inbox(vault).between(start, end, radar=radar)


def manual_items(vault: str | Path) -> list[Item]:
    return Inbox(vault).manual()


def targets(vault: str | Path, *, kinds: tuple[str, ...] = ("hypothesis", "seed", "watch")
            ) -> list[Target]:
    from . import conjecture
    from .wiki.base import meta_dir

    out: list[Target] = []
    if "hypothesis" in kinds:
        for n in conjecture._conjecture_pages(vault):
            w = STATUS_WEIGHT.get(str(n.meta.get("conjecture_status") or "đề-xuất"))
            if w is None:
                continue
            hyp = re.search(r"^## Giả thuyết\s*\n(.+?)(?=^##\s|\Z)", n.body, re.S | re.M)
            name = n.title.removeprefix(conjecture.PAGE_PREFIX)
            out.append(Target(n.title, "hypothesis",
                              f"{name}. {hyp.group(1).strip() if hyp else ''}"[:600], w))
    if "seed" in kinds:
        out += [Target(s.title, "seed", s.items[0], SEED_WEIGHT)
                for s in conjecture.read_seeds(vault)]
    if "watch" in kinds:
        path = meta_dir(vault) / WATCH_FILE
        if path.exists():
            for ln in path.read_text(encoding="utf-8").splitlines():
                m = re.match(r"^\s*[-*]\s+(.+)$", ln)
                if m and m.group(1).strip():
                    t = m.group(1).strip()
                    short = t if len(t) <= 80 else t[:80].rsplit(" ", 1)[0].rstrip(",;:(") + "…"
                    out.append(Target(f"Theo dõi: {short}", "watch", t, WATCH_WEIGHT))
    return out


def load_feedback(vault: str | Path) -> list[dict]:
    from .wiki.base import meta_dir

    path = meta_dir(vault) / FEEDBACK_FILE
    if not path.exists():
        return []
    out = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(ln))
        except json.JSONDecodeError:
            continue
    return out


def record_feedback(vault: str | Path, note: str, useful: bool, target: str = "",
                    by: str = "user", today: _dt.date | None = None) -> dict:
    """Ghi 1 nhãn của NGƯỜI (append-only). note = slug note thô (có/không '.md')."""
    from .wiki.base import meta_dir

    slug = Path(str(note)).name.removesuffix(".md")
    if not (_inbox(vault) / f"{slug}.md").exists():
        return {"ok": False, "error": f"không thấy note thô '{slug}' trong 00_Inbox"}
    path = meta_dir(vault) / FEEDBACK_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    row = {"date": (today or _dt.date.today()).isoformat(), "note": slug,
           "useful": bool(useful), "target": target or "", "by": by}
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"ok": True, "recorded": row, "n_feedback": len(load_feedback(vault))}


# ── 2. Điểm liên tục + hiệu chỉnh tách rời ───────────────────────────────────────────────────────
def calibrate(z_pos: list[float]) -> dict:
    """N(μ1, σ1) của tin liên quan trên thang z, co về prior bằng K giả-quan-sát. Sàn σ1 ≥ 1 và
    μ1 ≥ 1.5 giữ log Bayes factor đơn điệu tăng theo z (≥ 0) — tránh ảo giác đuôi Normal."""
    z_pos = [min(max(float(z), -5.0), 12.0) for z in z_pos]   # một nhãn lạ không kéo lệch cả thang
    n = len(z_pos)
    mean = sum(z_pos) / n if n else PRIOR_MU1
    var = (sum((z - mean) ** 2 for z in z_pos) / (n - 1)) if n > 1 else PRIOR_SD1 ** 2
    mu1 = (n * mean + PRIOR_K * PRIOR_MU1) / (n + PRIOR_K)
    sd1 = math.sqrt((n * var + PRIOR_K * PRIOR_SD1 ** 2) / (n + PRIOR_K))
    return {"mu1": round(max(mu1, 1.5), 3), "sd1": round(max(sd1, 1.0), 3), "n_pos": n}


def log_bf(z, calib: dict):
    """log N(z; μ1, σ1) − log N(z; 0, 1) với z cắt ở 0: độ gần dưới trung vị không bao giờ làm
    TĂNG khả năng liên quan. Nhận số hoặc mảng numpy."""
    import numpy as np

    z = np.maximum(np.asarray(z, dtype=float), 0.0)
    mu, sd = calib["mu1"], calib["sd1"]
    return -0.5 * ((z - mu) / sd) ** 2 - math.log(sd) + 0.5 * z ** 2


def relevance(zmat, calib: dict, pi: float):
    """q_it = P(tin i đổi quyết định về mục tiêu t | điểm) = σ(logit π + log BF(z_it))."""
    import numpy as np

    logit = math.log(pi / (1 - pi)) + log_bf(zmat, calib)
    return 1 / (1 + np.exp(-np.clip(logit, -40, 40)))


SCALE_FLOOR = {"embedding": 0.01, "tfidf": 0.05}   # sàn thang z (đơn vị cosine) theo backend


def _zstats(sims, floor: float = 0.01) -> tuple:
    """Tâm = trung vị; thang = max(nửa trái (p50 − p16), MAD·1.4826, sàn) theo cột (mục tiêu).
    Nửa trái không dính đuôi tin liên quan → mục tiêu nhiều tin không bị nén z. Sàn theo backend:
    TF-IDF thưa (nhất là khác ngôn ngữ) cho đa số cos = 0 → không có sàn thì va chạm băm nhỏ xíu
    cũng thành z khổng lồ."""
    import numpy as np

    med = np.median(sims, axis=0)
    left = med - np.percentile(sims, 16, axis=0)
    mad = np.median(np.abs(sims - med), axis=0) * 1.4826
    return med, np.maximum(np.maximum(left, mad), floor)


def _sample(xs: list, cap: int) -> list:
    if len(xs) <= cap:
        return xs
    step = len(xs) / cap
    return [xs[int(i * step)] for i in range(cap)]


def _score_texts(pool: list[Item], tgts: list[Target], reference: list[Item],
                 positives: list[Item]) -> tuple[list[Item], list[str]]:
    """(mẫu tham chiếu, danh sách text cần vector) — dùng chung cho score() và backtest."""
    in_pool = {p.slug for p in pool}
    ref = _sample([r for r in reference if r.slug not in in_pool], REF_CAP)
    texts = [i.text for i in pool] + [r.text for r in ref] + [p.text for p in positives] + [
        t.text for t in tgts]
    return ref, texts


def score(vault: str | Path, pool: list[Item], tgts: list[Target], *, reference: list[Item],
          positives: list[Item], days: int, use_embeddings: bool = True,
          embed: Callable[[list[str]], object] | None = None) -> Scored:
    """Điểm z (theo mục tiêu, trên kho tham chiếu) → q đã hiệu chỉnh bằng nhãn dương.
    `embed` (tuỳ chọn): hàm texts → ma trận vector chuẩn hoá (backtest tính 1 lần cho tất cả)."""
    import numpy as np

    from .conjecture import LAST_BACKEND, text_vectors

    ref, texts = _score_texts(pool, tgts, reference, positives)
    vecs = embed(texts) if embed else text_vectors(vault, texts, use_embeddings=use_embeddings,
                                                   cache=CACHE)
    n1, n2, n3 = len(pool), len(pool) + len(ref), len(pool) + len(ref) + len(positives)
    tv = vecs[n3:]
    sims_pool, sims_pos = vecs[:n1] @ tv.T, vecs[n2:n3] @ tv.T
    stack = vecs[:n2] @ tv.T
    if stack.shape[0]:
        med, mad = _zstats(stack, SCALE_FLOOR.get(LAST_BACKEND["name"], 0.01))
    else:
        med, mad = np.zeros(len(tgts)), np.ones(len(tgts))
    z_pool = (sims_pool - med) / mad
    z_pos = ((sims_pos - med) / mad).max(axis=1).tolist() if len(positives) else []
    calib = calibrate(z_pos)
    pi = min(0.05, DAILY_RATE * max(days, 1) / max(n1, 1))
    calib["pi"] = round(pi, 6)
    calib["backend"] = LAST_BACKEND["name"]
    return Scored(pool, tgts, relevance(z_pool, calib, pi), vecs[:n1], calib)


# ── 3. Chọn tin: lợi ích kỳ vọng theo mục tiêu, giảm dần ─────────────────────────────────────────
def select(q, w, k: int, *, exclude: set[int] | None = None, eps: float = EPS
           ) -> tuple[list[tuple[int, float]], bool]:
    """Tham lam F(S) = Σ_t w_t[1 − Π_{j∈S}(1 − q_jt)] (submodular → đảm bảo ≥ 1−1/e tối ưu).
    Trả [(chỉ số, lợi ích biên)], dừng_sớm."""
    import numpy as np

    n = q.shape[0]
    if n == 0 or k <= 0:
        return [], False
    miss = np.ones(q.shape[1])
    banned = set(exclude or ())
    picks: list[tuple[int, float]] = []
    floor = eps * float(np.max(w)) if len(w) else 0.0
    for _ in range(min(k, n)):
        gains = (q * miss[None, :]) @ w
        if banned:
            gains[list(banned)] = -1.0
        i = int(np.argmax(gains))
        if gains[i] < floor:
            return picks, True
        picks.append((i, float(gains[i])))
        banned.add(i)
        miss = miss * (1 - q[i])
    return picks, False


def select_max_score(q, w, k: int, *, exclude: set[int] | None = None) -> list[int]:
    """Baseline kiểu 'max-score' của ACORN: k tin có độ liên quan (có trọng số) cao nhất."""
    import numpy as np

    best = (q * w[None, :]).max(axis=1) if q.size else np.zeros(0)
    order = [int(i) for i in np.argsort(-best) if int(i) not in (exclude or set())]
    return order[:k]


def _main_target(q_row, w, miss) -> int:
    import numpy as np

    return int(np.argmax(q_row * w * miss))


# ── 4. Ráp: tiêu điểm của một ngày ───────────────────────────────────────────────────────────────
REVIEW_PROMPT = (
    "Mục tiêu người dùng đang theo dõi (đánh số):\n{targets}\n\nTin:\n{item}\n\n"
    "Tin này có thể làm người đó ĐỔI quyết định hoặc hiểu biết về một mục tiêu nào không (vd đã có "
    "người làm, có dữ liệu/công cụ mới, có bằng chứng ngược)? Chỉ trả JSON: "
    '{{"target": <số hoặc null>, "relevant": true|false, "reason": "1 câu"}}'
)


def focus(vault: str | Path, *, days: int = 1, k: int = 5, today: _dt.date | None = None,
          use_embeddings: bool = True, review: int = 0,
          complete: Callable[..., str] | None = None) -> dict:
    """Tiêu điểm cho cửa sổ `days` ngày tới `today`: tin nên đọc trước + xác suất theo mục tiêu."""
    import numpy as np

    today = today or _dt.date.today()
    tgts = targets(vault)
    if not tgts:
        return {"error": "chưa có mục tiêu — thêm dòng vào _meta/problem-seeds.md hoặc "
                         "_meta/focus-targets.md, hoặc tạo giả thuyết bằng conjecture"}
    inbox = Inbox(vault)
    pool = inbox.between(today - _dt.timedelta(days=max(days, 1) - 1), today)
    fb = load_feedback(vault)
    neg = {r["note"] for r in fb if not r.get("useful")}
    positives = inbox.manual()
    have = {p.slug for p in positives}
    positives += [it for s in sorted({r["note"] for r in fb if r.get("useful")} - have)
                  if (it := inbox.note(s))]
    reference = inbox.between(today - _dt.timedelta(days=REF_DAYS - 1), today)
    sc = score(vault, pool, tgts, reference=reference, positives=positives, days=days,
               use_embeddings=use_embeddings)
    q, w = sc.q.copy(), np.array([t.weight for t in tgts])
    exclude = {i for i, it in enumerate(pool) if it.slug in neg}
    reviews = _review(sc, q, w, review, complete, exclude) if review else []
    picks, stopped = select(q, w, k, exclude=exclude)

    miss = np.ones(len(tgts))
    out_picks = []
    for rank, (i, gain) in enumerate(picks, 1):
        t = _main_target(q[i], w, miss)
        out_picks.append({**_item_row(pool[i]), "rank": rank, "target": tgts[t].title,
                          "q": round(float(q[i, t]), 3), "gain": round(gain, 3),
                          "bridge": _bridge(pool[i], tgts[t])})
        miss = miss * (1 - q[i])
    p_any = 1 - np.prod(1 - q, axis=0) if len(pool) else np.zeros(len(tgts))
    best = q.argmax(axis=0) if len(pool) else []
    trows = sorted(({"title": t.title, "kind": t.kind, "weight": t.weight,
                     "p_any": round(float(p_any[j]), 3),
                     "best": _item_row(pool[int(best[j])]) if len(pool) else None,
                     "best_q": round(float(q[int(best[j]), j]), 3) if len(pool) else 0.0}
                    for j, t in enumerate(tgts)), key=lambda r: -r["p_any"])
    taken = {i for i, _ in picks} | exclude
    gains = q @ w if len(pool) else np.zeros(0)
    cands = [int(i) for i in np.argsort(-gains) if int(i) not in taken][: 3 * k]
    return {
        "date": today.isoformat(), "days": days, "n_items": len(pool), "k": k,
        "calibration": sc.calib, "picks": out_picks, "stopped_early": stopped,
        "candidates": [{**_item_row(pool[i]), "score": round(float(gains[i]), 3)}
                       for i in cands],
        "explore": _explore(sc, q, {i for i, _ in picks} | exclude, today),
        "targets": trows, "quiet": [r["title"] for r in trows if r["p_any"] < 0.2],
        "reviews": reviews,
    }


def _item_row(it: Item) -> dict:
    return {"note": it.slug, "title": it.title, "url": it.url, "date": it.date}


def _bridge(it: Item, t: Target) -> list[str]:
    from .conjecture import Signal, _features
    from .conjecture import _bridge as bridge

    a, b = Signal(it.title, "item", [it.text]), Signal(t.title, "target", [t.text])
    df = Counter(f for s in (a, b) for f in set(_features(s.text)))
    return bridge(a, b, df, 10)


def _explore(sc: Scored, q, taken: set[int], today: _dt.date) -> dict | None:
    """1 tin ngẫu nhiên NGOÀI mục tiêu (max q < 0,2), không gần trùng tin đã chọn."""
    import numpy as np

    if not len(sc.items):
        return None
    cand = [i for i in range(len(sc.items)) if i not in taken and float(q[i].max()) < 0.2]
    if taken:
        tv = sc.vecs[sorted(taken & set(range(len(sc.items))))]
        cand = [i for i in cand if float(np.max(tv @ sc.vecs[i])) < 0.9]
    if not cand:
        return None
    i = random.Random(f"{today}|{len(sc.items)}").choice(cand)
    return _item_row(sc.items[i])


def _review(sc: Scored, q, w, n: int, complete, exclude: set[int]) -> list[dict]:
    """Bước 'chuyên gia duyệt' của ACORN với người duyệt rẻ = LLM: đọc n ứng viên lợi ích cao nhất,
    chốt q về ~0/~1 cho lần chọn này. KHÔNG đưa vào hiệu chỉnh (chỉ nhãn người mới hiệu chỉnh)."""
    import numpy as np

    from . import llm

    complete = complete or llm.complete
    gains = q @ w
    order = [int(i) for i in gains.argsort()[::-1] if int(i) not in exclude][:n]
    listing = "\n".join(f"{j + 1}. {t.text[:200]}" for j, t in enumerate(sc.targets))
    out = []
    for i in order:
        it = sc.items[i]
        data = llm.parse_json(complete(REVIEW_PROMPT.format(
            targets=listing, item=it.text[:700]), task="cheap"), want=dict) or {}
        rel, tnum = bool(data.get("relevant")), data.get("target")
        if rel and isinstance(tnum, int) and 1 <= tnum <= len(sc.targets):
            q[i, tnum - 1] = max(q[i, tnum - 1], 0.95)
        elif not rel:
            q[i, :] = np.minimum(q[i, :], 0.01)     # dưới ngưỡng dừng → không được chọn lần này
        out.append({"note": it.slug, "relevant": rel, "target": tnum,
                    "reason": str(data.get("reason") or "")[:200]})
    return out


# ── 5. Trang Obsidian ────────────────────────────────────────────────────────────────────────────
def _link(row: dict) -> str:
    title = row["title"].replace("[", "(").replace("]", ")")
    return f"[{title}]({row['url']})" if row.get("url") else title


def _tlink(title: str) -> str:
    return f"[[{title}]]" if title.startswith("Giả thuyết — ") else title


def render_page(res: dict) -> str:
    c = res["calibration"]
    lines = [f"# {PAGE_TITLE}", "",
             "> [!note] Chọn theo MỤC TIÊU bạn viết (Bảng giả thuyết, _meta/problem-seeds.md, "
             "_meta/focus-targets.md), kiểu ACORN",
             "> Điểm liên tục cho mọi tin → chọn tin làm tăng nhiều nhất khả năng gặp tin đổi "
             "quyết định, lợi ích giảm dần trong cùng mục tiêu (không chọn trùng chuyện).",
             f"> Ngày {res['date']} · cửa sổ {res['days']} ngày · {res['n_items']} tin · hiệu "
             f"chỉnh từ {c.get('n_pos', 0)} nhãn của bạn.", ""]
    if c.get("backend") == "tfidf":
        lines += ["> [!warning] Không có model embedding — điểm TF-IDF không so được tiếng Việt "
                  "với tiếng Anh; danh sách dưới chỉ để thử.", ""]
    lines.append("## Đọc trước")
    for p in res["picks"]:
        br = f" · cầu nối: {', '.join(p['bridge'])}" if p["bridge"] else ""
        lines.append(f"{p['rank']}. {_link(p)} — mục tiêu: {_tlink(p['target'])} · "
                     f"liên quan {p['q']:.2f}{br}")
    if not res["picks"]:
        lines.append("- Hôm nay không có tin nào đủ gần mục tiêu.")
    elif res["stopped_early"]:
        lines.append(f"- Chỉ {len(res['picks'])} tin vượt ngưỡng — phần còn lại không đổi thêm gì.")
    if res.get("explore"):
        lines += ["", "## Ngoài mục tiêu (ngẫu nhiên, chống buồng vang)",
                  f"- {_link(res['explore'])}"]
    lines += ["", "## Mục tiêu hôm nay", "",
              "| Mục tiêu | Loại | P(có tin đổi quyết định) | Tin gần nhất |", "|---|---|---|---|"]
    for t in res["targets"]:
        # P(có tin) cộng dồn từ nhiều tín hiệu yếu; chỉ nêu tên tin khi chính nó đủ gần (q ≥ 0,2)
        best = _link(t["best"]) if t["best"] and t["best_q"] >= 0.2 else "—"
        lines.append(f"| {_tlink(t['title'])} | {t['kind']} | {t['p_any']:.2f} | {best} |")
    lines += ["", "## Phản hồi (để lần sau chọn đúng hơn)",
              "- `sb radar focus --mark <note> --useful` hoặc `--not-useful`; hoặc nói với agent "
              "'tin này hữu ích / không' (MCP `radar_focus_feedback`).",
              "- Tin bạn tự capture vào vault cũng được tính là 'hữu ích'."]
    return "\n".join(lines) + "\n"


def write_page(vault: str | Path, res: dict) -> dict:
    from .wiki.pages import write_page as _write

    return _write(vault, PAGE_TITLE, render_page(res), sources=[], page_type="moc",
                  tags=["type/moc", "type/focus"])


# ── 6. Backtest: điểm cao nhất vs theo mục tiêu vs ngẫu nhiên ────────────────────────────────────
def _norm_words(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 2}


def _names(title: str) -> set[str]:
    """Tên riêng kiểu DoorDash, MinerU, REUNION, TiRex-2 (hoa giữa từ / toàn hoa / có số)."""
    out = set()
    for t in re.findall(r"[A-Za-z][A-Za-z0-9\-]{2,}", title):
        if any(c.isupper() for c in t[1:]) or any(c.isdigit() for c in t):
            out.add(t.lower())
    return out


def _arxiv_ids(it: Item) -> set[str]:
    ids = set(_ARXIV.findall(it.url))
    ids |= {f"{a}.{b}" for a, b in re.findall(r"arxiv_(\d{4})(\d{4,5})", it.slug)}
    return ids


def _story_score(m: Item, r: Item, name_freq: Counter) -> float:
    """Cùng một chuyện? URL / arXiv id trùng → chắc; tiêu đề giống nhiều → khá chắc; chung một tên
    riêng HIẾM + tiêu đề hơi giống → có thể (tin capture tay hay đặt tiêu đề tiếng Việt)."""
    if m.url and m.url == r.url:
        return 10.0
    if _arxiv_ids(m) & _arxiv_ids(r):
        return 9.0
    wm, wr = _norm_words(m.title), _norm_words(r.title)
    jac = len(wm & wr) / len(wm | wr) if wm and wr else 0.0
    if jac >= 0.6:
        return 5.0 + jac
    rare = {t for t in _names(m.title) & _names(r.title) if name_freq[t] <= 5}
    return 2.0 + jac + 0.1 * len(rare) if rare and jac >= 0.15 else 0.0


def backtest(vault: str | Path, *, k: int = 5, window: int = 3, use_embeddings: bool = True,
             kinds: tuple[str, ...] = ("seed", "watch"), lookback: int = 120,
             draws: int = 200) -> dict:
    """Mỗi tin bạn tự capture = 1 điểm thử: (a) radar từng có cùng chuyện → thử ở ngày radar có nó;
    (b) không thì CHÈN tin đó vào kho tin `window` ngày tới ngày capture. Hỏi: chính sách nào đưa
    nó vào top-k? Hiệu chỉnh bỏ-một-ngày (không dùng nhãn của chính điểm thử). Mặc định mục tiêu =
    hạt giống + theo dõi: trang giả thuyết viết từ chính các bài này → rò rỉ."""
    import numpy as np

    tgts = targets(vault, kinds=kinds)
    inbox = Inbox(vault)
    manual = inbox.manual()
    if not tgts or not manual:
        return {"error": "cần ≥1 mục tiêu và ≥1 tin tự capture"}
    w = np.array([t.weight for t in tgts])
    points: list[tuple[str, Item, bool, str]] = []   # (ngày thử, tin dương, chèn?, slug capture)
    for m in manual:
        md = _dt.date.fromisoformat(m.date)
        cands = inbox.between(md - _dt.timedelta(days=lookback), md)
        freq = Counter(t for r in cands for t in _names(r.title))
        best = max(cands, key=lambda r: (_story_score(m, r, freq), r.date), default=None)
        if best is not None and _story_score(m, best, freq) > 0:
            points.append((best.date, best, False, m.slug))
        else:
            points.append((m.date, m, True, m.slug))
    plan = []                                          # (điểm thử, kho, chỉ số dương, nhãn khác)
    for day, pos, injected, src in points:
        d = _dt.date.fromisoformat(day)
        pool = inbox.between(d - _dt.timedelta(days=window - 1), d)
        if injected:
            pool = pool + [pos]
        idx = next((i for i, it in enumerate(pool) if it.slug == pos.slug), None)
        if idx is None or len(pool) < k + 1:
            continue
        others = [m for m in manual if m.date != day and m.slug not in (src, pos.slug)]
        reference = inbox.between(d - _dt.timedelta(days=REF_DAYS - 1), d)
        plan.append((day, pos, injected, pool, idx, others, reference))
    union = list(dict.fromkeys(
        t for p in plan for t in _score_texts(p[3], tgts, p[6], p[5])[1]))
    from .conjecture import text_vectors

    allv = text_vectors(vault, union, use_embeddings=use_embeddings, cache=CACHE)
    where = {t: i for i, t in enumerate(union)}

    def embed(texts: list[str]):
        return allv[[where[t] for t in texts]]

    rows, agg = [], {p: {"hits": 0.0, "targets": [], "dup": []}
                     for p in ("focus", "max_score", "random")}
    for day, pos, injected, pool, idx, others, reference in plan:
        sc = score(vault, pool, tgts, reference=reference, positives=others, days=window,
                   embed=embed)
        sel = {"focus": [i for i, _ in select(sc.q, w, k, eps=0.0)[0]],
               "max_score": select_max_score(sc.q, w, k)}
        row = {"day": day, "positive": pos.title[:80], "injected": injected, "pool": len(pool),
               "best_q": round(float(sc.q[idx].max()), 3),
               "rank_focus_score": int((sc.q @ w > float(sc.q[idx] @ w)).sum()) + 1}
        for name, picks in sel.items():
            agg[name]["hits"] += int(idx in picks)
            agg[name]["targets"].append(len({int(np.argmax(sc.q[i] * w)) for i in picks}))
            agg[name]["dup"].append(_dup_rate(sc.vecs, picks))
            row[name] = int(idx in picks)
        rng = random.Random(day + pos.slug)
        rnd = [rng.sample(range(len(pool)), k) for _ in range(draws)]
        agg["random"]["hits"] += sum(idx in r for r in rnd) / draws
        agg["random"]["targets"].append(float(np.mean(
            [len({int(np.argmax(sc.q[i] * w)) for i in r}) for r in rnd])))
        agg["random"]["dup"].append(float(np.mean([_dup_rate(sc.vecs, r) for r in rnd[:30]])))
        row["random"] = round(k / len(pool), 3)
        rows.append(row)
    n = len(rows)
    summary = {name: {"hits": round(a["hits"], 2), "of": n,
                      "mean_targets": round(float(np.mean(a["targets"])), 2) if n else 0.0,
                      "dup_rate": round(float(np.mean(a["dup"])), 3) if n else 0.0}
               for name, a in agg.items()}
    return {"k": k, "window": window, "targets": [t.title for t in tgts], "points": rows,
            "summary": summary}


def _dup_rate(vecs, picks: list[int], thr: float = 0.85) -> float:
    """Tỉ lệ cặp tin gần trùng (cos ≥ thr) trong danh sách chọn."""
    pairs = [(a, b) for i, a in enumerate(picks) for b in picks[i + 1:]]
    if not pairs:
        return 0.0
    return sum(float(vecs[a] @ vecs[b]) >= thr for a, b in pairs) / len(pairs)
