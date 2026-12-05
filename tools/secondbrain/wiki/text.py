"""Tách từ + chuẩn hoá tên + tiện ích văn bản dùng chung (0 I/O)."""

from __future__ import annotations

import datetime
import functools
import math
import re
from collections import Counter

from ..vault_io import Note

_STOP = set(
    "the a an of to in and or is are was were be been being for on at by with as that this "
    "it its from which who whom what when where how why his her their he she they them you "
    "your our we i not no but if then than also more most some any all".split()
    # Từ chức năng + động từ phổ biến tiếng Việt — KHÔNG lọc thì query Việt bị nhiễu (vd 'có gì
    # đáng học' khớp nhầm trang chứa 'học/gì'). Lọc để BM25 + index-first bám từ NỘI DUNG.
    + (
        "và của có là các một những được người này đó cho khi nếu thì mà như cũng đã đang sẽ bị "
        "bởi tại vì nên hay hoặc rồi nữa chỉ cả còn rất quá không chưa gì ai đâu nào sao vậy thế "
        "ấy kia đây đấy mình bạn tôi ta họ nó cái con cách làm việc điều thứ nơi lúc cần muốn phải "
        "biết thấy xem học tìm hiểu đến với để từ về theo trong ngoài trên dưới đi lại nhiều ít"
    ).split()
)


# ── search (BM25 + cosine hybrid) ─────────────────────────────────────────────

_CJK_RE = re.compile("[ぁ-ヿ㐀-鿿豈-﫿ｦ-ﾝ가-힣]")


def _has_cjk(s: str) -> bool:
    """Có chữ CJK (Nhật/Trung/Hàn) — dùng để bổ sung bigram cho BM25 (CJK không có dấu cách).

    Regex (quét ở tầng C) thay cho `any(... for c in s)`: profile `search` cho thấy vòng lặp
    Python này ngốn ~40% thời gian một câu query (2,4 triệu lần gọi/12 câu trên vault 454 trang)."""
    return _CJK_RE.search(s) is not None


def _tok(text: str) -> list[str]:
    # \w+ (Unicode) giữ tiếng Việt/Nhật; [a-z0-9] cũ chặt cụt dấu → BM25 hỏng với đa ngữ.
    # CJK KHÔNG có dấu cách → 1 câu = 1 token khổng lồ → BM25 vô dụng. Thêm BIGRAM ký tự cho
    # run CJK (言語モデル → 言語/語モ/モデ/デル) để khớp sub-term (kỹ thuật BM25 chuẩn cho CJK).
    toks: list[str] = []
    cjk = _has_cjk(text)                 # 1 lần/CHUỖI: vault Việt/Anh khỏi soi CJK từng từ
    for w in re.findall(r"\w+", text.lower()):
        if len(w) > 1 and w not in _STOP:
            toks.append(w)
        if cjk and len(w) >= 2 and _has_cjk(w):
            toks.extend(w[i:i + 2] for i in range(len(w) - 1))
    return toks


@functools.lru_cache(maxsize=131_072)
def _tok_doc(text: str) -> tuple[str, ...]:
    """`_tok` có memo cho VĂN BẢN TRANG (bất biến tới khi trang đổi): search tách token mọi trang
    ở MỖI câu hỏi — đo 2.000 trang 0,35 s/câu chỉ cho bước này. Trả tuple, dùng chung."""
    return tuple(_tok(text))


# Recency prior: nửa đời 180 ngày → hôm nay=1.0, ~6 tháng≈0.5, rất cũ→~0. Prior NHẸ (weight nhỏ
# ở search) nên KHÔNG lấn relevance — trang cũ mà đúng vẫn thắng trang mới mà lạc đề.
_RECENCY_HALFLIFE_DAYS = 180.0


def _page_age_days(p: Note, today: datetime.date) -> int:
    """Số ngày kể từ `updated`. Không parse được → coi rất cũ (KHÔNG được thưởng recency)."""
    try:
        upd = datetime.date.fromisoformat(str(p.meta.get("updated", ""))[:10])
        return max(0, (today - upd).days)
    except (ValueError, TypeError):
        return 10_000


def _recency_score(age_days: int) -> float:
    """[0,1] decay mượt theo tuổi trang (nửa đời `_RECENCY_HALFLIFE_DAYS`)."""
    return 0.5 ** (age_days / _RECENCY_HALFLIFE_DAYS)


# ── index ─────────────────────────────────────────────────────────────────────

def _first_prose(body: str) -> str:
    """Câu mô tả 1 dòng cho index: dòng prose ĐẦU TIÊN, bỏ qua H1/heading (tránh lặp tiêu đề).

    Giữ blockquote (thường là tóm tắt của trang MOC), bỏ dấu '>' '-' '*' và '**' đầu dòng.
    """
    for ln in body.splitlines():
        s = ln.strip().lstrip(">").strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"^[-*]\s+", "", s).replace("**", "").replace("__", "")
        return s.strip()
    return ""


