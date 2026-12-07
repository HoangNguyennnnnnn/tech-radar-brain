"""Truy hồi: hybrid BM25 + cosine + PPR + rerank (`search`), `query_context`, `search_raw`.

``search_raw(..., windows=True)`` — bitter lesson gated: wiki L0/L1; khi đào RAW chỉ nhét
cửa sổ semantic (nguồn ``prefer_sources``) / keyword, không nguyên paper.
"""

from __future__ import annotations

import datetime
import os
import re
from dataclasses import dataclass
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note
from .base import (
    _clip,
    _is_active,
    corpus_memo,
    embcache_path,
    index_path,
    iter_wiki_pages,
    log_event,
    meta_dir,
    read_snapshot,
    wiki_dir,
)
from .ledger import _ledger_key, _resolve_source_cite
from .pages import _alias_map, safe_title, title_resolver
from .privacy import is_sensitive_note
from .text import (
    _bm25_prep,
    _bm25_scores,
    _norm_name,
    _page_age_days,
    _recency_score,
    _tok,
    _tok_doc,
    coverage_label,
)

_MENTION = 0.5          # sàn title_bonus khi query nhắc ĐỦ tên/alias trang (× title_weight)
_BODY_BUDGET = 12_000   # ký tự thân trang trả về mỗi lượt query (~3.7k token) — xem query_context
_MIN_CHUNK = 1_200      # dưới mức này thì cắt tiếp vô nghĩa → trả THẺ thay vì mẩu vụn
_HEADING_RE = re.compile(r"^(#{2,4})\s+(.+)$", re.M)


def _sections(body: str) -> list[tuple[str, str]]:
    """Tách thân trang theo heading `##`/`###`: [(tiêu đề mục, nguyên văn mục)]; mục đầu tiêu đề
    rỗng = phần mở đầu (định nghĩa khái niệm — luôn giữ khi cắt)."""
    pos = [(m.start(), m.group(2).strip()) for m in _HEADING_RE.finditer(body)]
    if not pos:
        return [("", body)]
    out = [("", body[:pos[0][0]])]
    out += [(h, body[s:(pos[i + 1][0] if i + 1 < len(pos) else len(body))])
            for i, (s, h) in enumerate(pos)]
    return [(h, t) for h, t in out if t.strip()]


def page_outline(body: str) -> list[str]:
    """Danh sách tiêu đề mục — 'mục lục' cho thẻ trang (agent biết trang có gì mà gọi wiki_read)."""
    return [h for h, _ in _sections(body) if h]


def _section_score(text: str, q_set: set[str]) -> float:
    """MẬT ĐỘ từ-query trong mục (không dùng BM25: 1 trang chỉ vài mục → term có ở 1/2 mục cho
    idf=0, mọi điểm bằng nhau và việc chọn mục thành ngẫu nhiên theo thứ tự)."""
    toks = _tok(text)
    if not toks or not q_set:
        return 0.0
    hit = sum(1 for t in toks if t in q_set)
    return hit / (len(toks) ** 0.5)      # chuẩn hoá độ dài → mục ngắn mà đúng không bị lép


def _cut(text: str, limit: int) -> str:
    """Cắt còn ≤ `limit` ký tự, dừng ở ranh giới đọc được (dòng → câu → từ) gần cuối cửa sổ."""
    if len(text) <= limit:
        return text
    window = text[:max(0, limit - 3)]              # chỗ cho '…' → kết quả KHÔNG vượt `limit`
    for sep in ("\n", ". ", " "):
        i = window.rfind(sep)
        if i > limit * 0.6:                 # ranh giới quá sớm → thử ranh giới mịn hơn
            return window[:i].rstrip() + "\n…\n"
    return window.rstrip() + "\n…\n"


def _fit_body(body: str, q_terms: list[str], budget: int) -> str:
    """Giữ phần mở đầu + các MỤC khớp query nhất, vừa `budget` ký tự; ghi rõ mục nào chưa hiện."""
    secs = _sections(body)
    intro = secs[0][1].strip() if secs and secs[0][0] == "" else ""
    rest = [s for s in secs if s[0]]
    if not rest:
        return body[:budget]
    q_set = set(q_terms)
    budget -= 44 + sum(len(h) for h, _ in rest)    # chỗ cho dòng '✂️ Mục chưa hiện: …'
    scores = [_section_score(t, q_set) for _, t in rest]
    order = sorted(range(len(rest)), key=lambda j: (scores[j], -j), reverse=True)
    if scores[order[0]] <= 0:                       # không mục nào khớp → giữ thứ tự gốc
        order = list(range(len(rest)))
    kept: dict[int, str] = {}
    used = len(intro)
    for n, i in enumerate(order):
        text = rest[i][1]
        if scores[i] <= 0 and kept:                 # đã có mục khớp → thôi nhồi mục lạc đề
            break
        if used + len(text) <= budget:
            kept[i] = text
            used += len(text)
        elif n == 0 and budget - used > 200:
            # Mục KHỚP NHẤT không vừa → CẮT BỚT nó, đừng thay bằng mục không liên quan (greedy
            # knapsack từng giữ mục 'Cài đặt' và bỏ 'Đánh giá' đúng chủ đề — test hồi quy).
            kept[i] = _cut(text, budget - used)
            used = budget
    body_out = intro + "\n\n" + "".join(kept[i] for i in sorted(kept))
    if (miss := [rest[i][0] for i in range(len(rest)) if i not in kept]):
        body_out += f"\n\n> ✂️ Mục chưa hiện (gọi `wiki_read` nếu cần): {' · '.join(miss)}\n"
    return body_out.strip()


def _fit_body_capped(body: str, q_terms: list[str], budget: int) -> str:
    """`_fit_body` + chặn cứng: KHÔNG trả dài hơn `budget` (ngân sách phải đúng là ngân sách)."""
    return _cut(_fit_body(body, q_terms, budget), budget)


@dataclass
class SearchHit:
    title: str
    path: str
    score: float
    snippet: str


def _names(p: Note) -> list[str]:
    """TÊN của trang: tiêu đề + `aliases` (bản dịch Việt/Anh, viết tắt, tên thường gọi)."""
    al = p.meta.get("aliases") or []
    al = [al] if isinstance(al, str) else al
    return [p.title, *(str(a) for a in al if str(a).strip())]


def _name_bonus(q_terms: list[str], names: list[list[str]]) -> list[float]:
    """Thưởng khớp TÊN ∈ [0,1] mỗi trang (`names[i]` = tiêu đề + alias trang i).

    Tỷ lệ từ query (đã bỏ stopword) nằm trong tên khớp nhất — hỏi 'CoT', 'Sinh tăng cường truy
    hồi' cũng trúng trang. Query NHẮC ĐỦ 1 tên ('Mem0 ra quyết định gì…') → trang đó là CHỦ THỂ:
    sàn `_MENTION`, tên ngắn không chìm trong câu dài. Longest-match như T0 wikilink: tên bị tên
    KHÁC dài hơn cũng được nhắc bao trùm ('RAG' ⊂ 'Agentic RAG') không tính → trang chung không
    hưởng."""
    q = set(q_terms)
    if not q:
        return [0.0] * len(names)
    toks = [[frozenset(_tok(nm)) for nm in ns] for ns in names]
    said = {t for ts in toks for t in ts if t and t <= q}
    said = {t for t in said if not any(t < u for u in said)}
    return [max(max((len(q & t) for t in ts), default=0) / len(q),
                _MENTION if said.intersection(ts) else 0.0) for ts in toks]


