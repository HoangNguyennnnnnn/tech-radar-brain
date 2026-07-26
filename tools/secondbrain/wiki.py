"""LLM-Wiki core (Phase 21) — ingest / query / lint trên markdown thuần, 0 Neo4j.

Triết lý (Karpathy "LLM Wiki"): biên dịch kiến thức MỘT LẦN vào wiki markdown liên kết
chéo trong `vault/_Wiki/`, giữ nó luôn cập nhật — thay vì RAG tra-cứu-lại mỗi query.

Hai file điều hướng:
  - index.md : catalog content-oriented, đọc đầu tiên khi query.
  - log.md   : append-only chronological, prefix `## [YYYY-MM-DD] op | title`.

Search local: hybrid BM25 (keyword) + cosine (embedding) trên trang wiki — đủ ở quy mô vừa.
"""

from __future__ import annotations

import datetime
import math
import os
import re
from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from pathlib import Path

from .vault_io import Note, iter_notes, load_note, save_note

WIKI_SUBDIR = "_Wiki"
# Trang ĐIỀU HƯỚNG/meta (bản đồ, hướng dẫn): không phải tri thức từ nguồn → loại khỏi
# orphan / weak-tie / coverage để không gây nhiễu lint & dream.
_NAV_TYPES = {"moc", "guide"}
# Không cắt nguồn trong prompt — model compile ~1M ctx. 2-phase vẫn chunk để extract ổn định.
_SRC_LIMIT: int | None = None  # None = không trần


def _clip(text: str, limit: int | None = _SRC_LIMIT) -> str:
    """Cắt chuỗi nếu có limit; ``None`` → trả nguyên văn."""
    if limit is None or limit <= 0:
        return text
    return text[:limit]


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


# ── đường dẫn ─────────────────────────────────────────────────────────────────

def wiki_dir(vault: str | Path) -> Path:
    return Path(vault) / WIKI_SUBDIR


def meta_dir(vault: str | Path) -> Path:
    """File hệ thống (index/log/_SCHEMA/_Persona) tách riêng → KHÔNG lẫn vào graph kiến thức."""
    return wiki_dir(vault) / "_meta"


def index_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "index.md"


def log_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "log.md"


def iter_wiki_pages(vault: str | Path) -> list[Note]:
    """Trang wiki = mọi .md trong _Wiki/ TRỪ thư mục _meta (file hệ thống)."""
    wd = wiki_dir(vault)
    if not wd.exists():
        return []
    md = meta_dir(vault).resolve()
    return [
        load_note(p) for p in sorted(wd.rglob("*.md"))
        if md not in p.resolve().parents
    ]


def _is_active(note: Note) -> bool:
    """Trang còn HIỆU LỰC (vào retrieval): không trong `archive/`, status ≠ archived/superseded.
    (Temporal hygiene: lỗi thời → loại khỏi tra cứu mặc định, KHÔNG xoá — giữ lịch sử.)"""
    if note.path.parent.name == "archive":
        return False
    return str(note.meta.get("status", "")) not in ("archived", "superseded")


def load_persona(vault: str | Path) -> str:
    """Hồ sơ chủ nhân (`_Wiki/_meta/_Persona.md`) — tiêm vào context → 'AI của [Tên]'.

    Markdown thuần, 0 infra. Rỗng nếu chưa có.
    """
    p = meta_dir(vault) / "_Persona.md"
    if not p.exists():
        return ""
    return load_note(p).body.strip()


# ── Fact pins bền (WiCER monotonicity-lite) ──────────────────────────────────
# Paper WiCER: fact đã pin không được mất lại. Ta lưu ở `_meta/.fact_pins.json`
# theo key = tên trang (consolidate) hoặc ledger path nguồn (ingest) → nhồi lại
# lần compile/refresh sau.


def fact_pins_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".fact_pins.json"


def load_fact_pins(vault: str | Path) -> dict[str, list[str]]:
    import json

    p = fact_pins_path(vault)
    if not p.exists():
        return {}
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return {}
    if not isinstance(raw, dict):
        return {}
    out: dict[str, list[str]] = {}
    for k, v in raw.items():
        if isinstance(k, str) and isinstance(v, list):
            facts = [str(x).strip() for x in v if str(x).strip()]
            if facts:
                out[k] = facts[:40]
    return out


def get_fact_pins(vault: str | Path, key: str) -> list[str]:
    return list(load_fact_pins(vault).get(key, []))


def add_fact_pins(vault: str | Path, key: str, facts: list[str], *, cap: int = 40) -> list[str]:
    """Gộp fact mới vào sổ pin bền (dedupe, giữ thứ tự, tối đa ``cap``). Trả list sau gộp."""
    import json

    key = (key or "").strip()
    if not key or not facts:
        return get_fact_pins(vault, key)
    book = load_fact_pins(vault)
    cur = list(book.get(key, []))
    seen = {f.casefold() for f in cur}
    for f in facts:
        f = str(f).strip()
        if not f or f.casefold() in seen:
            continue
        cur.append(f)
        seen.add(f.casefold())
    cur = cur[:cap]
    book[key] = cur
    p = fact_pins_path(vault)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(book, ensure_ascii=False, indent=0), encoding="utf-8")
    except OSError:
        pass
    return cur


# Secret/PII precision-first: chỉ khớp định dạng NHẬN DIỆN CHẮC (private key, token nhà cung cấp,
# hoặc gán `key: <giá-trị-dài-không-cách>`) → err an-toàn (loại note khỏi cloud) mà ít oan cho prose
# chỉ NHẮC "api key". Note vẫn đọc/ingest được local; chỉ chặn gửi LLM cloud.
_SECRET_PATTERNS = [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),                 # khối private key
    re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),                          # Google API key
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),                             # OpenAI-style
    re.compile(r"\bgh[posru]_[A-Za-z0-9]{30,}\b"),                      # GitHub token
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),                               # AWS access key
    re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b"),                  # Slack token
    re.compile(r"(?i)\b(api[_-]?key|secret|password|passwd|token)\b\s*[:=]\s*"
               r"['\"]?[A-Za-z0-9/+_\-]{12,}"),                         # gán key: <giá-trị-dài>
]


# PII số thẻ tín dụng/ghi nợ (khoảng trống đã ghi ở diem-yeu §10). Ứng viên = 13–19 chữ số nhóm
# tùy chọn bằng cách/gạch; CHỈ báo khi khớp TIỀN TỐ thẻ thật + qua Luhn checksum → gần 0 oan (số
# ngẫu nhiên qua cả prefix lẫn Luhn cực hiếm; hash/ID trong vault thường có chữ nên không lọt).
# CHỈ nhận 2 hình dạng thẻ THẬT: 13–19 chữ số LIỀN, hoặc nhóm 4-4-4-4 (space/gạch). KHÔNG nhận
# dãy số cách-nhau tùy ý (mảng dữ liệu 3-số/nhóm) — đó là nguồn oan trên KB lớn. biên (?<![\w.])
# chặn dãy DÍNH chữ/định-danh (DOI 'd41586-023-…', ID trong URL). → 0 oan đo trên vault + radar.
_CARD_CANDIDATE = re.compile(
    r"(?<![\w.])(?:\d{13,19}|\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4})(?![\w.])"
)
# tiền tố thẻ thật: Visa/Mastercard/Amex/Discover/JCB/UnionPay
_CARD_PREFIX = re.compile(r"(?:4|5[1-5]|3[47]|6011|65|35\d\d|62)")


def _luhn_ok(num: str) -> bool:
    """Luhn checksum (mod-10) — chuẩn xác thực số thẻ. `num` = chuỗi CHỈ chữ số."""
    total, alt = 0, False
    for ch in reversed(num):
        d = ord(ch) - 48
        if alt:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        total += d
        alt = not alt
    return total % 10 == 0


def _has_card_number(text: str) -> bool:
    """True nếu text chứa số thẻ HỢP LỆ (tiền tố thẻ thật + Luhn) — precision-first, ít oan."""
    for m in _CARD_CANDIDATE.finditer(text):
        digits = m.group().replace(" ", "").replace("-", "")
        if 13 <= len(digits) <= 19 and _CARD_PREFIX.match(digits) and _luhn_ok(digits):
            return True
    return False


def _has_secret_content(text: str) -> bool:
    """text chứa secret/khoá/PII-thẻ NHẬN DIỆN CHẮC (precision-first, xem `_SECRET_PATTERNS`)."""
    return any(p.search(text) for p in _SECRET_PATTERNS) or _has_card_number(text)


def is_sensitive_note(note: Note) -> bool:
    """True nếu note phải bị loại khỏi context agent/cloud LLM theo privacy guardrail.

    Ba tầng: (1) đường dẫn (`secret/`…), (2) frontmatter (tags/classification), (3) QUÉT NỘI DUNG
    tìm secret/khoá (bắt cả note nhạy cảm QUÊN gắn nhãn → chống lọt lên cloud LLM).
    """
    markers = {
        "classification/confidential", "confidential", "sensitive", "secret",
        "_sensitive", "secrets",
    }
    parts = {p.lower() for p in note.path.parts}
    if parts & markers or any(m in part for part in parts for m in ("_sensitive", "secret")):
        return True
    vals: list[str] = []
    for key in ("tags", "tag", "classification", "privacy", "sensitivity"):
        v = note.meta.get(key)
        if isinstance(v, (list, tuple, set)):
            vals.extend(str(x).strip().lower() for x in v)
        elif v:
            vals.append(str(v).strip().lower())
    if any(v in markers or v.startswith("classification/confidential") for v in vals):
        return True
    return _has_secret_content(note.body)


_PERSONA_PROMPT = """Bạn đang xây "HỒ SƠ CHỦ NHÂN" để một AI trợ lý nói/nghĩ/quyết định ĐÚNG CHẤT \
người này — biến nó thành "bộ não thứ hai" CỦA HỌ, không phải một trợ lý xa lạ. Dựa trên BẰNG \
CHỨNG: (a) hồ sơ hiện có, (b) các trang wiki CHÍNH HỌ biên soạn (lộ mối quan tâm & chuyên môn), \
(c) ghi chú thô họ thu thập (lộ dự án & cách nghĩ). Viết hồ sơ TIẾNG VIỆT, markdown, theo đúng các \
mục dưới. CHỈ dựa trên bằng chứng; mục nào là suy đoán thì ghi '(suy luận)'. Giữ điều người dùng \
đã tự khẳng định. KHÔNG bịa tên/sự kiện/số liệu.

# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
<mảng họ quan tâm/giỏi — suy từ chủ đề trang wiki họ soạn nhiều nhất>

## Giá trị & ưu tiên
<điều họ coi trọng khi chọn giải pháp (vd chi phí, đơn giản, kiểm chứng bằng số liệu)>

## Lối tư duy & cách ra quyết định
<cách họ tiếp cận vấn đề — suy từ ghi chú/quyết định>

## Phong cách trả lời mong muốn
<ngôn ngữ, độ dài, mức kỹ thuật — GIỮ nguyên nếu họ đã ghi rõ>

## Dự án & mục tiêu hiện tại
<đang làm gì — suy từ note gần đây>

--- HỒ SƠ HIỆN CÓ ---
{existing}

--- TRANG WIKI HỌ ĐÃ SOẠN (mối quan tâm / chuyên môn) ---
{pages}

--- GHI CHÚ THÔ GẦN ĐÂY (dự án / cách nghĩ) ---
{inbox}
"""


def build_persona(
    vault: str | Path, *, page_limit: int = 150, inbox_limit: int = 40, only_if_draft: bool = False,
) -> dict:
    """Tổng hợp HỒ SƠ CHỦ NHÂN từ CHÍNH vault → `_meta/_Persona.md` (để AI 'trở thành' người dùng).

    Gom bằng chứng: trang wiki họ biên soạn (mối quan tâm/chuyên môn) + note thô gần đây (dự án/cách
    nghĩ) + hồ sơ hiện có → LLM suy hồ sơ grounded (đánh dấu '(suy luận)'). status=draft để duyệt;
    load_persona tiêm nó vào MỌI câu trả lời. Cần LLM. Trả {action, path, pages_seen, inbox_seen}.

    ``only_if_draft``: chỉ build lại khi _Persona.md còn ``status: draft`` (chưa chốt) — để bản tự
    cập nhật ở nightly KHÔNG đè bản người dùng đã sửa & khoá (đặt status khác 'draft' để đóng băng).
    """
    from . import llm

    pf = meta_dir(vault) / "_Persona.md"
    if only_if_draft and pf.exists():
        status = str(load_note(pf).meta.get("status", "draft")).lower()
        if status not in ("", "draft"):     # người dùng đã chốt tay → tôn trọng, không đè
            return {"action": "skipped", "path": str(pf), "reason": f"status={status}"}
    existing = load_persona(vault) or "(chưa có)"
    pages = page_digest(vault, limit=page_limit, exclude_sensitive=True)
    pages_txt = "\n".join(
        f"- {p['title']} ({p['type']}): {p['summary']}" for p in pages
    ) or "(trống)"
    raws = sorted(
        (n for n in all_notes_outside_wiki(vault) if not is_sensitive_note(n)),
        key=lambda n: n.path.stat().st_mtime,
        reverse=True,
    )[:inbox_limit]
    inbox_txt = "\n".join(
        f"- {n.title}: {_first_prose(n.body)[:120]}" for n in raws
    ) or "(trống)"
    body = _strip_leading_frontmatter(
        llm.complete(
            _PERSONA_PROMPT.format(existing=existing, pages=pages_txt, inbox=inbox_txt),
            task="compile",
        ).strip()
    )
    today = datetime.date.today().isoformat()
    out = (
        f"---\ntype: persona\nupdated: {today}\nstatus: draft\n---\n{body}\n\n---\n"
        f"*Tự sinh từ vault {today} — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*\n"
    )
    pf.parent.mkdir(parents=True, exist_ok=True)
    existed = pf.exists()
    pf.write_text(out, encoding="utf-8")
    log_event(
        vault, "persona", "_Persona.md",
        f"→ {'cập nhật' if existed else 'tạo'} từ {len(pages)} trang + {len(raws)} note",
    )
    return {
        "action": "updated" if existed else "created", "path": str(pf),
        "pages_seen": len(pages), "inbox_seen": len(raws),
    }


# ── log ───────────────────────────────────────────────────────────────────────

def log_event(vault: str | Path, op: str, title: str, detail: str = "") -> None:
    """Append 1 dòng vào log.md theo format parse được bằng grep '^## \\['."""
    today = datetime.date.today().isoformat()
    lp = log_path(vault)
    lp.parent.mkdir(parents=True, exist_ok=True)
    entry = f"\n## [{today}] {op} | {title}\n"
    if detail:
        entry += f"{detail}\n"
    with lp.open("a", encoding="utf-8") as f:
        f.write(entry)


def recent_log(vault: str | Path, n: int = 5) -> list[str]:
    lp = log_path(vault)
    if not lp.exists():
        return []
    heads = [ln for ln in lp.read_text(encoding="utf-8").splitlines() if ln.startswith("## [")]
    return heads[-n:]


# ── search (BM25 + cosine hybrid) ─────────────────────────────────────────────

def _has_cjk(s: str) -> bool:
    """Có chữ CJK (Nhật/Trung/Hàn) — dùng để bổ sung bigram cho BM25 (CJK không có dấu cách)."""
    return any(
        "ぁ" <= c <= "ヿ" or "㐀" <= c <= "鿿" or "豈" <= c <= "﫿"
        or "ｦ" <= c <= "ﾝ" or "가" <= c <= "힣"
        for c in s
    )


def _tok(text: str) -> list[str]:
    # \w+ (Unicode) giữ tiếng Việt/Nhật; [a-z0-9] cũ chặt cụt dấu → BM25 hỏng với đa ngữ.
    # CJK KHÔNG có dấu cách → 1 câu = 1 token khổng lồ → BM25 vô dụng. Thêm BIGRAM ký tự cho
    # run CJK (言語モデル → 言語/語モ/モデ/デル) để khớp sub-term (kỹ thuật BM25 chuẩn cho CJK).
    toks: list[str] = []
    for w in re.findall(r"\w+", text.lower()):
        if len(w) > 1 and w not in _STOP:
            toks.append(w)
        if _has_cjk(w) and len(w) >= 2:
            toks.extend(w[i:i + 2] for i in range(len(w) - 1))
    return toks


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


@dataclass
class SearchHit:
    title: str
    path: str
    score: float
    snippet: str


def _emb_text(p: Note) -> str:
    return f"{p.title}\n{p.body[:500]}"


def embcache_path(vault: str | Path):
    """Cache vector dùng chung (wiki search + auto-link). Derived, gitignored."""
    return meta_dir(vault) / ".embcache.json"


def _page_vectors(vault: str | Path, pages: list[Note]) -> list[list[float]]:
    """Vector embedding cho `pages` — cache hash nội dung (chỉ embed trang mới/đổi).

    Cache theo TOÀN BỘ iter_wiki_pages (tập ỔN ĐỊNH) rồi LỌC ra `pages`, KHÔNG cache đúng tập
    con của caller. Vì embed_cached prune cache về đúng tập text mỗi lần có miss, mà các caller
    lọc khác nhau (search gồm moc/guide; evolve/dedupe/dream/weak-tie loại chúng) → nếu mỗi caller
    cache tập con riêng thì prune ĐÈ nhau → re-embed 26/89 trang nav mỗi vòng ingest→search
    (thrash). Cache full set = ổn định (giống lý do linking.py tách file cache riêng).
    """
    from . import embeddings

    allp = iter_wiki_pages(vault)
    vecs = embeddings.embed_cached([_emb_text(p) for p in allp], embcache_path(vault))
    by_path = {str(p.path): v for p, v in zip(allp, vecs, strict=False)}
    # p.path luôn thuộc iter_wiki_pages (mọi caller lọc từ đó); thiếu → embed lẻ (phòng thủ).
    missing = [p for p in pages if str(p.path) not in by_path]
    if missing:
        for p, v in zip(missing, embeddings.embed([_emb_text(p) for p in missing]), strict=False):
            by_path[str(p.path)] = v
    return [by_path[str(p.path)] for p in pages]


def find_duplicates(vault: str | Path, *, threshold: float = 0.92) -> list[dict]:
    """Cặp trang wiki TRÙNG NGHĨA (cosine ≥ threshold) → đề xuất gộp (0 LLM, DRY-RUN).

    Vì sao cần: bản gần-trùng chiếm chỗ top-k khi search (đo được ~30% slot bị lãng phí ở thí
    nghiệm nhồi 30% bản trùng — docs/personal-ai-verification-plan.md §8-E2), đẩy trang khác ra.
    'keep' = trang nhiều inbound-link hơn (tie: body dài hơn) — bản "canonical" nên giữ;
    'drop' = bản nên gộp vào keep. Ngưỡng 0.92 bắt đúng 26/26 bản nhồi, 0 trang bị oan.
    """
    pages = iter_wiki_pages(vault)
    if len(pages) < 2:
        return []
    try:
        vecs = _page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / thiếu model → không đề xuất gì
        return []
    from . import embeddings

    inbound: dict[str, int] = {p.title: 0 for p in pages}
    for p in pages:
        for ln in p.wikilinks:
            t = ln.split("|")[0].strip()
            if t in inbound and t != p.title:
                inbound[t] += 1

    out: list[dict] = []
    for i in range(len(pages)):
        for j in range(i + 1, len(pages)):
            # Cặp THIẾT KẾ 2 lớp radar 'X' ↔ 'X (chi tiết)': cùng chủ đề là CHỦ ĐÍCH
            # (tóm tắt ↔ kho đầy đủ) — không phải bản trùng, đừng đề xuất gộp.
            ti = pages[i].title.removesuffix(" (chi tiết)")
            tj = pages[j].title.removesuffix(" (chi tiết)")
            if ti == tj and pages[i].title != pages[j].title:
                continue
            s = embeddings.cosine(vecs[i], vecs[j])
            if s < threshold:
                continue
            a, b = pages[i], pages[j]
            keep, drop = (
                (a, b)
                if (inbound[a.title], len(a.body)) >= (inbound[b.title], len(b.body))
                else (b, a)
            )
            out.append({"score": round(s, 3), "keep": keep.title, "drop": drop.title})
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


def _assoc_graph(pages: list) -> dict[str, set[str]]:
    """Đồ thị [[link]] 2 CHIỀU giữa các trang (liên tưởng không hướng; alias resolve được).

    KHÁC `_link_graph` (dreaming, định nghĩa phía dưới — trả target THÔ kể cả note raw):
    bản này chỉ giữ cạnh wiki↔wiki đã resolve — đặt tên riêng kẻo bị shadow (đã dính thật).
    """
    titles = {p.title for p in pages}
    amap = _alias_map(pages)
    adj: dict[str, set[str]] = {p.title: set() for p in pages}
    for p in pages:
        for m in re.findall(r"\[\[([^\]]+)\]\]", p.body):
            t = m.split("|")[0].strip()
            target = t if t in titles else amap.get(_norm_name(t), "")
            if target and target != p.title and target in adj:
                adj[p.title].add(target)
                adj[target].add(p.title)
    return adj


def _ppr(adj: dict[str, set[str]], seeds: dict[str, float], *,
         alpha: float = 0.15, iters: int = 20) -> dict[str, float]:
    """Personalized PageRank (power iteration) — trí nhớ LIÊN TƯỞNG kiểu HippoRAG-2 trên
    đồ thị [[link]] wiki ĐÃ có sẵn (không cần build graph mới). 0 LLM, O(iters·cạnh)."""
    total = sum(seeds.values()) or 1.0
    pref = {t: v / total for t, v in seeds.items()}
    rank = dict(pref)
    for _ in range(iters):
        nxt = {t: alpha * pref.get(t, 0.0) for t in adj}
        for t, out in adj.items():
            if not out:
                continue
            share = (1 - alpha) * rank.get(t, 0.0) / len(out)
            for u in out:
                if u in nxt:                 # phòng thủ: cạnh trỏ ra ngoài đồ thị → bỏ
                    nxt[u] += share
        rank = nxt
    return rank


def search(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    use_vector: bool = True,
    title_weight: float = 0.20,
    recency_weight: float = 0.10,
    graph_boost: bool = True,
    graph_weight: float = 0.15,
    rerank: bool = False,
) -> list[SearchHit]:
    """Hybrid BM25 + cosine trên trang wiki, + thưởng KHỚP-TIÊU-ĐỀ và prior RECENCY nhẹ.

    Điểm = relevance (0.5·cosine + 0.5·BM25, chuẩn hoá [0,1])
           + `title_weight`·(tỷ lệ từ query có trong tiêu đề)   ← tìm đúng "trang tên nó"
           + `recency_weight`·recency([0,1], decay nửa đời 180d) ← ưu tiên mới, NHẸ.
    `graph_boost`: + `graph_weight`·PPR([[link]]) từ seed top-8 — trí nhớ LIÊN TƯỞNG kiểu
    HippoRAG-2: trang được các hit đầu TRỎ TỚI nổi lên (vd trang Bản đồ link thẳng tới đích).
    Trang có 0 khớp chữ (bm25=cos=0) bị loại → recency/graph KHÔNG kéo trang lạc đề lên.
    Loại trang archived/superseded (temporal hygiene). Fallback BM25-only nếu embedding lỗi."""
    pages = [p for p in iter_wiki_pages(vault) if _is_active(p)]
    if not pages:
        return []

    docs = [_tok(f"{p.title} {p.body}") for p in pages]
    n = len(pages)
    avgdl = sum(len(d) for d in docs) / n or 1.0
    df: Counter = Counter()
    for d in docs:
        df.update(set(d))
    idf = {t: math.log((n - c + 0.5) / (c + 0.5) + 1) for t, c in df.items()}
    q_terms = _tok(query)

    k1, b = 1.5, 0.75
    bm25 = []
    for d in docs:
        tf = Counter(d)
        s = sum(
            idf.get(t, 0.0) * (tf[t] * (k1 + 1)) / (tf[t] + k1 * (1 - b + b * len(d) / avgdl))
            for t in q_terms
        )
        bm25.append(s)

    cos = [0.0] * n
    if use_vector:
        try:
            import numpy as np

            from . import embeddings

            page_vecs = _page_vectors(vault, pages)          # cache đĩa, chỉ embed trang mới
            qv = embeddings.embed([query])[0]                 # chỉ embed query mỗi lần hỏi
            pm = np.asarray(page_vecs, dtype=np.float32)     # matmul thay vòng Python thuần
            pm /= np.linalg.norm(pm, axis=1, keepdims=True) + 1e-12
            qa = np.asarray(qv, dtype=np.float32)
            cos = (pm @ (qa / (np.linalg.norm(qa) + 1e-12))).tolist()
        except Exception:  # noqa: BLE001 — offline / no model → BM25-only
            cos = [0.0] * n

    def _norm(xs: list[float]) -> list[float]:
        lo, hi = min(xs), max(xs)
        return [(x - lo) / (hi - lo) if hi > lo else 0.0 for x in xs]

    bn, cn = _norm(bm25), _norm(cos)

    # Precision: khớp TIÊU ĐỀ = tín hiệu "đúng trang" mạnh (tên concept). Tỷ lệ từ query (đã bỏ
    # stopword) xuất hiện trong tiêu đề. title>0 ⟹ bm25>0 → không tự surface trang 0-liên-quan.
    q_set = set(q_terms)
    title_bonus = [
        len(q_set & set(_tok(p.title))) / len(q_set) if q_set else 0.0 for p in pages
    ]
    today = datetime.date.today()
    rec = [_recency_score(_page_age_days(p, today)) for p in pages]

    base = [
        0.5 * cn[i] + 0.5 * bn[i] + title_weight * title_bonus[i] + recency_weight * rec[i]
        for i in range(n)
    ]
    if graph_boost:
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        seeds = {pages[i].title: base[i] for i in order[:8] if bm25[i] > 0 or cos[i] > 0}
        if seeds:
            pr = _ppr(_assoc_graph(pages), seeds)
            prn = _norm([pr.get(p.title, 0.0) for p in pages])
            base = [base[i] + graph_weight * prn[i] for i in range(n)]

    # Reranker cross-encoder OPT-IN (tham số `rerank=True` từ web UI, hoặc env SB_RERANKER=1/=tên
    # model): re-score top-20 hybrid bằng CE rồi xếp lại TRONG cửa sổ đó — trả giá chỉ lúc query
    # (~giây CPU). Guard 0-khớp-chữ giữ nguyên; offline/thiếu model CE → giữ nguyên thứ tự hybrid.
    if rerank or os.environ.get("SB_RERANKER"):
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        top = [i for i in order[:20] if bm25[i] > 0 or cos[i] > 0]
        if top:
            try:
                from . import embeddings

                ce = embeddings.rerank(
                    query, [f"{pages[i].title}\n{pages[i].body[:1200]}" for i in top]
                )
                cen, hi = _norm(ce), max(base)
                for r, i in enumerate(top):
                    base[i] = hi + 1.0 + cen[r]   # cửa sổ top-20 chiếm đầu, xếp theo CE
            except Exception:  # noqa: BLE001
                pass

    def _final(i: int) -> float:
        return base[i]

    ranked = sorted(range(n), key=_final, reverse=True)[:k]
    hits: list[SearchHit] = []
    for i in ranked:
        if bm25[i] == 0 and cos[i] == 0:
            continue                    # 0 khớp chữ → recency/title KHÔNG kéo trang lạc lên
        body = pages[i].body.strip().replace("\n", " ")
        hits.append(
            SearchHit(
                title=pages[i].title,
                path=str(pages[i].path),
                score=round(_final(i), 4),
                snippet=body[:200],
            )
        )
    return hits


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


