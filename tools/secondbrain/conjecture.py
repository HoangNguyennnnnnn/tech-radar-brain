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

Hai cách SINH ý:
- `pairs` (mặc định): vấn đề × năng lực gần nghĩa mà chưa nối (Swanson, như trên).
- `transfer` — DỊCH KẾT QUẢ kiểu 'từ điển' (định lý đã biết ở A dịch thành giả thuyết ở B, như từ
  điển Vojta Nevanlinna ↔ xấp xỉ Diophantine): câu KẾT QUẢ đã có ở lĩnh vực A ('X giảm lặp vô hạn
  ở mô hình lượng tử hoá') × câu VẤN ĐỀ ở lĩnh vực B có CÙNG lỗi. Điểm = giống ở mức câu (cùng
  bệnh) − giống ở mức trang (cùng chỗ) — tìm phép dịch XA (structure-mapping, Gentner 1983:
  loại suy tốt là cùng quan hệ, khác bề mặt). Thẻ bắt buộc có bảng tương ứng A↔B + 'phép dịch hỏng
  nếu…'.
CHỌN ý nên thử (`plan`) kiểu ACORN: điểm sàng lọc → xác suất qua bài thử (hồi quy logistic có
prior, tự hiệu chỉnh từ ý đã xác-nhận / bác-bỏ) → chọn tham lam theo lợi ích biên / tuần trong
ngân sách, ý cùng vấn đề giảm dần (phủ nhiều vấn đề), + 1 suất ngẫu nhiên chống buồng vang.

Cửa vào: CLI `sb radar conjecture [--mode transfer] [--apply] [--plan]` (LLM qua `llm.complete`)
· MCP `conjecture_brief` → agent viết thẻ + đấu cặp → `conjecture_save` · `conjecture_plan`.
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