def _source_bonus(vault: str | Path, pages: list[Note], q_terms: list[str],
                  query: str = "", ref_idf: dict[str, float] | None = None) -> list[float]:
    """Thưởng theo PROVENANCE: query khớp NỘI DUNG NGUỒN THÔ → nâng trang biên dịch từ nguồn đó.

    Vì sao: trang wiki là bản ĐÃ NẤU — chữ trong paper thường không còn nguyên trên trang. Đo thật
    (`sb eval raw`, hỏi bằng câu lấy từ nguồn): hit@1 chỉ 60% trong khi golden tự-sinh đạt 95%; các
    ca hụt đều kiểu "câu này nằm trong abstract paper, không nằm trên trang".

    CHỈ quét nguồn ĐANG ĐƯỢC TRÍCH (`sources` của trang) → vault cá nhân ~70 file; radar-vault ghi
    nguồn trong thân chứ không ở `sources` nên tập này rỗng, không tốn gì. Thống kê BM25 của tập
    nguồn được cache theo VÂN TAY (slug, mtime) — đo: +45ms/câu nếu dựng lại mỗi lượt (224k token),
    còn ~3ms khi cache trúng; nguồn đổi/thêm → vân tay đổi → tự dựng lại.

    `ref_idf` (IDF của kho TRANG WIKI, `search` truyền vào): nhân điểm với ĐỘ PHỦ — tỷ lệ thông tin
    của câu hỏi (trọng số IDF-wiki) thật sự có mặt trong nguồn. Vì sao: chuẩn hoá theo nguồn khớp
    nhất cho nguồn "ít tệ nhất" 1.0 kể cả khi chẳng liên quan; bản đặc tả ERCF là nguồn TIẾNG VIỆT
    dài duy nhất giữa các paper tiếng Anh, nên âm tiết phổ thông của mọi câu hỏi tiếng Việt thành
    "từ hiếm" trong kho nguồn → 14 trang ERCF lên top câu Tesla/Roformer/attention (2026-12-02).
    IDF tính trên kho wiki (chủ yếu tiếng Việt): âm tiết phổ thông nhẹ ký, thuật ngữ hiếm nặng ký.
    """
    from .ledger import cite_slug

    cited: dict[str, list[int]] = {}
    for i, p in enumerate(pages):
        for s in p.meta.get("sources") or []:
            cited.setdefault(cite_slug(str(s)), []).append(i)
    out = [0.0] * len(pages)
    if not cited or not q_terms:
        return out
    slugs, prep, texts = _source_corpus(vault, tuple(cited))
    if not slugs:
        return out
    quote = _norm_quote(query) if len(query) >= _QUOTE_MIN_CHARS and len(q_terms) >= 6 else ""
    scores = _bm25_scores([], q_terms, prep=prep)
    hi = max(scores)
    if hi <= 0 and not quote:
        return out
    cover = [1.0] * len(slugs)
    if ref_idf:
        rare = max(ref_idf.values())               # từ chưa từng có trên trang wiki = hiếm nhất
        w = {t: ref_idf.get(t, rare) for t in set(q_terms)}
        tot = sum(w.values()) or 1.0
        cover = [sum(v for t, v in w.items() if t in tf) / tot for tf in prep["tfs"]]
    for j, slug in enumerate(slugs):
        sc = scores[j] / hi * cover[j] if hi > 0 else 0.0     # chuẩn hoá [0,1] × độ phủ
        if quote and quote in texts[j]:
            sc = _QUOTE                            # câu hỏi nằm NGUYÊN VĂN trong nguồn
        if sc <= 0:
            continue
        for i in cited[slug]:
            out[i] = max(out[i], sc)               # trang nhiều nguồn lấy nguồn khớp nhất
    return out


_SOURCE_COVER = True     # nhân điểm khớp-nguồn với độ phủ IDF-wiki (xem `_source_bonus`)
_QUOTE = 3.0             # nhân với source_weight (0.25) ⇒ +0.75 điểm, đủ lật trang "đúng chủ đề"
_QUOTE_MIN_CHARS = 40    # cụm ngắn ('PagedAttention') trùng nguyên văn là thường → không tính
_WS_RE = re.compile(r"\s+")


def _norm_quote(text: str) -> str:
    """Chuẩn hoá để so TRÙNG NGUYÊN VĂN: thường hoá + gộp mọi khoảng trắng về 1 dấu cách."""
    return _WS_RE.sub(" ", text.lower()).strip()


_RAW_TOK_CACHE: dict[tuple[str, float], str] = {}
_SRC_PATH_CACHE: dict[tuple[str, str], Path | None] = {}
_SRC_PREP_CACHE: dict[tuple, tuple[list[str], dict, list[str]]] = {}


def _env_on(name: str) -> bool:
    """Env cờ bật/tắt: rỗng/0/false/off/no = TẮT (trước `SB_RERANKER=0` vẫn bị coi là BẬT)."""
    return os.environ.get(name, "").strip().lower() not in ("", "0", "false", "off", "no")


def _source_corpus(
    vault: str | Path, slugs: tuple[str, ...]
) -> tuple[list[str], dict, list[str]]:
    """(slug đọc được, thống kê BM25, nguyên văn đã chuẩn hoá) — cache theo vân tay (slug, mtime).

    Tách khỏi `_source_bonus` vì phần ĐẮT là dựng tf/idf trên toàn corpus, KHÔNG phụ thuộc query:
    dựng 1 lần rồi mọi query sau chỉ tra từ điển. Vân tay gồm mtime nên sửa/thêm nguồn là tự mới.
    """
    from .ledger import _resolve_source_cite

    wd = wiki_dir(vault).resolve()
    paths: list[tuple[str, Path]] = []
    for slug in slugs:
        key = (str(vault), slug)
        if key not in _SRC_PATH_CACHE:
            path = _resolve_source_cite(vault, slug)
            _SRC_PATH_CACHE[key] = None if path is None or wd in path.resolve().parents else path
        if (path := _SRC_PATH_CACHE[key]) is not None:
            paths.append((slug, path))
    fp: list[tuple[str, float]] = []
    for slug, path in paths:
        try:
            fp.append((slug, path.stat().st_mtime))
        except OSError:
            _SRC_PATH_CACHE.pop((str(vault), slug), None)   # file đã xoá/đổi tên → quên đường dẫn
    key_fp = tuple(sorted(fp))
    if key_fp not in _SRC_PREP_CACHE:
        _SRC_PREP_CACHE.clear()                  # chỉ giữ vân tay mới nhất của vault đang dùng
        ok, docs, texts = [], [], []
        for slug, path in paths:
            try:
                text = _raw_text(path)
            except OSError:
                continue
            ok.append(slug)
            texts.append(text)
            docs.append(_tok(text))
        _SRC_PREP_CACHE[key_fp] = (ok, _bm25_prep(docs) if docs else {}, texts)
    return _SRC_PREP_CACHE[key_fp]


def _raw_text(path: Path) -> str:
    """Nguyên văn note thô đã chuẩn hoá để so trùng, cache theo (đường dẫn, mtime).

    `_tok` chỉ lấy `\\w+` và thường hoá nên token sinh từ bản chuẩn hoá y hệt bản gốc — giữ 1 bản
    là đủ cho cả BM25 lẫn so-trùng-nguyên-văn (vài MB/vault, khỏi đọc lại mỗi query)."""
    key = (str(path), path.stat().st_mtime)
    if key not in _RAW_TOK_CACHE:
        _RAW_TOK_CACHE.clear() if len(_RAW_TOK_CACHE) > 4000 else None
        _RAW_TOK_CACHE[key] = _norm_quote(path.read_text(encoding="utf-8", errors="ignore"))
    return _RAW_TOK_CACHE[key]