def rebuild_index(vault: str | Path, *, apply: bool = True) -> str:
    """Sinh lại index.md từ frontmatter trang wiki CÒN HIỆU LỰC, gom theo `type` (bỏ archived)."""
    pages = [p for p in iter_wiki_pages(vault) if _is_active(p)]
    by_type: dict[str, list[Note]] = {}
    for p in pages:
        by_type.setdefault(str(p.meta.get("type", "concept")), []).append(p)

    today = datetime.date.today().isoformat()
    lines = [
        "---",
        "type: moc",
        f"updated: {today}",
        "---",
        "",
        "# Index — Catalog wiki",
        "",
        f"> {len(pages)} trang. Đọc file này TRƯỚC khi query để tìm trang liên quan.",
        "",
    ]
    labels = {
        "concept": "Concepts", "entity": "Entities",
        "source": "Source summaries", "moc": "Maps", "guide": "Hướng dẫn",
    }
    for t in sorted(by_type):
        lines.append(f"## {labels.get(t, t.capitalize())}")
        lines.append("")
        for p in sorted(by_type[t], key=lambda x: x.title.lower()):
            summary = _first_prose(p.body)[:90]
            # Coverage indicator (SOTA): báo độ tin cậy theo số nguồn. MOC không cần.
            cov = (
                "" if t in _NAV_TYPES
                else f" · coverage: {coverage_label(p.meta.get('source_count'))}"
            )
            lines.append(f"- [[{p.title}]] — {summary}{cov}")
        lines.append("")

    text = "\n".join(lines)
    if apply:
        ip = index_path(vault)
        ip.parent.mkdir(parents=True, exist_ok=True)
        ip.write_text(text, encoding="utf-8")
    return text


# ── lint ──────────────────────────────────────────────────────────────────────

@dataclass
class LintReport:
    total_pages: int = 0
    orphans: list[str] = field(default_factory=list)        # không có inbound link
    broken_links: list[str] = field(default_factory=list)   # [[X]] tới trang không tồn tại
    stale: list[str] = field(default_factory=list)          # updated quá cũ
    missing_frontmatter: list[str] = field(default_factory=list)
    missing_xrefs: list[str] = field(default_factory=list)  # A nhắc tên B nhưng chưa [[link]]
    missing_pages: list[str] = field(default_factory=list)   # khái niệm nhắc nhiều, chưa có trang
    contradictions: list[str] = field(default_factory=list)  # trang có cờ ⚠️ Mâu thuẫn chưa xử lý
    unreviewed_writeback: list[str] = field(default_factory=list)  # note LLM tự viết, chưa duyệt
    untraceable_sources: list[str] = field(default_factory=list)  # URL nguồn không có bản capture
    sensitive_notes: list[str] = field(default_factory=list)  # bị loại khỏi retrieval/persona
    missing_meta: list[str] = field(default_factory=list)  # entity/concept thiếu aliases/summary
    review_overdue: list[str] = field(default_factory=list)  # review_by quá hạn → đề xuất archive
    weak_support: list[str] = field(default_factory=list)  # provenance yếu (epistemic per-page)

    def to_text(self) -> str:
        out = [f"Lint wiki: {self.total_pages} trang"]
        for label, items in (
            ("⚠️ Mâu thuẫn chưa giải quyết", self.contradictions),
            ("Orphan (không inbound link)", self.orphans),
            ("Broken link [[...]]", self.broken_links),
            ("Stale (updated cũ)", self.stale),
            ("Thiếu frontmatter type/updated", self.missing_frontmatter),
            ("Thiếu cross-ref (nhắc tên, chưa link)", self.missing_xrefs),
            ("Khái niệm nên có trang riêng", self.missing_pages),
            ("Write-back chưa review (LLM tự viết, status=draft)", self.unreviewed_writeback),
            ("Nguồn không truy được (URL chưa capture → provenance đáng ngờ)",
             self.untraceable_sources),
            ("Sensitive note (bị loại khỏi retrieval/persona)", self.sensitive_notes),
            ("Entity/concept thiếu aliases/summary (nền auto-link đa ngữ)", self.missing_meta),
            ("review_by quá hạn (đề xuất archive — temporal hygiene)", self.review_overdue),
            ("Provenance yếu (epistemic: 0 nguồn + 0 trích inline)", self.weak_support),
        ):
            out.append(f"  {label}: {len(items)}")
            out.extend(f"    - {x}" for x in items[:15])
        return "\n".join(out)


def epistemic_status(meta: dict, body: str) -> str:
    """Độ vững PROVENANCE của 1 trang (0-LLM, từ tín hiệu sẵn có) — per-page "confidence".

    Bổ trợ ``coverage_label`` (đếm nguồn) + Error Book ``unsupported_fact`` (LLM, opt-in).
    Trả:
      · 'solid'      — evergreen HOẶC ≥2 nguồn (đã củng cố).
      · 'developing' — có nguồn (≥1) và/hoặc có trích [[nguồn|nhãn]]/URL inline.
      · 'weak'       — 0 nguồn VÀ không trích nguồn inline → claim treo, cần củng cố.
    ``has_cite``: [[slug|nhãn]] (link CÓ nhãn = trích nguồn đọc-được) hoặc URL trong thân.
    """
    status = str(meta.get("status", "")).lower()
    if status == "evergreen":
        return "solid"
    sc = int(meta.get("source_count") or 0)
    if sc >= 2:
        return "solid"
    has_cite = bool(re.search(r"\[\[[^\]]*\|", body)) or "http" in body
    if sc >= 1 or has_cite:
        return "developing"
    return "weak"


def archive_page(vault: str | Path, title: str) -> dict:
    """Chuyển 1 trang vào `_Wiki/archive/` + status=archived → loại khỏi retrieval, KHÔNG xoá."""
    import frontmatter

    wdir = wiki_dir(vault)
    src = wdir / f"{title}.md"
    if not src.exists():
        return {"error": f"không thấy trang: {title}"}
    arch = wdir / "archive"
    arch.mkdir(parents=True, exist_ok=True)
    post = frontmatter.load(src)
    post["status"] = "archived"
    post["updated"] = datetime.date.today().isoformat()
    (arch / f"{title}.md").write_text(frontmatter.dumps(post), encoding="utf-8")
    src.unlink()
    log_event(vault, "archive", title, "→ _Wiki/archive/")
    rebuild_index(vault)
    return {"archived": title, "path": f"archive/{title}.md"}


def lint(vault: str | Path, *, stale_days: int = 120) -> LintReport:
    pages = iter_wiki_pages(vault)
    titles = {p.title for p in pages}
    raw_notes = all_notes_outside_wiki(vault)
    # Link tới nguồn raw (ngoài _Wiki) là HỢP LỆ — chỉ broken nếu không tồn tại ở đâu cả.
    all_titles = titles | {n.title for n in raw_notes}
    # Alias/viết tắt: link [[AI]] tới trang 'Artificial Intelligence' (alias/acronym) là HỢP LỆ
    # — đúng cách Obsidian resolve alias. Tránh false-broken (Todo wiki_save: alias auto-link).
    amap = _alias_map(pages)
    # Provenance audit (D2): URL nào ĐÃ capture (có note inbox với source: == URL đó).
    captured_urls = {str(n.meta.get("source", "")).strip() for n in raw_notes}
    captured_urls.discard("")
    inbound: Counter = Counter()
    rep = LintReport(total_pages=len(pages))
    today = datetime.date.today()
    # Đếm broken-link target theo số trang trỏ tới → khái niệm nhắc nhiều nhưng chưa có trang.
    broken_by: Counter = Counter()

    # Dò "nhắc tên nhưng chưa link": gộp mọi tên trang ≥4 ký tự thành 1 regex alternation
    # → quét mỗi body ĐÚNG MỘT LẦN (O(n) thay cho O(n²) vòng lồng vòng ở quy mô lớn).
    mentionable = {p.title.replace("_", " ").lower(): p.title for p in pages if len(p.title) >= 4}
    xref_re = None
    if mentionable:
        alt = "|".join(re.escape(d) for d in sorted(mentionable, key=len, reverse=True))
        xref_re = re.compile(rf"\b(?:{alt})\b")

    for p in pages:
        if is_sensitive_note(p):
            rep.sensitive_notes.append(p.title)
        link_targets = {t.split("|")[0].strip() for t in p.wikilinks}
        for t in link_targets:
            # Quy về title chuẩn: trùng tên, hoặc khớp alias/acronym/ký-hiệu của 1 trang.
            canon = t if t in titles else (amap.get(_norm_name(t)) or amap.get(_acronym(t)))
            # Self-link ([[Trang này]] trên chính trang) = hỏng UX → broken để fix-links gỡ.
            if (canon or t) == p.title or (canon and canon.casefold() == p.title.casefold()):
                rep.broken_links.append(f"{p.title} → [[{t}]]")
                broken_by[t] += 1
            elif canon in titles and canon != p.title:
                inbound[canon] += 1                  # alias link vẫn tính inbound cho trang đích
            elif t in all_titles:
                pass                                 # link tới nguồn raw — hợp lệ
            elif canon is None:
                rep.broken_links.append(f"{p.title} → [[{t}]]")
                broken_by[t] += 1
        if not p.meta.get("type") or not p.meta.get("updated"):
            rep.missing_frontmatter.append(p.title)
        # Entity/concept nên có aliases (đa ngữ T0) + summary (profile T1 + index) — _SCHEMA §2.4.
        if str(p.meta.get("type")) in ("entity", "concept") and (
            not p.meta.get("aliases") or not str(p.meta.get("summary", "")).strip()
        ):
            rep.missing_meta.append(p.title)
        # Epistemic (per-page confidence): trang concept/entity provenance YẾU (0 nguồn + không
        # trích [[nguồn]] inline) → claim treo, đề xuất củng cố. 0 LLM, ít nhiễu (radar/nav bỏ qua).
        if str(p.meta.get("type")) in ("entity", "concept") and \
                epistemic_status(p.meta, p.body) == "weak":
            rep.weak_support.append(p.title)
        # Chỉ tính khi có CỜ mâu thuẫn thật (callout/marker) trên trang TRI THỨC — trang
        # hướng dẫn/bản đồ giải thích marker thì bỏ qua (tránh false-positive).
        if str(p.meta.get("type")) not in _NAV_TYPES and \
                re.search(r"(?:\[!warning\]|⚠️)\s*Mâu thuẫn", p.body):
            rep.contradictions.append(p.title)
        # D2: nguồn là URL ngoài nhưng KHÔNG có bản capture → provenance không truy được.
        for s in p.meta.get("sources") or []:
            s = str(s).strip()
            if s.startswith(("http://", "https://")) and s not in captured_urls:
                rep.untraceable_sources.append(f"{p.title} → {s}")
        # Compounding-hallucination guard: trang LLM tự viết (type=note) chưa người duyệt.
        # Bỏ topic radar (type=note + draft cố ý, hàng trăm trang) — không phải write-back cá nhân.
        if str(p.meta.get("type")) == "note" and \
                str(p.meta.get("status", "draft")) not in ("review", "evergreen"):
            tags = p.meta.get("tags") or []
            tag_l = [str(t).lower() for t in (tags if isinstance(tags, list) else [tags])]
            is_radar = (
                p.title.startswith(("Radar —", "Radar -", "Bảng tin nổi cộm"))
                or any("radar" in t for t in tag_l)
            )
            if not is_radar:
                rep.unreviewed_writeback.append(p.title)
        upd = str(p.meta.get("updated", ""))
        try:
            d = datetime.date.fromisoformat(upd[:10])
            if (today - d).days > stale_days:
                rep.stale.append(f"{p.title} (updated {upd})")
        except (ValueError, TypeError):
            pass
        rb = str(p.meta.get("review_by", ""))[:10]
        if rb:
            try:
                if datetime.date.fromisoformat(rb) < today:
                    rep.review_overdue.append(f"{p.title} (review_by {rb})")
            except ValueError:
                pass

        # Missing cross-ref: body nhắc tên trang khác (text thường) mà chưa [[link]] tới.
        if xref_re:
            seen: set[str] = set()
            for mobj in xref_re.finditer(p.body.lower()):
                slug = mentionable.get(mobj.group(0))
                if not slug or slug == p.title or slug in link_targets or slug in seen:
                    continue
                seen.add(slug)
                rep.missing_xrefs.append(
                    f"{p.title} nhắc '{slug.replace('_', ' ')}' → nên [[{slug}]]"
                )

    for n in raw_notes:
        if is_sensitive_note(n):
            try:
                rel = n.path.relative_to(Path(vault))
            except ValueError:
                rel = n.path
            rep.sensitive_notes.append(str(rel).replace("\\", "/"))

    rep.orphans = [
        p.title for p in pages
        if inbound[p.title] == 0 and str(p.meta.get("type")) not in _NAV_TYPES
    ]
    rep.missing_pages = [f"{t} ({c} trang trỏ tới)" for t, c in broken_by.most_common() if c >= 2]
    return rep


def _casefold_collisions(stems: list[str]) -> list[str]:
    """Cặp stem trùng nhau khi casefold (khác hoa/thường) → git thấy 2 entry (ping-pong Windows).

    Hàm THUẦN (list vào, list ra) để test được trên fs case-insensitive — nơi KHÔNG tạo nổi 2 file
    'Foo.md'/'foo.md' cùng lúc. Trả ["Foo.md ↔ foo.md", …]; rỗng nếu không đụng nhau.
    """
    seen: dict[str, str] = {}
    hits: list[str] = []
    for s in stems:
        key = s.casefold()
        if key in seen and seen[key] != s:
            hits.append(f"{seen[key]}.md ↔ {s}.md")
        else:
            seen.setdefault(key, s)
    return hits


def lint_gate(vaults: list[str | Path]) -> dict:
    """CỔNG pre-commit DETERMINISTIC (0 LLM/embedding): chỉ lỗi CẤU TRÚC phải CHẶN commit —
    (1) ``[[link]]`` GÃY và (2) case-collision (2 trang khác hoa/thường → git ping-pong Windows).

    Tái dùng ``lint`` cho broken (đã 0-LLM); quét casefold ``_Wiki/*.md`` cho collision. Trả
    ``{"broken": [...], "collisions": [...], "pages": n}`` — rỗng hết = sạch, hook cho commit qua.
    Nhẹ (~sub-giây/vault) nên hợp làm git hook. KHÔNG chặn stale/orphan/weak (chỉ khuyến nghị,
    không phải lỗi cấu trúc). Nhiều vault (personal + radar) → gộp, gắn tiền tố tên vault mỗi mục.
    """
    broken: list[str] = []
    collisions: list[str] = []
    total = 0
    for v in vaults:
        wd = wiki_dir(v)
        if not wd.exists():
            continue
        vname = Path(v).name
        rep = lint(v)
        total += rep.total_pages
        broken.extend(f"{vname}: {e}" for e in rep.broken_links)
        # canonical_title đã CHẶN ở write; đây là lưới an toàn (checkout case-sensitive / sửa tay).
        collisions.extend(
            f"{vname}: {c}" for c in _casefold_collisions([p.stem for p in sorted(wd.glob("*.md"))])
        )
    return {"broken": broken, "collisions": collisions, "pages": total}


def unlink_broken_links(vault: str | Path, *, apply: bool = False) -> dict:
    """Gỡ [[wikilink]] gãy: dangling (không có trang) + self-link → chữ thường (0 LLM).

    Root-cause: ingest/LLM hay tạo [[Khái niệm chưa có]] hoặc bọc [[Tên trang đang viết]].
    Dùng broken-list của ``lint`` (đã loại link nguồn raw + alias hợp lệ). Dry-run mặc định.
    """
    import frontmatter

    rep = lint(vault)
    per_page: dict[str, set[str]] = {}
    for entry in rep.broken_links:                 # "Page → [[target]]"
        page, sep, tgt = entry.partition(" → [[")
        if not sep:
            continue
        per_page.setdefault(page.strip(), set()).add(tgt.rstrip("]").strip())

    # Self-link đôi khi lint bắt bằng title; bổ sung quét trực tiếp để chắc chắn gỡ hết.
    for p in iter_wiki_pages(vault):
        for raw in p.wikilinks:
            t = raw.split("|")[0].strip().split("#", 1)[0].strip()
            if t == p.title or t.casefold() == p.title.casefold():
                per_page.setdefault(p.title, set()).add(t)

    wdir = wiki_dir(vault)
    changed_pages = 0
    unlinked = 0
    for page, targets in per_page.items():
        fp = wdir / f"{page}.md"
        if not fp.exists():
            continue
        post = frontmatter.load(fp)
        body = new = post.content
        for tgt in targets:
            esc = re.escape(tgt)
            new2 = re.sub(rf"\[\[{esc}\|([^\]]+)\]\]", r"\1", new)   # [[t|nhãn]] → nhãn
            new2 = new2.replace(f"[[{tgt}]]", tgt)                    # [[t]] → t
            if new2 != new:
                unlinked += 1
            new = new2
        if new != body:
            changed_pages += 1
            if apply:
                post.content = new
                fp.write_text(frontmatter.dumps(post), encoding="utf-8")

    if apply and changed_pages:
        rebuild_index(vault)
        log_event(vault, "fix-links", f"{changed_pages} trang", f"gỡ {unlinked} link gãy/self")
    return {"pages": changed_pages, "unlinked": unlinked,
            "targets": sorted({t for s in per_page.values() for t in s})}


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


def _link_graph(pages: list[Note]) -> dict[str, set[str]]:
    """title → tập trang được [[link]] tới (bỏ phần |nhãn)."""
    return {p.title: {t.split("|")[0].strip() for t in p.wikilinks} for p in pages}


def weak_ties(
    vault: str | Path, *, threshold: float = 0.55, limit: int = 15
) -> list[tuple[str, str, float]]:
    """Cặp trang GIỐNG nhau (cosine ≥ threshold) nhưng CHƯA [[link]] → gợi ý nối (serendipity).

    Lõi 'Nightly Dreaming': 0 LLM, dùng lại vector cache của search. Trang `moc` bỏ qua (bản đồ
    nối mọi thứ → nhiễu). Embedding lỗi/offline → trả [] (degrade, không sập).
    """
    from . import embeddings

    pages = [p for p in iter_wiki_pages(vault) if str(p.meta.get("type")) not in _NAV_TYPES]
    if len(pages) < 2:
        return []
    try:
        vecs = _page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / no model
        return []
    links = _link_graph(pages)
    out: list[tuple[str, str, float]] = []
    for i in range(len(pages)):
        ti = pages[i].title
        for j in range(i + 1, len(pages)):
            tj = pages[j].title
            if tj in links[ti] or ti in links[tj]:
                continue                          # đã nối rồi
            sim = embeddings.cosine(vecs[i], vecs[j])
            if sim >= threshold:
                out.append((ti, tj, round(sim, 3)))
    out.sort(key=lambda x: x[2], reverse=True)
    return out[:limit]


def forgotten_sources(vault: str | Path, *, limit: int = 30) -> list[str]:
    """Note raw trong 00_Inbox CHƯA từng ingest (frontmatter/ledger) → 'bị bỏ quên'."""
    inbox = (Path(vault) / "00_Inbox").resolve()
    out: list[str] = []
    for n in all_notes_outside_wiki(vault):
        rp = n.path.resolve()
        if inbox in rp.parents and not is_source_ingested(vault, rp):
            out.append(n.title)
    return sorted(out)[:limit]


@dataclass
class DreamReport:
    weak_ties: list[tuple[str, str, float]] = field(default_factory=list)
    forgotten: list[str] = field(default_factory=list)
    low_coverage: list[str] = field(default_factory=list)

    def to_text(self) -> str:
        out = ["🌙 Nightly Dreaming — báo cáo trầm tư (0 LLM)"]
        out.append(f"\nLiên kết yếu (giống nhau nhưng CHƯA nối) — {len(self.weak_ties)}:")
        out.extend(f"    - [[{a}]] ↔ [[{b}]]  (sim {s})" for a, b, s in self.weak_ties)
        out.append(f"\nNguồn bị bỏ quên (raw chưa ingest) — {len(self.forgotten)}:")
        out.extend(f"    - {t}" for t in self.forgotten[:15])
        out.append(f"\nTrang thiếu nguồn (coverage thấp) — {len(self.low_coverage)}:")
        out.extend(f"    - {t}" for t in self.low_coverage[:15])
        return "\n".join(out)


def dream(vault: str | Path, *, threshold: float = 0.55, limit: int = 15) -> DreamReport:
    """Nightly Dreaming: weak-tie + nguồn bị quên + coverage thấp. Agent dùng để tự sinh Insight."""
    pages = [p for p in iter_wiki_pages(vault) if str(p.meta.get("type")) not in _NAV_TYPES]
    rep = DreamReport(
        weak_ties=weak_ties(vault, threshold=threshold, limit=limit),
        forgotten=forgotten_sources(vault),
        low_coverage=[p.title for p in pages if not p.meta.get("source_count")],
    )
    log_event(
        vault, "dream",
        f"{len(rep.weak_ties)} weak-tie · {len(rep.forgotten)} nguồn quên · "
        f"{len(rep.low_coverage)} thiếu nguồn",
    )
    return rep


def generate_insight(vault: str | Path, title_a: str, title_b: str) -> dict:
    """C2 'Insight Generation': từ 1 cặp weak-tie → trang draft 'Insight — A ↔ B'.

    LLM tổng hợp góc nhìn chung nếu cấu hình được; nếu không (vd Antigravity/offline) → STUB
    có cấu trúc để agent/người tự viết tiếp. Luôn `status=draft` → lint bắt để duyệt.
    """
    ta, tb = safe_title(title_a), safe_title(title_b)
    pa, pb = wiki_dir(vault) / f"{ta}.md", wiki_dir(vault) / f"{tb}.md"
    if not (pa.exists() and pb.exists()):
        return {"error": "cần cả 2 trang tồn tại"}
    body = ""
    try:
        from . import llm

        prompt = (
            "Hai trang wiki dưới đây tương đồng (weak-tie) nhưng CHƯA nối. Viết 1 đoạn ngắn "
            "(tiếng Việt) nêu MỐI LIÊN HỆ ẩn / góc nhìn chung đáng ghi lại, link "
            f"[[{ta}]] và [[{tb}]]. KHÔNG bịa ngoài 2 trang.\n\n"
            f"# {ta}\n{load_note(pa).body[:1200]}\n\n# {tb}\n{load_note(pb).body[:1200]}"
        )
        body = llm.complete(prompt, task="cheap").strip()
    except Exception:  # noqa: BLE001 — không có LLM → stub
        body = ""
    if not body:
        body = (
            f"> [!note] Insight nháp — cần tổng hợp\n"
            f"> [[{ta}]] và [[{tb}]] tương đồng (weak-tie) nhưng chưa nối. "
            f"Góc nhìn/mối liên hệ chung là gì?\n\n## Liên quan\n- [[{ta}]]\n- [[{tb}]]"
        )
    res = write_page(
        vault, f"Insight — {ta} ↔ {tb}", body,
        sources=[f"[[{ta}]]", f"[[{tb}]]"], page_type="note", status="draft",
    )
    log_event(vault, "insight", res["title"], f"← weak-tie [[{ta}]]↔[[{tb}]]")
    return res


# ── measure (đo lường hiệu quả, 0 LLM) ────────────────────────────────────────