def _is_label(item: str) -> bool:
    """Dòng chỉ là nhãn/tiêu đề lọt vào mục ('ĐIỂM CHính:', 'Chi tiết:') hoặc quá ngắn để là một
    vấn đề/kết quả → bỏ, kẻo chế độ dịch kết quả ghép cặp trên rác."""
    return item.rstrip().endswith(":") or len(item.split()) < 4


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
        title=note.title, kind=kind, items=[i for i in items if i and not _is_label(i)],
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
    mode: str = "pairs"           # pairs | transfer | typed (dịch kết quả, ghép theo loại lỗi)
    source_result: str = ""       # transfer: câu KẾT QUẢ đã có ở lĩnh vực A (trang năng lực)
    target_pain: str = ""         # transfer: câu VẤN ĐỀ ở lĩnh vực B có cùng lỗi
    domain_sim: float = 0.0       # transfer: độ giống hai TRANG (thấp = dịch xa)

    def to_brief(self, max_items: int = 4) -> dict:
        out = {
            "id": self.id,
            "mode": self.mode,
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
        if self.mode in TRANSFER_LIKE:
            out.update({"source_result": self.source_result, "target_pain": self.target_pain,
                        "pain_similarity": round(self.sim, 3),
                        "domain_similarity": round(self.domain_sim, 3)})
        if self.mode == "typed":
            out["shared_failure_and_metric"] = self.bridge   # cái hỏng chung + chỉ số đúng chiều
        return out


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

    return _diversify(scored, n)


def _diversify(scored: list[Candidate], n: int) -> list[Candidate]:
    """Xếp theo điểm sơ bộ, mỗi vấn đề ≤1, mỗi năng lực ≤2 — chống 'nhiều biến thể của một ý'."""
    picked: list[Candidate] = []
    used_p: Counter = Counter()
    used_c: Counter = Counter()
    for cand in sorted(scored, key=lambda x: (-x.pre, x.id)):
        if used_p[cand.problem.title] >= 1 or used_c[cand.capability.title] >= 2:
            continue
        picked.append(cand)
        used_p[cand.problem.title] += 1
        used_c[cand.capability.title] += 1
        if len(picked) >= n:
            break
    return picked


# ── 2b. Dịch kết quả A → B (0 LLM) ───────────────────────────────────────────────────────────────
# Câu KẾT QUẢ = câu nói một CÁCH LÀM đã chữa/cải thiện được gì (động từ hiệu quả + đối tượng).
# Loại: dự báo ('sẽ tăng', 'dự kiến'), tác dụng phụ ('làm giảm', 'gây'), 'vượt quá' (= quá sức).
_FIX_VERB = (r"giảm thiểu|cắt giảm|giảm|khắc phục|chữa|loại bỏ|ngăn chặn|ngăn|tránh|chống|hạn chế|"
             r"cải thiện|nâng cao|nâng|tăng|rút ngắn|tiết kiệm|giúp|vượt trội|vượt qua|"
             r"reduces?|reduced|improves?|improved|fix(?:es|ed)?|prevents?|cuts?|boosts?|"
             r"outperforms?|beats?")
_RESULT_CUE = re.compile(rf"(?<!\w)({_FIX_VERB})(?!\w)", re.I)
_NOT_RESULT = re.compile(r"(?<!\w)(làm|gây|khiến|có thể làm)\s+(giảm|tăng)(?!\w)|(?<!\w)(vượt quá|"
                         r"dự báo|dự kiến|sẽ tăng|sẽ giảm|nguy cơ)(?!\w)", re.I)
_OBJECT_END = re.compile(r"[,.;:()\[\]]|(?<!\w)(và|so với|nhờ|khi|trong khi|mà|bằng cách|"
                         r"than|by|when|while)(?!\w)", re.I)
TRANSFER_ALPHA = 1.0     # trừ độ giống TRANG: phần 'cùng bệnh' VƯỢT phần 'cùng chỗ' mới là loại suy
TRANSFER_FLOOR = 0.4     # câu kết quả phải giống ≥ 40% mức giống tốt nhất của vấn đề (bỏ nhiễu)
TRANSFER_MAX_DOMAIN = 0.85   # hai trang giống hơn ngưỡng này = cùng một lĩnh vực → để chế độ pairs
TRANSFER_LIKE = ("transfer", "typed")   # thẻ dạng 'kết quả ở A → vấn đề ở B' (mapping, breaks_if)


def result_sentences(sig: Signal, limit: int = 4) -> list[str]:
    """Câu kết quả của một trang năng lực (≤ limit, ưu tiên câu có số liệu)."""
    hits = [(k, s[:300]) for k, s in enumerate(sig.items)
            if _RESULT_CUE.search(s) and not _NOT_RESULT.search(s)]
    hits.sort(key=lambda t: (not re.search(r"\d", t[1]), t[0]))
    return [s for _, s in hits[:limit]]


def effect_object(sentence: str) -> str:
    """Thứ được chữa/cải thiện: cụm ngay sau động từ hiệu quả, tới dấu câu hoặc liên từ
    ('giảm 60% vòng lặp vô hạn của …' → '60% vòng lặp vô hạn của …'). Quá ngắn → cả câu."""
    m = _RESULT_CUE.search(sentence)
    if not m or re.match(r"vượt|outperform|beat", m.group(1), re.I):   # đối tượng = baseline
        return sentence
    rest = sentence[m.end():]
    cut = _OBJECT_END.search(rest)
    obj = (rest[:cut.start()] if cut else rest).strip(" \"'“”")
    return obj if len(obj.split()) >= 2 else sentence


def transfer_candidates(
    vault: str | Path, *, n: int = 8, focus: str = "", per_problem: int = 3,
    use_embeddings: bool = True, pages: list[Note] | None = None,
    today: _dt.date | None = None, alpha: float = TRANSFER_ALPHA,
) -> list[Candidate]:
    """Ứng viên DỊCH KẾT QUẢ: kết quả đã có ở trang năng lực A × câu vấn đề ở B có cùng lỗi.

    s = max cos(câu vấn đề, câu kết quả) — cùng bệnh, lẫn cả độ trùng bề mặt; d = cos(trang B,
    trang A) — trùng bề mặt/lĩnh vực. Điểm = s − alpha·d: phần giống ở mức câu mà mức trang KHÔNG
    giải thích được (alpha = 1 ≈ tách phần quan hệ khỏi phần bề mặt). Câu có s < 40% mức tốt nhất
    của vấn đề bị bỏ (nhiễu). Cùng loại trừ như `candidates` + bỏ cặp cùng lĩnh vực.
    """
    import numpy as np

    today = today or _dt.date.today()
    problems, caps = harvest(vault, pages)
    if focus.strip():
        want = set(_tok(focus))
        problems = [p for p in problems if want <= set(_tok(p.title + " " + p.text))]
    results = [(j, s) for j, c in enumerate(caps) for s in result_sentences(c)]
    pains = [(i, s[:300]) for i, p in enumerate(problems) for s in p.items[:4]]
    if not results or not pains:
        return []
    existing = _existing(vault, pages)
    objects = [effect_object(s) for _, s in results]
    texts = ([p.text for p in problems] + [c.text for c in caps]
             + [s for _, s in pains] + [s for _, s in results] + objects)
    vecs = text_vectors(vault, texts, use_embeddings=use_embeddings,
                        cache=".transfer.embcache.json")
    np_, nc, npain, nr = len(problems), len(caps), len(pains), len(results)
    dom = vecs[:np_] @ vecs[np_:np_ + nc].T
    pain_v = vecs[np_ + nc:np_ + nc + npain]
    res_v = vecs[np_ + nc + npain:np_ + nc + npain + nr]
    obj_v = vecs[np_ + nc + npain + nr:]
    # 'cùng bệnh': so vấn đề với THỨ được chữa (đối tượng) nặng hơn với cả câu kết quả
    sent = 0.6 * (pain_v @ obj_v.T) + 0.4 * (pain_v @ res_v.T)
    pain_owner = np.array([i for i, _ in pains])
    res_owner = np.array([j for j, _ in results])
    df = Counter(f for s in problems + caps for f in set(_features(s.text)))
    total = len(problems) + len(caps)

    raw: list[tuple[int, int, int, int, float, float]] = []   # i, j, pain idx, result idx, s, d
    for i in range(np_):
        rows = np.where(pain_owner == i)[0]
        best: dict[int, tuple[float, int, int]] = {}
        sub = sent[rows]                                    # câu vấn đề của B × mọi câu kết quả
        for r_local, col in zip(*np.unravel_index(np.argsort(-sub, axis=None)[:200], sub.shape),
                                strict=False):
            j = int(res_owner[col])
            s = float(sub[r_local, col])
            if j not in best or s > best[j][0]:
                best[j] = (s, int(rows[r_local]), int(col))
        p = problems[i]
        top = max((v[0] for v in best.values()), default=0.0)
        ranked = sorted(best.items(), key=lambda kv: -(kv[1][0] - alpha * float(dom[i, kv[0]])))
        kept = 0
        for j, (s, pk, rk) in ranked:
            c, d = caps[j], float(dom[i, j])
            if d >= TRANSFER_MAX_DOMAIN or s <= 0 or s < TRANSFER_FLOOR * top:
                continue
            if (c.title in p.links or p.title in c.links or (p.sources & c.sources)
                    or pair_key(p.title, c.title) in existing):
                continue
            raw.append((i, j, pk, rk, s, d))
            kept += 1
            if kept >= per_problem:
                break
    if not raw:
        return []

    def norm(vals: list[float]) -> list[float]:
        lo, hi = min(vals), max(vals)
        return [(v - lo) / (hi - lo) if hi > lo else 1.0 for v in vals]

    transfer_n = norm([r[4] - alpha * r[5] for r in raw])
    scored: list[Candidate] = []
    for (i, j, pk, rk, s, d), tn in zip(raw, transfer_n, strict=True):
        p, c = problems[i], caps[j]
        res = results[rk][1]
        parts = {
            "transfer": tn,                              # cùng bệnh vượt cùng chỗ (chuẩn hoá)
            "pain": s, "domain": d,                      # thô, để người đọc hiểu vì sao
            "evidence": _log_count(c.count),
            "momentum": _recency(c.date, today),
            "quantified": 1.0 if re.search(r"\d", res) else 0.0,   # kết quả có số = đã đo
        }
        pre = _CAP_KIND_WEIGHT.get(c.kind, 0.7) * (
            0.7 * parts["transfer"] + 0.1 * parts["evidence"]
            + 0.1 * parts["momentum"] + 0.1 * parts["quantified"])
        scored.append(Candidate(pair_id(p.title, c.title), p, c, s, _bridge(p, c, df, total),
                                parts, pre, mode="transfer", source_result=res,
                                target_pain=pains[pk][1], domain_sim=d))
    return _diversify(scored, n)


# ── 3. Thẻ giả thuyết: hướng dẫn, kiểm tra, chấm điểm ───────────────────────────────────────────
CARD_INSTRUCTIONS = (
    "Viết THẺ GIẢ THUYẾT cho mỗi ứng viên (vấn đề × năng lực). Chỉ dùng điều có trong bằng chứng "
    "đưa kèm; kiến thức nền ngoài bằng chứng phải nói rõ là giả định. Trả JSON đúng khoá:\n"
    '{"id": <giữ nguyên id>, "problem": <giữ nguyên>, "capability": <giữ nguyên>,\n'
    ' "title": "tên ngắn ≤12 từ, tự nhiên, không viết HOA",\n'
    ' "hypothesis": "Nếu <dùng năng lực gì> cho <ai/việc gì> thì <chỉ số> tốt hơn <baseline>",\n'
    ' "mechanism": "1–3 câu: vì sao có thể đúng", "who_cares": "ai hưởng lợi / ai trả tiền",\n'
    ' "value_if_true": "nếu ĐÚNG thì đem lại gì, cho ai, cỡ bao nhiêu (ước bằng số: giờ, tiền, '
    'số người, tỉ lệ lỗi) — đây là căn cứ chấm impact",\n'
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
    "Không có cách đo rõ thì testability ≤2. Thêm \"test_weeks\": số tuần ước cho bài thử nhỏ nhất "
    "(1 ngày = 0.2)."
)

TRANSFER_INSTRUCTIONS = CARD_INSTRUCTIONS + (
    "\n\nCHẾ ĐỘ DỊCH KẾT QUẢ (mode = transfer): 'source_result' là kết quả ĐÃ CÓ ở lĩnh vực A "
    "(trang capability), 'target_pain' là vấn đề ở lĩnh vực B (trang problem). Giữ \"mode\": "
    "\"transfer\" và chép nguyên 'source_result', 'target_pain'. 'hypothesis' viết dạng: 'Ở <A>, "
    "<cách X> đã <kết quả>. Nếu dùng phiên bản tương ứng của X cho <B> thì <chỉ số> tốt hơn "
    "<baseline>.' Thêm 2 khoá:\n"
    ' "mapping": [["thứ ở A", "thứ tương ứng ở B"], ...] — 2–5 cặp: đối tượng, lỗi, cách đo,\n'
    ' "breaks_if": "điểm khác giữa A và B có thể làm phép dịch hỏng".\n'
    "Kết quả gốc thật ra KHÔNG cùng lỗi với vấn đề ở B (chỉ trùng chữ) → bỏ ứng viên, "
    "không viết thẻ."
)

JUDGE_PROMPT = (
    "Hai giả thuyết A và B. Nếu chỉ được làm BÀI THỬ NHỎ NHẤT của một cái trong 2 tuần, cái nào "
    "có GIÁ TRỊ KỲ VỌNG cao hơn = (khả năng bài thử thành công, xét khả thi thật sự) × (giá trị "
    "nếu đúng: cho ai, bao nhiêu)? Kết quả đổi được quyết định thì cộng; độ mới chỉ để phân xử "
    "khi ngang nhau. Đừng thưởng câu chữ bóng bẩy hay chi tiết hẹp. Dòng đầu chỉ ghi A, B hoặc "
    "HOA; dòng hai 1 câu lý do.\n\nA:\n{a}\n\nB:\n{b}"
)


def card_prompt(cand: Candidate) -> str:
    head = TRANSFER_INSTRUCTIONS if cand.mode in TRANSFER_LIKE else CARD_INSTRUCTIONS
    return head + "\n\nỨNG VIÊN:\n" + json.dumps(cand.to_brief(), ensure_ascii=False)


def _mapping(card: dict) -> list[tuple[str, str]]:
    rows = []
    for row in card.get("mapping") or []:
        if isinstance(row, dict):
            row = [row.get("a"), row.get("b")]
        if (isinstance(row, (list, tuple)) and len(row) == 2
                and all(str(x or "").strip() for x in row)):
            rows.append((str(row[0]).strip(), str(row[1]).strip()))
    return rows


def validate_card(card: dict) -> list[str]:
    """Lỗi của thẻ (rỗng = hợp lệ). Khả thi phải là true/false, điểm phải là số nguyên 1–5; thẻ
    dịch kết quả phải có ≥2 cặp tương ứng A↔B + điều kiện phép dịch hỏng."""
    errs = [f"thiếu '{f}'" for f in ("id", "problem", "capability", *CARD_FIELDS)
            if not str(card.get(f) or "").strip()]
    if card.get("mode") == "transfer":
        if len(_mapping(card)) < 2:
            errs.append("mapping cần ≥2 cặp [thứ ở A, thứ tương ứng ở B]")
        if not str(card.get("breaks_if") or "").strip():
            errs.append("thiếu 'breaks_if'")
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
                     ("title", "hypothesis", "value_if_true", "cheapest_test", "kill_criteria",
                      "who_cares"))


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
    value = (f"\n## Giá trị nếu đúng\n{card['value_if_true']}\n"
             if str(card.get("value_if_true") or "").strip() else "")
    how = ("dịch một kết quả đã có ở lĩnh vực khác sang vấn đề này"
           if card.get("mode") == "transfer" else "một vấn đề × một năng lực mà vault chưa nối")
    transfer = ""
    if card.get("mode") == "transfer":
        maps = "\n".join(f"| {a} | {b} |" for a, b in _mapping(card))
        transfer = f"""
## Phép dịch A → B
- Kết quả đã có (A): {card.get('source_result') or '—'}
- Vấn đề đích (B): {card.get('target_pain') or '—'}

| Ở A | Tương ứng ở B |
|---|---|
{maps}

**Phép dịch hỏng nếu:** {card.get('breaks_if')}
"""
    return f"""# {page_title(card)}

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: {how}. Điểm sàng lọc
> {scores['triage']:.2f}; thứ hạng cuối theo đấu cặp ở [[{BOARD_TITLE}]].

## Giả thuyết
{card['hypothesis']}
{transfer}
## Vì sao có thể đúng
{card['mechanism']}

## Ai quan tâm
{card['who_cares']}
{value}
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


# ── 5b. Chọn bộ ý nên thử (kiểu ACORN) ──────────────────────────────────────────────────────────
# Xác suất QUA bài thử nhỏ nhất = σ(α + β·z), z = (điểm sàng lọc − 0,65)/0,12. Prior là GIẢ ĐỊNH
# (chưa có dữ liệu thật): ~30% ý qua, điểm sàng lọc chỉ dự báo YẾU (β = 0,5) vì một nửa do LLM chấm.
# Mỗi ý xác-nhận / bác-bỏ là một nhãn → hồi quy logistic MAP tự kéo α, β về dữ liệu thật.
PASS_PRIOR, PASS_PRIOR_SD = 0.30, 1.0
SLOPE_PRIOR, SLOPE_PRIOR_SD = 0.5, 1.0
TRIAGE_CENTER, TRIAGE_SCALE = 0.65, 0.12
DEFAULT_WEEKS = 4.0
MIN_WEEKS = 0.2                      # 1 ngày làm việc
VALUE_FLOOR = 0.25                   # giá trị v = 0,25 + 0,75 × tác động (ưu tiên ý nhiều giá trị)
EXACT_MAX = 16                       # ≤16 ý đang mở → tìm bộ tối ưu đúng bằng vét cạn
_DURATION = re.compile(
    r"(\d+(?:[.,]\d+)?)(?:\s*[–-]\s*(\d+(?:[.,]\d+)?))?\s*"
    r"(ngày|tuần|tháng|days?|weeks?|months?)\b", re.I)
_UNIT_WEEKS = {"ngày": 0.2, "day": 0.2, "days": 0.2, "tuần": 1.0, "week": 1.0, "weeks": 1.0,
               "tháng": 4.3, "month": 4.3, "months": 4.3}


def test_weeks(text: str, *, feasible_2w: bool | None = None) -> float:
    """Ước số tuần của bài thử từ chữ: câu ĐẦU có thời lượng; phần nối '+' cộng lại; khoảng '1–2'
    lấy cận TRÊN (kế hoạch hay lạc quan). Không có thời lượng → 2 tuần nếu checklist '≤2 tuần'
    đạt, không thì 4."""
    for sent in re.split(r"(?<=[.;!?])\s+|\n", text or ""):
        total, found = 0.0, False
        for part in sent.split("+"):
            vals = [float((m.group(2) or m.group(1)).replace(",", "."))
                    * _UNIT_WEEKS[m.group(3).lower()] for m in _DURATION.finditer(part)]
            if vals:
                total += max(vals)
                found = True
        if found:
            return round(max(total, MIN_WEEKS), 2)
    return 2.0 if feasible_2w else 4.0


def card_weeks(card: dict) -> float:
    w = card.get("test_weeks")
    if isinstance(w, (int, float)) and not isinstance(w, bool) and w > 0:
        return round(max(float(w), MIN_WEEKS), 2)
    feas = (card.get("feasibility") or {}).get("test_within_2_weeks")
    return test_weeks(str(card.get("cheapest_test") or ""), feasible_2w=bool(feas))


def _logit(p: float) -> float:
    return math.log(p / (1 - p))


def fit_pass_model(outcomes: list[tuple[float, int]]) -> dict:
    """Hồi quy logistic MAP (prior Gauss trên α, β) từ [(điểm sàng lọc, 1 xác-nhận | 0 bác-bỏ)].
    0 nhãn → đúng prior. Newton 2 chiều, hội tụ vài bước."""
    a0, b0 = _logit(PASS_PRIOR), SLOPE_PRIOR
    va, vb = PASS_PRIOR_SD ** 2, SLOPE_PRIOR_SD ** 2
    xs = [(t - TRIAGE_CENTER) / TRIAGE_SCALE for t, _ in outcomes]
    ys = [int(y) for _, y in outcomes]
    a, b = a0, b0
    for _ in range(50):
        ga, gb = -(a - a0) / va, -(b - b0) / vb
        haa, hbb, hab = -1 / va, -1 / vb, 0.0
        for x, y in zip(xs, ys, strict=True):
            p = 1 / (1 + math.exp(-(a + b * x)))
            ga += y - p
            gb += (y - p) * x
            w = p * (1 - p)
            haa -= w
            hab -= w * x
            hbb -= w * x * x
        det = haa * hbb - hab * hab
        da, db = (hbb * ga - hab * gb) / det, (haa * gb - hab * ga) / det
        a, b = a - da, b - db
        if abs(da) + abs(db) < 1e-9:
            break
    return {"alpha": round(a, 4), "beta": round(b, 4), "n": len(ys), "n_pass": sum(ys),
            "prior": PASS_PRIOR}


def pass_probability(triage: float, calib: dict) -> float:
    z = (triage - TRIAGE_CENTER) / TRIAGE_SCALE
    return 1 / (1 + math.exp(-(calib["alpha"] + calib["beta"] * z)))


def _ideas(vault: str | Path, pages: list[Note] | None = None) -> list[dict]:
    notes = ([p for p in pages if "type/conjecture" in {str(t) for t in p.tags}]
             if pages is not None else _conjecture_pages(vault))
    out = []
    for p in notes:
        m = p.meta
        body_test = _section_text(p.body, "Bài thử nhỏ nhất")
        feas_2w = bool(re.search(r"✅\s*Bài thử nhỏ nhất làm xong trong ≤2 tuần", p.body))
        weeks = m.get("test_weeks")
        out.append({
            "title": p.title,
            "status": str(m.get("conjecture_status") or STATUSES[0]),
            "mode": str(m.get("conjecture_mode") or "pairs"),
            "triage": float(m.get("triage") or 0),
            "impact": float((m.get("scores") or {}).get("impact") or 0.5),
            "problem": str(m.get("conjecture_pair") or "").split("||")[0] or p.title,
            "weeks": (round(max(float(weeks), MIN_WEEKS), 2)
                      if isinstance(weeks, (int, float)) and not isinstance(weeks, bool)
                      and weeks > 0 else test_weeks(body_test, feasible_2w=feas_2w)),
            "elo": float(m.get("elo") or ELO_START),
            "matches": int(m.get("matches") or 0),
        })
    return out


def _section_text(body: str, header: str) -> str:
    m = re.search(rf"^##\s+{re.escape(header)}\s*\n(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    return m.group(1).strip() if m else ""


def plan(vault: str | Path, *, weeks: float = DEFAULT_WEEKS, today: _dt.date | None = None,
         explore: bool = True, pages: list[Note] | None = None) -> dict:
    """Bộ ý NÊN THỬ trong ngân sách `weeks` tuần, kiểu ACORN.

    Mục tiêu F(S) = Σ_vấn đề [1 − Π_{i∈S, i thuộc vấn đề}(1 − q_i·v_i)]: khả năng mỗi vấn đề có ít
    nhất một ý thành công CÓ GIÁ TRỊ (q = xác suất qua bài thử, v = 0,25 + 0,75·tác động — ưu tiên
    ý đem lại nhiều giá trị, ý tác động thấp vẫn còn 1/4 sức nặng). ≤16 ý: vét cạn lấy bộ tối ưu
    đúng trong ngân sách; nhiều hơn: tham lam theo lợi ích biên / tuần rồi so với ý lẻ tốt nhất
    (F submodular → đảm bảo hằng số kiểu Khuller 1999). Ý 'đang-thử' đã ở trong bộ (không tốn
    ngân sách mới) → ý khác cùng vấn đề bị giảm điểm.
    Thêm 1 suất NGẪU NHIÊN (hạt = ngày) trong số ý còn lại — chống chỉ thử thứ mình đã thích.
    """
    import random

    today = today or _dt.date.today()
    ideas = _ideas(vault, pages)
    outcomes = [(i["triage"], 1 if i["status"] == "xác-nhận" else 0)
                for i in ideas if i["status"] in ("xác-nhận", "bác-bỏ")]
    calib = fit_pass_model(outcomes)
    for i in ideas:
        i["q"] = round(pass_probability(i["triage"], calib), 3)
        i["value"] = round(VALUE_FLOOR + (1 - VALUE_FLOOR) * i["impact"], 3)
    active = [i for i in ideas if i["status"] == "đang-thử"]
    pool = [i for i in ideas if i["status"] == "đề-xuất"]
    miss: dict[str, float] = {}
    for i in active:
        miss[i["problem"]] = miss.get(i["problem"], 1.0) * (1 - i["q"] * i["value"])

    def gain(i: dict, m: dict[str, float]) -> float:
        return m.get(i["problem"], 1.0) * i["q"] * i["value"]

    affordable = [i for i in pool if i["weeks"] <= weeks + 1e-9]
    if len(affordable) <= EXACT_MAX:
        chosen_set = _best_subset(affordable, miss, float(weeks))
    else:                                    # nhiều ý: tham lam lợi ích biên / tuần + ý lẻ tốt nhất
        budget, chosen_set, left, m = float(weeks), [], list(affordable), dict(miss)
        while True:
            fit = [i for i in left if i["weeks"] <= budget + 1e-9]
            if not fit:
                break
            best = max(fit, key=lambda i: (gain(i, m) / max(i["weeks"], MIN_WEEKS),
                                           -i["weeks"], i["title"]))
            chosen_set.append(best)
            budget -= best["weeks"]
            m[best["problem"]] = m.get(best["problem"], 1.0) * (1 - best["q"] * best["value"])
            left.remove(best)
        single = max(affordable, key=lambda i: gain(i, miss), default=None)
        if single and _coverage([single], miss) > _coverage(chosen_set, miss) + 1e-9:
            chosen_set = [single]
    picks, m = [], dict(miss)            # thứ tự hiển thị: tham lam trong bộ đã chọn
    rest_sel = list(chosen_set)
    while rest_sel:
        best = max(rest_sel, key=lambda i: (gain(i, m) / max(i["weeks"], MIN_WEEKS), i["title"]))
        picks.append({**best, "gain": round(gain(best, m), 3)})
        m[best["problem"]] = m.get(best["problem"], 1.0) * (1 - best["q"] * best["value"])
        rest_sel.remove(best)
    chosen = {p["title"] for p in picks}
    rest = sorted((i for i in pool if i["title"] not in chosen), key=lambda i: i["title"])
    extra = random.Random(today.toordinal()).choice(rest) if explore and rest else None
    in_play = active + picks
    p_any = 1 - math.prod(1 - i["q"] for i in in_play) if in_play else 0.0
    return {
        "budget_weeks": float(weeks),
        "used_weeks": round(sum(p["weeks"] for p in picks), 2),
        "picks": picks,
        "active": active,
        "explore": extra,
        "p_any_pass": round(p_any, 3),
        "calibration": calib,
        "ideas": ideas,
        "resolved": len(outcomes),
    }


def _coverage(sel: list[dict], miss: dict[str, float]) -> float:
    """F(S) = Σ_vấn đề [1 − Π(1 − q·v)] — tính cả ý đang thử (đã có trong `miss`)."""
    m = dict(miss)
    for i in sel:
        m[i["problem"]] = m.get(i["problem"], 1.0) * (1 - i["q"] * i["value"])
    return sum(1 - x for x in m.values())


def _best_subset(items: list[dict], miss: dict[str, float], budget: float) -> list[dict]:
    """Vét cạn mọi bộ ý vừa ngân sách (≤ EXACT_MAX ý → ≤ 65.536 bộ): lấy F lớn nhất, hoà thì ít
    tuần hơn. Tham lam theo tỉ lệ dễ bỏ ý giá trị cao nhưng tốn (ngân sách lẻ còn thừa)."""
    from itertools import combinations

    best, best_key = [], (_coverage([], miss), 0.0)
    for r in range(1, len(items) + 1):
        for combo in combinations(items, r):
            w = sum(i["weeks"] for i in combo)
            if w > budget + 1e-9:
                continue
            key = (round(_coverage(list(combo), miss), 9), -w)
            if key > best_key:
                best, best_key = list(combo), key
    return best


def set_status(vault: str | Path, page: str, status: str) -> dict:
    """Đổi `conjecture_status` của 1 giả thuyết (tên đầy đủ, hoặc phần sau 'Giả thuyết — ', hoặc
    một đoạn chữ khớp DUY NHẤT) — nhãn này hiệu chỉnh xác suất qua bài thử của `plan`."""
    from .vault_io import patch_frontmatter

    if status not in STATUSES:
        raise ValueError(f"trạng thái phải là một trong: {', '.join(STATUSES)}")
    notes = _conjecture_pages(vault)
    key = page.strip().lower()
    exact = [n for n in notes if n.title.lower() in (key, (PAGE_PREFIX + page.strip()).lower())]
    hits = exact or [n for n in notes if key and key in n.title.lower()]
    if len(hits) != 1:
        raise ValueError(f"'{page}' khớp {len(hits)} giả thuyết — ghi rõ hơn")
    patch_frontmatter(hits[0].path, {"conjecture_status": status})
    return {"page": hits[0].title, "status": status}


def _pct(x: float) -> str:
    return f"{round(100 * x)}%"


def _weeks_label(w: float) -> str:
    return f"{round(w * 5)} ngày" if w < 1 else f"{w:g} tuần"


def render_plan(res: dict) -> str:
    cal = res["calibration"]
    lines = [f"## Nên thử tiếp (ngân sách {res['budget_weeks']:g} tuần)", "",
             "> Chọn kiểu ACORN: bộ ý làm khả năng **mỗi vấn đề có ít nhất một ý thành công, có "
             "giá trị** cao nhất trên mỗi tuần công sức (tác động nặng ký: ý đem lại nhiều giá trị "
             "được ưu tiên); ý cùng vấn đề với ý đã chọn bị giảm điểm.",
             f"> 'Khả năng qua' là ước lượng: hiệu chỉnh từ {cal['n']} kết quả thật "
             f"({cal['n_pass']} xác-nhận) trên prior {_pct(cal['prior'])} — đổi trạng thái sang "
             "xác-nhận / bác-bỏ sau mỗi bài thử để nó tự chỉnh.", ""]
    if res["picks"]:
        lines += ["| Thứ tự | Giả thuyết | Khả năng qua | Thời gian thử | Lợi ích biên |",
                  "|---|---|---|---|---|"]
        lines += [f"| {k} | [[{p['title']}]] | {_pct(p['q'])} | {_weeks_label(p['weeks'])} | "
                  f"{p['gain']:.2f} |" for k, p in enumerate(res["picks"], 1)]
    else:
        lines.append("_Không ý nào vừa ngân sách._")
    if res["active"]:
        lines += ["", "Đang thử (đã tính vào bộ): "
                  + " · ".join(f"[[{i['title']}]]" for i in res["active"])]
    if res["explore"]:
        e = res["explore"]
        lines += ["", f"Suất ngẫu nhiên (chống bỏ sót): [[{e['title']}]] — "
                  f"{_pct(e['q'])}, {_weeks_label(e['weeks'])}"]
    lines += ["", f"Khả năng có ít nhất 1 ý qua: **{_pct(res['p_any_pass'])}** · dùng "
              f"{res['used_weeks']:g}/{res['budget_weeks']:g} tuần."]
    return "\n".join(lines) + "\n"


def render_board(vault: str | Path, plan_res: dict | None = None) -> str:
    res = plan_res or plan(vault)
    by_title = {i["title"]: i for i in res["ideas"]}
    rows = sorted(res["ideas"], key=lambda i: (-(i["elo"] if i["matches"] else 0), -i["triage"]))
    lines = "\n".join(
        f"| {k} | [[{i['title']}]] | {i['status']} | {i['triage']:.2f} | "
        f"{round(i['elo']) if i['matches'] else '—'} | {i['matches']} | {_pct(i['q'])} | "
        f"{_weeks_label(i['weeks'])} |"
        for k, i in enumerate(rows, 1))
    plan_md = render_plan(res) if by_title else ""
    return f"""# {BOARD_TITLE}