def _search_text(p: Note) -> str:
    """Văn bản BM25 của trang: tên + `summary` + thân. Trước chỉ tiêu đề + thân → hỏi bằng
    alias/bản dịch ('Sinh tăng cường truy hồi' → trang RAG) hụt dù alias đã khai báo."""
    return " ".join([*_names(p), str(p.meta.get("summary") or ""), p.body])


def _emb_text(p: Note) -> str:
    """Văn bản embed trang: tên + summary (câu mô tả cô đọng) + đầu thân (bỏ H1 lặp tiêu đề).
    Trước chỉ `tiêu đề + 500 ký tự đầu thân` — bỏ phí summary/aliases đã điền đủ."""
    body = re.sub(r"^#\s+.*\n+", "", p.body.lstrip(), count=1)
    parts = (" · ".join(_names(p)), str(p.meta.get("summary") or "").strip(), body[:500])
    return "\n".join(x for x in parts if x)


def _page_vectors(vault: str | Path, pages: list[Note]) -> list[list[float]]:
    """Vector embedding cho `pages` — cache hash nội dung (chỉ embed trang mới/đổi).

    Cache theo TOÀN BỘ iter_wiki_pages (tập ỔN ĐỊNH) rồi LỌC ra `pages`, KHÔNG cache đúng tập
    con của caller. Vì embed_cached prune cache về đúng tập text mỗi lần có miss, mà các caller
    lọc khác nhau (search gồm moc/guide; evolve/dedupe/dream/weak-tie loại chúng) → nếu mỗi caller
    cache tập con riêng thì prune ĐÈ nhau → re-embed 26/89 trang nav mỗi vòng ingest→search
    (thrash). Cache full set = ổn định (giống lý do linking.py tách file cache riêng).
    """
    from .. import embeddings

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
        vecs = _w._page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / thiếu model → không đề xuất gì
        return []
    from .. import embeddings

    inbound: dict[str, int] = {p.title: 0 for p in pages}
    for p in pages:
        for ln in p.wikilinks:
            t = ln.split("|")[0].strip()
            if t in inbound and t != p.title:
                inbound[t] += 1

    out: list[dict] = []
    for i, j, s in embeddings.similar_pairs(vecs, threshold):   # numpy theo khối thay O(N²) Python
        # Cặp THIẾT KẾ 2 lớp radar 'X' ↔ 'X (chi tiết)': cùng chủ đề là CHỦ ĐÍCH
        # (tóm tắt ↔ kho đầy đủ) — không phải bản trùng, đừng đề xuất gộp.
        ti = pages[i].title.removesuffix(" (chi tiết)")
        tj = pages[j].title.removesuffix(" (chi tiết)")
        if ti == tj and pages[i].title != pages[j].title:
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


@corpus_memo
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


_PAIR_SUFFIX = " (chi tiết)"


def _pair_key(stem: str) -> str:
    """Khoá CẶP trang: 'X (chi tiết)' và 'X' là 2 lớp của CÙNG chủ đề (radar: tóm tắt/chi tiết)."""
    return stem[: -len(_PAIR_SUFFIX)] if stem.endswith(_PAIR_SUFFIX) else stem


def _collapse_pairs(order: list[int], keys: list[str]) -> list[int]:
    """Giữ trang xếp CAO NHẤT mỗi cặp tóm tắt/chi tiết, bỏ trang còn lại.

    Đo radar-vault: 1.001/2.023 trang là bản '(chi tiết)' song song bản tóm tắt cùng nội dung →
    top-k hay chứa CẢ HAI ('Công cụ hỗ trợ AI Coding…' và '… (chi tiết)' cùng top-5) = phí 1 chỗ.
    Trang tóm tắt đã link sang bản chi tiết (graph 1-hop của query_context vẫn kéo được nó)."""
    seen: set[str] = set()
    out: list[int] = []
    for i in order:
        if keys[i] in seen:
            continue
        seen.add(keys[i])
        out.append(i)
    return out


def _adaptive_select(order, evidence, k, *, keep, similar=None, ratio=0.5, dup=0.95):
    """Chọn hit kiểu TASTE (arXiv 2611.35454) bản KHÔNG huấn luyện: duyệt theo thứ hạng `order`,

    - bỏ ứng viên không có bằng chứng (`keep` sai) — không còn ai → trả RỖNG (câu không có đáp án),
    - DỪNG khi bằng chứng < `ratio` × bằng chứng của hit đầu (đủ rồi, phần đuôi là nhiễu),
    - BỎ ứng viên gần-trùng (`similar` ≥ `dup`) với trang đã chọn → mỗi hit thêm thông tin mới,
    - tối đa `k`. Hàm thuần (không I/O) để test được độc lập."""
    picked: list[int] = []
    top = None
    for i in order:
        if len(picked) >= k:
            break
        if not keep(i):
            continue
        if top is None:
            top = evidence[i]
        elif evidence[i] < ratio * top:
            break
        if similar is not None and any(similar(i, j) >= dup for j in picked):
            continue
        picked.append(i)
    return picked