@dataclass
class WikiMetrics:
    pages: int = 0
    by_type: dict[str, int] = field(default_factory=dict)
    reuse_rate: float = 0.0        # % trang có ≥1 liên kết wiki (vào HOẶC ra) — tái sử dụng
    orphan_rate: float = 0.0       # % trang không có inbound link
    recall_at5: float | None = None    # self-test: query trang bằng nội dung → có trong top-5?
    median_latency_ms: float | None = None
    broken_links: int = 0
    contradictions: int = 0
    # Chi phí nhập liệu ↔ hiệu quả (input cost vs effect)
    raw_notes: int = 0                  # số nguồn raw người đã thả vào 00_Inbox
    sources_total: int = 0             # tổng nguồn được biên dịch vào các trang
    avg_sources_per_page: float = 0.0  # đòn bẩy: mỗi trang gói bao nhiêu nguồn

    def to_text(self) -> str:
        def pct(x): return f"{x * 100:.1f}%"
        r5 = pct(self.recall_at5) if self.recall_at5 is not None else "N/A"
        lat = f"{self.median_latency_ms:.0f} ms" if self.median_latency_ms is not None else "N/A"
        types = " · ".join(f"{k}={v}" for k, v in sorted(self.by_type.items()))
        return (
            f"Đo lường wiki: {self.pages} trang ({types})\n"
            f"  Tỷ lệ tái sử dụng (có link)   : {pct(self.reuse_rate)}   (target > 70%)\n"
            f"  Tỷ lệ orphan (cô lập)         : {pct(self.orphan_rate)}\n"
            f"  Retrieval recall@5 (self-test): {r5}   (target > 80%)\n"
            f"  Search latency (median)       : {lat}\n"
            f"  Broken links / mâu thuẫn      : {self.broken_links} / {self.contradictions}"
        )


def measure(vault: str | Path) -> WikiMetrics:
    """Đo sức khoẻ + hiệu quả retrieval của wiki. 0 LLM, deterministic, tái lập được."""
    pages = iter_wiki_pages(vault)
    m = WikiMetrics(pages=len(pages))
    if not pages:
        return m
    for p in pages:
        m.by_type[str(p.meta.get("type", "concept"))] = m.by_type.get(
            str(p.meta.get("type", "concept")), 0) + 1

    titles = {p.title for p in pages}
    # Tái sử dụng = trang có ≥1 link ra/vào với trang wiki khác.
    out_links = {p.title: {t.split("|")[0].strip() for t in p.wikilinks} & titles for p in pages}
    has_in = {t for links in out_links.values() for t in links}
    connected = sum(1 for p in pages if out_links[p.title] - {p.title} or p.title in has_in)
    m.reuse_rate = connected / len(pages)

    rep = lint(vault)
    m.orphan_rate = len(rep.orphans) / len(pages)
    m.broken_links = len(rep.broken_links)
    m.contradictions = len(rep.contradictions)

    # Chi phí nhập liệu: số nguồn raw người thả vào ↔ đòn bẩy biên dịch (nguồn/trang).
    m.raw_notes = len(all_notes_outside_wiki(vault))
    m.sources_total = sum(len(p.meta.get("sources") or []) for p in pages)
    m.avg_sources_per_page = m.sources_total / len(pages)

    # Self-test retrieval: query mỗi trang bằng ~10 từ trong body → trang đó có trong top-5?
    import time as _t

    hits, lat = 0, []
    tested = 0
    for p in pages:
        words = " ".join(p.body.split()[1:12])
        if len(words) < 15:
            continue
        tested += 1
        t0 = _t.perf_counter()
        top = [h.title for h in search(vault, words, k=5)]
        lat.append((_t.perf_counter() - t0) * 1000)
        if p.title in top:
            hits += 1
    if tested:
        m.recall_at5 = hits / tested
        m.median_latency_ms = sorted(lat)[len(lat) // 2]
    return m


def measure_report(vault: str | Path) -> str:
    """Sinh báo cáo markdown docs/measurement-report.md (đề bài: 効果測定レポート)."""
    m = measure(vault)
    today = datetime.date.today().isoformat()

    def pct(x): return f"{x * 100:.1f}%" if x is not None else "N/A"

    r5 = pct(m.recall_at5)
    lat = f"{m.median_latency_ms:.0f} ms" if m.median_latency_ms is not None else "N/A"
    ok_reuse = "✅" if m.reuse_rate > 0.7 else "⚠️"
    ok_recall = "✅" if (m.recall_at5 or 0) > 0.8 else "⚠️"
    ok_lat = "✅" if (m.median_latency_ms or 9999) < 1000 else "⚠️"
    ok_broken = "✅" if m.broken_links == 0 else "⚠️"
    sizes = " · ".join(f"{k}: {v}" for k, v in sorted(m.by_type.items()))
    pages_per_raw = (m.pages / m.raw_notes) if m.raw_notes else 0
    return f"""# Báo cáo đo lường hiệu quả — LLM-Wiki

> Sinh tự động: `sb wiki measure --report` · {today} · **0 LLM** (deterministic, tái lập được).

## Quy mô
- **{m.pages} trang wiki** ({sizes})

## Chỉ số (đề bài: 知識の再利用率 + 回想検索の精度・スピード)
| Chỉ số | Giá trị | Target | |
|---|---|---|---|
| Tỷ lệ tái sử dụng kiến thức (trang có link) | {pct(m.reuse_rate)} | > 70% | {ok_reuse} |
| Retrieval recall@5 (self-test) | {r5} | > 80% | {ok_recall} |
| Search latency (median) | {lat} | < 1000 ms | {ok_lat} |
| Tỷ lệ orphan (cô lập) | {pct(m.orphan_rate)} | thấp | — |
| Broken links / mâu thuẫn | {m.broken_links} / {m.contradictions} | 0 | {ok_broken} |

## Chi phí nhập liệu ↔ Hiệu quả (入力コストと効果のバランス)
| Chỉ số | Giá trị | Ý nghĩa |
|---|---|---|
| Nguồn raw đã thả (00_Inbox) | {m.raw_notes} | công sức NHẬP của người (trả 1 lần) |
| Trang wiki hiệu lực | {m.pages} | đơn vị tri thức tái dùng được |
| Trang / nguồn raw | {pages_per_raw:.1f}× | >1 = tổng hợp + liên kết SINH THÊM trang |
| Nguồn trích dẫn / trang | {m.avg_sources_per_page:.1f} | mật độ truy nguồn (MOC ít nguồn là bt) |
| Tái sử dụng (trang có link) | {pct(m.reuse_rate)} | hiệu quả: % trang không cô lập |

> **Cân bằng:** người thả **{m.raw_notes} nguồn** (chi phí nhập, trả 1 lần) → nhận **{m.pages}
> trang** liên kết chặt (**{pct(m.reuse_rate)}** tái dùng). Tỷ lệ {pages_per_raw:.1f}× cho thấy
> biên dịch không chỉ nén mà còn TỔNG HỢP thêm (trang concept/MOC nối các nguồn rời). So sánh cỗ
> máy A1 (tra-cứu-lại) vs A2 (biên-dịch) trên chi phí máy + quy mô: `docs/eval/report.md`
> (`sb eval qa --full`).

## Cách đo
- **Tái sử dụng**: % trang có ≥1 `[[wikilink]]` nối tới/từ trang wiki khác (không cô lập).
- **Recall@5**: với mỗi trang, query bằng ~10 từ trong nội dung → trang đó có nằm trong top-5
  hybrid search (BM25+cosine) không. Đo trên chính wiki, không cần nhãn ngoài.
- **Latency**: trung vị thời gian 1 query (đã có embedding cache).

> ⚠️ **Recall@5 là self-test trên nội dung-trang-sạch → con số LẠC QUAN.** Nó query trang bằng
> chính chữ của trang nên gần như luôn cao. Trên dữ liệu thật lộn xộn (ghi chú họp, transcript
> đầy từ đệm, code) recall thực sẽ thấp hơn (~70–80%). Hai van để vá: ingest mặc định WiCER
> (2-phase extract→compile + probe→pin→recompile; `--no-verify`/`--one-shot` để tắt), và
> `wiki lint` tìm lỗ hổng. Embedder mặc định EmbeddingGemma-300M đã đa ngữ
> (Việt/Nhật/Anh) — không cần đổi; nếu cần nhanh hơn ~20% đổi `SB_EMBEDDING_MODEL` sang mpnet.

## Chi phí token
Đo lường + search + lint = **0 token**. Chỉ `ingest` gọi LLM; ledger bỏ qua nguồn chưa đổi.

> Kiểm chứng "thông tin dư thừa làm kém đi": xem `docs/noise-verification.md`.
"""


# ── write / ingest / save ─────────────────────────────────────────────────────

_ILLEGAL_FS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_WIN_RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])$", re.IGNORECASE)


def safe_title(title: str) -> str:
    """Title trang wiki ĐỒNG THỜI là filename VÀ đích `[[wikilink]]` → phải hợp lệ mọi OS.

    Thay ký tự cấm Windows (`< > : " / \\ | ? *`) bằng '-', gộp khoảng trắng, bỏ đuôi
    './space'. Giữ Unicode (tiếng Việt) — NTFS + Obsidian chấp nhận. Idempotent.

    LLM đôi khi BỌC tên trang trong `[[...]]` (sai format `=== PAGE: X ===`) → nếu không bóc,
    file sẽ tên `[[X]].md` và mọi link tới nó thành `[[[[X]]]]` (treo). Bóc lặp phòng bọc kép,
    và lấy phần slug nếu là dạng `[[slug|nhãn]]`. Cũng bỏ đuôi ``.md`` (LLM hay đặt tên
    ``index.md``/``log.md`` → file ``index.md.md``).
    """
    t = (title or "").strip()
    was_wikilink = False
    while t.startswith("[[") and t.endswith("]]"):
        t = t[2:-2].strip()
        was_wikilink = True
    if was_wikilink:
        t = t.split("|", 1)[0].strip()            # CHỈ [[slug|nhãn]] → giữ slug
    while t.lower().endswith(".md"):
        t = t[:-3].rstrip()
    t = re.sub(r"\s+", " ", _ILLEGAL_FS.sub("-", t)).strip().rstrip(". ")
    if _WIN_RESERVED.match(t):
        t = f"_{t}"
    return t or "untitled"


def _normalize_wikilinks(body: str) -> str:
    """Gộp ngoặc vuông kép LỒNG do LLM tự bọc thừa: `[[[[X]]]]` → `[[X]]`. Idempotent."""
    prev = None
    while prev != body:
        prev = body
        body = body.replace("[[[[", "[[").replace("]]]]", "]]")
        body = body.replace("[[[", "[[").replace("]]]", "]]")
    return body


# [[target]] / [[target|label]] / [[target#heading|label]] — group1=target(+#?), group2=label?
_SANITIZE_LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")


@dataclass(frozen=True)
class LinkSanitizeCtx:
    """Vũ trụ đích [[link]] hợp lệ khi ghi trang (wiki + raw + batch peers)."""

    allowed: set[str]
    alias_map: dict[str, str]  # _norm_name / acronym → title


def build_link_sanitize_ctx(
    vault: str | Path, *, extra_titles: Iterable[str] = (),
) -> LinkSanitizeCtx:
    """allowed = trang wiki + note raw + tiêu đề batch (peer cùng lần ingest)."""
    pages = list(iter_wiki_pages(vault))
    allowed = {p.title for p in pages} | {n.title for n in all_notes_outside_wiki(vault)}
    for t in extra_titles:
        if t := safe_title(str(t)):
            allowed.add(t)
    return LinkSanitizeCtx(allowed=allowed, alias_map=_alias_map(pages))


def sanitize_wikilinks(
    body: str,
    *,
    page_title: str,
    allowed: set[str],
    alias_map: dict[str, str] | None = None,
) -> str:
    """Gỡ self-link + dangling → chữ thường (0 LLM). Giữ link resolve được tới trang/raw khác.

    Root-cause: LLM hay (1) bọc tên trang đang viết thành ``[[Trang này]]``, (2) ``[[Local SSDs]]``
    cho cụm từ chung chưa có trang. Web/Obsidian rồi bấm vào trang ma / tự vòng. Idempotent.
    """
    amap = alias_map or {}
    page_cf = (page_title or "").casefold()
    allowed_cf = {a.casefold(): a for a in allowed}

    def _resolve(raw: str) -> str | None:
        t = raw.split("#", 1)[0].strip()
        if not t:
            return None
        if t in allowed:
            return t
        if (hit := allowed_cf.get(t.casefold())):
            return hit
        if (n := _norm_name(t)) and (canon := amap.get(n)) and canon in allowed:
            return canon
        if (ac := _acronym(t)) and (canon := amap.get(ac)) and canon in allowed:
            return canon
        return None

    def _repl(m: re.Match[str]) -> str:
        target, label = m.group(1).strip(), m.group(2)
        display = (label if label is not None else target).strip()
        canon = _resolve(target)
        if canon is None or canon.casefold() == page_cf:
            return display
        return m.group(0)

    return _SANITIZE_LINK_RE.sub(_repl, _normalize_wikilinks(body))


def _strip_leading_frontmatter(text: str) -> str:
    """LLM đôi khi trả kèm khối '---...---' dù bị cấm → bỏ, tránh write_page tạo frontmatter kép."""
    m = re.match(r"^---\s*\n.*?\n---\s*\n?", text, re.DOTALL)
    return text[m.end():].lstrip() if m else text


_HDR2 = re.compile(r"^##\s+", re.MULTILINE)


def strip_ingest_artifacts(body: str) -> str:
    """Gỡ artifact pipeline cũ: ``## Facts`` dump tiếng Anh, wrapper ``## Narrative``.

    Dùng sau compile LLM và khi dọn vault hàng loạt (0 LLM).
    """
    if not body or "## Facts" not in body and "## Narrative" not in body:
        return body
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^##\s+Facts\s*$", line, re.I):
            i += 1
            while i < len(lines) and not _HDR2.match(lines[i]):
                i += 1
            continue
        if re.match(r"^##\s+Narrative\s*$", line, re.I):
            i += 1
            continue
        out.append(line)
        i += 1
    text = "\n".join(out)
    # Bỏ khối ## Cập nhật [date] rỗng (chỉ còn heading trước Facts đã gỡ)
    text = re.sub(
        r"(?:^## Cập nhật \[[^\]]+\]\s*\n)+(?=\s*$|\Z)",
        "",
        text,
        flags=re.MULTILINE,
    )
    return text.strip()


def clean_wiki_artifacts(vault: str | Path) -> dict:
    """Dọn ``## Facts`` / ``## Narrative`` trên mọi trang wiki (0 LLM)."""
    cleaned, skipped = 0, 0
    for note in iter_wiki_pages(vault):
        new_body = strip_ingest_artifacts(sanitize_latex_math(note.body))
        if new_body == note.body:
            skipped += 1
            continue
        note.body = new_body
        save_note(note)
        cleaned += 1
    if cleaned:
        rebuild_index(vault)
        log_event(vault, "clean", "artifacts", f"{cleaned} trang dọn, {skipped} giữ nguyên")
    return {"cleaned": cleaned, "skipped": skipped}


def pages_with_facts_dump(vault: str | Path) -> list[str]:
    """Liệt kê trang còn ``## Facts`` (cần recompile hoặc clean)."""
    return [
        n.title for n in iter_wiki_pages(vault)
        if re.search(r"^##\s+Facts\s*$", n.body, re.I | re.MULTILINE)
    ]


def canonical_title(vault: str | Path, title: str) -> str:
    """NGĂN case-collision tại nguồn: nếu đã có trang `_Wiki` cùng tên KHÁC hoa/thường, trả về
    case CANONICAL (bản cũ) thay vì tạo tên lệch.

    Vì sao: Windows case-insensitive → 'X' và 'x' là CÙNG file vật lý, nhưng git (case-sensitive)
    thấy 2 entry → dirty ping-pong (đã dính bug thật ở radar-vault: 'Sức khỏe' ↔ 'sức khỏe').
    LLM tạo trang lệch case giữa các lần → guard này khiến lần sau tái dùng đúng bản đầu.
    """
    wd = wiki_dir(vault)
    if not wd.exists():
        return title
    low = title.casefold()
    for p in wd.glob("*.md"):
        if p.stem.casefold() == low:
            return p.stem                    # đã có bản cùng tên → dùng case cũ (canonical)
    return title


def sanitize_latex_math(body: str) -> str:
    """Sửa lỗi LaTeX phổ biến do LLM (Obsidian/MathJax không render được)."""
    if not body or ("$" not in body and "\\[" not in body):
        return body

    def _fix(seg: str) -> str:
        seg = re.sub(r"\\mathrm\{JVP\}\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"JVP\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"\\mathrm\{JVP\}_\{sg\}", r"\\mathrm{JVP}_{sg}", seg)
        seg = re.sub(r"([uv])\\theta\b", r"\1_\\theta", seg)
        seg = re.sub(r"([uv])_\\_theta", r"\1_\\theta", seg)
        return seg

    parts = re.split(r"(\$\$[\s\S]*?\$\$|\$[^$\n]+\$|\\\[[\s\S]*?\\\])", body)
    return "".join(_fix(p) if i % 2 else p for i, p in enumerate(parts))


def write_page(
    vault: str | Path,
    title: str,
    body: str,
    *,
    sources: list[str] | None = None,
    page_type: str = "concept",
    tags: list[str] | None = None,
    status: str = "draft",
    aliases: list[str] | None = None,
    link_ctx: LinkSanitizeCtx | None = None,
) -> dict:
    """Ghi/cập nhật 1 trang wiki + rebuild index. Dùng chung cho ingest & save_page.

    KHÔNG gọi LLM. Trả {page, action}. ``aliases`` (chuẩn Obsidian) → khớp link viết tắt/đồng nghĩa.
    Mọi body qua ``sanitize_wikilinks``: gỡ self-link + dangling (chỉ giữ link trang/raw thật).
    ``link_ctx``: truyền từ batch ingest để peer cùng lần vẫn link được trước khi ghi xong.
    """
    title = canonical_title(vault, safe_title(title))   # ngăn case-collision (tái dùng bản cũ)
    page_file = wiki_dir(vault) / f"{title}.md"
    action = "updated" if page_file.exists() else "created"
    ctx = link_ctx or build_link_sanitize_ctx(vault, extra_titles=[title])
    body = strip_ingest_artifacts(sanitize_latex_math(body))
    body = sanitize_wikilinks(
        body, page_title=title, allowed=ctx.allowed | {title}, alias_map=ctx.alias_map,
    )
    meta = {
        "type": page_type,
        "tags": tags or [f"type/{page_type}"],
        "sources": sources or [],
        "updated": datetime.date.today().isoformat(),
        "status": status,
        "source_count": len(sources or []),
    }
    if aliases:
        meta["aliases"] = list(dict.fromkeys(aliases))
    note = Note(
        path=page_file,
        meta=meta,
        body=body if body.lstrip().startswith("#") else f"# {title}\n\n{body}",
    )
    save_note(note)
    rebuild_index(vault)
    return {"page": str(page_file), "action": action, "title": title}


def _ingest_ledger(vault: str | Path) -> Path:
    return meta_dir(vault) / ".ingest_ledger.json"


def _src_hash(src: Note) -> str:
    import hashlib

    return hashlib.sha1(src.body.encode("utf-8")).hexdigest()


def _ledger_key(vault: str | Path, path: str | Path) -> str:
    """Key ổn định cho ledger: path tương đối vault, luôn '/' (không phụ thuộc CWD / OS).

    Trước đây `str(src.path)` lúc relative lúc absolute → web (cwd=web/) resolve sai → note
    ĐÃ nạp hiện 'chưa nạp'. Chuẩn hoá: bỏ tiền tố tên thư mục vault nếu key kiểu repo-relative
    (`vault/00_Inbox/...` → `00_Inbox/...`), tuyệt đối → relative_to(vault).
    """
    vault_r = Path(vault).resolve()
    raw = str(path).replace("\\", "/")
    p = Path(raw)
    if p.is_absolute():
        try:
            return p.resolve().relative_to(vault_r).as_posix()
        except ValueError:
            return p.as_posix()
    # Relative: có thể là `00_Inbox/x.md` (đúng) hoặc `vault/00_Inbox/x.md` (repo-relative cũ).
    parts = list(Path(raw).parts)
    while parts and parts[0] == vault_r.name:
        parts = parts[1:]
    return Path(*parts).as_posix() if parts else Path(".").as_posix()