> Giả thuyết ý tưởng tự sinh từ vault (vấn đề × năng lực chưa nối, hoặc dịch kết quả từ lĩnh vực
> khác). Xếp theo Elo đấu cặp, chưa đấu thì theo điểm sàng lọc. Đổi `conjecture_status` trong
> frontmatter từng trang (hoặc `sb radar conjecture --mark <trang> --status …`):
> {' → '.join(STATUSES[:3])} / {STATUSES[3]}.

| # | Giả thuyết | Trạng thái | Sàng lọc | Elo | Số trận | Khả năng qua | Thời gian thử |
|---|---|---|---|---|---|---|---|
{lines}

{plan_md}"""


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
            "conjecture_mode": card.get("mode") or "pairs",
            "triage": scores["triage"],
            "scores": {k: v for k, v in scores.items() if k != "triage"},
            "test_weeks": card_weeks(card),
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

    pl = plan(vault, today=today)
    _write(vault, BOARD_TITLE, render_board(vault, pl), sources=[], board=True)
    ranking = sorted(ratings, key=lambda i: (-(ratings[i] if counts[i] else 0),
                                             -float(by_id[i].meta.get("triage") or 0)))
    return {
        "saved": saved, "rejected": rejected, "matches_applied": applied,
        "ranking": [{"id": i, "page": by_id[i].title, "elo": round(ratings[i]),
                     "matches": counts[i], "triage": by_id[i].meta.get("triage")}
                    for i in ranking],
        "next_pairs": [list(x) for x in swiss_pairs(list(ratings), ratings)],
        "plan": plan_summary(pl),
        "board": BOARD_TITLE,
    }


def plan_summary(res: dict) -> dict:
    """Bản gọn của `plan` cho MCP/CLI (không kèm danh sách ý đầy đủ)."""
    def row(i: dict) -> dict:
        return {"page": i["title"], "p_pass": i["q"], "weeks": i["weeks"], "problem": i["problem"],
                **({"gain": i["gain"]} if "gain" in i else {})}

    return {
        "budget_weeks": res["budget_weeks"], "used_weeks": res["used_weeks"],
        "try_next": [row(p) for p in res["picks"]],
        "in_progress": [row(i) for i in res["active"]],
        "explore": row(res["explore"]) if res["explore"] else None,
        "p_any_pass": res["p_any_pass"],
        "calibration": res["calibration"],
    }


def plan_and_write(vault: str | Path, *, weeks: float = DEFAULT_WEEKS,
                   updates: list[dict] | None = None, write: bool = True,
                   today: _dt.date | None = None) -> dict:
    """Áp nhãn trạng thái (nếu có) → lập bộ nên thử → (tuỳ chọn) ghi lại Bảng giả thuyết."""
    applied, errors = [], []
    for u in updates or []:
        try:
            applied.append(set_status(vault, str(u.get("page") or ""), str(u.get("status") or "")))
        except ValueError as e:
            errors.append({"page": u.get("page"), "error": str(e)})
    res = plan(vault, weeks=weeks, today=today)
    if write and res["ideas"]:
        _write(vault, BOARD_TITLE, render_board(vault, res), sources=[], board=True)
    return {**plan_summary(res), "updated": applied, "errors": errors,
            "board": BOARD_TITLE if write else None}


# ── 6. Hai cửa vào: brief cho agent MCP · chạy trọn bằng LLM cho CLI ────────────────────────────
def generate(vault: str | Path, *, mode: str = "pairs", **kw) -> list[Candidate]:
    """Ứng viên theo chế độ: 'pairs' (vấn đề × năng lực chưa nối) | 'transfer' (dịch kết quả, ghép
    theo độ giống câu) | 'typed' (dịch kết quả, ghép theo loại lỗi chung — relations.py)."""
    if mode == "typed":
        from .relations import typed_candidates

        return typed_candidates(vault, **kw)
    if mode not in ("pairs", "transfer"):
        raise ValueError("mode phải là 'pairs', 'transfer' hoặc 'typed'")
    return (transfer_candidates if mode == "transfer" else candidates)(vault, **kw)


def brief(vault: str | Path, *, n: int = 8, focus: str = "", use_embeddings: bool = True,
          mode: str = "pairs") -> dict:
    cands = generate(vault, mode=mode, n=n, focus=focus, use_embeddings=use_embeddings)
    return {
        "mode": mode,
        "candidates": [c.to_brief() for c in cands],
        "instructions": TRANSFER_INSTRUCTIONS if mode in TRANSFER_LIKE else CARD_INSTRUCTIONS,
        "steps": [
            "1. Mỗi ứng viên: viết 1 thẻ JSON theo 'instructions' (giữ id/problem/capability"
            + ("/source_result/target_pain, mode='transfer'" if mode in TRANSFER_LIKE else "")
            + "). "
            "Cầu nối yếu (bridge_terms rỗng/chung chung, relevance thấp) → được ĐỔI 'capability' "
            "sang trang năng lực hợp hơn tìm bằng wiki_query, ghi ĐÚNG tên trang.",
            "2. Có công cụ tìm paper/web: tra nhanh 'đã có ai ghép đúng như vậy chưa' → ghi "
            "prior_art + hạ novelty nếu có.",
            "3. Gọi conjecture_save(cards=[...]) → server kiểm, chấm, ghi trang + bảng.",
            "4. Đấu cặp: với mỗi cặp trong 'next_pairs' trả về, chọn thẻ có BÀI THỬ đáng làm hơn "
            "(khả thi → đổi được quyết định → tác động → độ mới; đọc cả hai thứ tự A/B), rồi gọi "
            "conjecture_save(cards=[], matches=[{a,b,winner: a|b|tie}]). 2–3 vòng là đủ.",
            "5. Gọi conjecture_plan → bộ ý NÊN THỬ trong ngân sách (kiểu ACORN). Báo người dùng "
            "bảng xếp hạng + bộ nên thử + nhắc: đây là giả thuyết để NGƯỜI duyệt; thử xong thì "
            "đánh dấu xác-nhận / bác-bỏ (conjecture_plan updates=[...]) để xác suất tự chỉnh.",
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
        extra = ({"mode": "transfer", "source_result": cand.source_result,
                  "target_pain": cand.target_pain} if cand.mode in TRANSFER_LIKE else {})
        cards.append({**data, "id": cand.id, "problem": cand.problem.title,
                      "capability": cand.capability.title, **extra})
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