def search(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    use_vector: bool = True,
    title_weight: float = 0.20,
    recency_weight: float = 0.10,
    source_weight: float = 0.25,
    graph_boost: bool = True,
    graph_weight: float = 0.15,
    rerank: bool = False,
    adaptive: bool | None = None,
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

    docs = [_tok_doc(_search_text(p)) for p in pages]     # memo: chỉ tách lại trang đổi
    n = len(pages)
    q_terms = _tok(query)
    wprep = _bm25_prep(docs)
    bm25 = _bm25_scores(docs, q_terms, prep=wprep)

    cos = [0.0] * n
    unit_vecs = None                                     # vector trang đã chuẩn hoá (cho lọc trùng)
    if use_vector:
        try:
            import numpy as np

            from .. import embeddings

            page_vecs = _w._page_vectors(vault, pages)          # cache đĩa, chỉ embed trang mới
            qv = embeddings.embed([query])[0]                 # chỉ embed query mỗi lần hỏi
            pm = np.asarray(page_vecs, dtype=np.float32)     # matmul thay vòng Python thuần
            pm /= np.linalg.norm(pm, axis=1, keepdims=True) + 1e-12
            qa = np.asarray(qv, dtype=np.float32)
            cos = (pm @ (qa / (np.linalg.norm(qa) + 1e-12))).tolist()
            unit_vecs = pm
        except Exception:  # noqa: BLE001 — offline / no model → BM25-only
            cos = [0.0] * n

    def _norm(xs: list[float]) -> list[float]:
        lo, hi = min(xs), max(xs)
        return [(x - lo) / (hi - lo) if hi > lo else 0.0 for x in xs]

    bn, cn = _norm(bm25), _norm(cos)

    # Precision: khớp TÊN = tín hiệu "đúng trang" mạnh. Tên ⊂ docs BM25 ⟹ bonus>0 kéo theo bm25>0.
    title_bonus = _name_bonus(q_terms, [_names(p) for p in pages])
    sb = (_source_bonus(vault, pages, q_terms, query,
                        ref_idf=wprep["idf"] if _SOURCE_COVER else None)
          if source_weight > 0 else [0.0] * n)
    today = datetime.date.today()
    rec = [_recency_score(_page_age_days(p, today)) for p in pages]

    base = [
        0.5 * cn[i] + 0.5 * bn[i] + title_weight * title_bonus[i] + recency_weight * rec[i]
        + source_weight * sb[i]
        for i in range(n)
    ]
    if graph_boost:
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        seeds = {pages[i].title: base[i] for i in order[:8]
                 if bm25[i] > 0 or cos[i] > 0 or sb[i] > 0}
        if seeds:
            pr = _ppr(_assoc_graph(pages), seeds)
            prn = _norm([pr.get(p.title, 0.0) for p in pages])
            base = [base[i] + graph_weight * prn[i] for i in range(n)]

    # Reranker cross-encoder OPT-IN (tham số `rerank=True` từ web UI, hoặc env SB_RERANKER=1/=tên
    # model): re-score top-20 hybrid bằng CE rồi xếp lại TRONG cửa sổ đó — trả giá chỉ lúc query
    # (~giây CPU). Guard 0-khớp-chữ giữ nguyên; offline/thiếu model CE → giữ nguyên thứ tự hybrid.
    if rerank or _env_on("SB_RERANKER"):
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        top = [i for i in order[:20] if bm25[i] > 0 or cos[i] > 0 or sb[i] > 0]
        if top:
            try:
                from .. import embeddings

                ce = embeddings.rerank(
                    query, [f"{pages[i].title}\n{pages[i].body[:1200]}" for i in top]
                )
                cen, hi = _norm(ce), max(base)
                for r, i in enumerate(top):
                    base[i] = hi + 1.0 + cen[r]   # cửa sổ top-20 chiếm đầu, xếp theo CE
            except Exception:  # noqa: BLE001
                pass

    pair_keys = [_pair_key(p.path.stem) for p in pages]
    if adaptive is None:
        adaptive = _env_on("SB_ADAPTIVE_K")
    if adaptive:
        # TASTE-lite: k thành TRẦN, không phải số cố định — dừng khi bằng chứng yếu hẳn so với hit
        # đầu, bỏ trang gần-trùng nội dung với trang đã chọn (thêm nó không thêm bằng chứng).
        order = _collapse_pairs(sorted(range(n), key=base.__getitem__, reverse=True), pair_keys)
        evidence = [0.5 * cn[i] + 0.5 * bn[i] + source_weight * sb[i] for i in range(n)]
        # Bằng chứng TUYỆT ĐỐI: điểm đã chuẩn hoá min-max luôn đẩy hit đầu lên ~1 kể cả khi lạc đề,
        # và BM25 tiếng Việt khớp từ phổ thông ("công", "thức") → chỉ cosine GỐC tách được "có/không
        # có đáp án". Đo trên radar (EmbeddingGemma): đúng chủ đề top cos 0.44–0.47; lạc đề
        # 0.23–0.36.
        # Ngoại lệ: query nhắc NGUYÊN VẸN tên/alias trang (hỏi đúng tên riêng có thể cos thấp).
        # KHÔNG dùng tỷ lệ từ-trong-tên: "công thức nấu phở" khớp 2/4 từ với tên "...Công cụ... Tri
        # thức" → lọt (đo thật). Thiếu model → như cũ.
        min_cos = float(os.environ.get("SB_ADAPTIVE_MINCOS", "0.40"))
        if unit_vecs is not None:
            qset = set(q_terms)
            named = [any((t := frozenset(_tok(nm))) and t <= qset for nm in _names(p))
                     for p in pages]

            def _keep(i: int) -> bool:
                return cos[i] >= min_cos or named[i]
        else:
            def _keep(i: int) -> bool:
                return bm25[i] > 0 or cos[i] > 0 or sb[i] > 0
        ranked = _adaptive_select(
            order, evidence, k,
            keep=_keep,
            similar=(None if unit_vecs is None
                     else lambda a, b: float(unit_vecs[a] @ unit_vecs[b])),
            ratio=float(os.environ.get("SB_ADAPTIVE_RATIO", "0.5")),
            dup=float(os.environ.get("SB_ADAPTIVE_DUP", "0.95")),
        )
    else:
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        ranked = _collapse_pairs(order, pair_keys)[:k]
    hits: list[SearchHit] = []
    for i in ranked:
        if bm25[i] == 0 and cos[i] == 0 and sb[i] == 0:
            # 0 khớp chữ VÀ 0 khớp nguồn → recency/title KHÔNG kéo trang lạc lên. Khớp NGUỒN vẫn
            # là bằng chứng thật (trang biên dịch từ note chứa đúng câu đang hỏi) nên được giữ.
            continue
        body = pages[i].body.strip().replace("\n", " ")
        hits.append(
            SearchHit(
                title=pages[i].title,
                path=str(pages[i].path),
                score=round(base[i], 4),
                snippet=body[:200],
            )
        )
    return hits


def _link_graph(pages: list[Note]) -> dict[str, set[str]]:
    """title → tập trang được [[link]] tới (bỏ phần |nhãn)."""
    return {p.title: {t.split("|")[0].strip() for t in p.wikilinks} for p in pages}


_SIB_MAX = 8      # nguồn được NHIỀU hơn ngần này trang trích = nguồn "hub" → gợi ý vô nghĩa


def _pages_by_source(page_by_title: dict[str, Note]) -> dict[str, list[str]]:
    """slug nguồn thô → tên các trang trích nó (dựng 1 lần cho cả lượt query)."""
    from .ledger import cite_slug

    out: dict[str, list[str]] = {}
    for t, p in page_by_title.items():
        for s in p.meta.get("sources") or []:
            out.setdefault(cite_slug(str(s)), []).append(t)
    return out


def _same_source_siblings(by_source: dict[str, list[str]], note: Note, limit: int = 6) -> list[str]:
    """Trang khác biên dịch từ CÙNG nguồn thô với `note`.

    BỎ QUA nguồn "hub" (>`_SIB_MAX` trang cùng trích — survey lớn, trang tổng hợp nhiều nguồn):
    liệt kê 6 cái tên đầu bảng chữ cái trong 50 trang là nhiễu, không phải điều hướng. Giữ đúng
    trường hợp có ích: 1 paper bị chẻ thành vài trang khái niệm.
    """
    from .ledger import cite_slug

    out: list[str] = []
    for s in note.meta.get("sources") or []:
        fam = by_source.get(cite_slug(str(s)), [])
        if len(fam) > _SIB_MAX:
            continue
        out += [t for t in fam if t != note.title and t not in out]
    return out[:limit]


# Ngân sách thân trang chỉ nên tiêu cho bằng chứng BỔ TRỢ (xMemory, arXiv 2602.02007, NeurIPS
# 2026: truy hồi phẳng trả bằng chứng dư thừa; chọn tập bổ trợ thì đúng hơn mà ít token hơn). Đo
# 2026-12-02 trên trang ĐƯỢC TRẢ THÂN: radar-vault 18% gần trùng (cos ≥ 0.90) trang có thân trước
# nó — cặp tóm tắt/chi tiết, chủ đề chồng lấn — vault cá nhân 1%. 0.90 nằm giữa ngưỡng gộp trùng
# 0.92 (26/26 bản nhồi, 0 oan — `find_duplicates`) và vùng "cùng chủ đề khác ý" ~0.85–0.88.
_DUP_BODY_COS = 0.90
_DUP_LONGER = 1.5       # dài hơn hẳn (≥1.5×) = bản RỘNG hơn (vd chi tiết sau tóm tắt) → vẫn đọc


def _near_duplicate_of(
    t: str, note: Note, bodied: list[str], vec_of: dict[str, list[float]],
    page_by_title: dict[str, Note],
) -> str | None:
    """Trang ĐÃ có thân mà `note` gần trùng và `note` không rộng hơn hẳn → tên trang đó."""
    v = vec_of.get(t)
    if v is None:
        return None
    from .. import embeddings

    for b in bodied:
        bv = vec_of.get(b)
        if (bv is not None and embeddings.cosine(v, bv) >= _DUP_BODY_COS
                and len(note.body) < _DUP_LONGER * len(page_by_title[b].body)):
            return b
    return None


@read_snapshot
def query_context(
    vault: str | Path, question: str, k: int = 8, *, full_body: bool = False,
    graph_hops: int = 1, neighbor_budget: int = 4, exclude_sensitive: bool = True,
    rerank: bool = False, body_budget: int = _BODY_BUDGET, dedupe_bodies: bool = True,
) -> dict:
    """Truy hồi cho answer/MCP/web: hybrid search xếp hạng → index.md BÙ trang search sót → 1-hop.

    `full_body=True`: kèm thân trang để LLM tổng hợp đọc FULL PAGE chứ không phải snippet 200 ký
    tự (pattern Karpathy LLM-Wiki) — nhưng theo NGÂN SÁCH `body_budget` ký tự, tiêu từ trang hạng
    cao xuống (`0` = không giới hạn, hành vi cũ). Hết ngân sách: trang còn lại chỉ trả THẺ (title +
    snippet + `outline` các mục + `links`) kèm `body_omitted=True` → agent gọi `wiki_read` khi thật
    sự cần. Đo golden 40 câu: 12.197 → 4.234 token/câu (−65%), đáp án vẫn nằm trong payload 40/40
    (39/40 câu đáp án ở NGAY trang hạng 1) — trả 12 trang đầy đủ là trả thừa, không phải trả đúng.
    `graph_hops=1`: thêm wikilink/backlink 1-hop từ trang direct, có budget riêng.
    `dedupe_bodies`: trang gần trùng một trang ĐÃ có thân chỉ trả THẺ (`near_duplicate_of`) →
    ngân sách dành cho trang bổ trợ xếp sau. Thứ hạng/`found` không đổi (recall@k giữ nguyên).
    """
    all_pages = iter_wiki_pages(vault)
    page_by_title = {
        p.title: p for p in all_pages
        if not exclude_sensitive or not is_sensitive_note(p)
    }
    _canon = title_resolver(page_by_title)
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
    # 2. Hybrid search trên nội dung trang = XẾP HẠNG CHÍNH.
    hits = _w.search(vault, question, k=k, rerank=rerank)
    hit_titles = [h.title for h in hits if h.title in page_by_title]
    # Index chỉ BÙ trang search bỏ sót (xếp SAU). Khớp index = đếm âm tiết trùng dòng catalog —
    # tín hiệu yếu (tiếng Việt tách âm tiết 'tổ','chức','định'…): đặt TRƯỚC search từng đẩy trang
    # đúng khỏi top-k (golden 22 câu: recall trang-gold @5 50% vs search 100% — RAGAS 2026-09-18).
    direct = (hit_titles + [t for t in index_matches if t not in hit_titles])[:k]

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
    if question.strip():                 # client gọi câu rỗng → đừng để dòng `query | ` rỗng vào sổ
        log_event(vault, "query", question[:80])
    snip = {h.title: h.snippet for h in hits}
    q_tok = _tok(question)               # list (không dùng lại tên q_terms = set ở phần index trên)
    left = body_budget if body_budget > 0 else None      # None = không giới hạn (hành vi cũ)
    by_source = _pages_by_source(page_by_title) if full_body else {}
    vec_of: dict[str, list[float]] = {}
    if full_body and dedupe_bodies and len(ordered) > 1:
        notes = [page_by_title[t] for t in ordered if t in page_by_title]
        try:
            vec_of = {n.title: v for n, v in
                      zip(notes, _w._page_vectors(vault, notes), strict=False)}
        except Exception:  # noqa: BLE001 — embedding lỗi/offline → không lọc trùng, như cũ
            vec_of = {}
    bodied: list[str] = []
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
            # Thẻ (outline/links) CHỈ ở đường đọc-thân: `wiki_query` chạy k=100 chỉ cần snippet —
            # gắn mục lục cho 100 trang thì tiết kiệm chỗ này lại tiêu chỗ khác.
            entry["outline"] = page_outline(note.body)     # trang này có những mục nào
            entry["links"] = outgoing.get(t, [])[:12]      # … và đi tiếp được sang đâu
            if sib := _same_source_siblings(by_source, note):
                # Trang ANH EM: cùng biên dịch từ một nguồn thô. 1 paper thường bị chẻ thành nhiều
                # trang khái niệm; đo `sb eval raw`: truy hồi trúng ≥1 trang gold 85% nhưng lấy ĐỦ
                # mọi trang cùng nguồn chỉ ~46% @5 → agent cần biết còn trang nào để `wiki_read`.
                entry["same_source"] = sib
            if dup := _near_duplicate_of(t, note, bodied, vec_of, page_by_title):
                entry["body_omitted"] = True             # gần trùng trang đã đọc → chỉ THẺ
                entry["near_duplicate_of"] = dup
            elif left is None or len(note.body) <= left:
                entry["body"] = note.body
                left = None if left is None else left - len(note.body)
                bodied.append(t)
            elif left >= _MIN_CHUNK:
                entry["body"] = _fit_body_capped(note.body, q_tok, left)
                entry["body_trimmed"] = True
                left = 0
                bodied.append(t)
            else:
                entry["body_omitted"] = True             # chỉ còn thẻ → wiki_read nếu cần
        pages.append(entry)
    return {
        "question": question,
        "found": bool(ordered),
        # Trả TỐI ĐA 20 tên: đây là tín hiệu YẾU (trùng âm tiết dòng catalog) chỉ để client biết
        # "còn trang nào nữa"; đo thật trung bình 4.662 ký tự/câu (đỉnh 10.549) = 18% payload.
        "index_matches": index_matches[:20],
        "pages": pages,
    }


def _enrich_page_bodies(
    vault: str | Path, pages: list[dict], *, direct_limit: int | None = None,
    other_limit: int | None = None,
) -> list[dict]:
    """Nạp lại thân trang đầy đủ (không cắt — ``*_limit=None``).

    TÔN TRỌNG ngân sách của `query_context`: trang đã bị cắt/bỏ thân (`body_trimmed`/`body_omitted`)
    thì GIỮ NGUYÊN — nếu không, `answer()` nạp lại full body và ngân sách thành vô nghĩa.
    """
    out: list[dict] = []
    for p in pages:
        if p.get("body_trimmed") or p.get("body_omitted"):
            out.append(p)
            continue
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


# Cửa sổ RAW (bitter lesson / Hatchery): wiki L0 → đào nguồn thô gắn sources, không nhét cả paper.
_RAW_CHUNK = 1_200          # ký tự/chunk khi chọn cửa sổ ngữ nghĩa
_RAW_WIN_BUDGET = 8_000     # ngân sách CHUNG mọi cửa sổ raw trong 1 lượt fallback
_RAW_MAX_NOTES = 4          # tối đa note thô đưa vào pool chunk (ưu tiên sources= wiki)
_RAW_MAX_CHUNKS = 80        # trần embed mỗi lượt — tránh O(paper dài)
_NEEDLE_BUDGET_CAP = 2_500  # dành sẵn cho cửa sổ khớp kim (số/%/ID) trước cosine
# Kim trong câu hỏi: số, %, $, chuỗi ngoặc kép, path, token có chữ+số/gạch dưới (OOLONG-Query_212).
_NEEDLE_RE = re.compile(
    r"\"([^\"\n]{2,80})\"|'([^'\n]{2,80})'|"
    r"\$\d+(?:[.,]\d+)*%?|\d+(?:[.,]\d+)+%?|\d+%|"
    r"\./[\w.-]+|[\w.-]+/[\w./-]{2,}|"
    r"\b(?=[A-Za-z0-9_-]*\d)[A-Za-z][A-Za-z0-9_-]{3,}\b"
)


def _query_needles(query: str) -> list[str]:
    """Tách 'kim' từ câu hỏi — Direct Corpus Interaction: grep thắng cosine ở số liệu/ID."""
    found: list[str] = []
    for m in _NEEDLE_RE.finditer(query or ""):
        g = next((x for x in m.groups() if x), m.group(0))
        g = (g or "").strip()
        if len(g) >= 2:
            found.append(g)
    out, seen = [], set()
    for n in found:
        key = n.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(n)
    return out


def _window_around(body: str, idx: int, width: int) -> str:
    """Cắt cửa sổ quanh vị trí khớp, cố bám ranh giới dòng."""
    if width <= 0 or not body:
        return ""
    if len(body) <= width:
        return body
    start = max(0, idx - width // 3)
    end = min(len(body), start + width)
    if start > 0:
        nl = body.rfind("\n", start, idx)
        if nl != -1 and idx - nl < width // 2:
            start = nl + 1
    if end < len(body):
        nl = body.find("\n", end - width // 10, end + width // 5)
        if nl != -1:
            end = nl
    return body[start:end]


def _needle_windows(
    notes: list[Note],
    needles: list[str],
    *,
    budget: int,
    width: int = 2_400,
) -> list[dict]:
    """Ghim cửa sổ quanh kim trong nguồn ưu tiên — trước khi cosine chọn đoạn chủ đề lạc số."""
    if budget <= 0 or not notes or not needles:
        return []
    hits: list[dict] = []
    left = budget
    seen_body: set[str] = set()
    for n in notes:
        if left < 200:
            break
        low = (n.body or "").lower()
        best_pos, best_n = -1, ""
        for needle in needles:
            pos = low.find(needle.lower())
            if pos < 0:
                continue
            # Ưu tiên kim dài/hiếm (ID) hơn số ngắn trùng nhiều chỗ.
            if best_pos < 0 or len(needle) > len(best_n):
                best_pos, best_n = pos, needle
        if best_pos < 0:
            continue
        w = _window_around(n.body, best_pos, min(width, left))
        if not w.strip() or w in seen_body:
            continue
        seen_body.add(w)
        hits.append({
            "title": n.title,
            "path": "",  # caller điền ledger key
            "body": w,
            "score": 2.0,  # cao hơn cosine thuần → luôn đứng đầu khi merge
            "_note": n,
            "_needle": best_n,
        })
        left -= len(w)
    return hits


def _paragraph_chunks(body: str, chunk: int = _RAW_CHUNK) -> list[str]:
    """Ghép đoạn văn thành khối ≤ ``chunk`` — ranh giới đọc được, không cắt giữa câu HTML/PDF.

    Soft-flush ở ~85% chunk: tránh dính đoạn lạc đề vào đuôi cửa sổ gần đầy (đoạn số liệu
    ngắn hay bị ghép sau khối padding dài).
    """
    paras = [p for p in re.split(r"\n\s*\n|\n", body or "") if p.strip()]
    if not paras:
        return []
    soft = max(200, int(chunk * 0.85))
    out: list[str] = []
    buf = ""
    for p in paras:
        need = len(p) + (1 if buf else 0)
        if buf and (len(buf) + need > chunk or (len(buf) >= soft and need > 40)):
            out.append(buf)
            buf = ""
        buf = f"{buf}{p}\n" if buf else f"{p}\n"
    if buf.strip():
        out.append(buf)
    return out


def _keyword_best_window(
    body: str, q_terms: set[str], width: int, weights: dict[str, float] | None = None,
) -> str:
    """Cửa sổ khớp từ-query nhất (0 embed) — fallback khi tắt semantic / embed lỗi.

    ``weights`` (IDF từ `raw_term_scores`): chấm Σ idf(từ CÓ MẶT) thay vì đếm số lần lặp — đếm
    lặp làm đoạn nhắc 'model' 9 lần thắng đoạn duy nhất chứa 'CATMIL' + '0.873'."""
    if width <= 0:
        return ""
    if len(body) <= width:
        return body
    if not q_terms:
        return _clip(body, width)
    paras = [p for p in re.split(r"\n\s*\n|\n", body) if p.strip()]
    best, best_sc = "", -1
    for i in range(len(paras)):
        buf, j = "", i
        while j < len(paras) and len(buf) + len(paras[j]) + 1 <= width:
            buf += paras[j] + "\n"
            j += 1
        if not buf:
            buf = paras[i][:width]
        low = buf.lower()
        if weights:
            sc = sum(weights.get(t, 0.0) for t in q_terms if t in low)
        else:
            sc = sum(low.count(t) for t in q_terms)
        if sc > best_sc:
            best, best_sc = buf, sc
    return best or _clip(body, width)


def _keyword_chunks(
    body: str, q_terms: set[str], width: int, weights: dict[str, float],
    needles: list[str] | None = None, chunk: int = 600,
) -> str:
    """Ghép các KHỐI ~``chunk`` ký tự điểm cao nhất (Σ idf từ có mặt, kim cộng thêm) tới đủ
    ``width``, giữ thứ tự gốc, nối bằng ' … '.

    Vì sao (đo 2026-12-07, radar-vault, 40 câu từ nguồn thô): một cửa sổ LIỀN 2.400 ký tự trên
    README/tin dài 10–30k ký tự trượt dòng chứa đáp án ở 14/40 câu dù note đã đứng hạng 1 —
    tên riêng nằm ở đầu bài, con số ở giữa. Chọn nhiều khối rời bắt được cả hai."""
    if width <= 0:
        return ""
    if len(body) <= width:
        return body
    parts = _paragraph_chunks(body, chunk)
    if not parts:
        return _clip(body, width)
    nd = [n.lower() for n in (needles or []) if n]
    top_w = max(weights.values()) if weights else 1.0
    scored = []
    for i, c in enumerate(parts):
        low = c.lower()
        sc = sum(weights.get(t, 0.0) for t in q_terms if t in low)
        sc += sum(top_w for n in nd if n in low)
        scored.append((sc, i))
    scored.sort(key=lambda x: (-x[0], x[1]))
    pick, used = [], 0
    for sc, i in scored:
        if sc <= 0 and pick:
            break
        if used + len(parts[i]) > width:
            continue
        pick.append(i)
        used += len(parts[i]) + 3
    if not pick:
        return _keyword_best_window(body, q_terms, width, weights)
    pick.sort()
    return " … ".join(parts[i].strip() for i in pick)


def _rawwin_cache_path(vault: str | Path) -> Path:
    """Cache embed cửa sổ raw — TÁCH khỏi `.embcache` wiki (embed_cached prune theo lô hiện tại)."""
    return meta_dir(vault) / ".rawwin.embcache.json"


def _chunk_fusion_score(
    cosine: float,
    chunk: str,
    q_terms: set[str],
    needles: list[str],
) -> float:
    """Cosine + từ khoá + kim — golden_raw hay hỏi số/ID mà cosine chọn đoạn mở đầu lạc đề."""
    low = (chunk or "").lower()
    kw = 0.0
    if q_terms:
        kw = sum(1 for t in q_terms if t in low) / len(q_terms)
    needle = 0.0
    for n in needles:
        if n.lower() in low:
            needle += 0.35 + 0.05 * min(len(n), 20)
    return float(cosine) + 0.30 * kw + needle


def _semantic_windows(
    vault: str | Path,
    query: str,
    notes: list[Note],
    *,
    budget: int,
    chunk: int = _RAW_CHUNK,
    max_chunks: int = _RAW_MAX_CHUNKS,
    needles: list[str] | None = None,
) -> list[dict]:
    """Chọn cửa sổ fusion (cosine+keyword+kim) từ note thô gắn wiki (bitter-lesson L1→L2).

    Trả [{title, path, body, score}] — mỗi note tối đa 1 hit (các chunk thắng nối lại).
    Embed lỗi → [] để caller lùi keyword window.
    """
    if budget <= 0 or not notes or not (query or "").strip():
        return []
    from .. import embeddings

    needles = needles if needles is not None else _query_needles(query)
    q_terms = {t for t in _tok(query) if len(t) > 1}
    cands: list[tuple[Note, str]] = []
    for n in notes:
        for c in _paragraph_chunks(n.body, chunk)[:max_chunks]:
            cands.append((n, c))
            if len(cands) >= max_chunks:
                break
        if len(cands) >= max_chunks:
            break
    if not cands:
        return []
    try:
        cache = _rawwin_cache_path(vault)
        texts = [query] + [c for _, c in cands]
        vecs = embeddings.embed_cached(texts, cache)
        qv, cvs = vecs[0], vecs[1:]
        fused = [
            _chunk_fusion_score(embeddings.cosine(qv, cvs[i]), cands[i][1], q_terms, needles)
            for i in range(len(cands))
        ]
        order = sorted(range(len(cands)), key=lambda i: fused[i], reverse=True)
    except Exception:  # noqa: BLE001 — không có onnx/model → caller dùng keyword
        return []

    # Gom chunk theo note rồi nối trong ngân sách chung — chỉ giữ chunk gần điểm tốt nhất
    # của note (tránh nhồi nốt padding cosine thấp cho đủ budget).
    picked: dict[str, dict] = {}
    left = budget
    for i in order:
        n, c = cands[i]
        key = str(n.path.resolve())
        sc = fused[i]
        if key in picked:
            cur = picked[key]
            if sc < max(0.35, 0.85 * cur["score"]):
                continue
            if left < 80 or len(c) > left:
                continue
            if c in cur["body"]:
                continue
            cur["body"] = f"{cur['body'].rstrip()}\n\n{c}"
            left -= len(c)
            continue
        if len(c) > left:
            continue
        picked[key] = {
            "title": n.title,
            "path": _ledger_key(vault, n.path),
            "body": c,
            "score": round(sc, 3),
        }
        left -= len(c)
        if left < 300:
            break
    return sorted(picked.values(), key=lambda h: h["score"], reverse=True)


def search_raw(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    prefer_sources: list[str] | None = None,
    body_limit: int | None = None,
    windows: bool = True,
) -> list[dict]:
    """Hybrid Wiki-RAG: tìm note RAW (00_Inbox…) theo keyword (+ ưu tiên sources= trang wiki).

    Trả [{title, path, body, score}].

    ``windows=True`` (mặc định, bitter lesson): thay vì cắt đầu note / nhét cả paper, chọn
    **cửa sổ** khớp câu hỏi — kim (số/ID) ghim trước, rồi fusion cosine+keyword trên
    `prefer_sources`, thiếu thì cửa sổ keyword. ``body_limit`` = ngân sách CHUNG (mặc định
    ``_RAW_WIN_BUDGET``); ``windows=False`` giữ hành vi cũ (cắt đầu mỗi note, ``None`` = full).
    """
    hits: list[dict] = []
    seen: set[str] = set()
    q_terms = {t for t in _tok(query) if len(t) > 1}
    needles = _query_needles(query)
    budget = body_limit if body_limit is not None else (_RAW_WIN_BUDGET if windows else None)

    # 1) Ưu tiên raw gắn sources= của trang wiki vừa hit (agent "đào source").
    prefer_notes: list[Note] = []
    for cite in prefer_sources or []:
        rp = _resolve_source_cite(vault, str(cite))
        if rp is None:
            continue
        key = str(rp.resolve())
        if key in seen:
            continue
        try:
            n = load_note(rp)
        except (OSError, ValueError):
            continue
        if is_sensitive_note(n):
            continue
        seen.add(key)
        prefer_notes.append(n)
        if len(prefer_notes) >= _RAW_MAX_NOTES:
            break

    if windows and prefer_notes and budget:
        # 1a) Ghim kim trước — golden_raw: cosine hay chọn đoạn chủ đề, bỏ dòng có số/ID.
        needle_cap = min(_NEEDLE_BUDGET_CAP, budget // 3) if needles else 0
        for h in _needle_windows(prefer_notes, needles, budget=needle_cap):
            n = h.pop("_note")
            h.pop("_needle", None)
            h["path"] = _ledger_key(vault, n.path)
            hits.append(h)
        used = sum(len(h.get("body") or "") for h in hits)
        left = max(0, budget - used)
        # 1b) Fusion semantic trên phần ngân sách còn lại (bỏ note đã ghim kim đủ dày).
        sem_notes = [
            n for n in prefer_notes
            if not any(
                h.get("path") == _ledger_key(vault, n.path) and len(h.get("body") or "") > 800
                for h in hits
            )
        ] or prefer_notes
        if left >= 200:
            sem = _semantic_windows(
                vault, query, sem_notes, budget=left, needles=needles,
            )
            if sem:
                for h in sem:
                    key = h["path"]
                    if any(x.get("path") == key for x in hits):
                        # Đã có cửa sổ kim → nối thêm chunk fusion nếu còn chỗ và khác nội dung.
                        cur = next(x for x in hits if x["path"] == key)
                        extra = h["body"]
                        if extra and extra not in cur["body"] and used + len(extra) <= budget:
                            cur["body"] = f"{cur['body'].rstrip()}\n\n{extra}"
                            used += len(extra)
                        continue
                    hits.append(h)
                    used += len(h.get("body") or "")
            elif not hits:
                # Embed lỗi / không chunk → cửa sổ keyword trên từng note ưu tiên.
                left = budget
                for n in prefer_notes:
                    if left < 200:
                        break
                    w = _keyword_best_window(n.body, q_terms, min(_RAW_CHUNK * 2, left))
                    if not w.strip():
                        continue
                    hits.append({
                        "title": n.title,
                        "path": _ledger_key(vault, n.path),
                        "body": w,
                        "score": 1.0,
                    })
                    left -= len(w)
    else:
        for n in prefer_notes:
            hits.append({
                "title": n.title,
                "path": _ledger_key(vault, n.path),
                "body": _clip(n.body, body_limit),
                "score": 1.0,
            })

    # 2) Keyword overlap trên mọi note ngoài _Wiki (bổ sung khi chưa đủ k / ngân sách).
    if not q_terms:
        return hits[:k]
    from .rawindex import raw_term_scores

    # Chấm BM25-lite (Σ IDF từ khớp, thưởng tiêu đề) trên chỉ mục SQLite — không đọc 18,5k
    # file/câu; đồng điểm theo đường dẫn như vòng quét cũ, rồi chỉ NẠP các note thắng.
    scores, idf = raw_term_scores(vault, q_terms)
    ranked = sorted(scores.items(), key=lambda x: x[0])
    ranked.sort(key=lambda x: x[1], reverse=True)
    idf_sum = sum(idf.values()) or 1.0
    used = sum(len(h.get("body") or "") for h in hits) if windows else 0
    left = (budget - used) if (windows and budget is not None) else None
    # Kim chưa thấy trong prefer → quét FTS trước theo kim (DCI), rồi mới keyword thường.
    if windows and needles and left is not None and left >= 200:
        for path, cnt in ranked:
            if left < 200 or len(hits) >= k:
                break
            key = str(path.resolve())
            if key in seen:
                continue
            try:
                n = load_note(path)
            except (OSError, ValueError):
                continue
            if is_sensitive_note(n):
                continue
            low = (n.body or "").lower()
            hit_n = next((nd for nd in needles if nd.lower() in low), None)
            if not hit_n:
                continue
            # Khối điểm cao (kim + IDF) thay vì 1 cửa sổ quanh lần xuất hiện ĐẦU của kim — kim
            # kiểu 'owner/repo' khớp ngay dòng tiêu đề, cửa sổ đó bỏ lỡ chi tiết ở giữa README.
            cap = max(_RAW_CHUNK * 2, left // 2) if not hits else _RAW_CHUNK * 2
            w = _keyword_chunks(n.body, q_terms, min(cap, left), idf, needles)
            if not w.strip():
                continue
            seen.add(key)
            hits.append({
                "title": n.title,
                "path": _ledger_key(vault, n.path),
                "body": w,
                "score": round(1.5 + cnt / idf_sum, 3),
            })
            left -= len(w)
    for path, cnt in ranked:
        if len(hits) >= k:
            break
        if left is not None and left < 200:
            break
        key = str(path.resolve())
        if key in seen:
            continue
        try:
            n = load_note(path)
        except (OSError, ValueError):
            continue
        if is_sensitive_note(n):
            continue
        sc = cnt / idf_sum
        seen.add(key)
        if windows and left is not None:
            # Note hạng đầu (chưa có hit nào) nhận nửa ngân sách: đo 40 câu, đáp án nằm ở note
            # hạng 1 tới 27/36 lần — chia đều 5×2.400 bỏ phí chỗ cho note lạc đề.
            cap = max(_RAW_CHUNK * 2, left // 2) if not hits else _RAW_CHUNK * 2
            body = _keyword_chunks(n.body, q_terms, min(cap, left), idf, needles)
            left -= len(body)
        else:
            body = _clip(n.body, body_limit)
        hits.append({
            "title": n.title,
            "path": _ledger_key(vault, n.path),
            "body": body,
            "score": round(sc, 3),
        })
    return hits[:k]


def _grep_snippet(line: str, rx: re.Pattern[str], width: int = 240) -> str:
    """Dòng khớp, cắt quanh chỗ khớp đầu tiên nếu dài (bảng/đoạn PDF hay dồn cả nghìn ký tự)."""
    line = line.strip()
    if len(line) <= width:
        return line
    m = rx.search(line)
    start = max(0, (m.start() if m else 0) - width // 3)
    return ("…" if start else "") + line[start:start + width] + "…"


def grep_corpus(
    vault: str | Path, pattern: str, *, scope: str = "all", regex: bool = False,
    max_hits: int = 30, per_file: int = 3,
) -> dict:
    """Tìm CHÍNH XÁC chuỗi/regex trên trang wiki và/hoặc note thô, trả từng DÒNG khớp.

    Direct Corpus Interaction (arXiv 2605.05242, NeurIPS 2026): agent tra thẳng kho bằng grep/đọc
    vượt retriever thưa/dày/rerank ở chỗ similarity làm kém — tên riêng, con số, công thức, cụm
    nguyên văn, ghép nhiều manh mối. Không phân biệt hoa/thường; bỏ note nhạy cảm + trang archived
    như mọi đường đọc. Trang wiki xếp trước (đã biên dịch, rẻ để đọc), rồi note thô; trong mỗi nhóm
    file nhiều khớp hơn lên trước. `path` của hit đưa thẳng vào `wiki_read`.

    ponytail: wiki quét tuyến tính (cache `load_note`); raw lọc qua chỉ mục sqlite (`raw_grep`).
    Regex do agent đưa không có timeout (ReDoS chỉ làm chậm server cục bộ) → chặn mẫu >200 ký tự.
    Quá ~100k note: lọc ứng viên bằng BM25 trước khi grep (RISE, arXiv 2606.06880).
    """
    pattern = (pattern or "").strip()
    if not pattern:
        return {"error": "pattern rỗng"}
    if len(pattern) > 200:
        return {"error": "pattern dài quá 200 ký tự"}
    if scope not in ("wiki", "raw", "all"):
        return {"error": "scope phải là wiki | raw | all"}
    try:
        rx = re.compile(pattern if regex else re.escape(pattern), re.IGNORECASE)
    except re.error as e:
        return {"error": f"regex lỗi: {e}"}
    max_hits = max(1, min(int(max_hits or 30), 100))

    cands: list[tuple[int, int, str, Note | Path]] = []      # (nhóm, -số khớp, khoá xếp, note|path)
    if scope in ("wiki", "all"):
        for p in iter_wiki_pages(vault):
            n = len(rx.findall(f"{p.title}\n{p.body}"))
            if n and _is_active(p) and not is_sensitive_note(p):
                cands.append((0, -n, p.title, p))
    if scope in ("raw", "all"):
        from .rawindex import raw_grep

        for path, n in raw_grep(vault, rx, "" if regex else pattern.lower()).items():
            cands.append((1, -n, str(path), path))
    cands.sort(key=lambda c: c[:3])

    hits: list[dict] = []
    files: list[dict] = []
    for group, neg, _key, obj in cands:
        if len(files) >= 20 and len(hits) >= max_hits:
            break
        try:
            note = obj if isinstance(obj, Note) else load_note(obj)
        except (OSError, ValueError):
            continue
        kind = "wiki" if group == 0 else "raw"
        path = note.title if kind == "wiki" else _ledger_key(vault, note.path)
        if len(files) < 20:
            files.append({"title": note.title, "path": path, "kind": kind, "matches": -neg})
        if len(hits) >= max_hits:
            continue
        lines = [(i, ln) for i, ln in enumerate(note.body.splitlines(), 1) if rx.search(ln)]
        for i, ln in (lines or [(0, note.title)])[:per_file]:    # chỉ khớp ở tên → dòng 0 = tên
            hits.append({"title": note.title, "path": path, "kind": kind, "line": i,
                         "text": _grep_snippet(ln, rx)})
    return {
        "pattern": pattern, "scope": scope, "regex": regex,
        "files_matched": len(cands), "total_matches": -sum(c[1] for c in cands),
        "files": files, "hits": hits[:max_hits],
        "truncated": len(hits) > max_hits or len(cands) > len({h["path"] for h in hits}),
    }