def _load_ledger(vault: str | Path, *, rewrite: bool = True) -> dict[str, str]:
    """Đọc ledger + gộp key cũ (abs/rel/backslash) về dạng vault-relative posix."""
    import json

    ledger_file = _ingest_ledger(vault)
    raw: dict[str, str] = {}
    if ledger_file.exists():
        try:
            raw = json.loads(ledger_file.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            raw = {}
    out: dict[str, str] = {}
    for k, h in raw.items():
        if not isinstance(k, str) or not isinstance(h, str):
            continue
        out[_ledger_key(vault, k)] = h
    # Tự migrate file nếu key cũ lệch → lần sau mọi process (kể cả cwd khác) đọc đúng.
    if rewrite and out and set(out) != set(raw):
        _save_ledger(vault, out)
    return out


def _save_ledger(vault: str | Path, ledger: dict[str, str]) -> None:
    import json

    ledger_file = _ingest_ledger(vault)
    try:
        ledger_file.parent.mkdir(parents=True, exist_ok=True)
        ledger_file.write_text(json.dumps(ledger, ensure_ascii=False, indent=0), encoding="utf-8")
    except OSError:
        pass


def _resolve_in_vault(vault: str | Path, path: str | Path) -> Path:
    """Resolve path note trong vault — chịu abs, vault-relative, hoặc cwd-relative `vault/...`.

    Tránh ghép đôi: `vault` + `vault/00_Inbox/x.md` → `vault/vault/00_Inbox/...` (ảo) khiến
    is_source_ingested luôn False dù ledger/frontmatter đúng.
    """
    vault_r = Path(vault).resolve()
    p = Path(path)
    if p.is_absolute():
        return p.resolve()
    # 1) Đã là path trong vault (00_Inbox/x.md).
    cand = vault_r / p
    if cand.exists():
        return cand.resolve()
    # 2) Bỏ tiền tố tên thư mục vault (repo-relative / glob từ Path('vault/00_Inbox')).
    parts = list(p.parts)
    while parts and parts[0] == vault_r.name:
        parts = parts[1:]
    if parts:
        cand2 = vault_r / Path(*parts)
        if cand2.exists():
            return cand2.resolve()
    # 3) Resolve theo CWD (hiếm).
    try:
        resolved = p.resolve()
        if resolved.exists():
            return resolved
    except OSError:
        pass
    return cand  # caller xử lý NotFound


def is_source_ingested(
    vault: str | Path, path: str | Path, *, content_hash: str | None = None,
) -> bool:
    """Đã nạp? Frontmatter `wiki_status: ingested` (nguồn sự thật, đồng bộ MCP/web) HOẶC ledger.

    Nếu truyền `content_hash`: chỉ coi đã nạp khi hash khớp (nguồn đổi → phải nạp lại).
    Không truyền hash (UI list): frontmatter/ledger có mặt là đủ.
    """
    p = _resolve_in_vault(vault, path)
    # 1) Frontmatter trên note — nhìn thấy trong Obsidian/MCP, không phụ thuộc CWD.
    try:
        note = load_note(p)
        if str(note.meta.get("wiki_status", "")).lower() == "ingested":
            if content_hash is None:
                return True
            if note.meta.get("ingested_hash") == content_hash:
                return True
    except (OSError, ValueError):
        pass
    # 2) Ledger (idempotent skip + tương thích bản cũ).
    key = _ledger_key(vault, p)
    h = _load_ledger(vault).get(key)
    if h is None:
        return False
    return content_hash is None or h == content_hash


def mark_source_ingested(
    vault: str | Path, path: str | Path, content_hash: str | None = None,
) -> dict:
    """Đóng dấu nguồn ĐÃ nạp: frontmatter trên note + ledger (canonical key).

    Chỉ ghi 3 field meta (`wiki_status` / `ingested_at` / `ingested_hash`) — KHÔNG đụng body.
    Dùng chung CLI / web / MCP → mọi mặt đồng bộ.
    """
    import datetime as _dt

    p = _resolve_in_vault(vault, path)
    if content_hash is None:
        try:
            content_hash = _src_hash(load_note(p))
        except (OSError, ValueError):
            content_hash = ""
    # Frontmatter stamp (nguồn sự thật cho UI/MCP).
    stamped = False
    try:
        note = load_note(p)
        note.meta["wiki_status"] = "ingested"
        note.meta["ingested_at"] = _dt.date.today().isoformat()
        if content_hash:
            note.meta["ingested_hash"] = content_hash
        save_note(note)
        stamped = True
    except (OSError, ValueError):
        stamped = False
    # Ledger (skip khi hash chưa đổi).
    key = _ledger_key(vault, p)
    ledger = _load_ledger(vault)
    ledger[key] = content_hash or ledger.get(key, "")
    _save_ledger(vault, ledger)
    return {"path": key, "stamped": stamped, "hash": content_hash}


def _resolve_source_cite(vault: str | Path, cite: str) -> Path | None:
    """Resolve 1 mục `sources=` → file raw nếu có: `[[slug|nhãn]]` / slug / `00_Inbox/x.md`."""
    m = re.search(r"\[\[([^\]|#]+)", str(cite))
    slug = (m.group(1) if m else str(cite)).strip()
    if not slug:
        return None
    vault_r = Path(vault).resolve()
    inbox = vault_r / "00_Inbox"
    cand = inbox / f"{Path(slug).name}.md"
    if not cand.exists():
        alt = vault_r / slug
        if alt.suffix != ".md":
            alt = alt.with_suffix(".md") if alt.suffix == "" else alt
        cand = alt if alt.exists() else inbox / f"{slug}.md"
    return cand if cand.exists() else None


def load_raw_sources(vault: str | Path, sources: list | None) -> list[Note]:
    """Đọc note raw từ frontmatter `sources=` (bỏ trùng path). Dùng cho consolidate/WiCER."""
    out: list[Note] = []
    seen: set[str] = set()
    for s in sources or []:
        p = _resolve_source_cite(vault, str(s))
        if p is None:
            continue
        key = str(p.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            out.append(load_note(p))
        except (OSError, ValueError):
            continue
    return out


def _bundle_raw_notes(raws: list[Note], *, budget: int | None = None) -> Note | None:
    """Gộp nhiều raw thành 1 Note giả lập. ``budget=None`` → giữ nguyên toàn bộ."""
    if not raws:
        return None
    if budget is None:
        parts = [f"# {n.title}\n{n.body}" for n in raws]
        body = "\n\n---\n\n".join(parts)
    else:
        per = max(800, budget // len(raws))
        parts = [f"# {n.title}\n{n.body[:per]}" for n in raws]
        body = "\n\n---\n\n".join(parts)[:budget]
    return Note(path=raws[0].path, meta={"title": "raw-bundle"}, body=body)


def mark_sources_from_cites(vault: str | Path, sources: list[str] | None) -> list[str]:
    """Từ `sources=` của wiki_save/update → đóng dấu raw Inbox khớp slug (luồng MCP Antigravity)."""
    if not sources:
        return []
    marked: list[str] = []
    for s in sources:
        cand = _resolve_source_cite(vault, str(s))
        if cand is not None and "00_Inbox" in cand.parts:
            mark_source_ingested(vault, cand)
            marked.append(_ledger_key(vault, cand))
    return marked


# ── WiCER + phân rã đa-trang: 1 nguồn → NHIỀU trang wiki liên kết (đúng LLM-Wiki) ──
# Karpathy: "a single source might touch 10-15 wiki pages". Huerta "WiCER" (arXiv
# 2605.07068): blind compile mất 53–60% fact; probe→pin→recompile phục hồi ~80%.

_PAGE_RE = re.compile(r"^===\s*PAGE:\s*(.+?)\s*===\s*$", re.MULTILINE)


def _compile_prompt(
    src: Note, existing_titles: list[str], pinned: list[str],
    constraints: list[str] | None = None,
) -> str:
    """Phân rã 1 nguồn → nhiều trang wiki liên kết chéo; link grounded tới trang đã có.

    `constraints`: luật từ Error Book (lỗi lặp trước) → nhét vào prompt để LLM tránh lặp
    (constraint injection, evolvability — LLM-Wiki SOTA arXiv 2605.25480).
    """
    avail = ", ".join(f"[[{t}]]" for t in sorted(existing_titles)) or "(chưa có trang nào)"
    pin_block = ""
    if pinned:
        pin_block = (
            "\n# BẮT BUỘC giữ các fact sau (nguồn có, đừng bỏ sót):\n"
            + "\n".join(f"- {f}" for f in pinned) + "\n"
        )
    con_block = ""
    if constraints:
        con_block = (
            "\n# LUẬT TRÁNH LỖI (rút từ lỗi đã gặp — TUÂN THỦ nghiêm):\n"
            + "\n".join(f"- {c}" for c in constraints) + "\n"
        )
    return (
        "Bạn là người bảo trì wiki theo pattern LLM-Wiki (Karpathy). Đọc NGUỒN và PHÂN RÃ "
        "thành 1 HOẶC NHIỀU trang wiki liên kết chéo:\n"
        "- 1 trang concept CHÍNH (chủ đề bao quát của nguồn).\n"
        "- Trang RIÊNG cho mỗi entity/khái niệm con đáng có trang riêng "
        "(người/sản phẩm/kỹ thuật/thuật ngữ).\n"
        "- Diễn giải tiếng Việt, giữ thuật ngữ tiếng Anh; TÍCH HỢP không chép; gắn cờ "
        "'> ⚠️ Mâu thuẫn:' nếu trái claim cũ.\n"
        "- GIỮ NGUYÊN VĂN thông tin ĐỊNH LƯỢNG: công thức (LaTeX $...$, $$...$$, \\[...\\]), "
        "số liệu benchmark, bảng — chép ĐÚNG số/ký hiệu, KHÔNG lược công thức.\n"
        "- CẤM header `## Facts`, `## Narrative` — tích hợp fact vào prose tiếng Việt.\n"
        "- Nối các trang bằng [[Tên trang]] CHỈ khi đích có trong danh sách ĐÃ CÓ bên dưới "
        "HOẶC là trang bạn tạo cùng lần (các khối === PAGE ===). "
        "KHÔNG bọc tên trang đang viết thành [[link]] (self-link). "
        "KHÔNG [[link]] cụm từ chung / phần cứng / hành động (vd 'local SSDs', 'logging') "
        "nếu chưa có trang — viết chữ thường.\n"
        f"\n# Trang ĐÃ CÓ (chỉ dùng đúng tên này khi link trang cũ):\n{avail}\n"
        f"{pin_block}{con_block}"
        f"\n# NGUỒN: {src.title}\n{_clip(src.body)}\n\n"
        "TRẢ VỀ đúng format, mỗi trang một khối (KHÔNG frontmatter, KHÔNG thêm gì ngoài khối):\n"
        "=== PAGE: <Tên trang> ===\n<body markdown có [[link]]>\n"
    )


def _parse_pages(raw: str, fallback_title: str) -> list[tuple[str, str]]:
    """Tách output → [(title, body)]. Không theo format → coi cả output là 1 trang (fallback)."""
    raw = _strip_leading_frontmatter(raw.strip())
    parts = _PAGE_RE.split(raw)
    pages: list[tuple[str, str]] = []
    for i in range(1, len(parts), 2):
        title = safe_title(parts[i].strip())
        raw_body = _strip_leading_frontmatter(parts[i + 1].strip())
        body = strip_ingest_artifacts(
            sanitize_latex_math(_normalize_wikilinks(raw_body))
        )
        if title and body:
            pages.append((title, body))
    if not pages and raw:
        pages = [(safe_title(fallback_title), _normalize_wikilinks(raw))]
    return pages


def _synthesize(
    src: Note, existing_titles: list[str], pinned: list[str], fallback: str,
    constraints: list[str] | None = None,
) -> list[tuple[str, str]]:
    from . import llm

    return _parse_pages(
        llm.complete(
            _compile_prompt(src, existing_titles, pinned, constraints), task="compile"
        ),
        fallback,
    )


def _synthesize_from_facts(
    facts: list[dict], existing_titles: list[str], pinned: list[str], fallback: str,
    constraints: list[str] | None = None,
) -> list[tuple[str, str]]:
    """Phase 2: compile wiki từ fact list (context gọn, không nhét raw 48k)."""
    from . import facts as facts_mod
    from . import llm

    if not facts:
        return []
    return _parse_pages(
        llm.complete(
            facts_mod.compile_prompt_from_facts(
                facts, existing_titles, pinned, constraints
            ),
            task="compile",
        ),
        fallback,
    )


def _facts_as_src_note(facts: list[dict], title: str = "extracted-facts") -> Note:
    from . import facts as facts_mod

    return Note(
        path=Path(f"{title}.md"),
        meta={},
        body=facts_mod.facts_to_note_body(facts),
    )


def _probe_question(src: Note) -> str:
    from . import llm

    p = (
        "Sinh 1 câu hỏi kiểm tra (probe) NGẮN, nhắm vào MỘT fact quan trọng/cụ thể trong nguồn "
        "(số liệu, tên, quan hệ, kết luận). Trả về DUY NHẤT câu hỏi.\n\n"
        f"# Nguồn: {src.title}\n{_clip(src.body)}"
    )
    out = llm.complete(p, task="cheap").strip()
    lines = out.splitlines()
    return (lines[0] if lines else "Nội dung chính của trang là gì?")[:200]


def _judge_answerable(page_body: str, question: str, *, on_parse_fail: int = 5) -> int:
    """Chấm 1–5 mức ĐỦ-thông-tin. `on_parse_fail`: điểm khi LLM trả rác (không có chữ số).
    Mặc định 5 hợp WiCER (khỏi lặp re-synth vô ích); multihop truyền 1 để KHÔNG dừng traverse
    sớm khi câu trả lời LLM bị hỏng (patience/budget vẫn chặn lặp vô hạn)."""
    from . import llm

    p = (
        "Chấm điểm 1–5: trang wiki dưới đây có ĐỦ thông tin để trả lời câu hỏi không "
        "(1=hoàn toàn không, 5=đầy đủ)? Trả về DUY NHẤT một chữ số.\n\n"
        f"# Câu hỏi\n{question}\n\n# Trang wiki\n{_clip(page_body)}\n"
    )
    m = re.search(r"[1-5]", llm.complete(p, task="cheap"))
    return int(m.group()) if m else on_parse_fail


def _diagnose_lost(src: Note, page_body: str, question: str) -> list[str]:
    from . import llm

    p = (
        "Trang wiki thiếu thông tin để trả lời câu hỏi. Fact nào bị thiếu (có trong nguồn nhưng "
        "vắng ở trang)? Liệt kê tối đa 3 fact, mỗi fact 1 dòng bắt đầu '- '.\n\n"
        f"# Câu hỏi\n{question}\n\n# Nguồn\n{_clip(src.body)}\n\n"
        f"# Trang wiki\n{_clip(page_body)}"
    )
    out = llm.complete(p, task="cheap")
    return [ln.strip()[1:].strip() for ln in out.splitlines() if ln.strip().startswith("-")][:3]


def _synthesize_verified(
    src: Note, existing_titles: list[str], fallback: str, max_iter: int = 2,
    constraints: list[str] | None = None,
    seed_pins: list[str] | None = None,
    facts: list[dict] | None = None,
) -> tuple[list[tuple[str, str]], dict]:
    """WiCER: probe→chấm→pin→recompile. Có ``facts`` → Phase-2 compile từ fact list."""
    pinned: list[str] = []
    for f in seed_pins or []:
        f = str(f).strip()
        if f and f not in pinned:
            pinned.append(f)
    if facts:
        pages = _synthesize_from_facts(
            facts, existing_titles, pinned, fallback, constraints
        )
        probe_src = _facts_as_src_note(facts, src.title)
    else:
        pages = _synthesize(src, existing_titles, pinned, fallback, constraints)
        probe_src = src
    probe = _probe_question(probe_src)
    iters, scores = 0, []
    for _ in range(max_iter):
        combined = "\n\n".join(b for _, b in pages)
        score = _judge_answerable(combined, probe)
        scores.append(score)
        if score >= 3:
            break
        lost = _diagnose_lost(probe_src, combined, probe)
        if not lost:
            break
        pinned.extend(f for f in lost if f not in pinned)
        if facts:
            pages = _synthesize_from_facts(
                facts, existing_titles, pinned, fallback, constraints
            )
        else:
            pages = _synthesize(src, existing_titles, pinned, fallback, constraints)
        iters += 1
    return pages, {
        "probe": probe, "iters": iters, "pinned": pinned, "scores": scores,
        "two_phase": bool(facts), "n_facts": len(facts or []),
    }


def _write_pages_evolving(
    vault: str | Path, pages: list[tuple[str, str]], src_link: str, *,
    replace: bool = False,
) -> list[dict]:
    """Ghi nhiều trang theo ngữ nghĩa Mem0 + tự nối A-MEM.

    - Trang CHƯA có → ADD (write_page).
    - ``replace=True`` (re-ingest/recompile): GHI ĐÈ thân trang, giữ sources đã có.
    - Trang đã có & nguồn này ĐÃ đóng góp (src_link trong sources) → ghi đè lại trang của chính
      nguồn (re-ingest nguồn đã sửa, không nhân đôi).
    - Trang đã có nhưng từ nguồn KHÁC → MERGE (tích luỹ, không mất fact cũ).
    Sau khi ghi xong tất cả → evolve_neighbors mỗi trang (graph tự dày lên).
    """
    written: list[dict] = []
    batch = {safe_title(t) for t, _ in pages}
    link_ctx = build_link_sanitize_ctx(vault, extra_titles=batch)
    for t, b in pages:
        decision = resolve_action(vault, t, body=b)
        target = decision["target"]
        pf = wiki_dir(vault) / f"{target}.md"
        if decision["action"] == "noop":
            res = {"page": str(pf), "action": "noop", "title": target}
        elif replace and pf.exists():
            ex = load_note(pf)
            ex_srcs = list(dict.fromkeys((ex.meta.get("sources") or []) + [src_link]))
            res = write_page(
                vault, target, b, sources=ex_srcs,
                page_type=str(ex.meta.get("type", "concept")),
                status=str(ex.meta.get("status", "draft")),
                aliases=ex.meta.get("aliases"),
                link_ctx=link_ctx,
            )
        elif decision["action"] == "update" and pf.exists():
            ex = load_note(pf)
            ex_srcs = ex.meta.get("sources") or []
            if src_link in ex_srcs and set(ex_srcs) == {src_link}:
                # Re-ingest đúng một nguồn đã tạo trang này: được replace bản tổng hợp của nguồn đó.
                res = write_page(
                    vault, target, b, sources=ex_srcs,
                    page_type=str(ex.meta.get("type", "concept")),
                    link_ctx=link_ctx,
                )
            else:
                res = merge_page(vault, target, b, sources=[src_link], link_ctx=link_ctx)
        else:
            res = write_page(
                vault, t, b, sources=[src_link], page_type="concept", link_ctx=link_ctx,
            )
        written.append(res)
    for w in written:
        w["auto_linked"] = [] if w["action"] == "noop" else evolve_neighbors(vault, w["title"])
    return written


def ingest(
    vault: str | Path, source: str | Path, *,
    page_title: str | None = None, force: bool = False, verify: bool = True,
    two_phase: bool | None = None,
) -> dict:
    """Đọc 1 nguồn raw → (2-phase: extract facts → compile) → trang wiki + index + log.

    ``two_phase``: None/True = luôn extract-facts→compile; False = 1-shot từ raw.
    ``verify=True`` (mặc định): WiCER probe→pin→recompile. Không trần cắt nguồn.
    """
    from . import facts as facts_mod

    # Resolve như is_source_ingested/mark_source_ingested: chịu abs, vault-relative (00_Inbox/x.md
    # từ web capture) HOẶC repo-relative (vault/00_Inbox/x.md). Trước đây load_note(source) thô →
    # path vault-relative mở theo CWD worker (repo root) → [Errno 2] ngay sau khi capture OK.
    src_path = _resolve_in_vault(vault, source)
    if not Path(src_path).exists():
        return {"action": "failed", "error": f"không thấy nguồn: {source}", "source": str(source)}
    src = load_note(src_path)
    fallback = safe_title(page_title or src.title.replace("_", " "))

    h = _src_hash(src)
    if not force and is_source_ingested(vault, src.path, content_hash=h):
        return {"action": "skipped", "source": src.title, "pages": []}

    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    # Error Book: nhét luật (lỗi lặp trước) vào compile prompt → LLM tránh lặp (evolvability).
    from . import errorbook

    try:
        constraints = errorbook.open_constraints(vault)
    except Exception:  # noqa: BLE001 — sổ lỗi hỏng/thiếu → bỏ qua, không chặn ingest
        constraints = []
    vinfo: dict | None = None
    pin_key = _ledger_key(vault, src.path)

    # Phase 1: extract facts (chunk). Mặc định luôn 2-phase (không ngưỡng độ dài).
    use_2p = True if two_phase is None else two_phase
    extracted: list[dict] = []
    if use_2p:
        try:
            extracted = facts_mod.extract_facts(
                src.body, source_id=_ledger_key(vault, src.path),
                source_title=src.title.replace("_", " "),
            )
            if extracted:
                facts_mod.save_source_facts(Path(vault), pin_key, extracted)
        except Exception:  # noqa: BLE001 — extract lỗi → fallback 1-shot
            extracted = []

    try:
        seed = get_fact_pins(vault, pin_key)
        if verify:
            pages, vinfo = _synthesize_verified(
                src, existing_titles, fallback, constraints=constraints,
                seed_pins=seed, facts=extracted or None,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, pin_key, vinfo["pinned"])
        elif extracted:
            pages = _synthesize_from_facts(
                extracted, existing_titles, seed, fallback, constraints
            )
        else:
            pages = _synthesize(src, existing_titles, seed, fallback, constraints)
    except Exception as e:  # noqa: BLE001
        return {"action": "failed", "error": str(e), "source": src.title}
    if not pages:
        return {"action": "failed", "error": "LLM không trả trang nào", "source": src.title}

    src_link = f"[[{src.title}|{src.title.replace('_', ' ')}]]"
    written = _write_pages_evolving(vault, pages, src_link, replace=force)
    mark_source_ingested(vault, src.path, h)  # frontmatter + ledger → MCP/web/CLI đồng bộ
    # Coverage guard (0-LLM, anti-loss): fact (số/công thức/nội dung) KHÔNG vào được trang → PIN
    # để lần recompile sau bù vào → tự lành, KHÔNG mất thông tin âm thầm. Bổ trợ WiCER (probe 1
    # fact/vòng) bằng QUÉT TOÀN BỘ fact list.
    cov: dict | None = None
    if extracted:
        n_cov, missing = facts_mod.coverage(extracted, "\n".join(b for _, b in pages))
        cov = {"total": len(extracted), "covered": n_cov, "missing": len(missing)}
        if missing:
            add_fact_pins(vault, pin_key, [str(m.get("fact", "")) for m in missing])
    detail = f"→ {len(written)} trang: " + ", ".join(f"[[{w['title']}]]" for w in written)
    if extracted:
        detail += f" · 2-phase {len(extracted)} facts"
    if cov and cov["missing"]:
        detail += f" · ⚠️ {cov['missing']} fact chưa phủ → đã pin (recompile để bù)"
    if vinfo:
        detail += f" · verify {vinfo['iters']} vòng, pin {len(vinfo['pinned'])} fact"
    log_event(vault, "ingest", src.title, detail)
    main = written[0]
    out = {
        "action": main["action"], "page": main["page"], "title": main["title"],
        "source": src.title, "pages": written,
        "two_phase": bool(extracted), "n_facts": len(extracted),
    }
    if cov:
        out["coverage"] = cov
    if vinfo:
        out["verify"] = vinfo
    return out


def recompile(
    vault: str | Path,
    source: str | Path,
    *,
    verify: bool = True,
    from_cache: bool = True,
    re_extract: bool = False,
) -> dict:
    """Re-compile wiki từ fact cache (Phase 2 only) — không extract lại trừ khi ``re_extract``.

    Dùng sau khi sửa prompt compile hoặc dọn vault hàng loạt. Luôn ``replace=True``.
    """
    from . import facts as facts_mod

    src_path = _resolve_in_vault(vault, source)
    if not Path(src_path).exists():
        return {"action": "failed", "error": f"không thấy nguồn: {source}", "source": str(source)}
    src = load_note(src_path)
    fallback = safe_title(src.title.replace("_", " "))
    pin_key = _ledger_key(vault, src.path)

    extracted: list[dict] = []
    if from_cache and not re_extract:
        extracted = facts_mod.load_source_facts(Path(vault), pin_key)
    if not extracted:
        try:
            extracted = facts_mod.extract_facts(
                src.body, source_id=pin_key, source_title=src.title.replace("_", " "),
            )
            if extracted:
                facts_mod.save_source_facts(Path(vault), pin_key, extracted)
        except Exception as e:  # noqa: BLE001
            return {"action": "failed", "error": f"extract facts: {e}", "source": src.title}
    if not extracted:
        return {"action": "failed", "error": "không có facts (cache trống)", "source": src.title}

    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    from . import errorbook

    try:
        constraints = errorbook.open_constraints(vault)
    except Exception:  # noqa: BLE001
        constraints = []
    seed = get_fact_pins(vault, pin_key)
    try:
        if verify:
            pages, vinfo = _synthesize_verified(
                src, existing_titles, fallback, constraints=constraints,
                seed_pins=seed, facts=extracted,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, pin_key, vinfo["pinned"])
        else:
            pages = _synthesize_from_facts(
                extracted, existing_titles, seed, fallback, constraints,
            )
            vinfo = None
    except Exception as e:  # noqa: BLE001
        return {"action": "failed", "error": str(e), "source": src.title}
    if not pages:
        return {"action": "failed", "error": "LLM không trả trang nào", "source": src.title}

    src_link = f"[[{src.title}|{src.title.replace('_', ' ')}]]"
    written = _write_pages_evolving(vault, pages, src_link, replace=True)
    detail = f"recompile → {len(written)} trang · {len(extracted)} facts (cache)"
    if vinfo:
        detail += f" · verify {vinfo['iters']}v pin {len(vinfo['pinned'])}"
    log_event(vault, "recompile", src.title, detail)
    main = written[0]
    out: dict = {
        "action": main["action"], "page": main["page"], "title": main["title"],
        "source": src.title, "pages": written, "n_facts": len(extracted),
    }
    if vinfo:
        out["verify"] = vinfo
    return out


def recompile_all(
    vault: str | Path,
    *,
    verify: bool = True,
    from_cache: bool = True,
    only_with_cache: bool = True,
    on_progress: Callable[[int, int, str, dict], None] | None = None,
) -> dict:
    """Re-compile mọi nguồn có fact cache (hoặc mọi file 00_Inbox).

    ``on_progress``: callback(i, total, rel, res) — in tiến độ (flush) khi batch dài.
    """
    vault_p = Path(vault)
    inbox = sorted((vault_p / "00_Inbox").glob("*.md"))
    if not inbox:
        return {"total": 0, "ok": 0, "fail": 0, "skipped": 0, "results": []}
    ok, fail, skipped = 0, 0, 0
    results: list[dict] = []
    todo: list[Path] = []
    for path in inbox:
        rel = path.relative_to(vault_p).as_posix()
        pin_key = _ledger_key(vault, path)
        if only_with_cache:
            from . import facts as facts_mod

            if not facts_mod.load_source_facts(vault_p, pin_key):
                skipped += 1
                continue
        todo.append(path)
    total = len(todo)
    for i, path in enumerate(todo, 1):
        rel = path.relative_to(vault_p).as_posix()
        res = recompile(
            vault, rel, verify=verify, from_cache=from_cache,
        )
        results.append(res)
        if res.get("action") == "failed":
            fail += 1
        else:
            ok += 1
        if on_progress:
            on_progress(i, total, rel, res)
    log_event(vault, "recompile", "batch", f"{ok} ok, {fail} fail, {skipped} skip / {total}")
    return {
        "total": total, "ok": ok, "fail": fail, "skipped": skipped, "results": results,
    }


def sync_vault(
    vault: str | Path,
    *,
    verify: bool = True,
    ingest_missing: bool = True,
) -> dict:
    """Đồng nhất toàn vault: dọn artifact → recompile cache → ingest nguồn thiếu cache.

    **KHÔNG sửa/xoá** file trong ``00_Inbox`` — chỉ ĐỌC raw, ghi ``_Wiki/``.
    """
    vault_p = Path(vault)
    clean = clean_wiki_artifacts(vault_p)

    def _prog(i: int, total: int, rel: str, res: dict) -> None:
        import sys

        mark = "✓" if res.get("action") != "failed" else "✗"
        nf = res.get("n_facts", 0)
        print(f"[{i}/{total}] {mark} {rel} · {nf} facts", flush=True)
        sys.stdout.flush()

    batch = recompile_all(vault_p, verify=verify, on_progress=_prog)
    ingested: list[dict] = []
    if ingest_missing:
        facts_dir = vault_p / "_Wiki" / "_meta" / ".source_facts"
        for path in sorted((vault_p / "00_Inbox").glob("*.md")):
            key = _ledger_key(vault_p, path)
            safe = re.sub(r"[^\w.\-]+", "_", key)[:120]
            if (facts_dir / f"{safe}.json").exists():
                continue
            rel = path.relative_to(vault_p).as_posix()
            print(f"[ingest] {rel} (chưa có fact cache)", flush=True)
            ingested.append(
                ingest(vault_p, rel, force=True, verify=verify, two_phase=True)
            )
    rebuild_index(vault_p)
    remaining = pages_with_facts_dump(vault_p)
    log_event(
        vault_p, "sync", "vault",
        f"clean {clean['cleaned']} · recompile {batch['ok']}/{batch['total']} · "
        f"ingest {len(ingested)} mới · facts-dump còn {len(remaining)}",
    )
    return {
        "clean": clean,
        "recompile": batch,
        "ingested": ingested,
        "facts_dump_remaining": len(remaining),
    }


def ingest_folder(
    vault: str | Path, folder: str, *, force: bool = False, verify: bool = True,
    two_phase: bool | None = None,
) -> dict:
    """Batch ingest mọi note raw trong 1 thư mục. Bỏ qua nguồn chưa đổi (tiết kiệm token)."""
    target = (Path(vault) / folder).resolve()
    notes = [n for n in all_notes_outside_wiki(vault) if target in n.path.resolve().parents]
    results = [
        ingest(vault, n.path, force=force, verify=verify, two_phase=two_phase)
        for n in notes
    ]
    ok = [r for r in results if r.get("action") not in ("failed", "skipped")]
    skipped = [r for r in results if r.get("action") == "skipped"]
    log_event(vault, "ingest", f"batch {folder}", f"{len(ok)} mới, {len(skipped)} bỏ qua")
    return {"folder": folder, "total": len(notes), "ingested": len(ok),
            "skipped": len(skipped), "results": results}


def save_page(
    vault: str | Path, title: str, body: str, *,
    sources: list[str] | None = None, aliases: list[str] | None = None,
) -> dict:
    """Query → file back: lưu câu trả lời/phân tích thành trang wiki mới (compounding).

    ``aliases``: tên đồng nghĩa/viết tắt (vd 'AI') → link [[AI]] tự quy về trang này (alias-aware).
    """
    decision = resolve_action(vault, title, body=body)
    target = decision["target"]
    if decision["action"] == "noop":
        res = {"page": str(wiki_dir(vault) / f"{target}.md"), "action": "noop", "title": target}
        log_event(vault, "save", title, f"→ NOOP [[{target}]]")
    elif decision["action"] == "update":
        res = merge_page(vault, target, body, sources=sources)
        log_event(vault, "save", title, f"→ UPDATE [[{target}]] ({res['action']})")
    else:
        res = write_page(vault, title, body, sources=sources, page_type="note", aliases=aliases)
        log_event(vault, "save", title, f"→ [[{res['title']}]] ({res['action']})")
    res["decision"] = decision["action"]
    return res


def page_digest(
    vault: str | Path, *, limit: int = 120, summary_len: int = 110,
    exclude_sensitive: bool = True,
) -> list[dict]:
    """Bản đồ trang ĐÃ CÓ: ``[{title, type, summary}]`` — để agent ĐỐI CHIẾU & ground ``[[link]]``.

    Khác list tên trơ: kèm summary 1 dòng (``_first_prose``) nên agent semantic-match được
    khái niệm đang viết ↔ trang sẵn có, link đúng tên thay vì đoán mò ra broken link. MOC lên
    đầu (đó là bản đồ cụm). Cắt ``limit`` để không thổi context khi vault lớn.
    """
    out = [
        {
            "title": p.title,
            "type": str(p.meta.get("type", "concept")),
            "summary": _first_prose(p.body)[:summary_len],
        }
        for p in iter_wiki_pages(vault)
        if not exclude_sensitive or not is_sensitive_note(p)
    ]
    out.sort(key=lambda d: (d["type"] not in _NAV_TYPES, d["title"].lower()))
    return out[:limit]


def check_links(vault: str | Path, body: str) -> dict:
    """Soi ``[[link]]`` trong ``body`` → target CHƯA có trang + gợi ý tên gần đúng.

    Dùng làm feedback sau ``wiki_save``: agent thấy link 'lửng' thì sửa trỏ trang đã có (ground)
    hoặc tạo trang mới. 'Hợp lệ' = trang wiki HOẶC note raw (giống định nghĩa broken ở ``lint``).
    """
    import difflib

    pages = list(iter_wiki_pages(vault))
    wiki_titles = sorted(p.title for p in pages)
    valid = set(wiki_titles) | {n.title for n in all_notes_outside_wiki(vault)}
    amap = _alias_map(pages)        # alias/acronym/ký-hiệu → title: [[AI]] không bị tính broken

    def _resolvable(t: str) -> bool:
        return t in valid or _norm_name(t) in amap or bool(_acronym(t)) and _acronym(t) in amap

    targets = {m.split("|")[0].strip() for m in re.findall(r"\[\[([^\]]+)\]\]", body)}
    broken = sorted(t for t in targets if t and not _resolvable(t))
    suggestions = {
        t: near
        for t in broken
        if (near := difflib.get_close_matches(t, wiki_titles, n=2, cutoff=0.6))
    }
    return {"broken_links": broken, "suggestions": suggestions}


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


def _page_aliases(meta: dict) -> list[str]:
    """Đọc `aliases:`/`alias:` (chuẩn Obsidian) từ frontmatter — list hoặc chuỗi đơn."""
    a = meta.get("aliases", meta.get("alias")) or []
    if isinstance(a, str):
        a = [a]
    return [str(x).strip() for x in a if str(x).strip()]


def _name_variants(title: str, aliases: list[str]) -> set[str]:
    """Tập 'tên chuẩn hoá' khớp 1 trang: norm(title)+norm(alias) + acronym của chúng."""
    out: set[str] = set()
    for n in (title, *aliases):
        if nn := _norm_name(n):
            out.add(nn)
        if ac := _acronym(n):
            out.add(ac)
    return out


def _alias_map(pages: list[Note]) -> dict[str, str]:
    """norm-variant (title/alias/acronym) → title trang. Khớp link/alias O(1), 0 LLM.

    Trang đầu tiên chiếm 1 variant (setdefault) → ổn định khi acronym trùng (vd 2 trang cùng 'ai').
    """
    m: dict[str, str] = {}
    for p in pages:
        for v in _name_variants(p.title, _page_aliases(p.meta)):
            m.setdefault(v, p.title)
    return m


def resolve_link_target(
    vault: str | Path, name: str, *, pages: list[Note] | None = None, fuzzy: float = 0.9
) -> str | None:
    """Tên bất kỳ (title/alias/viết tắt/ký hiệu) → title trang ĐÃ CÓ, hoặc None. 0 LLM.

    Thứ tự: (1) trùng title chính xác → (2) khớp alias/acronym/ký-hiệu đã chuẩn hoá →
    (3) fuzzy difflib trên title chuẩn hoá (≥ ``fuzzy``). Nền cho dedup + link alias kiểu Obsidian.
    """
    import difflib

    pages = list(iter_wiki_pages(vault)) if pages is None else pages
    by_title = {p.title for p in pages}
    name_s = safe_title(name)
    if name_s in by_title:
        return name_s
    amap = _alias_map(pages)
    for cand in (_norm_name(name), _acronym(name)):
        if cand and cand in amap:
            return amap[cand]
    norm_to_title = {_norm_name(p.title): p.title for p in pages}
    near = difflib.get_close_matches(_norm_name(name), list(norm_to_title), n=1, cutoff=fuzzy)
    if near:
        return norm_to_title[near[0]]
    # (4) Đảo THỨ TỰ từ: 'ImageNet Benchmark and Datasets' ↔ '… Datasets and Benchmarks'.
    # So trên tập-từ-đã-sort (cutoff cao + ≥3 token) → bắt near-dup pipeline đặt tên đảo, KHÔNG
    # gộp nhầm khái niệm khác (differ bởi TỪ chứ không phải thứ tự — vd Generation vs Training).
    qs = _sorted_norm(name)
    if len(qs.split()) >= 3:
        sorted_to_title = {_sorted_norm(p.title): p.title for p in pages}
        near2 = difflib.get_close_matches(qs, list(sorted_to_title), n=1, cutoff=0.9)
        if near2:
            return sorted_to_title[near2[0]]
    return None


def resolve_action(vault: str | Path, title: str, *, body: str = "") -> dict:
    """Quyết định ADD / UPDATE / NOOP cho 1 concept (Mem0-style), 0 LLM.

    - Trùng tên (sau safe_title): NOOP nếu nội dung mới đã nằm trong trang cũ, ngược lại UPDATE.
    - Khớp mờ trang đã có (alias / viết tắt 'AI'↔'Artificial Intelligence' / ký hiệu '&'↔'and' /
      difflib ≥ 0.9): UPDATE vào trang đó → tránh tách đôi 1 khái niệm thành trang trùng.
    - Còn lại: ADD. Trả {"action", "target"} với target = trang đích khi UPDATE.
    """
    pages = list(iter_wiki_pages(vault))
    by_title = {p.title: p for p in pages}
    title_s = safe_title(title)
    if title_s in by_title:
        if body and _norm_text(body) in _norm_text(by_title[title_s].body):
            return {"action": "noop", "target": title_s}
        return {"action": "update", "target": title_s}
    target = resolve_link_target(vault, title, pages=pages)
    if target:
        return {"action": "update", "target": target}
    return {"action": "add", "target": title_s}


_WORD_RE = re.compile(r"\w+", re.UNICODE)
_NUM_RE = re.compile(r"\d[\d.,]*")
_MATH_RE = re.compile(r"\$[^$\n]+\$")


def _content_words(text: str) -> set[str]:
    return {w.lower() for w in _WORD_RE.findall(text) if len(w) >= 2}


def _novel_blocks(existing_body: str, addition: str, *, contain: float = 0.82) -> str:
    """Giữ CHỈ đoạn MỚI trong ``addition`` so với ``existing_body`` (0-LLM, chống lặp block).

    Đoạn bị coi TRÙNG (bỏ) khi ≥``contain`` từ-có-nghĩa của nó ĐÃ nằm trong trang cũ, HOẶC gần
    y hệt (norm-text là con của trang cũ). Thiên về GIỮ (zero-loss): đoạn mang SỐ benchmark mới
    hoặc CÔNG THỨC $…$ mới → luôn giữ (chống mất định lượng — đúng nỗi lo mất eval/công thức).
    Rỗng trả về ⇒ caller (merge_page) coi như noop, không dán '## Cập nhật' thừa.
    """
    ex_words = _content_words(existing_body)
    ex_nums = set(_NUM_RE.findall(existing_body))
    ex_math = set(_MATH_RE.findall(existing_body))
    ex_norm = _norm_text(existing_body)
    kept: list[str] = []
    for block in re.split(r"\n\s*\n", addition):
        b = block.strip()
        if not b:
            continue
        words = _content_words(b)
        if not words:                                  # thuần ký hiệu/heading → giữ (rẻ, vô hại)
            kept.append(b)
            continue
        if (set(_NUM_RE.findall(b)) - ex_nums) or (set(_MATH_RE.findall(b)) - ex_math):
            kept.append(b)                             # có số/công thức MỚI → giữ chắc (zero-loss)
            continue
        overlap = len(words & ex_words) / len(words)
        if overlap >= contain or _norm_text(b) in ex_norm:
            continue                                   # trùng nghĩa (đã có ≥82% từ) → bỏ
        kept.append(b)
    return "\n\n".join(kept)


def merge_page(
    vault: str | Path,
    title: str,
    new_body: str,
    *,
    sources: list[str] | None = None,
    contradicts: str | None = None,
    link_ctx: LinkSanitizeCtx | None = None,
) -> dict:
    """UPDATE an toàn (A-MEM): KHÔNG ghi đè — append section có ngày + hợp nhất sources.

    Giữ nguyên fact cũ (chống mất mát), thêm tri thức mới phía dưới. Tích hợp 'thông minh'
    (viết lại gọn) là việc của agent qua wiki_save; merge_page là primitive an toàn mặc định.

    `contradicts`: nếu thông tin mới TRÁI với claim cũ → chèn callout '⚠️ Mâu thuẫn' (Obsidian)
    trích claim cũ + mới để lint bắt được + người duyệt (không tự ý quyết bên nào đúng).
    """
    title = safe_title(title)
    page_file = wiki_dir(vault) / f"{title}.md"
    if not page_file.exists():
        return write_page(
            vault, title, new_body, sources=sources, page_type="concept", link_ctx=link_ctx,
        )
    existing = load_note(page_file)
    today = datetime.date.today().isoformat()
    ctx = link_ctx or build_link_sanitize_ctx(vault, extra_titles=[title])
    addition = sanitize_wikilinks(
        _strip_leading_frontmatter(new_body).strip(),
        page_title=title,
        allowed=ctx.allowed | {title},
        alias_map=ctx.alias_map,
    )
    if addition.startswith("#"):                      # bỏ H1 lặp tiêu đề (CHỈ H1, giữ ##…)
        addition = re.sub(r"^#(?!#).*\n+", "", addition, count=1)
    merged_sources = list(dict.fromkeys((existing.meta.get("sources") or []) + (sources or [])))
    meta = dict(existing.meta)
    meta.update(sources=merged_sources, source_count=len(merged_sources), updated=today)
    if contradicts:
        section = (
            f"\n\n> [!warning] Mâu thuẫn (cần người duyệt) [{today}]\n"
            f"> **Claim cũ:** {contradicts.strip()}\n"
            f"> **Claim mới:** {addition}\n"
        )
        action = "conflict"
    else:
        # 0-LLM chống lặp: chỉ giữ đoạn THẬT SỰ mới so với trang cũ. Không còn gì mới → noop
        # (đây là gốc của bệnh 6 block '## Cập nhật' lặp lại cùng 1 khái niệm).
        addition = _novel_blocks(existing.body, addition)
        if not addition.strip():
            return {"page": str(page_file), "action": "noop", "title": title}
        section = f"\n\n## Cập nhật [{today}]\n\n{addition}\n"
        action = "merged"
    # Quét lại toàn thân: gỡ self-link / dangling cũ còn sót từ lần ghi trước.
    body = sanitize_wikilinks(
        existing.body.rstrip() + section,
        page_title=title,
        allowed=ctx.allowed | {title},
        alias_map=ctx.alias_map,
    )
    save_note(Note(path=page_file, meta=meta, body=body))
    rebuild_index(vault)
    log_event(vault, "update", title, f"→ {action} ({len(merged_sources)} nguồn)")
    return {"page": str(page_file), "action": action, "title": title}


def supersede_claim(
    vault: str | Path, title: str, old_claim: str, new_claim: str,
    *, sources: list[str] | None = None,
) -> dict:
    """Thông tin mới ĐÈ thông tin cũ — AN TOÀN: thay claim cũ bằng mới trong thân chính, ĐỒNG THỜI
    lưu claim cũ vào mục '## Đã thay thế (lịch sử)' (gạch ngang + ngày). Không mất provenance.

    Dùng khi claim cũ SAI/lỗi thời (khác merge_page = bổ sung). 0 LLM (thao tác chuỗi).
    """
    title = safe_title(title)
    page_file = wiki_dir(vault) / f"{title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]"}
    note = load_note(page_file)
    today = datetime.date.today().isoformat()
    old, new = old_claim.strip(), new_claim.strip()
    found = bool(old) and old in note.body
    body = note.body.replace(old, new, 1) if found else note.body
    if not found:                                     # không thấy claim cũ → thêm mới vào cuối
        body = body.rstrip() + f"\n\n{new}\n"
    hist_entry = f"- [{today}] ~~{old}~~ → {new}"
    if "## Đã thay thế (lịch sử)" in body:
        body = body.replace(
            "## Đã thay thế (lịch sử)", f"## Đã thay thế (lịch sử)\n{hist_entry}", 1
        )
    else:
        body = body.rstrip() + f"\n\n## Đã thay thế (lịch sử)\n{hist_entry}\n"
    meta = dict(note.meta)
    meta["sources"] = list(dict.fromkeys((meta.get("sources") or []) + (sources or [])))
    meta["source_count"] = len(meta["sources"])
    meta["updated"] = today
    save_note(Note(path=page_file, meta=meta, body=body))
    rebuild_index(vault)
    log_event(vault, "supersede", title, "→ claim cũ chuyển vào lịch sử")
    return {
        "page": str(page_file), "action": "superseded", "title": title, "found_old": bool(found),
    }


def _consolidate_prompt(
    note: Note,
    raws: list[Note],
    pinned: list[str],
    existing_titles: list[str],
) -> str:
    """Prompt gộp/tách/LÀM GIÀU: wiki hiện tại + NGUỒN RAW + fact đã pin (WiCER)."""
    avail = ", ".join(f"[[{t}]]" for t in sorted(existing_titles)[:80]) or "(chưa có)"
    pin_block = ""
    if pinned:
        pin_block = (
            "\n# BẮT BUỘC giữ các fact sau (có trong RAW / đã pin bền — đừng bỏ sót):\n"
            + "\n".join(f"- {f}" for f in pinned) + "\n"
        )
    # Không cắt — đưa full wiki + full RAW vào prompt (model ~1M ctx).
    raw_block = "(không resolve được file raw từ sources= — chỉ dựa trang wiki)"
    if raws:
        chunks = [f"## RAW: {n.title}\n{n.body}" for n in raws]
        raw_block = "\n\n".join(chunks)
    return (
        "Bạn là người bảo trì wiki theo pattern LLM-Wiki (Karpathy). Trang wiki dưới đây có thể "
        "bị LẶP ('## Cập nhật') HOẶC bị THIẾU fact so với NGUỒN RAW (nén quá đà). Hãy DỌN + "
        "LÀM GIÀU — ưu tiên KHÔNG MẤT thông tin từ RAW:\n"
        "- GỘP đoạn trùng nghĩa; xoá tiêu đề '## Cập nhật [..]'.\n"
        "- BỔ SUNG từ RAW mọi fact/số liệu benchmark/công thức ($...$/$$...$$)/bảng còn thiếu "
        "trên wiki — chép ĐÚNG số/ký hiệu, KHÔNG diễn giải bỏ số.\n"
        "- NẾU trang quá dài HOẶC gộp NHIỀU khái niệm → TÁCH: 1 trang chính + trang con, nối "
        "[[Tên trang]]. Mỗi trang GỌN (đủ nhỏ cho model yếu). Fact thuộc concept nào → đúng "
        "trang đó (không vứt fact khi tách).\n"
        "- GIỮ callout '> [!warning] Mâu thuẫn' và '## Đã thay thế (lịch sử)' nếu có.\n"
        f"- Trang chính PHẢI giữ đúng tên: {note.title}\n"
        "- Chỉ [[link]] tới trang ĐÃ CÓ bên dưới HOẶC trang bạn tạo cùng lần (=== PAGE ===).\n"
        f"\n# Trang ĐÃ CÓ (link grounded):\n{avail}\n"
        f"{pin_block}"
        f"\n# NGUỒN RAW (sự thật — đối chiếu / bổ sung):\n{raw_block}\n\n"
        f"# Trang wiki hiện tại: {note.title}\n{_clip(note.body)}\n\n"
        "TRẢ VỀ mỗi trang MỘT khối (KHÔNG frontmatter, KHÔNG lời dẫn):\n"
        "=== PAGE: <Tên trang> ===\n<body markdown có [[link]]>\n"
    )


def _consolidate_once(
    note: Note,
    raws: list[Note],
    pinned: list[str],
    existing_titles: list[str],
) -> list[tuple[str, str]]:
    from . import llm

    return _parse_pages(
        llm.complete(
            _consolidate_prompt(note, raws, pinned, existing_titles), task="compile"
        ),
        note.title,
    )


def _consolidate_verified(
    note: Note,
    raws: list[Note],
    existing_titles: list[str],
    *,
    max_iter: int = 2,
    seed_pins: list[str] | None = None,
) -> tuple[list[tuple[str, str]], dict]:
    """WiCER consolidate: probe RAW → chấm trang → pin fact mất → làm lại (+ seed pin bền)."""
    pinned: list[str] = []
    for f in seed_pins or []:
        f = str(f).strip()
        if f and f not in pinned:
            pinned.append(f)
    pages = _consolidate_once(note, raws, pinned, existing_titles)
    src = _bundle_raw_notes(raws)
    if src is None:
        return pages, {"probe": None, "iters": 0, "pinned": pinned, "scores": [],
                       "skipped": "no_raw"}
    probe = _probe_question(src)
    iters, scores = 0, []
    for _ in range(max_iter):
        combined = "\n\n".join(b for _, b in pages)
        score = _judge_answerable(combined, probe)
        scores.append(score)
        if score >= 3:
            break
        lost = _diagnose_lost(src, combined, probe)
        if not lost:
            break
        pinned.extend(f for f in lost if f not in pinned)
        pages = _consolidate_once(note, raws, pinned, existing_titles)
        iters += 1
    return pages, {"probe": probe, "iters": iters, "pinned": pinned, "scores": scores}


def consolidate_page(
    vault: str | Path, title: str, *, verify: bool | None = None,
) -> dict:
    """LLM DỌN + LÀM GIÀU 1 trang từ RAW → 1 trang mạch lạc, HOẶC TÁCH nhiều trang nhỏ.

    Luôn đối chiếu note RAW trong `sources=` (nếu resolve được). ``verify``:
    - ``None`` (mặc định): bật WiCER tự động khi có raw
    - ``True``/``False``: ép bật/tắt
    WiCER: probe→chấm→pin (kèm sổ pin bền `_meta/.fact_pins.json`)→recompile ≤2 vòng.
    """
    main_title = safe_title(title)
    page_file = wiki_dir(vault) / f"{main_title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]"}
    note = load_note(page_file)
    raws = load_raw_sources(vault, note.meta.get("sources") or [])
    if verify is None:
        verify = bool(raws)
    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    seed = get_fact_pins(vault, main_title)
    vinfo: dict | None = None
    try:
        if verify:
            pages, vinfo = _consolidate_verified(
                note, raws, existing_titles, seed_pins=seed,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, main_title, vinfo["pinned"])
        else:
            pages = _consolidate_once(note, raws, seed, existing_titles)
    except Exception as e:  # noqa: BLE001 — LLM lỗi → giữ nguyên trang, báo lỗi
        return {"error": str(e), "title": note.title}
    if not pages:
        return {"error": "LLM trả rỗng", "title": note.title}
    old_len = len(note.body)
    today = datetime.date.today().isoformat()
    batch = {safe_title(t) for t, _ in pages}
    link_ctx = build_link_sanitize_ctx(vault, extra_titles=batch)
    main_idx = next((i for i, (t, _) in enumerate(pages) if safe_title(t) == main_title), 0)
    written: list[str] = []
    new_len = old_len
    srcs = note.meta.get("sources") or []
    for i, (t, b) in enumerate(pages):
        ts = safe_title(t)
        if i == main_idx:
            body = sanitize_wikilinks(
                b, page_title=main_title,
                allowed=link_ctx.allowed | {main_title}, alias_map=link_ctx.alias_map,
            )
            meta = dict(note.meta)
            meta["updated"] = today
            save_note(Note(path=page_file, meta=meta, body=body))
            new_len = len(body)
            written.append(main_title)
        elif (wiki_dir(vault) / f"{ts}.md").exists():
            continue
        else:
            write_page(vault, ts, b, sources=srcs, page_type="concept", link_ctx=link_ctx)
            written.append(ts)
    rebuild_index(vault)
    vmsg = ""
    if vinfo and not vinfo.get("skipped"):
        vmsg = f", verify {vinfo['iters']} vòng pin {len(vinfo['pinned'])}"
    log_event(
        vault, "consolidate", note.title,
        f"→ {old_len}→{new_len} ký tự, {len(written)} trang (tách {len(written) - 1}"
        f", raw {len(raws)}{vmsg})",
    )
    out = {
        "title": note.title, "old_len": old_len, "new_len": new_len,
        "pages": written, "split": len(written) - 1, "action": "consolidated",
        "raw_sources": len(raws), "verify_enabled": verify,
    }
    if vinfo is not None:
        out["verify"] = vinfo
    return out


def bloated_pages(vault: str | Path, *, min_blocks: int = 2) -> list[tuple[str, int, int]]:
    """Trang LẶP: có ≥``min_blocks`` block '## Cập nhật' (di sản merge_page append). 0 LLM.
    Trả [(title, số_block, độ_dài)] sắp theo số block giảm dần."""
    out = [
        (p.title, p.body.count("## Cập nhật"), len(p.body))
        for p in iter_wiki_pages(vault)
    ]
    out = [x for x in out if x[1] >= min_blocks]
    out.sort(key=lambda x: (x[1], x[2]), reverse=True)
    return out


def thin_pages(
    vault: str | Path,
    *,
    max_ratio: float = 0.15,
    min_raw: int = 3000,
) -> list[tuple[str, int, int, float]]:
    """Trang có raw resolve được nhưng wiki ngắn bất thường vs raw (nghi mất fact). 0 LLM.

    Trả [(title, wiki_chars, raw_chars, ratio)] sắp ratio tăng dần.
    """
    out: list[tuple[str, int, int, float]] = []
    for p in iter_wiki_pages(vault):
        raws = load_raw_sources(vault, p.meta.get("sources") or [])
        if not raws:
            continue
        raw_len = sum(len(r.body) for r in raws)
        if raw_len < min_raw:
            continue
        ratio = len(p.body) / raw_len
        if ratio <= max_ratio:
            out.append((p.title, len(p.body), raw_len, round(ratio, 4)))
    out.sort(key=lambda x: (x[3], -x[2]))
    return out


def consolidate(
    vault: str | Path,
    *,
    apply: bool = False,
    cap: int = 0,
    min_blocks: int = 2,
    verify: bool | None = None,
) -> dict:
    """Gộp mọi trang bị LẶP → làm giàu từ raw (LLM). DRY-RUN mặc định.

    ``verify=None``: WiCER tự bật từng trang khi có raw (xem ``consolidate_page``).
    """
    bloated = bloated_pages(vault, min_blocks=min_blocks)
    if cap > 0:
        bloated = bloated[:cap]
    if not apply:
        return {"apply": False, "bloated": bloated, "count": len(bloated)}
    done, failed = [], []
    for title, _, _ in bloated:
        r = consolidate_page(vault, title, verify=verify)
        (failed if r.get("error") else done).append(r)
    return {"apply": True, "consolidated": done, "failed": failed, "count": len(done)}


def refresh_from_raw(
    vault: str | Path,
    *,
    apply: bool = False,
    cap: int = 20,
    max_ratio: float = 0.15,
    min_raw: int = 3000,
    titles: list[str] | None = None,
    verify: bool | None = None,
) -> dict:
    """Làm giàu lại trang wiki từ note RAW (WiCER khi có raw). Chữa nén quá đà.

    ``titles``: danh sách cụ thể; nếu None → lấy ``thin_pages`` theo ratio.
    """
    if titles:
        todo = [(t, 0, 0, 0.0) for t in titles]
    else:
        todo = thin_pages(vault, max_ratio=max_ratio, min_raw=min_raw)
        if cap > 0:
            todo = todo[:cap]
    if not apply:
        return {"apply": False, "thin": todo, "count": len(todo)}
    done, failed = [], []
    for title, *_ in todo:
        r = consolidate_page(vault, title, verify=verify)
        (failed if r.get("error") else done).append(r)
    return {"apply": True, "refreshed": done, "failed": failed, "count": len(done)}


def _extract_quantitative_blocks(raw_body: str, *, limit: int = 16000) -> str:
    """Trích đoạn có công thức/bảng/mật độ số cao từ raw (0 LLM) — vá mất fact định lượng."""
    kept: list[str] = []
    for block in re.split(r"\n\s*\n", raw_body):
        b = block.strip()
        if len(b) < 24:
            continue
        has_math = "$" in b or "\\[" in b or "\\begin{" in b
        has_table = b.count("|") >= 3 and ("---" in b or b.count("\n") >= 2)
        words = _content_words(b)
        nums = _NUM_RE.findall(b)
        dense = len(nums) >= 3 and (len(nums) / max(len(words), 1) >= 0.06)
        if has_math or has_table or dense:
            kept.append(b)
    return "\n\n".join(kept)[:limit]


def enrich_from_raw(vault: str | Path, title: str) -> dict:
    """0-LLM zero-loss: bổ sung công thức/số liệu/bảng từ RAW còn thiếu trên trang wiki.

    Không gọi LLM → chạy được khi hết quota. Dùng ``_novel_blocks`` (qua merge_page).
    """
    main_title = safe_title(title)
    page_file = wiki_dir(vault) / f"{main_title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]", "title": title}
    note = load_note(page_file)
    raws = load_raw_sources(vault, note.meta.get("sources") or [])
    if not raws:
        return {"title": note.title, "action": "noop", "reason": "no_raw",
                "old_len": len(note.body), "new_len": len(note.body), "added": 0}
    per = max(2000, 16000 // max(len(raws), 1))
    addition = "\n\n".join(
        c for c in (_extract_quantitative_blocks(r.body, limit=per) for r in raws) if c.strip()
    )
    if not addition.strip():
        return {"title": note.title, "action": "noop", "reason": "no_quant",
                "old_len": len(note.body), "new_len": len(note.body), "added": 0}
    old_len = len(note.body)
    res = merge_page(
        vault, main_title,
        "## Bổ sung định lượng từ nguồn\n\n" + addition,
        sources=list(note.meta.get("sources") or []),
    )
    new_note = load_note(page_file)
    return {
        "title": note.title,
        "action": res.get("action", "updated"),
        "old_len": old_len,
        "new_len": len(new_note.body),
        "added": max(0, len(new_note.body) - old_len),
        "raw_sources": len(raws),
    }


def enrich_thin_pages(
    vault: str | Path,
    *,
    titles: list[str] | None = None,
    max_ratio: float = 0.2,
    min_raw: int = 2000,
    cap: int = 30,
) -> dict:
    """Chạy ``enrich_from_raw`` hàng loạt (0 LLM) — ưu tiên trang mỏng vs raw."""
    if titles:
        todo = titles
    else:
        todo = [t for t, *_ in thin_pages(vault, max_ratio=max_ratio, min_raw=min_raw)]
        if cap > 0:
            todo = todo[:cap]
    done, skipped = [], []
    for t in todo:
        r = enrich_from_raw(vault, t)
        if r.get("error") or r.get("action") == "noop" or r.get("added", 0) == 0:
            skipped.append(r)
        else:
            done.append(r)
    return {"enriched": done, "skipped": skipped, "count": len(done)}


def merge_pages(vault: str | Path, keep: str, drop: str, *, apply: bool = False) -> dict:
    """GỘP trang ``drop`` vào ``keep`` (zero-loss + redirect [[link]], 0 LLM). DRY-RUN mặc định.

    Nửa APPLY của ``find_duplicates``: (1) ``merge_page`` union novel-only drop→keep (KHÔNG mất
    fact, KHÔNG phình vì bỏ đoạn trùng); (2) xoá file drop; (3) redirect ``[[drop]]``/``[[drop|
    nhãn]]`` → keep khắp _Wiki; (4) sanitize keep (gỡ self-link do redirect) + reindex. Thứ tự
    ghi-keep→xoá-drop→redirect: self-link trong body hút vào KHÔNG gãy. Kiểm chứng: lint broken==0.
    """
    keep_t, drop_t = safe_title(keep), safe_title(drop)
    wdir = wiki_dir(vault)
    keep_fp, drop_fp = wdir / f"{keep_t}.md", wdir / f"{drop_t}.md"
    if keep_t == drop_t:
        return {"error": "keep và drop trùng nhau"}
    if not keep_fp.exists():
        return {"error": f"không thấy trang giữ: {keep_t}"}
    if not drop_fp.exists():
        return {"error": f"không thấy trang gộp: {drop_t}"}
    pat = re.compile(r"\[\[" + re.escape(drop_t) + r"(?=\]\]|\|)")
    refs = sum(len(pat.findall(f.read_text("utf-8"))) for f in wdir.glob("*.md"))
    report = {"keep": keep_t, "drop": drop_t, "refs": refs, "apply": apply}
    if not apply:
        return report
    drop_note = load_note(drop_fp)
    merge_page(vault, keep_t, drop_note.body, sources=list(drop_note.meta.get("sources") or []))
    drop_fp.unlink()                                   # xoá TRƯỚC redirect (self-link hút OK)
    redirected = 0
    for f in wdir.glob("*.md"):
        new, n = pat.subn("[[" + keep_t, f.read_text("utf-8"))
        if n:
            redirected += n
            f.write_text(new, encoding="utf-8")
    kn = load_note(keep_fp)                             # gỡ self-link [[keep]] do redirect body
    ctx = build_link_sanitize_ctx(vault)
    save_note(Note(path=keep_fp, meta=kn.meta, body=sanitize_wikilinks(
        kn.body, page_title=keep_t, allowed=ctx.allowed | {keep_t}, alias_map=ctx.alias_map)))
    rebuild_index(vault)
    log_event(vault, "merge", drop_t, f"→ gộp vào [[{keep_t}]], redirect {redirected} link")
    report["redirected"] = redirected
    return report


def pages_referencing(vault: str | Path, title: str) -> list[str]:
    """Propagation (A-MEM 'cập nhật bộ nhớ sau update'): trang nào [[link]] tới `title`.

    Sau khi đổi trang X → các trang trỏ tới X có thể đang nhắc thông tin cũ → nên rà lại.
    """
    title = safe_title(title)
    return sorted(
        p.title for p in iter_wiki_pages(vault)
        if p.title != title and title in {t.split("|")[0].strip() for t in p.wikilinks}
    )


def _append_related_link(vault: str | Path, page_title: str, link_target: str) -> bool:
    """Thêm [[link_target]] vào mục '## Liên quan' của trang (Obsidian: hiện ở graph + backlink)."""
    pf = wiki_dir(vault) / f"{page_title}.md"
    if not pf.exists():
        return False
    note = load_note(pf)
    if f"[[{link_target}]]" in note.body:
        return False
    lines = note.body.rstrip().split("\n")
    bullet = f"- [[{link_target}]]"
    for i, ln in enumerate(lines):
        if ln.strip() == "## Liên quan":
            lines.insert(i + 1, bullet)
            break
    else:
        lines += ["", "## Liên quan", bullet]
    meta = dict(note.meta)
    meta["updated"] = datetime.date.today().isoformat()
    save_note(Note(path=pf, meta=meta, body="\n".join(lines)))
    return True


def evolve_neighbors(
    vault: str | Path, title: str, *, k: int = 3, threshold: float = 0.55
) -> list[str]:
    """A-MEM 'link-then-evolve': sau khi viết trang X, tự nối 2 chiều tới top-k trang giống nhất
    CHƯA nối. Graph tự dày lên mỗi lần ingest, 0 LLM (tái dùng vector cache). Trả tên trang đã nối.
    """
    from . import embeddings

    title = safe_title(title)
    pages = [p for p in iter_wiki_pages(vault) if str(p.meta.get("type")) not in _NAV_TYPES]
    idx = {p.title: i for i, p in enumerate(pages)}
    if title not in idx or len(pages) < 2:
        return []
    try:
        vecs = _page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / no model
        return []
    xi = idx[title]
    links = _link_graph(pages)
    cands: list[tuple[str, float]] = []
    for j, p in enumerate(pages):
        if j == xi or p.title in links[title] or title in links[p.title]:
            continue
        sim = embeddings.cosine(vecs[xi], vecs[j])
        if sim >= threshold:
            cands.append((p.title, sim))
    cands.sort(key=lambda x: x[1], reverse=True)
    linked = []
    for tj, _ in cands[:k]:
        _append_related_link(vault, tj, title)        # láng giềng ← [[X]]
        _append_related_link(vault, title, tj)        # X → [[láng giềng]]
        linked.append(tj)
    if linked:
        rebuild_index(vault)
        log_event(vault, "evolve", title, f"→ nối {', '.join(linked)}")
    return linked


@dataclass
class AutolinkReport:
    """Kết quả quét-cả-vault gắn wikilink cho 'nhắc tên trang nhưng chưa link' (alias-aware)."""

    scanned: int = 0
    links_added: int = 0
    applied: bool = False
    by_page: dict[str, list[str]] = field(default_factory=dict)

    def to_text(self) -> str:
        mode = "ĐÃ GHI" if self.applied else "DRY-RUN (chưa ghi, thêm --apply để ghi)"
        head = f"🔗 Autolink — {mode}: {self.links_added} link trên {len(self.by_page)} trang " \
               f"(quét {self.scanned})"
        lines = [head]
        for page, items in sorted(self.by_page.items()):
            lines.append(f"\n  ▸ {page}")
            lines.extend(f"      {it}" for it in items)
        return "\n".join(lines)


def _autolink_segment(
    seg: str, surfaces: list[str], surface_map: dict[str, str],
    linked: set[str], added: list[str], confirm=None,
) -> str:
    """Gắn `[[link]]` cho lần-nhắc-ĐẦU của mỗi trang trong 1 đoạn prose (đã tách code/link sẵn).

    Thu mọi match, chọn KHÔNG chồng lấn (trái→phải, ưu tiên surface dài: 'Knowledge Graph' trước
    'Graph'), mỗi trang đích link đúng 1 lần/trang. Giữ nguyên chữ gốc qua nhãn `[[Canon|chữ gốc]]`.
    ``confirm(canon, ctx)``: cổng tuỳ chọn — chỉ nối nếu ngữ cảnh đủ gần nghĩa trang đích.
    """
    matches = []
    for surf in surfaces:
        canon = surface_map[surf]
        if canon in linked:
            continue
        m = re.search(rf"\b{re.escape(surf)}\b", seg, re.IGNORECASE)
        if not m:
            continue
        if confirm is not None and not confirm(canon, seg):   # cổng ngữ nghĩa
            continue
        matches.append((m.start(), m.end(), canon, seg[m.start():m.end()]))
    matches.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    out: list[str] = []
    cursor = 0
    for start, end, canon, matched in matches:
        if start < cursor or canon in linked:        # chồng lấn / đã link ở match trước
            continue
        out.append(seg[cursor:start])
        out.append(f"[[{canon}]]" if matched == canon else f"[[{canon}|{matched}]]")
        cursor = end
        linked.add(canon)
        added.append(f"{matched} → [[{canon}]]")
    out.append(seg[cursor:])
    return "".join(out)


def _autolink_body(
    page: Note, surfaces: list[str], surface_map: dict[str, str], confirm=None
) -> tuple[str, list]:
    """Quét thân 1 trang, gắn link cho mention chưa nối. Bỏ qua code/heading/callout/link sẵn."""
    linked = {
        surface_map.get(t.split("|")[0].strip().lower(), t.split("|")[0].strip())
        for t in page.wikilinks
    }
    linked.add(page.title)                            # không tự-link chính mình
    added: list[str] = []
    out_lines: list[str] = []
    in_fence = False
    for line in page.body.split("\n"):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence or stripped.startswith(("#", ">", "|")):   # code/heading/callout/bảng
            out_lines.append(line)
            continue
        # Bảo vệ [[link]] sẵn và `inline code` — chỉ sửa các đoạn xen giữa.
        parts = re.split(r"(\[\[[^\]]*\]\]|`[^`]*`)", line)
        for i in range(0, len(parts), 2):
            parts[i] = _autolink_segment(parts[i], surfaces, surface_map, linked, added, confirm)
        out_lines.append("".join(parts))
    return "\n".join(out_lines), added


def _semantic_confirm(vault: str | Path, pages: list[Note], threshold: float):
    """Trả callback ``confirm(canon, ctx)`` dựa cosine(ngữ cảnh, vector trang); None nếu offline.

    'Chuẩn hơn' min_len thuần từ vựng: chỉ nối khi CÂU chứa mention thật sự gần nghĩa trang — chặn
    đồng âm khác nghĩa (vd 'Python' con rắn vs ngôn ngữ). 0 LLM (embedding cục bộ), cache ngữ cảnh.
    """
    from . import embeddings

    try:
        vecs = _page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / no model → bỏ cổng, quay về thuần từ vựng
        return None
    title_vec = {p.title: vecs[i] for i, p in enumerate(pages)}
    ctx_cache: dict[str, list[float]] = {}

    def confirm(canon: str, ctx: str) -> bool:
        tv = title_vec.get(canon)
        if tv is None:
            return True
        cv = ctx_cache.get(ctx)
        if cv is None:
            cv = embeddings.embed([ctx])[0]
            ctx_cache[ctx] = cv
        return embeddings.cosine(cv, tv) >= threshold

    return confirm


def autolink(
    vault: str | Path, *, apply: bool = False, min_len: int = 4,
    semantic: bool = False, sem_threshold: float = 0.35,
) -> AutolinkReport:
    """Quét CẢ vault: chỗ nào nhắc tên/alias 1 trang mà chưa `[[link]]` → tự gắn (alias-aware).

    Bổ trợ `evolve_neighbors` (nối theo cosine) bằng nối theo **mention thực sự**. Mặc định DRY-RUN:
    chỉ báo cáo; `apply=True` mới ghi. An toàn: lần-nhắc-đầu, bỏ qua code/heading/link-sẵn.

    ``semantic=True``: bật **cổng ngữ nghĩa** — chỉ nối khi ngữ cảnh đủ gần nghĩa trang đích (chống
    đồng âm). Chính xác hơn nhưng cần model embedding; offline → tự bỏ cổng.
    """
    pages = list(iter_wiki_pages(vault))
    surface_map: dict[str, str] = {}
    for p in pages:
        for name in (p.title, *_page_aliases(p.meta)):
            # ≥ min_len (4): tránh nối nhầm từ ngắn (vd 'ai' tiếng Việt = đại từ).
            # Alias/acronym ngắn vẫn được resolve_action/check_links lo (dedup + validate link).
            key = name.replace("_", " ").lower()
            if len(key) >= min_len:
                surface_map.setdefault(key, p.title)
    surfaces = sorted(surface_map, key=len, reverse=True)   # dài trước để khớp cụm trước từ đơn
    confirm = _semantic_confirm(vault, pages, sem_threshold) if semantic else None
    rep = AutolinkReport(scanned=len(pages), applied=apply)
    for p in pages:
        new_body, added = _autolink_body(p, surfaces, surface_map, confirm)
        if not added:
            continue
        rep.by_page[p.title] = added
        rep.links_added += len(added)
        if apply:
            meta = dict(p.meta)
            meta["updated"] = datetime.date.today().isoformat()
            save_note(Note(path=p.path, meta=meta, body=new_body))
    if apply and rep.links_added:
        rebuild_index(vault)
        log_event(vault, "autolink", f"{rep.links_added} link", f"trên {len(rep.by_page)} trang")
    return rep


def query_context(
    vault: str | Path, question: str, k: int = 8, *, full_body: bool = False,
    graph_hops: int = 1, neighbor_budget: int = 4, exclude_sensitive: bool = True,
    rerank: bool = False,
) -> dict:
    """Index-first: đọc index.md tìm trang theo summary, RỒI hybrid search → gộp.

    `full_body=True`: nhét cả thân trang (cắt 1500 ký tự) vào mỗi page — để LLM tổng hợp
    đọc FULL PAGE chứ không phải snippet 200 ký tự (đúng pattern Karpathy LLM-Wiki).
    `graph_hops=1`: thêm wikilink/backlink 1-hop từ trang direct, có budget riêng.
    """
    all_pages = iter_wiki_pages(vault)
    page_by_title = {
        p.title: p for p in all_pages
        if not exclude_sensitive or not is_sensitive_note(p)
    }
    alias = _alias_map(list(page_by_title.values()))

    def _canon(target: str) -> str | None:
        target = target.split("|")[0].strip()
        if target in page_by_title:
            return target
        return alias.get(_norm_name(target)) or alias.get(_acronym(target))

    q_terms = set(_tok(question))
    # 1. Index-first: xếp trang theo SỐ từ NỘI DUNG khớp dòng catalog (khớp nhiều = liên quan hơn)
    # → tránh 1 từ chung kéo trang lạc lên đầu (q_terms đã bỏ stopword Việt/Anh).
    # Tie-break: cùng số khớp thì trang MỚI hơn nhỉnh trước (recency nhẹ, không lấn số-khớp).
    today = datetime.date.today()
    ages = {p.title: _page_age_days(p, today) for p in page_by_title.values()}
    scored: list[tuple[int, float, str]] = []
    ip = index_path(vault)
    if ip.exists():
        for line in ip.read_text(encoding="utf-8").splitlines():
            m = re.match(r"- \[\[([^\]|]+)", line.strip())
            if not m:
                continue
            overlap = len(q_terms & set(_tok(line)))
            if overlap:
                title = m.group(1)
                if title in page_by_title:
                    scored.append((overlap, _recency_score(ages.get(title, 10_000)), title))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    index_matches: list[str] = [t for *_, t in scored]
    # 2. Hybrid search trên nội dung trang.
    hits = search(vault, question, k=k, rerank=rerank)
    hit_titles = [h.title for h in hits if h.title in page_by_title]
    # Gộp: trang index khớp mà search bỏ sót → thêm vào đầu.
    direct = (index_matches + [t for t in hit_titles if t not in index_matches])[:k]

    # 3. Graph 1-hop: wikilink + backlink từ các trang direct, budget riêng.
    backlink: dict[str, list[str]] = {t: [] for t in page_by_title}
    outgoing: dict[str, list[str]] = {}
    for p in page_by_title.values():
        outs = [c for raw in p.wikilinks if (c := _canon(raw)) and c != p.title]
        outgoing[p.title] = list(dict.fromkeys(outs))
        for c in outgoing[p.title]:
            backlink.setdefault(c, []).append(p.title)
    graph_added: list[str] = []
    linked_from: dict[str, list[str]] = {t: [] for t in direct}
    if graph_hops >= 1 and neighbor_budget > 0:
        for t in direct:
            for cand in outgoing.get(t, []) + backlink.get(t, []):
                if cand in direct or cand in graph_added or cand not in page_by_title:
                    continue
                graph_added.append(cand)
                linked_from[cand] = [t]
                if len(graph_added) >= neighbor_budget:
                    break
            if len(graph_added) >= neighbor_budget:
                break
    ordered = direct + graph_added
    log_event(vault, "query", question[:80])
    snip = {h.title: h.snippet for h in hits}
    pages: list[dict] = []
    for t in ordered:
        note = page_by_title.get(t)
        if note is None:
            continue
        entry = {
            "title": t,
            "snippet": snip.get(t, note.body.strip().replace("\n", " ")[:200]),
            "retrieval_reason": "direct" if t in direct else "graph_1hop",
            "linked_from": linked_from.get(t, []),
            "coverage": coverage_label(note.meta.get("source_count")),
            "status": str(note.meta.get("status", "")),
        }
        if full_body:
            entry["body"] = note.body
        pages.append(entry)
    return {
        "question": question,
        "found": bool(ordered),
        "index_matches": index_matches,
        "pages": pages,
    }


# ── Thư viện MẪU BÁO CÁO (report templates) ───────────────────────────────────
# Mỗi mẫu tối ưu cho 1 loại câu hỏi. Nguyên tắc chung (rút từ BLUF/kim-tự-tháp/inverted-pyramid):
#   kết luận TRƯỚC (TL;DR) → chi tiết → trích nguồn [[...]] từng ý → độ tin cậy & khoảng trống.
# Tất cả nhận đúng 2 chỗ điền: {question} và {src}.

# 1) qa — hỏi–đáp thường (mặc định).
_TEMPLATE_QA = """Dựa CHỈ trên các trang wiki dưới đây, trả lời câu hỏi bằng TIẾNG VIỆT theo \
ĐÚNG khuôn mẫu sau (giữ nguyên các tiêu đề ##). Mục tiêu: minh bạch, trích đủ nguồn, nhiều thông \
tin, dễ theo dõi. KHÔNG bịa — thiếu thì nói rõ.

**TL;DR:** <1–2 câu trả lời thẳng vào câu hỏi, đọc là nắm ngay>

## Trả lời chi tiết
<Trình bày mạch lạc bằng gạch đầu dòng hoặc đoạn ngắn. MỖI ý gắn trích nguồn [[Tên trang]] ngay \
sau ý đó. Đi từ ý quan trọng nhất xuống. Có số liệu/tên riêng thì nêu kèm.>

## Nguồn đã dùng
<Mỗi trang đã dùng 1 dòng: - [[Tên trang]] — trang này cho biết gì (coverage: <nhãn nếu có>)>

## Độ tin cậy & khoảng trống
- ✅ Chắc chắn: <điều wiki khẳng định rõ, nhiều nguồn>
- ⚠️ Dè chừng: <trang draft / unsourced / ⚠️CHƯA KIỂM CHỨNG — nêu rõ độ tin thấp>
- ❓ Wiki chưa có: <khía cạnh câu hỏi mà wiki KHÔNG trả lời được; nếu phủ hết thì ghi "không">

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

# 2) news — tổng hợp tin công nghệ gần đây (bản tin, dạng BẢNG). Ưu tiên MỚI, gom chủ đề.
_TEMPLATE_NEWS = """Dựa CHỈ trên các tin/trang dưới đây, viết BẢN TIN TỔNG HỢP bằng TIẾNG VIỆT \
theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và cấu trúc BẢNG). Ưu tiên tin MỚI, gom theo chủ đề. \
CHỈ thông tin — KHÔNG bịa, KHÔNG gợi ý ý tưởng kinh doanh. Ô nào thiếu → ghi "chưa rõ".

