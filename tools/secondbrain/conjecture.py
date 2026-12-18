"""Conjecture engine — sinh GIẢ THUYẾT Ý TƯỞNG kiểm chứng được từ vault rồi chấm điểm (kiểu Claude
Conjectures / AI co-scientist), NGƯỜI duyệt cuối.

Ý tưởng = VẤN ĐỀ (trang radar ⚠️ + hạt giống `_Wiki/_meta/problem-seeds.md`) × NĂNG LỰC (paper,
model, công cụ, khái niệm trong vault) mà vault CHƯA từng nối với nhau — literature-based discovery
kiểu Swanson (A—B—C: hai mảng chưa gặp nhau, nối qua thuật ngữ cầu B). Thiết kế bám phát hiện đã đo:

- Sinh DƯ rồi lọc + ÉP ĐA DẠNG: LLM sinh 4.000 ý chỉ ra ~200 ý khác nhau (Si et al., ICLR 2025) →
  ghép cặp bằng CODE (rẻ, phủ rộng), chọn có giới hạn mỗi vấn đề / mỗi năng lực.
- XẾP HẠNG BẰNG ĐẤU CẶP (Swiss + Elo), không tin điểm tuyệt đối: Si et al.; AI co-scientist
  (Gottweis et al., 2025); Ideation Arena (2026, Bradley–Terry trên >6.000 phiếu chuyên gia).
- KHẢ THI là điểm mù của LLM-judge (Ideation Arena: đa số judge <60% ở feasibility) và là chỗ
  ý tưởng AI rơi mạnh khi làm thật (Ideation–Execution Gap, ICLR 2026: hiệu quả 6,00 → 4,13) →
  khả thi chấm bằng CHECKLIST có/không (code tính), thẻ BẮT BUỘC có 'bài thử nhỏ nhất' + 'bỏ nếu'.
- ĐỘ MỚI do LLM chấm không ổn định (đổi prompt lệch >50 điểm, RAG có thể hại — "Old Ideas, Novel
  Problems", 2026) và thưởng nhầm ý HẸP ("novelty mirage" — On the Limits of LLM-as-Judge for
  Scientific Novelty, 2026) → trọng số thấp, tính CHUNG với 'phạm vi' (breadth), prompt trung tính.
- Bằng chứng + độ nóng tính bằng CODE từ vault (số nguồn, ngày cập nhật), không để LLM tự khai.
- Người chốt: AI sinh + người xếp lại cho điểm cao nhất (Si et al.: 5,34 so với 4,68 của người).

Hai chế độ: CLI `sb radar conjecture --apply` (LLM qua `llm.complete`) · MCP `conjecture_brief` →
agent viết thẻ + đấu cặp → `conjecture_save` (server kiểm, tính điểm, ghi trang + bảng).
ponytail: chưa tự kiểm 'đã có ai làm chưa' ngoài vault ở chế độ CLI (agent MCP tự tra rồi ghi
`prior_art`); chưa chấm lại giả thuyết cũ khi có nguồn mới — nâng cấp khi cần.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import math
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from .vault_io import Note

BOARD_TITLE = "Bảng giả thuyết"
PAGE_PREFIX = "Giả thuyết — "
SEEDS_FILE = "problem-seeds.md"            # _Wiki/_meta/problem-seeds.md — người dùng tự thêm
SEED_PREFIX = "Hạt giống: "
STATUSES = ("đề-xuất", "đang-thử", "xác-nhận", "bác-bỏ")
_CAP_KIND_WEIGHT = {
    "nghiên-cứu": 1.0, "concept": 1.0, "entity": 1.0, "thông-tin": 0.8, "xu-hướng": 0.7,
}
FEASIBILITY = {
    "data_available": "Có dữ liệu/benchmark công khai để thử ngay",
    "open_model_or_code": "Có model/code mở để dùng lại",
    "single_machine": "Chạy được trên ≤1 GPU / máy cá nhân",
    "test_within_2_weeks": "Bài thử nhỏ nhất làm xong trong ≤2 tuần",
    "no_special_access": (
        "Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)"),
}
RATINGS = {
    "impact": "1 = chỉ tiện hơn chút · 3 = đỡ hẳn một việc tốn kém · 5 = đổi cách cả ngành làm",
    "novelty": "1 = đã có sản phẩm/paper làm đúng vậy · 3 = có hướng gần · 5 = chưa thấy ai ghép",
    "testability": (
        "1 = không đo được · 3 = đo được nhưng tốn · 5 = có số đo + baseline rõ, thử nhanh"),
    "breadth": (
        "1 = chỉnh nhỏ trên đúng 1 paper/1 bộ dữ liệu · 3 = áp sang 1 lĩnh vực · 5 = mở hướng mới"),
}
CARD_FIELDS = ("title", "hypothesis", "mechanism", "who_cares", "cheapest_test", "kill_criteria")
WEIGHTS = {"feasibility": 0.25, "testability": 0.20, "impact": 0.20, "evidence": 0.15,
           "novelty": 0.10, "momentum": 0.10}

_RAW_LINK = re.compile(r"\[\[(\d{4}-\d{2}-\d{2}_[^\]|#]+)")
_WIKILINK = re.compile(r"\[\[([^\]|#]+)")
_PROBLEM_LINE = re.compile(r"^\s*-\s+(.*?)(?:\s+·\s+🗓\s+(\d{4}-\d{2}-\d{2}))?\s*$")
_BULLET = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+")


# ── 1. Thu hoạch tín hiệu (0 LLM) ────────────────────────────────────────────────────────────────
@dataclass
class Signal:
    """Một VẤN ĐỀ hoặc NĂNG LỰC lấy từ vault."""

    title: str                  # tên trang wiki; hạt giống = 'Hạt giống: …' (không có trang)
    kind: str                   # vấn-đề | seed | nghiên-cứu | thông-tin | xu-hướng | concept…
    items: list[str]            # dòng vấn đề / điểm chính — bằng chứng hiển thị
    sources: set[str] = field(default_factory=set)   # slug note thô được trích
    links: set[str] = field(default_factory=set)     # [[wikilink]] ra
    count: int = 0              # số nguồn
    date: str = ""              # ngày mới nhất YYYY-MM-DD

    @property
    def text(self) -> str:
        return (self.title.replace("Radar — ", "") + ". " + " ".join(self.items))[:1500]

    @property
    def is_problem(self) -> bool:
        return self.kind in ("vấn-đề", "seed")


def _clean(line: str) -> str:
    """Bỏ gạch đầu dòng + rút [[a|b]] → b, [[a]] → a, [x](url) → x (giữ chữ, bỏ cú pháp)."""
    t = _BULLET.sub("", line).strip()
    t = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t).strip()


def _section(body: str, header: str) -> list[str]:
    m = re.search(rf"^##\s+{re.escape(header)}\s*\n(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    return [ln for ln in (m.group(1).splitlines() if m else []) if _BULLET.match(ln)]


def _kind(note: Note) -> str | None:
    tags = {str(t) for t in note.tags}
    if "radar-detail" in tags or "type/conjecture" in tags or "type/conjecture-board" in tags:
        return None
    for t in tags:
        if t.startswith("radar-kind/"):
            return t.split("/", 1)[1]
    ptype = str(note.meta.get("type") or "")
    return ptype if ptype in ("concept", "entity") else None


def _first_paragraph(body: str, limit: int = 600) -> list[str]:
    paras = [p.strip() for p in re.split(r"\n\s*\n", body)
             if p.strip() and not p.lstrip().startswith(("#", ">", "|", "```"))]
    return [_clean(paras[0])[:limit]] if paras else []


def _signal(note: Note, kind: str) -> Signal:
    body = note.body
    dates: list[str] = []
    if kind == "vấn-đề":
        items = []
        for ln in _section(body, "Vấn đề"):
            m = _PROBLEM_LINE.match(ln)
            if m and m.group(1).strip():
                items.append(_clean(m.group(1)))
                if m.group(2):
                    dates.append(m.group(2))
    else:
        items = [_clean(ln) for ln in _section(body, "Điểm chính")][:6] or _first_paragraph(body)
    updated = str(note.meta.get("updated") or "")[:10]
    raw = set(_RAW_LINK.findall(body)) | {str(s) for s in (note.meta.get("sources") or [])}
    return Signal(
        title=note.title, kind=kind, items=[i for i in items if i],
        sources=raw, links={w.strip() for w in _WIKILINK.findall(body)},
        count=int(note.meta.get("source_count") or len(raw) or 0),
        date=max([*dates, updated]) if (dates or updated) else "",
    )


def read_seeds(vault: str | Path) -> list[Signal]:
    """Vấn đề NGƯỜI DÙNG tự ghi (mỗi gạch đầu dòng 1 vấn đề) — lăng kính riêng ngoài tin radar."""
    from .wiki.base import meta_dir

    path = meta_dir(vault) / SEEDS_FILE
    if not path.exists():
        return []
    out = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if _BULLET.match(ln) and (t := _clean(ln)):
            short = t if len(t) <= 80 else t[:80].rsplit(" ", 1)[0].rstrip(",;:") + "…"
            out.append(Signal(title=SEED_PREFIX + short, kind="seed", items=[t], count=1))
    return out


def harvest(
    vault: str | Path, pages: list[Note] | None = None,
) -> tuple[list[Signal], list[Signal]]:
    """(vấn đề, năng lực). Bản chi tiết radar, bảng điều hướng, trang giả thuyết bị bỏ qua."""
    if pages is None:
        from .wiki.base import iter_wiki_pages

        pages = iter_wiki_pages(vault)
    problems: list[Signal] = []
    caps: list[Signal] = []
    for note in pages:
        kind = _kind(note)
        if kind is None:
            continue
        sig = _signal(note, kind)
        if not sig.items:
            continue
        if kind == "vấn-đề":
            problems.append(sig)
        elif kind in _CAP_KIND_WEIGHT:
            caps.append(sig)
    return problems + read_seeds(vault), caps


# ── 2. Vector + ghép cặp (0 LLM) ─────────────────────────────────────────────────────────────────
def _tok(text: str) -> list[str]:
    from .wiki.text import _tok as tok

    return tok(text)


def _features(text: str) -> list[str]:
    """Từ + cụm 2 từ liền nhau (tiếng Việt tách theo âm tiết → cụm 2 mới mang nghĩa)."""
    toks = _tok(text)
    return toks + [f"{a} {b}" for a, b in zip(toks, toks[1:], strict=False)]


def _hash_vectors(texts: list[str], dim: int = 4096):
    """TF-IDF băm (numpy) — dự phòng khi không có model embedding (offline/test)."""
    import numpy as np

    feats = [Counter(_features(t)) for t in texts]
    df = Counter(f for c in feats for f in c)
    n = len(texts)
    mat = np.zeros((n, dim), dtype=np.float32)
    for i, c in enumerate(feats):
        for f, k in c.items():
            h = int(hashlib.md5(f.encode()).hexdigest()[:8], 16) % dim
            mat[i, h] += (1 + math.log(k)) * (math.log((1 + n) / (1 + df[f])) + 1)
    norm = np.linalg.norm(mat, axis=1, keepdims=True)
    norm[norm == 0] = 1
    return mat / norm


LAST_BACKEND = {"name": "tfidf"}   # backend của lần gọi text_vectors gần nhất (embedding|tfidf)


def text_vectors(vault: str | Path, texts: list[str], *, use_embeddings: bool = True,
                 cache: str = ".conjecture.embcache.json"):
    """Vector chuẩn hoá L2 cho `texts`: embedding (cache riêng trong _meta — cache dùng chung tự
    prune entry không dùng) → lỗi/offline thì TF-IDF băm. Dùng chung cho conjecture + focus."""
    import numpy as np

    LAST_BACKEND["name"] = "tfidf"
    if use_embeddings and texts:
        try:
            from . import embeddings
            from .wiki.base import meta_dir

            vecs = np.asarray(embeddings.embed_cached(texts, meta_dir(vault) / cache),
                              dtype=np.float32)
            norm = np.linalg.norm(vecs, axis=1, keepdims=True)
            norm[norm == 0] = 1
            LAST_BACKEND["name"] = "embedding"
            return vecs / norm
        except Exception:  # noqa: BLE001 — offline / chưa cài model → TF-IDF băm, không sập
            pass
    return _hash_vectors(texts)


def _vectors(vault: str | Path, signals: list[Signal], use_embeddings: bool):
    return text_vectors(vault, [s.text for s in signals], use_embeddings=use_embeddings)


def _shared_grams(a: list[str], b: list[str], sizes=(4, 3, 2)) -> list[tuple[str, ...]]:
    """Cụm từ chung DÀI NHẤT (4→2 âm tiết), bỏ cụm nằm trong cụm dài hơn đã lấy.

    Tiếng Việt không tách từ: bigram âm tiết hay vắt qua ranh giới từ ('tâm dữ' trong 'trung tâm dữ
    liệu') — lấy cụm dài nhất chung cho hai bên thì hiện đúng 'trung tâm dữ liệu'.
    """
    got: list[tuple[str, ...]] = []
    for size in sizes:
        ga = {tuple(a[i:i + size]) for i in range(len(a) - size + 1)}
        gb = {tuple(b[i:i + size]) for i in range(len(b) - size + 1)}
        for g in sorted(ga & gb):
            if not any(_contains(big, g) for big in got):
                got.append(g)
    return got


def _contains(big: tuple[str, ...], small: tuple[str, ...]) -> bool:
    n = len(small)
    return any(big[i:i + n] == small for i in range(len(big) - n + 1))


_ASCII_TERM = re.compile(r"[a-z][a-z0-9.\-]{2,}")   # từ đơn Anh/tên riêng (linux, vla) mới có nghĩa
# âm tiết Việt không dấu (cao, quan, chung) trông như ASCII nhưng lẻ ra thì vô nghĩa → loại
_VN_SYLLABLE = re.compile(r"(ngh|ng|nh|ch|gh|gi|kh|ph|qu|th|tr|[bcdghklmnprstvx])?[aeiouy]{1,3}"
                          r"(ng|nh|ch|[cmnpt])?")


def _bridge(p: Signal, c: Signal, df: Counter, n: int, k: int = 4) -> list[str]:
    """Thuật ngữ CẦU (B trong A—B—C): cụm chung hiếm nhất hai bên — lý do ghép, cho người đọc.

    Ghép cụm trên âm tiết GỐC (giữ hư từ) rồi bỏ cụm mở/đóng bằng hư từ: lọc hư từ trước khi ghép
    sinh cụm giả ('rào chắn an toàn' → 'rào chắn toàn').
    """
    from .wiki.text import _STOP

    cap = max(2, n * 0.2)                       # cụm có ở >20% trang = chung chung, không phải cầu

    def rarity(g: tuple[str, ...]) -> int:     # df của bigram (đã lọc hư từ) hiếm nhất trong cụm
        feats = [f for f in _features(" ".join(g)) if " " in f] or _features(" ".join(g))
        return min((df.get(f, 0) for f in feats), default=0)

    def ok(g: tuple[str, ...]) -> bool:       # cụm có số = cùng số liệu, không phải cầu
        return (g[0] not in _STOP and g[-1] not in _STOP and not any(t.isdigit() for t in g)
                and rarity(g) <= cap)

    sa, sb = (re.findall(r"\w+", x.text.lower()) for x in (p, c))
    grams = [g for g in _shared_grams(sa, sb) if ok(g)]
    grams.sort(key=lambda g: (-len(g), rarity(g), g))
    out = [" ".join(g) for g in grams]
    if len(out) < k:        # thiếu cụm → bù từ đơn Anh/tên riêng hiếm (âm tiết Việt lẻ vô nghĩa)
        inside = {t for g in grams for t in g}
        singles = [t for t in set(sa) & set(sb) if t not in inside and _ASCII_TERM.fullmatch(t)
                   and not _VN_SYLLABLE.fullmatch(t) and t not in _STOP and df.get(t, 0) <= cap]
        out += sorted(singles, key=lambda t: (df.get(t, 0), t))
    return out[:k]


def _recency(date: str, today: _dt.date) -> float:
    try:
        age = (today - _dt.date.fromisoformat(date[:10])).days
    except ValueError:
        return 0.3
    return 0.5 ** (max(age, 0) / 30)          # bán rã 30 ngày


def _log_count(n: int) -> float:
    return min(1.0, math.log1p(max(n, 0)) / math.log1p(10))


def pair_key(problem: str, capability: str) -> str:
    return f"{problem}||{capability}"


def pair_id(problem: str, capability: str) -> str:
    return "cj-" + hashlib.sha1(pair_key(problem, capability).encode()).hexdigest()[:6]


@dataclass
class Candidate:
    id: str
    problem: Signal
    capability: Signal
    sim: float
    bridge: list[str]
    parts: dict[str, float]
    pre: float

    def to_brief(self, max_items: int = 4) -> dict:
        return {
            "id": self.id,
            "problem": self.problem.title,
            "problem_kind": self.problem.kind,
            "problem_items": self.problem.items[:3],
            "capability": self.capability.title,
            "capability_kind": self.capability.kind,
            "capability_items": self.capability.items[:max_items],
            "bridge_terms": self.bridge,
            "pre_score": round(self.pre, 3),
            "parts": {k: round(v, 3) for k, v in self.parts.items()},
        }


def _existing(vault: str | Path, pages: list[Note] | None) -> dict[str, Note]:
    """Trang giả thuyết đã có, theo pair_key (ghép lại cặp cũ = trùng)."""
    if pages is None:
        from .wiki.base import iter_wiki_pages

        pages = iter_wiki_pages(vault)
    return {str(p.meta.get("conjecture_pair")): p for p in pages
            if "type/conjecture" in {str(t) for t in p.tags} and p.meta.get("conjecture_pair")}


def candidates(
    vault: str | Path, *, n: int = 8, focus: str = "", per_problem: int = 3,
    max_sim: float = 0.9, use_embeddings: bool = True, pages: list[Note] | None = None,
    today: _dt.date | None = None,
) -> list[Candidate]:
    """Ứng viên (vấn đề × năng lực) CHƯA nối trong vault, xếp theo điểm sơ bộ + ép đa dạng.

    Bỏ: cặp đã có [[link]] một chiều (vault đã biết chúng liên quan), cặp CHUNG nguồn thô (cùng một
    tin, không phải ghép mới), cặp quá giống (≥ max_sim: cùng chủ đề viết hai lần), cặp đã thành
    giả thuyết. Mỗi vấn đề ≤1 ứng viên, mỗi năng lực ≤2 — chống 'nhiều biến thể của một ý'.
    """
    import numpy as np

    today = today or _dt.date.today()
    problems, caps = harvest(vault, pages)
    if focus.strip():
        want = set(_tok(focus))                 # MỌI từ của focus phải có (AND), không phải bất kỳ
        problems = [p for p in problems if want <= set(_tok(p.title + " " + p.text))]
    if not problems or not caps:
        return []
    existing = _existing(vault, pages)
    vecs = _vectors(vault, problems + caps, use_embeddings)
    sims = vecs[: len(problems)] @ vecs[len(problems):].T
    df = Counter(f for s in problems + caps for f in set(_features(s.text)))
    total = len(problems) + len(caps)

    raw: list[tuple[int, int, float]] = []
    for i, p in enumerate(problems):
        kept = 0
        for j in np.argsort(-sims[i]):
            c, s = caps[int(j)], float(sims[i, int(j)])
            if s >= max_sim:
                continue
            if (c.title in p.links or p.title in c.links or (p.sources & c.sources)
                    or pair_key(p.title, c.title) in existing):
                continue
            raw.append((i, int(j), s))
            kept += 1
            if kept >= per_problem:
                break
    if not raw:
        return []
    lo, hi = min(r[2] for r in raw), max(r[2] for r in raw)
    scored: list[Candidate] = []
    for i, j, s in raw:
        p, c = problems[i], caps[j]
        parts = {
            "relevance": (s - lo) / (hi - lo) if hi > lo else 1.0,
            "severity": 0.6 * _log_count(p.count) + 0.4 * _recency(p.date, today),
            "evidence": _log_count(c.count),
            "momentum": _recency(c.date, today),
        }
        # năng lực = paper/khái niệm được ưu tiên; tin/xu hướng tổng hợp là năng lực yếu hơn
        pre = _CAP_KIND_WEIGHT.get(c.kind, 0.7) * (
            0.5 * parts["relevance"] + 0.2 * parts["severity"]
            + 0.15 * parts["evidence"] + 0.15 * parts["momentum"])
        scored.append(Candidate(pair_id(p.title, c.title), p, c, s,
                                _bridge(p, c, df, total), parts, pre))

    picked: list[Candidate] = []
    used_p: Counter = Counter()
    used_c: Counter = Counter()
    for cand in sorted(scored, key=lambda x: -x.pre):
        if used_p[cand.problem.title] >= 1 or used_c[cand.capability.title] >= 2:
            continue
        picked.append(cand)
        used_p[cand.problem.title] += 1
        used_c[cand.capability.title] += 1
        if len(picked) >= n:
            break
    return picked


# ── 3. Thẻ giả thuyết: hướng dẫn, kiểm tra, chấm điểm ───────────────────────────────────────────
CARD_INSTRUCTIONS = (
    "Viết THẺ GIẢ THUYẾT cho mỗi ứng viên (vấn đề × năng lực). Chỉ dùng điều có trong bằng chứng "
    "đưa kèm; kiến thức nền ngoài bằng chứng phải nói rõ là giả định. Trả JSON đúng khoá:\n"
    '{"id": <giữ nguyên id>, "problem": <giữ nguyên>, "capability": <giữ nguyên>,\n'
    ' "title": "tên ngắn ≤12 từ, tự nhiên, không viết HOA",\n'
    ' "hypothesis": "Nếu <dùng năng lực gì> cho <ai/việc gì> thì <chỉ số> tốt hơn <baseline>",\n'
    ' "mechanism": "1–3 câu: vì sao có thể đúng", "who_cares": "ai hưởng lợi / ai trả tiền",\n'
    ' "facets": {"purpose": "...", "mechanism": "...", "evaluation": "..."},\n'
    ' "cheapest_test": "bài thử NHỎ NHẤT cho ra tín hiệu (dữ liệu, cách đo, thời gian)",\n'
    ' "kill_criteria": "kết quả nào thì BỎ giả thuyết", "assumptions": ["..."],\n'
    ' "feasibility": {' + ", ".join(f'"{k}": true|false' for k in FEASIBILITY) + "},\n"
    ' "ratings": {' + ", ".join(f'"{k}": 1-5' for k in RATINGS) + "},\n"
    ' "prior_art": ["link nếu tra thấy đã có người làm (tuỳ chọn)"]}\n'
    "Checklist khả thi (trả lời THẬT, nghi ngờ thì false): "
    + "; ".join(f"{k} = {v}" for k, v in FEASIBILITY.items())
    + ".\nThang điểm: " + "; ".join(f"{k}: {v}" for k, v in RATINGS.items())
    + ".\nÝ tưởng chỉ là chỉnh nhỏ trên đúng một nguồn thì breadth thấp và novelty không được cao. "
    "Không có cách đo rõ thì testability ≤2."
)

JUDGE_PROMPT = (
    "Hai giả thuyết A và B. Nếu chỉ được làm BÀI THỬ NHỎ NHẤT của một cái trong 2 tuần, cái nào "
    "đáng làm hơn? Xét theo thứ tự: khả thi thật sự → kết quả có đổi được quyết định không → tác "
    "động → độ mới. Đừng thưởng câu chữ bóng bẩy hay chi tiết hẹp. Dòng đầu chỉ ghi A, B hoặc HOA; "
    "dòng hai 1 câu lý do.\n\nA:\n{a}\n\nB:\n{b}"
)


def card_prompt(cand: Candidate) -> str:
    return CARD_INSTRUCTIONS + "\n\nỨNG VIÊN:\n" + json.dumps(cand.to_brief(), ensure_ascii=False)


def validate_card(card: dict) -> list[str]:
    """Lỗi của thẻ (rỗng = hợp lệ). Khả thi phải là true/false, điểm phải là số nguyên 1–5."""
    errs = [f"thiếu '{f}'" for f in ("id", "problem", "capability", *CARD_FIELDS)
            if not str(card.get(f) or "").strip()]
    feas = card.get("feasibility") or {}
    errs += [f"feasibility.{k} phải true/false" for k in FEASIBILITY
             if not isinstance(feas.get(k), bool)]
    ratings = card.get("ratings") or {}
    errs += [f"ratings.{k} phải số nguyên 1–5" for k in RATINGS
             if not (isinstance(ratings.get(k), int) and not isinstance(ratings.get(k), bool)
                     and 1 <= ratings[k] <= 5)]
    return errs


def score_card(card: dict, problem: Signal, capability: Signal,
               today: _dt.date | None = None) -> dict[str, float]:
    """Điểm thành phần [0,1] + 'triage'. Khả thi = tỉ lệ mục checklist đạt; độ mới tính chung với
    phạm vi (ý hẹp không được điểm mới cao); bằng chứng/độ nóng tính từ vault, không từ LLM."""
    today = today or _dt.date.today()
    r = {k: (card["ratings"][k] - 1) / 4 for k in RATINGS}
    parts = {
        "feasibility": sum(bool(card["feasibility"][k]) for k in FEASIBILITY) / len(FEASIBILITY),
        "testability": r["testability"],
        "impact": r["impact"],
        "evidence": 0.5 * _log_count(problem.count)
        + 0.5 * _log_count(capability.count) * _CAP_KIND_WEIGHT.get(capability.kind, 0.7),
        "novelty": (r["novelty"] + r["breadth"]) / 2,
        "momentum": _recency(capability.date, today),
    }
    parts["triage"] = sum(WEIGHTS[k] * parts[k] for k in WEIGHTS)
    return {k: round(v, 3) for k, v in parts.items()}


# ── 4. Đấu cặp (Swiss + Elo) ─────────────────────────────────────────────────────────────────────
ELO_START = 1000.0


def elo_update(ra: float, rb: float, score_a: float, k: float = 32.0) -> tuple[float, float]:
    """score_a: 1 thắng · 0,5 hoà · 0 thua."""
    ea = 1 / (1 + 10 ** ((rb - ra) / 400))
    return ra + k * (score_a - ea), rb - k * (score_a - ea)


def swiss_pairs(ids: list[str], ratings: dict[str, float],
                played: set[frozenset] | None = None) -> list[tuple[str, str]]:
    """Ghép người điểm gần nhau, tránh trận đã đấu (Swiss)."""
    played = played or set()
    order = sorted(ids, key=lambda i: (-ratings.get(i, ELO_START), i))
    used: set[str] = set()
    pairs: list[tuple[str, str]] = []
    for a in order:
        if a in used:
            continue
        for b in order:
            if b != a and b not in used and frozenset((a, b)) not in played:
                pairs.append((a, b))
                used |= {a, b}
                break
    return pairs


def _card_digest(card: dict) -> str:
    return "\n".join(f"- {k}: {card.get(k, '')}" for k in
                     ("title", "hypothesis", "cheapest_test", "kill_criteria", "who_cares"))


def judge(card_a: dict, card_b: dict, complete: Callable[..., str]) -> float:
    """Điểm của A (1/0,5/0). Chấm 2 lần ĐẢO THỨ TỰ để khử thiên vị vị trí; lệch nhau → hoà."""
    def ask(x: dict, y: dict) -> str:
        out = complete(JUDGE_PROMPT.format(a=_card_digest(x), b=_card_digest(y)), task="compile")
        head = (out or "").strip().splitlines()[0].upper() if (out or "").strip() else ""
        return "A" if head.startswith("A") else "B" if head.startswith("B") else "H"

    first, second = ask(card_a, card_b), ask(card_b, card_a)
    if first == "A" and second == "B":
        return 1.0
    if first == "B" and second == "A":
        return 0.0
    return 0.5


# ── 5. Ghi trang + bảng ──────────────────────────────────────────────────────────────────────────
def page_title(card: dict) -> str:
    return PAGE_PREFIX + re.sub(r"\s+", " ", str(card["title"])).strip()[:90]


def _evidence_line(sig: Signal) -> str:
    name = sig.title if sig.kind == "seed" else f"[[{sig.title}]]"
    head = f"- **{'Vấn đề' if sig.is_problem else 'Năng lực'}** ({sig.kind}): {name}"
    return head + "".join(f"\n  - {i}" for i in sig.items[:4])


def render_page(card: dict, problem: Signal, capability: Signal, scores: dict) -> str:
    feas = card["feasibility"]
    checks = "\n".join(f"- {'✅' if feas[k] else '❌'} {v}" for k, v in FEASIBILITY.items())
    facets = card.get("facets") or {}
    rows = [
        ("Khả thi (checklist)", scores["feasibility"], "code từ checklist"),
        ("Kiểm chứng được", scores["testability"], "LLM, thang 1–5"),
        ("Tác động", scores["impact"], "LLM, thang 1–5"),
        ("Bằng chứng trong vault", scores["evidence"], "code: số nguồn"),
        ("Độ mới × phạm vi", scores["novelty"], "LLM, trọng số thấp"),
        ("Độ nóng", scores["momentum"], "code: ngày cập nhật"),
    ]
    table = "\n".join(f"| {a} | {b:.2f} | {c} |" for a, b, c in rows)
    prior = card.get("prior_art") or []
    return f"""# {page_title(card)}

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> {scores['triage']:.2f}; thứ hạng cuối theo đấu cặp ở [[{BOARD_TITLE}]].

## Giả thuyết
{card['hypothesis']}

## Vì sao có thể đúng
{card['mechanism']}

## Ai quan tâm
{card['who_cares']}

## Bài thử nhỏ nhất
{card['cheapest_test']}

## Bỏ nếu
{card['kill_criteria']}

## Giả định
{chr(10).join(f'- {a}' for a in (card.get('assumptions') or [])) or '- (chưa nêu)'}

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: {facets.get('purpose', '—')}
- Cơ chế: {facets.get('mechanism', '—')}
- Cách đo: {facets.get('evaluation', '—')}

## Khả thi
{checks}

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
{table}

## Bằng chứng
{_evidence_line(problem)}
{_evidence_line(capability)}
- **Cầu nối**: {', '.join(card.get('_bridge') or []) or '—'}
{('- **Đã có người làm?** ' + ', '.join(prior)) if prior else ''}
""".rstrip() + "\n"


def _conjecture_pages(vault: str | Path) -> list[Note]:
    from .wiki.base import iter_wiki_pages

    return [p for p in iter_wiki_pages(vault) if "type/conjecture" in {str(t) for t in p.tags}]


def render_board(vault: str | Path) -> str:
    rows = []
    for p in _conjecture_pages(vault):
        m = p.meta
        rows.append((float(m.get("elo") or ELO_START), int(m.get("matches") or 0),
                     float(m.get("triage") or 0), str(m.get("conjecture_status") or STATUSES[0]),
                     p.title))
    rows.sort(key=lambda r: (-(r[0] if r[1] else 0), -r[2]))
    lines = "\n".join(f"| {i} | [[{t}]] | {st} | {tr:.2f} | {round(e) if n else '—'} | {n} |"
                      for i, (e, n, tr, st, t) in enumerate(rows, 1))
    return f"""# {BOARD_TITLE}

> Giả thuyết ý tưởng tự sinh từ vault (vấn đề × năng lực chưa nối). Xếp theo Elo đấu cặp, chưa đấu
> thì theo điểm sàng lọc. Đổi `conjecture_status` trong frontmatter từng trang:
> {' → '.join(STATUSES[:3])} / {STATUSES[3]}.

| # | Giả thuyết | Trạng thái | Sàng lọc | Elo | Số trận |
|---|---|---|---|---|---|
{lines}
"""


def _write(vault: str | Path, title: str, body: str, *, sources: list[str], board: bool = False):
    from .wiki.pages import write_page

    return write_page(
        vault, title, body, sources=sources, page_type="moc" if board else "note",
        tags=["type/moc", "type/conjecture-board"] if board else ["type/conjecture"],
    )


def save_cards(vault: str | Path, cards: list[dict], *, matches: list[dict] | None = None,
               pages: list[Note] | None = None, today: _dt.date | None = None) -> dict:
    """Kiểm + chấm + ghi thẻ (trang 'Giả thuyết — …'), áp kết quả đấu cặp vào Elo, dựng lại bảng.

    Không trạng thái: thẻ mang tên trang vấn đề/năng lực → server tự lấy lại tín hiệu từ vault.
    Ghi lại trang cũ giữ `conjecture_status` người dùng đã đổi.
    """
    from .vault_io import load_note, patch_frontmatter
    from .wiki.base import wiki_dir

    if cards and not (wiki_dir(vault) / f"{BOARD_TITLE}.md").exists():
        # ghi bảng trước để link tới bảng trong trang giả thuyết không bị sanitize bỏ
        _write(vault, BOARD_TITLE, render_board(vault), sources=[], board=True)
    problems, caps = harvest(vault, pages)
    by_title = {s.title: s for s in problems + caps}
    df = Counter(f for s in problems + caps for f in set(_features(s.text))) if cards else Counter()
    saved, rejected = [], []
    for card in cards or []:
        errs = validate_card(card)
        p, c = by_title.get(str(card.get("problem"))), by_title.get(str(card.get("capability")))
        if not errs and (p is None or c is None or not p.is_problem or c.is_problem):
            errs.append("problem/capability không khớp tín hiệu nào trong vault")
        if errs:
            rejected.append({"id": card.get("id"), "errors": errs})
            continue
        card = {**card, "_bridge": _bridge(p, c, df, len(problems) + len(caps))}
        scores = score_card(card, p, c, today)
        res = _write(vault, page_title(card), render_page(card, p, c, scores),
                     sources=sorted(p.sources | c.sources)[:30])
        old = load_note(res["page"]).meta
        patch_frontmatter(res["page"], {
            "conjecture_id": pair_id(p.title, c.title),
            "conjecture_pair": pair_key(p.title, c.title),
            "conjecture_status": old.get("conjecture_status") or STATUSES[0],
            "triage": scores["triage"],
            "scores": {k: v for k, v in scores.items() if k != "triage"},
            "elo": old.get("elo") or ELO_START,
            "matches": old.get("matches") or 0,
        })
        saved.append({"id": pair_id(p.title, c.title), "page": res["title"],
                      "triage": scores["triage"]})

    by_id = {str(n.meta.get("conjecture_id")): n for n in _conjecture_pages(vault)}
    ratings = {i: float(n.meta.get("elo") or ELO_START) for i, n in by_id.items()}
    counts = {i: int(n.meta.get("matches") or 0) for i, n in by_id.items()}
    applied = 0
    for mt in matches or []:
        a, b, w = str(mt.get("a")), str(mt.get("b")), str(mt.get("winner", "")).lower()
        if a not in ratings or b not in ratings or a == b:
            continue
        sa = 1.0 if w == "a" else 0.0 if w == "b" else 0.5
        ratings[a], ratings[b] = elo_update(ratings[a], ratings[b], sa)
        counts[a] += 1
        counts[b] += 1
        applied += 1
    for i in {str(m.get("a")) for m in matches or []} | {str(m.get("b")) for m in matches or []}:
        if i in by_id:
            patch_frontmatter(by_id[i].path, {"elo": round(ratings[i], 1), "matches": counts[i]})

    _write(vault, BOARD_TITLE, render_board(vault), sources=[], board=True)
    ranking = sorted(ratings, key=lambda i: (-(ratings[i] if counts[i] else 0),
                                             -float(by_id[i].meta.get("triage") or 0)))
    return {
        "saved": saved, "rejected": rejected, "matches_applied": applied,
        "ranking": [{"id": i, "page": by_id[i].title, "elo": round(ratings[i]),
                     "matches": counts[i], "triage": by_id[i].meta.get("triage")}
                    for i in ranking],
        "next_pairs": [list(x) for x in swiss_pairs(list(ratings), ratings)],
        "board": BOARD_TITLE,
    }


# ── 6. Hai cửa vào: brief cho agent MCP · chạy trọn bằng LLM cho CLI ────────────────────────────
def brief(vault: str | Path, *, n: int = 8, focus: str = "", use_embeddings: bool = True) -> dict:
    cands = candidates(vault, n=n, focus=focus, use_embeddings=use_embeddings)
    return {
        "candidates": [c.to_brief() for c in cands],
        "instructions": CARD_INSTRUCTIONS,
        "steps": [
            "1. Mỗi ứng viên: viết 1 thẻ JSON theo 'instructions' (giữ id/problem/capability). "
            "Cầu nối yếu (bridge_terms rỗng/chung chung, relevance thấp) → được ĐỔI 'capability' "
            "sang trang năng lực hợp hơn tìm bằng wiki_query, ghi ĐÚNG tên trang.",
            "2. Có công cụ tìm paper/web: tra nhanh 'đã có ai ghép đúng như vậy chưa' → ghi "
            "prior_art + hạ novelty nếu có.",
            "3. Gọi conjecture_save(cards=[...]) → server kiểm, chấm, ghi trang + bảng.",
            "4. Đấu cặp: với mỗi cặp trong 'next_pairs' trả về, chọn thẻ có BÀI THỬ đáng làm hơn "
            "(khả thi → đổi được quyết định → tác động → độ mới; đọc cả hai thứ tự A/B), rồi gọi "
            "conjecture_save(cards=[], matches=[{a,b,winner: a|b|tie}]). 2–3 vòng là đủ.",
            "5. Báo người dùng bảng xếp hạng + nhắc: đây là giả thuyết để NGƯỜI duyệt.",
        ],
        "note": "Điểm LLM (novelty/feasibility) kém tin cậy theo các nghiên cứu → ưu tiên "
                "checklist khả thi + bài thử nhỏ; người chốt cuối.",
    }


def run_llm(vault: str | Path, cands: list[Candidate], *, rounds: int = 2,
            complete: Callable[..., str] | None = None) -> dict:
    """CLI: LLM viết thẻ từng ứng viên → ghi → `rounds` vòng Swiss (mỗi trận 2 lượt đảo thứ tự)."""
    from . import llm

    complete = complete or llm.complete
    cards, failed = [], []
    for cand in cands:
        data = llm.parse_json(complete(card_prompt(cand), task="compile"), want=dict)
        if not data:
            failed.append(cand.id)
            continue
        cards.append({**data, "id": cand.id, "problem": cand.problem.title,
                      "capability": cand.capability.title})
    out = save_cards(vault, cards)
    by_id = {c["id"]: c for c in cards}
    played: set[frozenset] = set()
    for _ in range(max(rounds, 0)):
        ids = [s["id"] for s in out["saved"]]
        ratings = {r["id"]: r["elo"] for r in out["ranking"]}
        matches = []
        for a, b in swiss_pairs(ids, ratings, played):
            sa = judge(by_id[a], by_id[b], complete)
            win = "a" if sa == 1 else "b" if sa == 0 else "tie"
            matches.append({"a": a, "b": b, "winner": win})
            played.add(frozenset((a, b)))
        if not matches:
            break
        out = {**save_cards(vault, [], matches=matches), "saved": out["saved"],
               "rejected": out["rejected"]}
    out["llm_failed"] = failed
    return out