# ── Nightly Dreaming (SOTA: weak-tie discovery, 0 LLM) ────────────────────────

def coverage_label(source_count: int | None) -> str:
    """Chỉ báo độ tin cậy theo số nguồn (SOTA coverage indicator). high≥5 · medium≥2 · low=1."""
    n = int(source_count or 0)
    if n >= 5:
        return f"high ({n} nguồn)"
    if n >= 2:
        return f"medium ({n} nguồn)"
    if n == 1:
        return "low (1 nguồn)"
    return "unsourced"


# ── Memory Evolution v4.0 (Mem0 ADD/UPDATE/NOOP + A-MEM cập nhật ngược) ───────

def _norm_text(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def _norm_name(s: str) -> str:
    """Chuẩn hoá TÊN để khớp mờ: '&'→'and', bỏ dấu nháy/chấm ('A.I.'→'ai'), bỏ dấu câu, gộp space.

    Giữ chữ Unicode (tiếng Việt) + chữ số. Dùng cho fuzzy-match viết tắt + ký hiệu (Todo wiki_save).
    """
    s = (s or "").lower().replace("&", " and ")
    s = re.sub(r"['.’]", "", s)                 # A.I. → ai ; don't → dont
    s = re.sub(r"[^\w\s]", " ", s).replace("_", " ")
    return re.sub(r"\s+", " ", s).strip()


def _acronym(s: str) -> str:
    """Acronym chữ đầu mỗi từ nếu ≥2 từ ('Artificial Intelligence'→'ai', 'RAG'→'')."""
    words = re.findall(r"[^\W_]+", (s or "").lower())
    return "".join(w[0] for w in words) if len(words) >= 2 else ""


def _sorted_norm(s: str) -> str:
    """`_norm_name` + SẮP XẾP từ → khớp bất chấp THỨ TỰ ('Benchmark and Datasets' == 'Datasets
    and Benchmarks'). Nền cho dedup near-dup do pipeline đặt tên đảo từ khi có tài liệu mới."""
    return " ".join(sorted(_norm_name(s).split()))


_WORD_RE = re.compile(r"\w+", re.UNICODE)
_NUM_RE = re.compile(r"\d[\d.,]*")
_MATH_RE = re.compile(r"\$[^$\n]+\$")


def _content_words(text: str) -> set[str]:
    return {w.lower() for w in _WORD_RE.findall(text) if len(w) >= 2}


# ── Câu văn xuôi: đơn vị đo TRÙNG LẶP giữa các trang (0 I/O) ─────────────────────────────
_SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+|\n+")
_TABLE_LINE = re.compile(r"^\s*\|.*\|\s*$", re.M)
_NAV_LINE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s*\[\[.*$", re.M)   # '- [[Trang]] — …' = điều hướng
_WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
_MD_MARK = re.compile(r"[*_`>#|]+")
_LIST_MARK = re.compile(r"^\s*[-\d.)]+\s+")
MIN_SENT_WORDS = 8


def consolidate_related(body: str) -> str:
    """Nhiều mục '## Liên quan' → MỘT mục cuối trang, bullet hợp nhất, bỏ trùng theo đích link.

    Gốc: merge_page/ingest dán nguyên '## Liên quan' của phần thêm vào khối '## Cập nhật', thành
    mục thứ 2–3 (đo 2026-10-04: 17/463 trang). Mục '## Cập nhật [ngày]' chỉ còn vỏ thì gỡ luôn.
    """
    parts = re.split(r"(?m)^(?=#{1,2} )", body)
    if sum(p.startswith("## Liên quan") for p in parts) < 2:
        return body
    kept, items, seen = [], [], set()
    for part in parts:
        head, _, rest = part.partition("\n")
        if head.strip() != "## Liên quan":
            kept.append(part)
            continue
        for ln in (x.rstrip() for x in rest.split("\n") if x.strip()):
            m = _WIKILINK.search(ln)
            key = (m.group(1) if m else ln).strip().casefold()
            if key not in seen:
                seen.add(key)
                items.append(ln)
    kept = [p for p in kept if not (re.match(r"## Cập nhật \[[^\]]*\]\s*$", p.strip()))]
    text = re.sub(r"\n{3,}", "\n\n", "".join(kept)).rstrip()
    return f"{text}\n\n## Liên quan\n" + "\n".join(items) + "\n"


MIN_PAGE_WORDS = 40      # lint: trang khái niệm mỏng cần bổ sung (đo 2026-10-04: 63/432 trang)
STUB_WORDS = 10          # guard khi lưu: dưới mức này là VỎ RỖNG (tiêu đề + mục lục link)


def prose_word_count(body: str) -> int:
    """Số từ VĂN XUÔI của thân trang: bỏ heading, dòng điều hướng `- [[…]]`, đường kẻ; link
    `[[x|nhãn]]` tính theo nhãn. Trang chỉ có mục lục link → 0."""
    body = re.sub(r"(?m)^(#.*|\s*[-*+]\s*\[\[.*|\s*-{3,}\s*)$", "", body)
    body = _WIKILINK.sub(lambda m: m.group(2) or m.group(1), body)
    return len(re.findall(r"\w+", body))


def concept_core(title: str) -> str:
    """Tên LÕI của khái niệm: bỏ hậu tố ngoặc cuối + chuẩn hoá — 'Matryoshka Representation Learning
    (MRL)' ≡ 'Matryoshka Representation Learning'."""
    return re.sub(r"[\W_]+", " ", re.sub(r"\s*\([^)]*\)\s*$", "", title).casefold()).strip()


@functools.lru_cache(maxsize=65_536)
def prose_sentences(text: str) -> frozenset[str]:
    """Các câu văn xuôi ≥`MIN_SENT_WORDS` từ, đã chuẩn hoá (thường hoá, gộp khoảng trắng, bỏ
    markdown, `[[x|nhãn]]` → nhãn).

    BỎ dòng điều hướng `- [[Trang]] — …`: đo thật trên vault, nếu không bỏ thì tên trang dài ≥8 từ
    trong mục `## Liên quan` bị đếm thành "câu trùng" ở hàng chục trang. Câu <8 từ cũng bỏ — tiêu
    đề mục, ô bảng, ký hiệu công thức trùng nhau là bình thường, không phải chép nội dung.

    Memo theo chuỗi thân: guard ghi trang (`content_guard`, `drop_owned_elsewhere`) tách câu của
    MỌI trang ở MỖI lần lưu; `load_note` trả CÙNG đối tượng str khi trúng cache nên lần sau chỉ là
    một phép tra băm (hash str đã được Python nhớ sẵn trên đối tượng).
    """
    # Dòng BẢNG markdown không phải văn xuôi: hàng tiêu đề 'method 16k 32k 64k…' lặp ở mọi bảng
    # của cùng paper từng bị đếm thành 11 'câu trùng' giữa các trang bảng EvoMemBench (2026-12-06).
    text = _TABLE_LINE.sub("", text)
    text = _WIKILINK.sub(lambda m: m.group(2) or m.group(1), _NAV_LINE.sub("", text))
    out: set[str] = set()
    for s in _SENT_SPLIT.split(text):
        s = _LIST_MARK.sub("", _MD_MARK.sub(" ", s))
        s = " ".join(s.lower().split()).strip(" .,:;")
        if len(_WORD_RE.findall(s)) >= MIN_SENT_WORDS:
            out.add(s)
    return frozenset(out)


def sentence_owners(pages: dict[str, str]) -> dict[str, set[str]]:
    """câu → tập tên trang chứa NGUYÊN VĂN câu đó (`pages`: tên → thân trang)."""
    owners: dict[str, set[str]] = {}
    for title, body in pages.items():
        for s in prose_sentences(body):
            owners.setdefault(s, set()).add(title)
    return owners


# ── BM25 (dùng chung: wiki.search + eval/bench) — k1=1.5, b=0.75 ─────────────────────────
def _bm25_prep(docs_toks: list[list[str]]) -> dict:
    """Tiền xử lý BM25 MỘT LẦN/corpus (tf, idf, độ dài) — tái dùng cho nhiều query."""
    n = len(docs_toks)
    avgdl = sum(len(d) for d in docs_toks) / n or 1.0
    df: Counter = Counter()
    for d in docs_toks:
        df.update(set(d))
    idf = {t: math.log((n - c + 0.5) / (c + 0.5) + 1) for t, c in df.items()}
    return {"idf": idf, "tfs": [Counter(d) for d in docs_toks],
            "lens": [len(d) for d in docs_toks], "avgdl": avgdl}


def _bm25_scores(docs_toks: list[list[str]], q_terms: list[str],
                 prep: dict | None = None) -> list[float]:
    """Điểm BM25 của `q_terms` trên từng doc (đã tách từ bằng `_tok`)."""
    p = prep or _bm25_prep(docs_toks)
    idf, avgdl = p["idf"], p["avgdl"]
    k1, b = 1.5, 0.75
    return [
        sum(
            idf.get(t, 0.0) * (tf[t] * (k1 + 1)) / (tf[t] + k1 * (1 - b + b * dl / avgdl))
            for t in q_terms
        )
        for tf, dl in zip(p["tfs"], p["lens"], strict=False)
    ]