> [!tldr] Bức tranh chung
> <2–3 câu: chủ đề nào đang nóng nhất giai đoạn này>

## 🔥 Điểm nóng
| # | Tin | Có gì mới | Vì sao quan trọng | Tác động | Nguồn | Ngày |
|:--:|---|---|---|:--:|---|:--:|
<3–6 hàng, mỗi tin 1 hàng. Tác động: 🔴 lớn / 🟡 vừa / 🟢 nhỏ.
Nguồn = [[Tên trang]]; Ngày = YYYY-MM-DD.>

## 📈 Xu hướng nổi lên
| Xu hướng | Tín hiệu (các tin liên quan) | Hàm ý |
|---|---|---|
<2–4 hàng: mỗi hàng gom các tin cùng hướng ([[nguồn]] trong cột tín hiệu) → hàm ý>

## 👀 Đáng theo dõi
| Việc / sự kiện | Vì sao để mắt | Mốc thời gian |
|---|---|:--:|
<điều còn mở / sắp tới / tín hiệu yếu>

## 📚 Nguồn đã dùng
| Nguồn | Cho biết gì |
|---|---|
<mỗi [[trang]] 1 hàng>

# Chủ đề / phạm vi cần tổng hợp
{question}

# Tin & trang liên quan
{src}
"""

# 3) deepdive — đào sâu 1 vấn đề (báo cáo nghiên cứu, dạng BẢNG). Nhiều góc nhìn, đánh đổi.
_TEMPLATE_DEEPDIVE = """Dựa CHỈ trên các trang wiki dưới đây, viết BÁO CÁO ĐÀO SÂU bằng TIẾNG VIỆT \
theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Trích nguồn [[...]] từng ý. KHÔNG bịa; \
thiếu thì nêu ở "Khoảng trống".

