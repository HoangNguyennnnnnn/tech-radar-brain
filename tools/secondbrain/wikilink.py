"""Cascade auto-wikilink — PRECISION-FIRST, đa ngữ (VN/JP/EN), dry-run mặc định.

Linker trong-thân-trang DUY NHẤT (thay `wiki autolink` cũ), cascade "rẻ trước, đắt sau":
  T0 (0 LLM): Aho-Corasick khớp title + `aliases` frontmatter → mask code/frontmatter/link sẵn có
              → boundary check → longest-match → first-occurrence → cap. 1 candidate → auto-link;
              ≥2 candidate (mention nhập nhằng) → T1.
  T1 (0 API): margin rule — cosine ngữ cảnh quanh mention vs profile embedding candidate:
              top1≥TAU_AUTO & (top1-top2)≥DELTA → link; ≥TAU_FLOOR → gray (chờ duyệt); else bỏ.
  Gray + entity mới → `link-review.md` (hàng chờ người duyệt).

Reuse: `embeddings`, `wiki` (iter_wiki_pages, meta_dir). Dep: pyahocorasick, regex (extra `ai`).
Mọi thay đổi qua DIFF; chỉ ghi khi `apply=True` (khớp approval-gate + Git rollback).
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

# ── Tuning (điểm khởi đầu — hiệu chỉnh trên golden set ở Phase 4) ──────────────
TAU_AUTO = 0.82      # T1: cosine tối thiểu để auto-link mention nhập nhằng
DELTA = 0.03         # T1: margin top1-top2 tối thiểu (điểm dồn dải hẹp → margin > ngưỡng)
TAU_FLOOR = 0.60     # dưới ngưỡng này → bỏ qua, không đẩy gray
MAX_LINKS_PER_NOTE = 25
_MIN_LEN_LATIN = 3   # alias Latin < 3 ký tự → bỏ (quá chung, dễ nhiễu)
_MIN_LEN_CJK = 2     # alias CJK < 2 ký tự → bỏ

_MASK = "\x00"       # placeholder giữ NGUYÊN offset khi che vùng cấm


# Full-width ASCII (U+FF01–FF5E) → half-width (1:1, GIỮ offset); ideographic space → space.
# → 'ＧＰＴ' khớp alias 'GPT'. Dùng NFKC toàn cục sẽ đổi độ dài (㍿→株式会社) làm lệch offset.
_FW = {c: c - 0xFEE0 for c in range(0xFF01, 0xFF5F)}
_FW[0x3000] = 0x20


def _nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def _norm(s: str) -> str:
    """Chuẩn hoá KHỚP: NFC + lower + gập full-width→half. Giữ độ dài → offset align với text gốc."""
    return _nfc(s).lower().translate(_FW)


def _has_cjk(s: str) -> bool:
    return any(
        "ぁ" <= c <= "ヿ"      # Hiragana + Katakana
        or "㐀" <= c <= "鿿"   # CJK ideographs (+ Extension A)
        or "豈" <= c <= "﫿"   # CJK compatibility ideographs
        or "ｦ" <= c <= "ﾝ"   # half-width Katakana
        or "가" <= c <= "힣"   # Hangul
        for c in s
    )


def _too_short(key: str) -> bool:
    return len(key) < (_MIN_LEN_CJK if _has_cjk(key) else _MIN_LEN_LATIN)


def _is_acronym(name: str) -> bool:
    """Viết tắt in hoa một khối ('SAT', 'RAG', 'GPT-5'): chỉ được khớp khi mention CŨNG in hoa —
    khớp không phân biệt hoa thường từng nối 'Sat' trong '📅 Sat, 05 Dec' vào trang bộ giải SAT."""
    return name.isupper() and not any(c.isspace() for c in name)


def _aliases_of(page) -> list[str]:
    a = page.meta.get("aliases") or []
    if isinstance(a, str):
        a = [x.strip() for x in a.strip("[]").split(",") if x.strip()]
    return [str(x) for x in a]


# ── Alias index (T0) ──────────────────────────────────────────────────────────

@dataclass
class AliasIndex:
    automaton: object                       # ahocorasick.Automaton
    alias_pages: dict[str, list[str]]       # norm alias → [page title]
    profiles: dict[str, str]                # page title → profile text (title + summary) cho T1
    acronyms: set[str] = field(default_factory=set)   # norm key chỉ đến từ viết tắt in hoa


def build_alias_index(vault: str | Path, *, blocklist: set[str] | None = None) -> AliasIndex:
    """Xây automaton từ title + aliases mọi trang wiki (đa ngữ). 0 LLM."""
    import ahocorasick

    from . import wiki

    blocklist = blocklist or _load_blocklist(vault)
    pages = [
        p for p in wiki.iter_wiki_pages(vault)
        if str(p.meta.get("type")) not in wiki._NAV_TYPES   # moc/guide: bỏ (nối mọi thứ → nhiễu)
    ]
    # Van chống alias PHỔ THÔNG (chống-tái-diễn): 1 trang tin lẻ hay đặt từ khoá chung ('AI Agent',
    # 'NVIDIA', 'An ninh mạng') làm alias → cascade nối MỌI lần nhắc về đúng trang đó (sai). Bỏ khỏi
    # automaton alias nào (KHÔNG phải tiêu đề) xuất hiện ở > df_cap thân trang. TIÊU ĐỀ luôn giữ nên
    # trang concept ở vault cá nhân (nối bằng chính tên nó) KHÔNG bị ảnh hưởng.
    bodies = [p.body.lower() for p in pages]
    df_cap = max(6, len(bodies) // 10)
    _df_cache: dict[str, int] = {}

    def _df(term: str) -> int:
        v = _df_cache.get(term)
        if v is None:
            v = sum(1 for b in bodies if term in b)
            _df_cache[term] = v
        return v

    alias_pages: dict[str, list[str]] = {}
    profiles: dict[str, str] = {}
    cased_only: dict[str, bool] = {}        # key → mọi tên sinh ra key đều là viết tắt in hoa?
    for p in pages:
        profiles[p.title] = f"{p.title}\n{p.meta.get('summary', '')}"
        for name in [p.title, *_aliases_of(p)]:
            key = _norm(name).strip()
            if not key or _too_short(key) or key in blocklist:
                continue
            if name != p.title and _df(name.lower()) > df_cap:   # alias chung (không phải tên) → bỏ
                continue
            alias_pages.setdefault(key, [])
            if p.title not in alias_pages[key]:
                alias_pages[key].append(p.title)
            cased_only[key] = cased_only.get(key, True) and _is_acronym(name.strip())
    a = ahocorasick.Automaton()
    for key, titles in alias_pages.items():
        a.add_word(key, (key, titles))
    if alias_pages:
        a.make_automaton()
    return AliasIndex(a, alias_pages, profiles, {k for k, v in cased_only.items() if v})


def _load_blocklist(vault: str | Path) -> set[str]:
    from . import wiki

    fp = wiki.meta_dir(vault) / "_data" / "blocklist.txt"
    if fp.exists():
        raw = fp.read_text(encoding="utf-8").splitlines()
        return {_norm(ln).strip() for ln in raw if ln.strip()}
    return set()


# ── Masking (giữ offset) ──────────────────────────────────────────────────────

def _mask_regions(text: str) -> str:
    """Thay vùng CẤM bằng placeholder cùng độ dài (giữ offset): frontmatter đầu file, code
    fenced/inline, wikilink/markdown-link sẵn có, URL, heading."""
    import regex as re

    patterns = [
        re.compile(r"(?s)\A---\r?\n.*?\r?\n---"),      # YAML frontmatter (CHỈ đầu file)
        re.compile(r"(?s)```.*?```"),                   # fenced code
        re.compile(r"`[^`\n]*`"),                       # inline code
        re.compile(r"\[\[[^\]]*\]\]"),                  # wikilink sẵn có
        re.compile(r"\[[^\]]*\]\([^)]*\)"),             # markdown link
        re.compile(r"https?://\S+"),                    # URL
        re.compile(r"(?m)^#{1,6}\s[^\n]*$"),            # dòng heading
    ]
    masked = list(text)
    for pat in patterns:
        for m in pat.finditer(text):
            for i in range(m.start(), m.end()):
                masked[i] = _MASK
    return "".join(masked)


def _ok_boundary(hay: str, start: int, end: int) -> bool:
    """Biên hợp lệ: match CJK → luôn OK (không dấu cách). Match Latin → 2 đầu KHÔNG phải chữ/số,
    HOẶC là ký tự CJK (kana/kanji tách run Latin: 'GPTは' → GPT vẫn nối; 'GPTX' → không)."""
    import regex as re

    if _has_cjk(hay[start:end]):
        return True
    before = hay[start - 1] if start > 0 else " "
    after = hay[end] if end < len(hay) else " "
    word = re.compile(r"[\p{L}\p{N}_]")

    def _sep(c: str) -> bool:
        return not word.match(c) or _has_cjk(c)

    return _sep(before) and _sep(after)


# ── Cascade link_pass ─────────────────────────────────────────────────────────

@dataclass
class LinkPassResult:
    new_text: str
    linked: list[tuple[str, str]] = field(default_factory=list)     # (mention, page)
    ambiguous: list[dict] = field(default_factory=list)             # gray → link-review
    changed: bool = False


def link_pass(
    text: str, index: AliasIndex, *, self_title: str = "", max_links: int = MAX_LINKS_PER_NOTE,
    gate: float | None = None,
) -> LinkPassResult:
    """T0 + T1 trên 1 note. Trả text mới (chưa ghi) + danh sách link + case nhập nhằng (gray).

    ``gate``: cổng ngữ nghĩa BẮT BUỘC cho MỌI link (kể cả candidate duy nhất) — cosine
    (ngữ cảnh quanh mention ↔ profile trang đích) phải ≥ gate, không đạt/offline → KHÔNG link.
    Cần cho vault mà alias là cụm đa nghĩa (radar: 'tiện ích', 'giao thông'…) — T0 khớp chuỗi
    thuần sẽ link bừa vào ngữ cảnh không liên quan.
    """
    text = _nfc(text)
    if not index.alias_pages:
        return LinkPassResult(text)
    # lower + gập full-width (đều 1:1, giữ độ dài) → offset align với text gốc + khớp alias _norm.
    hay = _mask_regions(text).lower().translate(_FW)

    # 1. Thu match, bỏ match chạm vùng mask, boundary check.
    raw: list[tuple[int, int, list[str]]] = []
    for end_i, (key, titles) in index.automaton.iter(hay):
        start = end_i - len(key) + 1
        seg = hay[start:end_i + 1]
        if _MASK in seg or not _ok_boundary(hay, start, end_i + 1):
            continue
        if key in index.acronyms and not text[start:end_i + 1].isupper():
            continue
        raw.append((start, end_i + 1, titles))

    # 2. Longest-match: overlap thì giữ match DÀI nhất (quét trái→phải, ưu tiên dài).
    raw.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    occupied: list[tuple[int, int]] = []
    chosen: list[tuple[int, int, list[str]]] = []
    for start, end, titles in raw:
        if any(start < e and end > s for s, e in occupied):
            continue
        occupied.append((start, end))
        chosen.append((start, end, titles))
    chosen.sort(key=lambda x: x[0])            # về lại document order

    # 3. Quyết định T0/T1 + first-occurrence + cap. Chèn từ CUỐI về ĐẦU (không lệch offset).
    linked_targets: set[str] = set()
    edits: list[tuple[int, int, str]] = []     # (start, end, replacement)
    result = LinkPassResult(text)
    for start, end, titles in chosen:
        if len(edits) >= max_links:
            break
        mention = text[start:end]
        cands = [t for t in titles if t != self_title]
        if not cands:
            continue
        ctx = text[max(0, start - 120):end + 120]
        if len(cands) == 1:
            target = cands[0]
        else:                                  # T1: nhập nhằng → margin rule
            decision, target = _disambiguate(ctx, cands, index.profiles)
            if decision == "gray":
                result.ambiguous.append({"mention": mention, "candidates": cands, "context": ctx})
                continue
            if decision == "skip" or not target:
                continue
        if gate is not None:                   # cổng ngữ nghĩa: mọi link phải khớp ngữ cảnh
            sc = _ctx_score(ctx, target, index.profiles)
            if sc is None or sc < gate:
                continue
        if target in linked_targets:           # first-occurrence per target
            continue
        linked_targets.add(target)
        repl = f"[[{target}]]" if _norm(mention) == _norm(target) else f"[[{target}|{mention}]]"
        edits.append((start, end, repl))
        result.linked.append((mention, target))

    for start, end, repl in sorted(edits, key=lambda x: -x[0]):
        text = text[:start] + repl + text[end:]
    result.new_text = text
    result.changed = bool(edits)
    return result


def _ctx_score(context: str, target: str, profiles: dict[str, str]) -> float | None:
    """Cosine (ngữ cảnh ↔ profile trang đích) cho cổng gate. None = offline/không chấm được."""
    from . import embeddings

    try:
        ctx_vec = embeddings.embed([context])[0]
        prof_vec = embeddings.embed([profiles.get(target, target)])[0]
        return embeddings.cosine(ctx_vec, prof_vec)
    except Exception:  # noqa: BLE001 — không chấm được thì để caller quyết (gate → bỏ link)
        return None


def _disambiguate(
    context: str, candidates: list[str], profiles: dict[str, str],
) -> tuple[str, str | None]:
    """Margin rule (0 API): cosine ngữ cảnh vs profile candidate → (link|gray|skip, target)."""
    from . import embeddings

    try:
        ctx_vec = embeddings.embed([context])[0]
        cand_vecs = embeddings.embed([profiles.get(t, t) for t in candidates])
    except Exception:  # noqa: BLE001 — offline/no model → coi như gray (để người duyệt)
        return "gray", candidates[0]
    scored = sorted(
        ((embeddings.cosine(ctx_vec, v), t) for v, t in zip(cand_vecs, candidates, strict=False)),
        reverse=True,
    )
    top1 = scored[0][0]
    top2 = scored[1][0] if len(scored) > 1 else 0.0
    if top1 >= TAU_AUTO and (top1 - top2) >= DELTA:
        return "link", scored[0][1]
    if top1 >= TAU_FLOOR:
        return "gray", scored[0][1]
    return "skip", None


# ── Driver + link-review.md ───────────────────────────────────────────────────

def _review_path(vault: str | Path) -> Path:
    from . import wiki

    return wiki.meta_dir(vault) / "link-review.md"


def run(
    vault: str | Path, target: str | Path | None = None, *,
    apply: bool = False, review: bool = True, gate: float | None = None,
) -> dict:
    """Chạy cascade trên 1 note (hoặc CẢ _Wiki nếu target=None). DRY-RUN mặc định (chỉ diff).

    apply=True → ghi link vào file + append gray vào link-review.md. Idempotent (link sẵn bị mask).
    review=False → bỏ ghi link-review.md (vault bot như radar: hàng nghìn gray không ai duyệt).
    gate → cổng ngữ nghĩa bắt buộc mọi link (xem link_pass).
    """
    import difflib

    import frontmatter

    from . import wiki

    index = build_alias_index(vault)
    wdir = wiki.wiki_dir(vault)
    if target is not None:
        fp = Path(target)
        files = [fp if fp.is_absolute() or fp.exists() else wdir / f"{target}.md"]
    else:
        files = [f for f in sorted(wdir.rglob("*.md")) if f.parent.name != "_meta"]

    diffs: list[str] = []
    total_links = 0
    gray: list[dict] = []
    changed_files = 0
    for fp in files:
        if not fp.exists():
            continue
        note = wiki.load_note(fp)
        res = link_pass(note.body, index, self_title=note.title, gate=gate)
        for amb in res.ambiguous:
            gray.append({**amb, "note": fp.name})
        if not res.changed:
            continue
        changed_files += 1
        total_links += len(res.linked)
        diff = "\n".join(difflib.unified_diff(
            note.body.splitlines(), res.new_text.splitlines(),
            fromfile=f"a/{fp.name}", tofile=f"b/{fp.name}", lineterm="",
        ))
        diffs.append(diff)
        if apply:
            post = frontmatter.load(fp)
            post.content = res.new_text
            fp.write_text(frontmatter.dumps(post), encoding="utf-8")

    if gray and review:
        _append_review(vault, gray, apply=apply)
    if apply and changed_files:
        wiki.log_event(vault, "link", f"{total_links} link / {changed_files} trang",
                       f"→ cascade T0/T1 · {len(gray)} gray")
    return {
        "files_changed": changed_files, "links": total_links,
        "gray": len(gray), "diff": "\n\n".join(diffs),
    }


def _append_review(vault: str | Path, gray: list[dict], *, apply: bool) -> None:
    """Ghi case nhập nhằng vào link-review.md (Obsidian dashboard, checkbox) để người duyệt."""
    import datetime

    fp = _review_path(vault)
    lines = [
        "---", "type: moc", f"updated: {datetime.date.today().isoformat()}", "---", "",
        "# Link review — hàng chờ duyệt (auto-wikilink cascade)", "",
        "> Tick `[x]` mục đã chọn rồi chạy `sb wiki review --apply` (hoặc sửa tay).", "",
        "## Mention nhập nhằng (chọn 1 trang)", "",
    ]
    for g in gray:
        cands = " · ".join(f"[[{c}]]" for c in g["candidates"])
        lines.append(f"- [ ] `{g['note']}` — \"{g['mention']}\" → {cands}")
    text = "\n".join(lines) + "\n"
    if apply:
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(text, encoding="utf-8")