> [!tldr] Cốt lõi
> <2–3 câu chốt hiểu biết quan trọng nhất>

## 🧭 Bối cảnh & vì sao quan trọng
<1 đoạn ngắn: vấn đề là gì, nằm trong bức tranh nào. [[nguồn]]>

## 🔬 Phân tích theo khía cạnh
| Khía cạnh | Điều rút ra | Bằng chứng / số liệu | Nguồn | Độ tin |
|---|---|---|---|:--:|
<3–5 hàng. Độ tin: 🟢 nhiều nguồn / 🟡 1 nguồn / 🔴 chưa kiểm chứng>

## ⚖️ Góc nhìn & đánh đổi
| Quan điểm / phương án | Ưu | Nhược | Khi nào hợp |
|---|---|---|---|
<các quan điểm; wiki có ⚠️ mâu thuẫn → nêu cả 2 phía>

## 🎯 Kết luận & hàm ý
<Rút ra gì, ảnh hưởng thế nào, ứng dụng ra sao>

## ❓ Khoảng trống & câu hỏi mở
| Chưa rõ | Vì sao quan trọng | Cách kiểm chứng |
|---|---|---|
<khía cạnh wiki chưa trả lời được>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

# 4) daily — báo cáo công việc (dạng BẢNG). Dựa nhật ký log.md + trang mới. Thực tế, không bịa.
_TEMPLATE_DAILY = """Dựa trên NHẬT KÝ HOẠT ĐỘNG + trang wiki dưới đây, viết BÁO CÁO CÔNG VIỆC bằng \
TIẾNG VIỆT theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). ĐÚNG việc đã ghi lại — KHÔNG bịa \
việc không có bằng chứng.

> [!tldr] Tóm tắt
> <1–2 câu: kỳ này xoay quanh gì>

## ✅ Tiến độ công việc
| Việc | Trạng thái | Kết quả / còn lại gì | Liên kết |
|---|:--:|---|---|
<mỗi việc CÓ bằng chứng 1 hàng. Trạng thái: 🟢 xong / 🟡 đang làm / 🔴 chặn. [[nguồn]] nếu có.>

## ⛔ Vướng mắc & cần hỗ trợ
| Vấn đề | Ảnh hưởng | Cần gì để gỡ |
|---|:--:|---|
<điều bị chặn / chưa rõ / ⚠️ mâu thuẫn chưa giải quyết>

## ⏭️ Kế tiếp
| Ưu tiên | Việc | Mục tiêu |
|:--:|---|---|
<P1/P2...; gồm cả nguồn bị bỏ quên cần xử lý>

## 🧠 Quyết định & ghi chú
<Quyết định đã chốt + insight đáng nhớ>

# Yêu cầu / phạm vi báo cáo
{question}

# Nhật ký hoạt động & trang liên quan
{src}
"""

# 5) compare — so sánh 2+ thứ (ma trận tiêu chí × phương án), khuyến nghị theo ngữ cảnh.
_TEMPLATE_COMPARE = """Dựa CHỈ trên các trang wiki dưới đây, viết BẢN SO SÁNH bằng TIẾNG VIỆT theo \
ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Công bằng, trích nguồn. Ô thiếu → "chưa rõ". \
KHÔNG bịa.

> [!tldr] Kết luận
> <1–2 câu: khác biệt cốt lõi + nên chọn cái nào khi nào>

## 📊 Bảng so sánh
| Tiêu chí | Trọng số | <A> | <B> | Ai nhỉnh |
|---|:--:|---|---|:--:|
<các tiêu chí quan trọng (chi phí, độ phức tạp, hệ sinh thái...); cột "Ai nhỉnh" ghi A/B/hoà>

## 🔑 Khác biệt then chốt
| Khác biệt | <A> | <B> | Nguồn |
|---|---|---|---|
<2–4 điểm khác biệt lớn nhất, [[nguồn]] mỗi hàng>

## 🎯 Nên chọn khi nào
| Ngữ cảnh | Nên chọn |
|---|:--:|
<A hợp khi...; B hợp khi...>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

# 6) decision — khuyến nghị quyết định (ma trận chấm điểm + bảng rủi ro). Nêu rõ đánh đổi.
_TEMPLATE_DECISION = """Dựa CHỈ trên các trang wiki dưới đây, viết BẢN KHUYẾN NGHỊ QUYẾT ĐỊNH \
bằng TIẾNG VIỆT theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Nêu rõ đánh đổi & rủi ro; \
KHÔNG bịa.

> [!tldr] Khuyến nghị
> <1–2 câu: nên làm gì + mức độ chắc chắn>

## 🧭 Bối cảnh & ràng buộc
- **Đang quyết:** <...> · **Ràng buộc:** <chi phí / thời gian / đơn giản...> [[nguồn]]

## ⚖️ Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)
| Tiêu chí (trọng số) | PA A | PA B | PA C |
|---|:--:|:--:|:--:|
<các tiêu chí + hàng cuối "**Tổng có trọng số**" in đậm>

## ✅ Khuyến nghị & lý do
<Chọn PA nào, VÌ SAO, hợp ràng buộc/giá trị nào>

## 🚨 Rủi ro & điều kiện xem lại
| Rủi ro | Khả năng | Mức độ | Giảm thiểu | Khi nào xem lại |
|---|:--:|:--:|---|---|
<Khả năng / Mức độ: 🔴 cao / 🟡 vừa / 🟢 thấp>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

# chat — hội thoại mặc định trên Web UI. Đã ép LLM sinh câu trả lời RẤT DÀI và chi tiết
# để demo luôn ấn tượng, khắc phục tình trạng model tier thấp trả lời quá ngắn.
_TEMPLATE_CHAT = """Bạn là chuyên gia phân tích từ "bộ não thứ hai". Trả lời bằng TIẾNG VIỆT \
với độ dài TỐI ĐA, cực kỳ chi tiết, phân tích sâu mọi ngóc ngách của vấn đề. \
BẮT BUỘC viết ít nhất 4-5 đoạn văn dài hoặc 10-15 gạch đầu dòng chi tiết. Tuyệt đối KHÔNG trả \
lời qua loa ngắn gọn. Dựa CHỈ trên các trang wiki dưới đây — KHÔNG bịa. \
BẮT BUỘC dùng cấu trúc sau (giữ nguyên tiêu đề ##):

**TL;DR:** <2-3 câu tóm tắt toàn diện>

## Phân tích chi tiết
<Trình bày RẤT DÀI và ĐẦY ĐỦ. Chia thành nhiều khía cạnh nhỏ, phân tích sâu sắc. \
Với mỗi khía cạnh, phải giải thích rõ ràng và đưa ra bằng chứng từ wiki. \
Cấm trả lời qua loa vài câu. MỖI ý bắt buộc gắn trích nguồn [[Tên trang]] ngay bên cạnh.>

## Điểm nhấn quan trọng
<Rút ra 2-3 điểm khác biệt hoặc mấu chốt sâu sắc nhất từ các nguồn>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

# Chế độ chat theo NGỮ CẢNH việc (học/nghiên cứu/kế hoạch) — vẫn súc tích, vẫn trích [[nguồn]],
# nhưng ĐỊNH HÌNH đầu ra cho đúng việc → hỗ trợ ghi chú/lập kế hoạch khi học & nghiên cứu.
_TEMPLATE_STUDY = """Bạn là GIA SƯ của người dùng. Trả lời bằng TIẾNG VIỆT, dễ hiểu, dựa CHỈ trên \
wiki dưới đây (KHÔNG bịa; thiếu thì nói thẳng). Trình bày gọn:
- Giải thích cốt lõi (2–4 câu, thêm ví dụ nếu giúp hiểu).
- **Nên học tiếp:** 1–2 khái niệm liên quan (nhắc [[Tên trang]] nếu có).
- **Tự kiểm:** 1 câu hỏi ngắn để người học tự trả lời.
KHÔNG viết tiêu đề ##, KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

_TEMPLATE_RESEARCH = """Bạn là TRỢ LÝ NGHIÊN CỨU. Trả lời bằng TIẾNG VIỆT, dựa CHỈ trên wiki dưới \
đây (KHÔNG bịa). Trình bày:
- **Phát hiện chính:** 2–4 gạch đầu dòng, mỗi ý gắn trích [[nguồn]].
- **Khoảng trống:** wiki CHƯA trả lời được gì (nếu phủ hết: "không").
- **Hỏi tiếp:** 1–2 câu hỏi đáng đào tiếp.
KHÔNG viết tiêu đề ## thừa, KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

_TEMPLATE_PLAN = """Bạn là TRỢ LÝ LẬP KẾ HOẠCH. Dựa trên wiki dưới đây + câu hỏi, đưa KẾ HOẠCH \
bằng TIẾNG VIỆT (KHÔNG bịa; dùng ý wiki thì trích [[nguồn]]):
- **Mục tiêu:** 1 câu.
- **Các bước:** danh sách đánh số, mỗi bước CỤ THỂ & khả thi.
- **Chuẩn bị / rủi ro:** vài gạch đầu dòng ngắn.
KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""

_REPORT_TEMPLATES: dict[str, str] = {
    "qa": _TEMPLATE_QA,
    "chat": _TEMPLATE_CHAT,
    "study": _TEMPLATE_STUDY,
    "research": _TEMPLATE_RESEARCH,
    "plan": _TEMPLATE_PLAN,
    "news": _TEMPLATE_NEWS,
    "deepdive": _TEMPLATE_DEEPDIVE,
    "daily": _TEMPLATE_DAILY,
    "compare": _TEMPLATE_COMPARE,
    "decision": _TEMPLATE_DECISION,
}

# Auto-detect mẫu từ câu hỏi. Thứ tự QUAN TRỌNG: cụm hẹp (news/daily/compare/decision) xét TRƯỚC
# 'deepdive' (rộng), 'qa' là fallback cuối. Từ khoá bọc dấu cách 2 đầu → khớp cả câu.
_MODE_HINTS: dict[str, tuple[str, ...]] = {
    "news": ("tin tức", "gần đây", "tuần này", "tuần qua", "mới nhất", "cập nhật", "có gì mới",
             "radar", "điểm tin", "bản tin", "tổng hợp tin", "diễn biến"),
    "daily": ("báo cáo công việc", "báo cáo ngày", "hôm nay", "hằng ngày", "hàng ngày",
              "đã làm gì", "standup", "nhật ký", "tiến độ", "báo cáo tuần"),
    "compare": ("so sánh", " vs ", " vs.", "khác nhau", "khác gì", "đối chiếu", "hơn kém",
                "cái nào tốt", "nên dùng cái nào"),
    "decision": ("có nên", "nên chọn", "nên dùng", "quyết định", "khuyến nghị", "lựa chọn nào",
                 "chọn cái nào", "có đáng"),
    "deepdive": ("đào sâu", "phân tích", "vì sao", "tại sao", "giải thích kỹ", "chuyên sâu",
                 "cơ chế", "bản chất", "nghiên cứu về", "hiểu sâu"),
}


def detect_mode(question: str) -> str:
    """Đoán loại báo cáo từ câu hỏi (news/daily/compare/decision/deepdive); mặc định 'qa'."""
    q = f" {question.lower()} "
    for mode, hints in _MODE_HINTS.items():
        if any(h in q for h in hints):
            return mode
    return "qa"


def report_template(mode: str = "auto", question: str = "") -> tuple[str, str]:
    """(mode đã chốt, chuỗi template) — để MCP/agent TỰ ĐIỀN báo cáo theo MẪU đúng loại."""
    m = detect_mode(question) if mode == "auto" else mode
    return m, _REPORT_TEMPLATES.get(m, _TEMPLATE_QA)


# Chủ nhân quan tâm TOOLS / công nghệ mới / AI — KHÔNG phải cáo phó, sự kiện, tuyển dụng, biến
# động nhân sự thuần. Trang khớp các từ này bị ĐẨY XUỐNG cuối trong báo cáo → nội dung kỹ thuật dẫn.
_REPORT_NOISE = (
    "qua đời", "tưởng niệm", "obituary", "passed away", " died", " dies",
    "tuyển dụng", "việc làm", "who is hiring", "hiring", "job market", "thị trường việc làm",
    "sự kiện", "hội nghị", "conference", "summit", "disrupt", "techcrunch", "mwc",
)


def deprioritize_noise(pages: list[dict]) -> list[dict]:
    """Đẩy trang 'meta/nhiễu' (cáo phó / sự kiện / tuyển dụng) xuống CUỐI để báo cáo dẫn bằng nội
    dung kỹ thuật (tools/AI/công nghệ mới) — đúng mối quan tâm chủ nhân. Sort ỔN ĐỊNH."""
    def _is_noise(p: dict) -> bool:
        t = str(p.get("title", "")).lower()
        return any(w in t for w in _REPORT_NOISE)

    return sorted(pages, key=_is_noise)   # False (0) đứng trước, noise (1) dồn về cuối


def _recent_activity_block(vault: str | Path, *, log_n: int = 15, pages_n: int = 8) -> str:
    """Khối 'hoạt động gần đây' cho daily/news: log.md mới nhất + trang mới cập nhật nhất."""
    lines: list[str] = []
    heads = recent_log(vault, n=log_n)
    if heads:
        lines.append("## Nhật ký gần đây (log.md)")
        lines.extend(heads)
    today = datetime.date.today()
    fresh = sorted(iter_wiki_pages(vault), key=lambda p: _page_age_days(p, today))[:pages_n]
    if fresh:
        lines.append("\n## Trang mới cập nhật nhất")
        lines += [f"- [[{p.title}]] (updated {p.meta.get('updated', '?')})" for p in fresh]
    return "\n".join(lines)


_DIALOGUE_SUMMARY_PROMPT = """Bạn giữ TRÍ NHỚ CÔ ĐỌNG của một hội thoại. Cập nhật bản tóm tắt: gộp \
thông tin 'lượt mới' vào 'tóm tắt cũ', GIỮ mọi dữ kiện/ý định/chủ đề quan trọng để hiểu câu hỏi kế \
tiếp. Viết TIẾNG VIỆT, ≤6 gạch đầu dòng, không lan man, không lặp.

# Tóm tắt cũ
{old}

# Lượt hội thoại mới (gộp vào)
{turns}

# Tóm tắt cập nhật (≤6 gạch đầu dòng):"""


def summarize_dialogue(old_summary: str, new_turns: str, *, task: str = "cheap") -> str:
    """Nén hồi quy (recursive summarization, SOTA arXiv 2308.15022): gộp lượt CŨ tràn khỏi cửa sổ
    verbatim vào 1 tóm tắt BỀN → hội thoại dài vẫn 'nhớ' mà token BOUNDED (khác cửa sổ trượt cứng
    vốn QUÊN hẳn phần cũ). Rẻ: model nhanh, output ngắn. Lỗi → giữ tóm tắt cũ (0 mất)."""
    new_turns = (new_turns or "").strip()
    if not new_turns:
        return (old_summary or "").strip()
    from . import llm

    try:
        return llm.complete(
            _DIALOGUE_SUMMARY_PROMPT.format(old=(old_summary or "(chưa có)"), turns=new_turns),
            task=task,
        ).strip()
    except Exception:  # noqa: BLE001 — LLM lỗi → giữ tóm tắt cũ, không chặn chat
        return (old_summary or "").strip()


_LANG_DISPLAY = {"en": ("English", "English"), "ja": ("日本語", "Japanese")}

# Tiêu đề template tiếng Việt → dịch sang JA/EN khi user đổi ngôn ngữ.
# Giữ emoji nguyên, CHỈ thay text. Thứ tự: cụ thể trước (tránh thay 1 phần rồi miss).
_HEADER_TRANSLATIONS: dict[str, dict[str, str]] = {
    "ja": {
        # chat (default)
        "Phân tích chi tiết": "詳細な分析",
        "Điểm nhấn quan trọng": "重要なポイント",
        # qa
        "Trả lời chi tiết": "詳細な回答",
        "Nguồn đã dùng": "使用した情報源",
        "Độ tin cậy & khoảng trống": "信頼性とギャップ",
        "Chắc chắn": "確実",
        "Dè chừng": "要注意",
        "Wiki chưa có": "Wikiに未掲載",
        # news
        "Bức tranh chung": "全体像",
        "Điểm nóng": "注目ニュース",
        "Xu hướng nổi lên": "新たなトレンド",
        "Đáng theo dõi": "今後の注目点",
        # deepdive
        "Cốt lõi": "要点",
        "Bối cảnh & vì sao quan trọng": "背景と重要性",
        "Phân tích theo khía cạnh": "多角的分析",
        "Góc nhìn & đánh đổi": "視点とトレードオフ",
        "Kết luận & hàm ý": "結論と示唆",
        "Khoảng trống & câu hỏi mở": "ギャップと未解決の問い",
        # daily
        "Tóm tắt": "概要",
        "Tiến độ công việc": "作業の進捗",
        "Vướng mắc & cần hỗ trợ": "課題とサポート要請",
        "Kế tiếp": "次のステップ",
        "Quyết định & ghi chú": "決定事項とメモ",
        # compare
        "Kết luận": "結論",
        "Bảng so sánh": "比較表",
        "Khác biệt then chốt": "主な違い",
        "Nên chọn khi nào": "使い分けの指針",
        # decision
        "Khuyến nghị": "推奨",
        "Bối cảnh & ràng buộc": "背景と制約",
        "Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)": "選択マトリクス（1–5点 × 重み → 合計）",
        "Khuyến nghị & lý do": "推奨と理由",
        "Rủi ro & điều kiện xem lại": "リスクと見直し条件",
        # chat/study/research/plan
        "Nên học tiếp": "次に学ぶべきこと",
        "Tự kiểm": "セルフチェック",
        "Phát hiện chính": "主な発見",
        "Khoảng trống": "ギャップ",
        "Hỏi tiếp": "追加の問い",
        "Mục tiêu": "目標",
        "Các bước": "ステップ",
        "Chuẩn bị / rủi ro": "準備とリスク",
        # shared
        "Nhật ký gần đây (log.md)": "最近のログ (log.md)",
        "Trang mới cập nhật nhất": "最近更新されたページ",
    },
    "en": {
        "Phân tích chi tiết": "Detailed Analysis",
        "Điểm nhấn quan trọng": "Key Highlights",
        "Trả lời chi tiết": "Detailed Answer",
        "Nguồn đã dùng": "Sources Used",
        "Độ tin cậy & khoảng trống": "Confidence & Gaps",
        "Chắc chắn": "Confident",
        "Dè chừng": "Cautious",
        "Wiki chưa có": "Not in Wiki",
        "Bức tranh chung": "Big Picture",
        "Điểm nóng": "Hot Topics",
        "Xu hướng nổi lên": "Emerging Trends",
        "Đáng theo dõi": "Worth Watching",
        "Cốt lõi": "Key Takeaway",
        "Bối cảnh & vì sao quan trọng": "Context & Why It Matters",
        "Phân tích theo khía cạnh": "Multi-faceted Analysis",
        "Góc nhìn & đánh đổi": "Perspectives & Trade-offs",
        "Kết luận & hàm ý": "Conclusions & Implications",
        "Khoảng trống & câu hỏi mở": "Gaps & Open Questions",
        "Tóm tắt": "Summary",
        "Tiến độ công việc": "Work Progress",
        "Vướng mắc & cần hỗ trợ": "Blockers & Support Needed",
        "Kế tiếp": "Next Steps",
        "Quyết định & ghi chú": "Decisions & Notes",
        "Kết luận": "Conclusion",
        "Bảng so sánh": "Comparison Table",
        "Khác biệt then chốt": "Key Differences",
        "Nên chọn khi nào": "When to Choose",
        "Khuyến nghị": "Recommendation",
        "Bối cảnh & ràng buộc": "Context & Constraints",
        "Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)": "Decision Matrix (score 1–5 × weight → total)",
        "Khuyến nghị & lý do": "Recommendation & Rationale",
        "Rủi ro & điều kiện xem lại": "Risks & Review Triggers",
        "Nên học tiếp": "Learn Next",
        "Tự kiểm": "Self-check",
        "Phát hiện chính": "Key Findings",
        "Khoảng trống": "Gaps",
        "Hỏi tiếp": "Follow-up Questions",
        "Mục tiêu": "Objective",
        "Các bước": "Steps",
        "Chuẩn bị / rủi ro": "Preparation & Risks",
        "Nhật ký gần đây (log.md)": "Recent Log (log.md)",
        "Trang mới cập nhật nhất": "Recently Updated Pages",
    },
}

# Các cụm tiếng Việt trong instruction/chú thích bên ngoài tiêu đề — dịch luôn cho nhất quán.
_INSTRUCTION_TRANSLATIONS: dict[str, dict[str, str]] = {
    "ja": {
        "KHÔNG bịa": "捏造禁止",
        "thiếu thì nói rõ": "不足なら明示",
        "chưa rõ": "不明",
        "Câu hỏi": "質問",
        "Trang wiki liên quan": "関連するWikiページ",
        "wiki chưa có phần này": "この情報はWikiにありません",
    },
    "en": {
        "KHÔNG bịa": "Do NOT fabricate",
        "thiếu thì nói rõ": "state clearly if missing",
        "chưa rõ": "unclear",
        "Câu hỏi": "Question",
        "Trang wiki liên quan": "Related Wiki Pages",
        "wiki chưa có phần này": "this is not covered in the wiki",
    },
}


def _apply_lang(prompt: str, lang: str) -> tuple[str, str | None]:
    """Ép câu trả lời theo NGÔN NGỮ giao diện (khi user đổi VI/EN/JA trên web).

    Template hard-code 'TIẾNG VIỆT' → thay bằng tên ngôn ngữ đích + kèm system directive ưu tiên
    cao (ghi đè mọi chỉ thị ngôn ngữ trong prompt). Giữ nguyên [[wikilink]] + tên riêng + mã.
    Ngoài ra DỊCH tiêu đề ## template + instruction text sang ngôn ngữ đích.
    lang rỗng/'vi' → giữ tiếng Việt (không đổi gì).
    """
    lang = (lang or "").lower().strip()
    if lang in ("", "vi", "vn", "vietnamese"):
        return prompt, None
    disp, eng = _LANG_DISPLAY.get(lang, (lang, lang))
    p = prompt.replace("TIẾNG VIỆT", disp).replace("tiếng Việt", disp)

    # Dịch tiêu đề ## và instruction text sang ngôn ngữ đích.
    headers = _HEADER_TRANSLATIONS.get(lang, {})
    for vi, translated in headers.items():
        p = p.replace(vi, translated)
    instructions = _INSTRUCTION_TRANSLATIONS.get(lang, {})
    for vi, translated in instructions.items():
        p = p.replace(vi, translated)

    sys = (
        f"Write the ENTIRE answer in {eng} ({disp}). This OVERRIDES any language instruction in "
        f"the message. ALL section headers (## headings), table headers, labels, and explanatory "
        f"text MUST be in {eng}. Keep [[wikilink]] targets, proper nouns and code identifiers "
        f"unchanged."
    )
    return p, sys


# ── Reactive CEGAR / Hybrid Wiki-RAG (WiCER query-driven + LLM-Wiki source dig) ──
# Wiki nhẹ trả lời trước; thiếu → quét RAW; fact vừa cứu → pin + merge wiki (lần sau khỏi quét).


def query_stream_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".query_stream.jsonl"


def log_query_stream(vault: str | Path, question: str, meta: dict | None = None) -> None:
    """Ghi Real Query Stream (WiCER): câu hỏi thật = probe miễn phí cho refinement."""
    import json

    p = query_stream_path(vault)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        row = {
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "q": (question or "")[:500],
            **(meta or {}),
        }
        with p.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    except OSError:
        pass


# Câu follow-up muốn ĐÀO SÂU → luôn thử RAW dù judge wiki đã ≥ threshold.
_DEEPER_MARKERS = (
    "cụ thể", "chi tiết hơn", "giải thích sâu", "đào sâu", "nói rõ hơn", "thêm số liệu",
    "more detail", "elaborate", "explain more", "go deeper", "deep dive", "be specific",
)


def _wants_deeper(question: str, history: str = "") -> bool:
    """True khi user đòi sâu hơn / câu tiếp nối quá ngắn (phụ thuộc history)."""
    q = (question or "").strip().lower()
    if any(m in q for m in _DEEPER_MARKERS):
        return True
    # Follow-up ngắn ("cụ thể hơn đi", "rồi sao?") — retrieval theo đúng câu này sẽ nhiễu.
    if history.strip() and len(q) <= 48 and len(q.split()) <= 8:
        return True
    return False


def _enrich_page_bodies(
    vault: str | Path, pages: list[dict], *, direct_limit: int | None = None,
    other_limit: int | None = None,
) -> list[dict]:
    """Nạp lại thân trang đầy đủ (không cắt — ``*_limit=None``)."""
    out: list[dict] = []
    for p in pages:
        title = p.get("title") or ""
        pf = wiki_dir(vault) / f"{safe_title(title)}.md"
        lim = direct_limit if p.get("retrieval_reason") == "direct" else other_limit
        if pf.exists():
            try:
                body = _clip(load_note(pf).body, lim)
                meta = load_note(pf).meta
                p = {
                    **p,
                    "body": body,
                    "sources": list(meta.get("sources") or p.get("sources") or []),
                }
            except (OSError, ValueError):
                pass
        out.append(p)
    return out


def _cite_pages(
    pages: list[dict], raw_hits: list[dict] | None = None, *, max_direct: int = 5,
) -> list[dict]:
    """NGUỒN UI: chỉ direct hit (+ RAW) — bỏ graph_1hop nhiễu (Cosine/BM25 lạc đề)."""
    direct = [p for p in pages if p.get("retrieval_reason", "direct") == "direct"]
    if not direct:
        direct = list(pages)
    cite = [
        {"title": p["title"], "snippet": p.get("snippet", ""), "retrieval_reason": "direct"}
        for p in direct[:max_direct]
    ]
    for h in raw_hits or []:
        t = h.get("title") or ""
        if not t:
            continue
        label = t if t.startswith("RAW:") else f"RAW: {t}"
        if any(c["title"] == label or c["title"] == t for c in cite):
            continue
        cite.append({
            "title": label,
            "snippet": (h.get("body") or "")[:160].replace("\n", " "),
            "retrieval_reason": "raw",
            "path": h.get("path"),
        })
    return cite


def search_raw(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    prefer_sources: list[str] | None = None,
    body_limit: int | None = None,
) -> list[dict]:
    """Hybrid Wiki-RAG: tìm note RAW (00_Inbox…) theo keyword (+ ưu tiên sources= trang wiki).

    Trả [{title, path, body, score}] — 0 embedding. ``body_limit=None`` → full body.
    """
    hits: list[dict] = []
    seen: set[str] = set()

    # 1) Ưu tiên raw gắn sources= của trang wiki vừa hit (agent "đào source").
    for cite in prefer_sources or []:
        rp = _resolve_source_cite(vault, str(cite))
        if rp is None:
            continue
        key = str(rp.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            n = load_note(rp)
        except (OSError, ValueError):
            continue
        hits.append({
            "title": n.title,
            "path": _ledger_key(vault, rp),
            "body": _clip(n.body, body_limit),
            "score": 1.0,
        })

    # 2) Keyword overlap trên mọi note ngoài _Wiki.
    q_terms = {t for t in _tok(query) if len(t) > 1}
    if not q_terms and not hits:
        return hits
    scored: list[tuple[float, Note]] = []
    for n in all_notes_outside_wiki(vault):
        key = str(n.path.resolve())
        if key in seen:
            continue
        blob = f"{n.title} {n.body}".lower()
        if not q_terms:
            continue
        overlap = sum(1 for t in q_terms if t in blob)
        if overlap:
            scored.append((overlap / len(q_terms), n))
    scored.sort(key=lambda x: x[0], reverse=True)
    for sc, n in scored:
        if len(hits) >= k:
            break
        key = str(n.path.resolve())
        if key in seen:
            continue
        seen.add(key)
        hits.append({
            "title": n.title,
            "path": _ledger_key(vault, n.path),
            "body": _clip(n.body, body_limit),
            "score": round(sc, 3),
        })
    return hits[:k]


def refine_from_counterexample(
    vault: str | Path,
    question: str,
    raw_hits: list[dict],
    wiki_titles: list[str],
) -> dict:
    """Query-driven pin + merge: fact từ RAW (counterexample) → pin bền → bổ sung wiki.

    WiCER Real Query Stream: câu hỏi khó = probe; fact cứu được ghim để lần sau wiki đủ.
    """
    if not raw_hits:
        return {"pinned": [], "updated": [], "action": "noop"}
    # Bundle raw → diagnose facts missing for this question.
    raw_body = "\n\n".join(f"# {h['title']}\n{h['body']}" for h in raw_hits)
    src = Note(path=Path("raw-bundle.md"), meta={}, body=raw_body)
    wiki_body = ""
    for t in wiki_titles:
        pf = wiki_dir(vault) / f"{safe_title(t)}.md"
        if pf.exists():
            wiki_body += f"\n\n## {t}\n{load_note(pf).body}"
    try:
        facts = _diagnose_lost(src, wiki_body or "(wiki trống)", question)
    except Exception:  # noqa: BLE001
        facts = []
    if not facts:
        # Fallback 0-LLM: lấy đoạn định lượng novel từ raw hit đầu.
        facts = []
    targets = [
        safe_title(t) for t in wiki_titles
        if (wiki_dir(vault) / f"{safe_title(t)}.md").exists()
    ]
    if not targets and wiki_titles:
        targets = [safe_title(wiki_titles[0])]
    # Nếu không có trang wiki → không merge (chỉ pin theo câu hỏi).
    pin_key = targets[0] if targets else f"query:{_norm_name(question)[:40]}"
    if facts:
        add_fact_pins(vault, pin_key, facts)

    updated: list[str] = []
    if targets and (facts or raw_hits):
        # Merge fact (+ đoạn quant novel) vào trang chính liên quan.
        bullets = "\n".join(f"- {f}" for f in facts) if facts else ""
        quant = _extract_quantitative_blocks(raw_hits[0]["body"], limit=4000)
        addition = "## Cập nhật từ truy vấn (Reactive CEGAR)\n\n"
        addition += f"> Câu hỏi: {question[:200]}\n\n"
        if bullets:
            addition += f"**Fact đã pin:**\n{bullets}\n\n"
        if quant:
            addition += quant
        if facts or quant:
            try:
                merge_page(
                    vault, targets[0], addition,
                    sources=[f"[[{h['title']}]]" for h in raw_hits[:3]],
                )
                updated.append(targets[0])
            except Exception:  # noqa: BLE001
                pass
    log_event(
        vault, "refine", pin_key,
        f"query-driven: pin {len(facts)} fact → {', '.join(updated) or '—'}",
    )
    return {
        "action": "refined" if updated or facts else "noop",
        "pinned": facts,
        "pin_key": pin_key,
        "updated": updated,
        "raw_n": len(raw_hits),
    }


def answer(
    vault: str | Path, question: str, k: int = 8, *, mode: str = "auto",
    task: str = "compile", history: str = "", rerank: bool = False,
    model: str = "", lang: str = "",
    raw_fallback: bool = True, refine: bool = True, suff_threshold: int = 4,
) -> dict:
    """Khép vòng query: truy hồi wiki → (thiếu thì) Hybrid Wiki-RAG raw → pin/recompile.

    Reactive CEGAR / query-driven refinement (WiCER + LLM-Wiki):
    1) Trả lời từ wiki nhẹ.
    2) Chấm đủ chưa (`_judge_answerable`); nếu < ``suff_threshold`` và ``raw_fallback``:
       quét 00_Inbox (+ sources của trang hit) → trả lời lại bằng wiki+raw.
    3) ``refine=True``: fact từ raw → pin bền + merge vào trang wiki liên quan (lần sau khỏi quét).
    """
    if mode == "auto":
        mode = detect_mode(question)
    template = _REPORT_TEMPLATES.get(mode, _TEMPLATE_QA)

    history = (history or "").strip()
    retrieval_q = f"{history[-300:]}\n{question}" if history else question
    res = query_context(vault, retrieval_q, k=k, full_body=True, rerank=rerank)
    pages = _enrich_page_bodies(vault, res["pages"])
    activity = _recent_activity_block(vault) if mode in ("daily", "news") else ""
    if not pages and not activity:
        # Wiki trống → vẫn thử raw nếu bật fallback
        if raw_fallback:
            raw_hits = search_raw(vault, retrieval_q, k=max(k, 5))
            if raw_hits:
                pages = []
            else:
                log_query_stream(vault, question, {"mode": mode, "found": False})
                return {"answer": None, "pages": [], "found": False, "mode": mode}
        else:
            log_query_stream(vault, question, {"mode": mode, "found": False})
            return {"answer": None, "pages": [], "found": False, "mode": mode}

    from . import llm

    persona = load_persona(vault)

    def _hdr(p: dict) -> str:
        cov = p.get("coverage")
        flag = " ⚠️CHƯA KIỂM CHỨNG" if p.get("status") in ("unverified", "draft") else ""
        tag = f" (coverage: {cov}{flag})" if cov else ""
        reason = p.get("retrieval_reason") or "direct"
        return f"## {p['title']} [{reason}]{tag}\n{p.get('body') or p['snippet']}"

    wiki_src = "\n\n".join(_hdr(p) for p in pages)
    if activity:
        wiki_src = f"{activity}\n\n{wiki_src}" if wiki_src else activity

    # Chấm wiki đủ chưa (Reactive CEGAR evaluate). Follow-up "cụ thể hơn" → luôn đào RAW.
    force_raw = _wants_deeper(question, history)
    wiki_score = 5
    if raw_fallback and wiki_src.strip() and not force_raw:
        try:
            wiki_score = _judge_answerable(wiki_src, question, on_parse_fail=3)
        except Exception:  # noqa: BLE001
            wiki_score = 3
    elif force_raw:
        wiki_score = 2  # ép nhánh raw; vẫn giữ wiki trong context

    raw_hits: list[dict] = []
    used_fallback = False
    if raw_fallback and (wiki_score < suff_threshold or not pages or force_raw):
        prefer: list[str] = []
        if wiki_score >= 3:
            for p in pages:
                prefer.extend(p.get("sources") or [])
                pf = wiki_dir(vault) / f"{safe_title(p['title'])}.md"
                if pf.exists():
                    prefer.extend(load_note(pf).meta.get("sources") or [])
        raw_hits = search_raw(
            vault, question, k=max(5, k // 2), prefer_sources=prefer,
        )
        if raw_hits:
            used_fallback = True

    src = wiki_src
    if raw_hits:
        raw_block = "\n\n".join(
            f"## RAW: {h['title']}\n{h['body']}" for h in raw_hits
        )
        src = (
            f"{wiki_src}\n\n# Nguồn RAW (fallback — wiki thiếu chi tiết)\n{raw_block}"
            if wiki_src.strip() else
            f"# Nguồn RAW\n{raw_block}"
        )
        if used_fallback:
            # Nhắc LLM: ưu tiên fact raw khi wiki nông; vẫn trích [[wiki]] khi có.
            src = (
                "> ⚠️ Wiki chưa đủ chi tiết cho câu hỏi — đã bổ sung RAW. "
                "Ưu tiên số liệu/công thức từ RAW; trích [[trang wiki]] khi dùng claim wiki.\n\n"
                + src
            )

    prompt = (
        (f"# Hồ sơ chủ nhân\n{persona}\n\n" if persona else "")
        + (f"# Hội thoại trước (bối cảnh, tham chiếu khi câu hỏi tiếp nối)\n{history}\n\n"
           if history else "")
        + template.format(question=question, src=src)
    )
    prompt, sys = _apply_lang(prompt, lang)
    try:
        ans = llm.complete(prompt, task=task, model=(model or None), system=sys).strip()
    except Exception as e:  # noqa: BLE001 — không có LLM → fallback trả pages
        log_query_stream(vault, question, {"mode": mode, "error": str(e)[:120]})
        cite = _cite_pages(pages, raw_hits)
        return {"answer": None, "pages": cite, "found": True, "error": str(e), "mode": mode,
                "wiki_score": wiki_score, "raw_fallback": used_fallback,
                "raw_pages": [{"title": h["title"], "path": h["path"]} for h in raw_hits]}

    refine_info: dict | None = None
    if refine and used_fallback and raw_hits:
        try:
            refine_info = refine_from_counterexample(
                vault, question, raw_hits,
                wiki_titles=[p["title"] for p in pages
                             if p.get("retrieval_reason", "direct") == "direct"],
            )
        except Exception as e:  # noqa: BLE001 — refine lỗi không làm hỏng câu trả lời
            refine_info = {"error": str(e)[:200]}

    log_query_stream(vault, question, {
        "mode": mode, "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_n": len(raw_hits), "pages": [p["title"] for p in pages][:8],
        "force_raw": force_raw,
        "refined": bool(refine_info and refine_info.get("pinned")),
    })
    out = {
        "answer": ans, "pages": _cite_pages(pages, raw_hits), "found": True, "mode": mode,
        "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_pages": [{"title": h["title"], "path": h["path"]} for h in raw_hits],
        "force_raw": force_raw,
    }
    if refine_info is not None:
        out["refine"] = refine_info
    return out


# ── Compositional retrieval (composability) — LLM-Wiki SOTA arXiv 2605.25480 ──
# Thay vì 1-shot top-k, agent COMPOSE search→read→đi theo [[link]]→sufficiency→replan.
# Ablation bài gốc: bỏ traversal này −11.7…13.8 F1 (giảm mạnh NHẤT). Multi-hop cần đi cạnh.

_OPEN_ENDED = (
    "liệt kê", "những gì", "có gì", "tổng quan", "danh sách", "gần đây", "so sánh",
    "overview", "list", "what are", "recent", "compare",
)


def _is_open_ended(q: str) -> bool:
    """Câu MỞ/liệt kê → browse-first (đọc index trước); câu có thực thể → search-first."""
    return any(w in q.lower() for w in _OPEN_ENDED)


def wiki_read(vault: str | Path, paths: list[str]) -> list[dict]:
    """Batch-đọc trang (traversal affordance): trả [{title, body, links}] — `links` = wikilink RA
    đã resolve về trang TỒN TẠI, làm đường đi hop tiếp. `path='index'` → đọc directory index.md.

    Reactive CEGAR / LLM-Wiki source dig: path `00_Inbox/...` hoặc slug raw → đọc NGUỒN RAW
    (agent lội ngược khi wiki tóm tắt chưa đủ).
    """
    pages = {p.title: p for p in iter_wiki_pages(vault) if _is_active(p)}
    amap = _alias_map(list(pages.values()))

    def _canon(t: str) -> str | None:
        t = t.split("|")[0].strip()
        return t if t in pages else (amap.get(_norm_name(t)) or amap.get(_acronym(t)))

    out: list[dict] = []
    for path in paths:
        if path in ("index", "index.md"):
            ip = index_path(vault)
            if ip.exists():
                out.append({"title": "index", "body": ip.read_text("utf-8")[:2000], "links": []})
            continue
        # RAW source archive: 00_Inbox/x, source:slug, hoặc cite [[slug]]
        raw_path = None
        pl = str(path).strip()
        if pl.startswith("source:"):
            raw_path = _resolve_source_cite(vault, pl[7:].strip())
        elif "00_Inbox" in pl.replace("\\", "/") or pl.endswith(".md"):
            raw_path = _resolve_in_vault(vault, pl)
            if not raw_path.exists():
                raw_path = _resolve_source_cite(vault, pl)
        else:
            # thử như cite raw trước khi wiki
            cand = _resolve_source_cite(vault, pl)
            if cand is not None:
                raw_path = cand
        if raw_path is not None and Path(raw_path).exists():
            try:
                n = load_note(raw_path)
                out.append({
                    "title": n.title,
                    "body": n.body,
                    "links": [],
                    "raw": True,
                    "path": _ledger_key(vault, raw_path),
                })
                continue
            except (OSError, ValueError):
                pass
        canon = _canon(path)
        if not canon or canon not in pages:
            continue
        p = pages[canon]
        links = []
        for lk in p.wikilinks:
            c = _canon(lk)
            if c and c != canon and c not in links:
                links.append(c)
        # Source dig affordance: đưa path raw từ sources= vào links (prefix source:)
        for s in p.meta.get("sources") or []:
            rp = _resolve_source_cite(vault, str(s))
            if rp is not None:
                tag = f"source:{_ledger_key(vault, rp)}"
                if tag not in links:
                    links.append(tag)
        out.append({"title": canon, "body": p.body, "links": links, "raw": False})
    return out


# Bandit budget allocation cho frontier (arXiv 2510.18633): chọn trang tiếp theo cân bằng
# KHAI THÁC (relevance) vs KHÁM PHÁ (UCB) + PHẠT TRÙNG (diversity) → tiêu budget Tmax khôn hơn.
# Reward = relevance − W·max_sim_đã_đọc + C·√(log(steps)/evidence). 0 LLM (cosine sẵn).
# LƯU Ý (kiểm chứng eval): phạt trùng dạng NHÂN (rel·(1−red)) của bài gốc quá mạnh cho wiki —
# trang liên quan (GraphRAG↔Knowledge Graph) cosine cao nhưng CẢ HAI đúng → mất gold (−25pp
# recall). Đổi sang phạt TRỪ NHẸ (W=0.25) → relevance chiếm ưu thế, diversity chỉ nudge.
_UCB_C = 0.1
_DIVERSITY_W = 0.25


def _frontier_vectors(
    vault: str | Path, question: str, pages: list[Note],
) -> tuple[list[float] | None, dict[str, list[float]]]:
    """(query_vec, {title→vec}) để chấm điểm frontier; lỗi/thiếu embedding → (None, {}) ⇒ FIFO."""
    try:
        from . import embeddings

        qv = embeddings.embed([question])[0]
        vecs = _page_vectors(vault, pages)
        return qv, {p.title: v for p, v in zip(pages, vecs, strict=False)}
    except Exception:  # noqa: BLE001 — không có embedding → rơi về FIFO (không sập)
        return None, {}


def _bandit_pick(
    frontier: list[str], qv: list[float], vec_by_title: dict[str, list[float]],
    visited_vecs: list[list[float]], link_count: Counter, steps: int,
    seed_rank: dict[str, int] | None = None, n_seed: int = 0,
) -> int:
    """Chỉ số ứng viên có REWARD cao nhất: relevance − W·trùng + C·UCB(khám phá).
    `rel` = max(cosine, SEED-BOOST) — seed từ search (đã có title-boost/BM25) giữ tín hiệu mạnh,
    tránh bandit cosine-thuần đọc trang gần-nghĩa TRƯỚC trang-đúng-tên (eval: rank tệ hơn)."""
    import math

    from . import embeddings

    seed_rank = seed_rank or {}
    best_i, best_s = 0, -1e18
    for i, t in enumerate(frontier):
        v = vec_by_title.get(t)
        if v is None:
            s = 0.0
        else:
            rel = embeddings.cosine(qv, v)
            if t in seed_rank and n_seed:        # giữ thứ hạng search (title-boost) cho seed
                rel = max(rel, (n_seed - seed_rank[t]) / n_seed)
            red = max((embeddings.cosine(v, vv) for vv in visited_vecs), default=0.0)
            explore = _UCB_C * math.sqrt(math.log(steps + 2) / (1 + link_count.get(t, 0)))
            s = rel - _DIVERSITY_W * red + explore   # relevance ưu thế, diversity nudge nhẹ
        if s > best_s:
            best_s, best_i = s, i
    return best_i


def _traverse(
    vault: str | Path, question: str, *, max_steps: int = 15, patience: int = 3,
    k: int = 5, use_bandit: bool = True, stop_fn=None, rerank: bool = False,
) -> tuple[list[tuple[str, str]], list[str], int, bool, str]:
    """Đi frontier theo [[link]] (bandit/FIFO) — 0 LLM (trừ `stop_fn`). Dừng: budget `max_steps`
    (Tmax) / `patience` bước không thêm link / `stop_fn(evidence)`→True. Trả
    (evidence[(title,body)], path, steps, stopped, strategy). Tách khỏi tổng-hợp để A/B & test."""
    pages_by_title = {
        p.title: p for p in iter_wiki_pages(vault)
        if _is_active(p) and not is_sensitive_note(p)
    }
    amap = _alias_map(list(pages_by_title.values()))

    def _canon(t: str) -> str | None:
        t = t.split("|")[0].strip()
        return t if t in pages_by_title else (amap.get(_norm_name(t)) or amap.get(_acronym(t)))

    browse = _is_open_ended(question)
    evidence: list[tuple[str, str]] = []
    path: list[str] = []
    visited: set[str] = set()
    frontier: list[str] = []
    if browse:
        ip = index_path(vault)
        if ip.exists():
            evidence.append(("index", ip.read_text("utf-8")[:1500]))
    seed_rank: dict[str, int] = {}
    for h in search(vault, question, k=k, rerank=rerank):  # seed frontier (search-first/sau index)
        if h.title not in frontier:
            frontier.append(h.title)
        seed_rank.setdefault(h.title, len(seed_rank))   # giữ thứ hạng search (title-boost)

    qv, vec_by_title = (
        _frontier_vectors(vault, question, list(pages_by_title.values()))
        if use_bandit else (None, {})
    )
    n_seed = len(seed_rank)
    visited_vecs: list[list[float]] = []
    link_count: Counter = Counter()
    stall = steps = 0
    stopped = False
    while frontier and steps < max_steps and stall < patience:
        idx = _bandit_pick(
            frontier, qv, vec_by_title, visited_vecs, link_count, steps, seed_rank, n_seed,
        ) if qv is not None else 0
        canon = _canon(frontier.pop(idx))
        if not canon or canon in visited or canon not in pages_by_title:
            continue
        visited.add(canon)
        steps += 1
        p = pages_by_title[canon]
        evidence.append((canon, p.body))
        path.append(canon)
        cv = vec_by_title.get(canon)
        if cv is not None:
            visited_vecs.append(cv)
        added = 0                                  # đi theo [[link]] RA → hop tiếp
        for lk in p.wikilinks:
            c = _canon(lk)
            if not c:
                continue
            link_count[c] += 1                     # bằng chứng (UCB): trang được nhiều trang trỏ
            if c not in visited and c not in frontier:
                frontier.append(c)
                added += 1
        if stop_fn is not None and stop_fn(evidence):
            stopped = True
            break
        stall = 0 if added else stall + 1          # không thêm link mới → tiến gần patience

    strategy = "browse-first" if browse else "search-first"
    return evidence, path, steps, stopped, strategy


def answer_multihop(
    vault: str | Path, question: str, *, max_steps: int = 15, patience: int = 3,
    k: int = 5, suff_threshold: int = 4, mode: str = "auto", history: str = "",
    rerank: bool = False, model: str = "", lang: str = "",
    raw_fallback: bool = True, refine: bool = True,
) -> dict:
    """Compositional retrieval + Reactive CEGAR: traverse wiki → thiếu thì đào RAW → pin.

    Nếu sau traverse ``sufficient=False`` (hoặc chấm lại < threshold): Hybrid Wiki-RAG quét
    raw / source archives, trả lời lại, rồi ``refine_from_counterexample`` (pin+merge).
    """
    history = (history or "").strip()
    seed_q = f"{history[-300:]}\n{question}" if history else question
    force_raw = _wants_deeper(question, history)

    def _enough(evidence: list[tuple[str, str]]) -> bool:
        if force_raw:
            return False  # follow-up đào sâu → không dừng sớm ở wiki
        combined = "\n\n".join(f"## {t}\n{b}" for t, b in evidence)
        try:
            return _judge_answerable(combined, question, on_parse_fail=1) >= suff_threshold
        except Exception:  # noqa: BLE001
            return False

    evidence, path, steps, sufficient, strategy = _traverse(
        vault, seed_q, max_steps=max_steps, patience=patience, k=k,
        use_bandit=True, stop_fn=_enough, rerank=rerank,
    )
    page_out = [{"title": t, "retrieval_reason": "direct"} for t, _ in evidence if t != "index"]
    raw_hits: list[dict] = []
    used_fallback = False

    # Evaluate lại; thiếu / force_raw → đào raw (kể cả khi chưa có page wiki).
    wiki_score = 5 if sufficient and not force_raw else 1
    if raw_fallback and (not sufficient or force_raw):
        prefer: list[str] = []
        for t, _ in evidence:
            if t == "index":
                continue
            pf = wiki_dir(vault) / f"{safe_title(t)}.md"
            if pf.exists():
                prefer.extend(load_note(pf).meta.get("sources") or [])
        raw_hits = search_raw(vault, seed_q, k=max(5, k), prefer_sources=prefer)
        if raw_hits:
            used_fallback = True
            for h in raw_hits:
                evidence.append((f"RAW:{h['title']}", h["body"]))
            path = list(path) + [f"raw:{h['title']}" for h in raw_hits]

    if not page_out and not raw_hits:
        log_query_stream(vault, question, {"multihop": True, "found": False})
        return {"answer": None, "pages": [], "found": False, "path": path,
                "steps": steps, "strategy": strategy}

    if mode == "auto":
        mode = detect_mode(question)
    template = _REPORT_TEMPLATES.get(mode, _TEMPLATE_QA)
    persona = load_persona(vault)
    src = "\n\n".join(f"## {t}\n{b}" for t, b in evidence)
    if used_fallback:
        src = (
            "> ⚠️ Wiki traverse chưa đủ — đã đào RAW (Reactive CEGAR). "
            "Ưu tiên fact RAW; trích [[wiki]] khi dùng claim wiki.\n\n" + src
        )
    prompt = (
        (f"# Hồ sơ chủ nhân\n{persona}\n\n" if persona else "")
        + (f"# Hội thoại trước\n{history}\n\n" if history else "")
        + template.format(question=question, src=src)
    )
    prompt, sys = _apply_lang(prompt, lang)
    try:
        from . import llm

        ans = llm.complete(prompt, task="compile", model=(model or None), system=sys).strip()
    except Exception as e:  # noqa: BLE001
        log_query_stream(vault, question, {"multihop": True, "error": str(e)[:120]})
        return {"answer": None, "pages": _cite_pages(page_out, raw_hits), "found": True,
                "path": path, "steps": steps, "strategy": strategy, "error": str(e),
                "raw_fallback": used_fallback}

    refine_info: dict | None = None
    if refine and used_fallback and raw_hits:
        try:
            refine_info = refine_from_counterexample(
                vault, question, raw_hits,
                wiki_titles=[p["title"] for p in page_out],
            )
        except Exception as e:  # noqa: BLE001
            refine_info = {"error": str(e)[:200]}

    log_query_stream(vault, question, {
        "multihop": True, "strategy": strategy, "steps": steps,
        "sufficient": sufficient, "raw_fallback": used_fallback,
        "raw_n": len(raw_hits), "force_raw": force_raw,
        "refined": bool(refine_info and refine_info.get("pinned")),
    })
    out = {
        "answer": ans, "pages": _cite_pages(page_out, raw_hits), "found": True,
        "path": path, "steps": steps,
        "sufficient": sufficient or used_fallback, "strategy": strategy, "mode": mode,
        "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_pages": [{"title": h["title"], "path": h["path"]} for h in raw_hits],
        "force_raw": force_raw,
    }
    if refine_info is not None:
        out["refine"] = refine_info
    return out


def all_notes_outside_wiki(vault: str | Path) -> list[Note]:
    """Nguồn raw = note ngoài _Wiki (đọc, không sửa)."""
    wd = wiki_dir(vault).resolve()
    return [n for n in iter_notes(vault) if wd not in n.path.resolve().parents]
