"""Vault repair — chuẩn hoá `_Wiki/` theo `_meta/_SCHEMA.md`. DRY-RUN mặc định (`sb wiki repair`).

0 LLM (idempotent — job đêm chạy `--apply` để vault tự sạch, không cần dọn tay):
  · gỡ file lạ ở `_Wiki/` (cache chết); điền `source_count` còn thiếu;
  · alias trong dòng `Aliases:` của THÂN (ingest cũ) → lọc → GỘP vào frontmatter `aliases`;
  · khối metadata DI SẢN trong thân (`Type:` / `Summary:` / `Aliases:`, cả dạng `- **Type:** …`)
    → gỡ: `Summary:` giữ lại thành đoạn văn, `Type:` bỏ (frontmatter đã có). CHỈ khi CẢ khối
    toàn key di sản — infobox lẫn key khác (`- **Developer:** …`) giữ nguyên;
  · stub radar (`concept-stub`): `summary`/`aliases` an toàn lấy từ trang đầy đủ ở vault cá nhân;
    deep-link tới trang đã gộp → trỏ về chủ mới (tên cũ là alias của nó); dựng lại
    `Bản đồ — Khái niệm nền` khi danh mục đổi.
LLM (opt-in `summaries=True`): sinh `summary` 1 dòng cho concept/entity thiếu — task=cheap, theo
lô, BỎ trang nhạy cảm (không gửi cloud). `summary` nuôi index.md + profile T1 auto-link (§2.4).
Frontmatter sửa TẠI CHỖ (`vault_io.patch_frontmatter`), thân qua `vault_io.write_body` (khối YAML
giữ nguyên văn). KHÔNG đổi `updated`: dọn hình thức không phải sửa nội dung — đổi sẽ làm lệch
recency prior của search.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

_STRAY = (".embcache.json",)          # cache cũ ở _Wiki/ trước khi dời về _meta/ — code không đọc
_ALIAS_LINE = re.compile(r"^\s*[-*]?\s*\**\s*Aliases\s*\**\s*:\s*\**\s*(.+)$", re.M | re.I)
# alias ↔ tiêu đề (embed STS): dưới ngưỡng đa số là thuật ngữ LIÊN QUAN/mảnh vỡ, không phải tên
# khác của trang (đo 238 ứng viên vault 2026-09-18: <0.60 gần như toàn rác; bản dịch VN ~0.62–0.70).
_ALIAS_MIN_SIM = 0.60
# Trang TRI THỨC (kể cả `note` — _SCHEMA: 'trang tổng hợp nhẹ hơn concept', vd Agentic RAG): search
# dùng summary + aliases (embedding + BM25 + khớp tên) → thiếu là truy hồi hụt.
_NEEDS_SUMMARY = {"concept", "entity", "note"}
# Note radar (tag type/radar) do `radar notes` VIẾT LẠI mỗi đêm: 'Điểm chính' là tóm tắt, TỪ KHOÁ là
# alias → repair không đòi LLM sinh summary/alias cho ~1.3k trang máy (sẽ cũ ngay đêm sau).
_PIPELINE_TAG = "type/radar"


def _knowledge_page(p) -> bool:
    tags = _as_list(p.meta.get("tags"))
    return p.meta.get("type") in _NEEDS_SUMMARY and _PIPELINE_TAG not in tags

# Quy ước tên trang điều hướng (_SCHEMA §2): 'Bản đồ — …' = moc, 'Hướng dẫn — …' = guide.
_NAV_PREFIX = {"Bản đồ — ": "moc", "Hướng dẫn — ": "guide"}
_BODY_CHARS = 1200                    # phần thân gửi LLM để tóm tắt (đủ ý, rẻ token)
_LEGACY_KEY = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?(type|summary|aliases)(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*?)\s*$", re.I)
_INLINE_SUMMARY = re.compile(r"\|\s*(?:\*\*)?Summary(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*)$", re.I)
_LINK_TARGET = re.compile(r"\[\[([^\]|#]+)")

_SUMMARY_PROMPT = (
    "Viết `summary` MỘT dòng (≤ 160 ký tự, tiếng Việt, giữ thuật ngữ gốc) cho MỖI trang wiki dưới "
    "đây: nói trang đó LÀ GÌ / nói gì. Không mở đầu bằng 'Trang này', không bịa ngoài nội dung.\n"
    'Chỉ trả JSON object {"<số trong [ ]>": "<summary>"}.\n\n'
)
_ALIAS_PROMPT = (
    "Với MỖI trang wiki dưới đây, liệt kê TÊN GỌI KHÁC của CHÍNH khái niệm/thực thể đó (dùng để "
    "tự nối link đa ngữ): bản dịch Việt↔Anh, tên đầy đủ↔viết tắt chuẩn, tên chính thức↔tên thường "
    "gọi. KHÔNG đưa thuật ngữ liên quan, khái niệm rộng/hẹp hơn, tên sản phẩm/tác giả/tổ chức "
    "khác, cụm chung chung. Không có tên khác THẬT → []. Tối đa 3 tên/trang.\n"
    'Chỉ trả JSON object {"<số trong [ ]>": ["tên khác", ...]}.\n\n'
)


@dataclass
class RepairPlan:
    stray: list[Path] = field(default_factory=list)
    source_count: dict[Path, int] = field(default_factory=dict)
    summary: dict[Path, str] = field(default_factory=dict)
    aliases: dict[Path, list[str]] = field(default_factory=dict)
    body: dict[Path, str] = field(default_factory=dict)   # thân mới (gỡ di sản / sửa deep-link)
    sources: dict[Path, list[str]] = field(default_factory=dict)  # đường dẫn → [[slug|nhãn]]
    page_type: dict[Path, str] = field(default_factory=dict)      # 'Bản đồ — …' → moc …
    stubs: int = 0                    # stub radar được đồng bộ (summary/aliases/deep-link)
    hub: bool = False                 # danh mục khái niệm radar cần dựng lại
    missing_summary: int = 0          # concept/entity thiếu summary (đủ điều kiện gửi LLM)
    missing_aliases: int = 0          # concept/entity CHƯA rà alias (key vắng; `[]` = đã rà)
    skipped_sensitive: int = 0        # thiếu summary nhưng nhạy cảm → không gửi cloud
    failed_batches: int = 0

    @property
    def edits(self) -> dict[Path, dict]:
        out: dict[Path, dict] = {}
        for p, n in self.source_count.items():
            out.setdefault(p, {})["source_count"] = n
        for p, s in self.summary.items():
            out.setdefault(p, {})["summary"] = s
        for p, a in self.aliases.items():
            out.setdefault(p, {})["aliases"] = a
        for p, s in self.sources.items():
            out.setdefault(p, {})["sources"] = s
        for p, t in self.page_type.items():
            out.setdefault(p, {}).update({"type": t, "tags": [f"type/{t}"]})
        return out


def _as_list(v) -> list:
    return v if isinstance(v, list) else [v] if v else []


def _legacy_split(text: str) -> tuple[str, list[str]]:
    """→ (thân đã gỡ khối di sản, các dòng bị bỏ HẲN). Khối = các dòng liền nhau không trống; chỉ
    gỡ khi MỌI dòng là key `Type`/`Summary`/`Aliases`. Bỏ qua code fence."""
    out: list[str] = []
    dropped: list[str] = []
    block: list[str] = []
    fence = False

    def flush() -> None:
        found = [_LEGACY_KEY.match(ln) for ln in block]
        if block and all(found):
            for ln, m in zip(block, found, strict=True):
                key, val = m.group(1).lower(), m.group(2)
                if key == "summary":
                    out.append(val)
                elif key == "type" and (s := _INLINE_SUMMARY.search(val)):
                    out.append(s.group(1).strip())
                else:
                    dropped.append(ln)
        else:
            out.extend(block)
        block.clear()

    for ln in text.split("\n"):
        if ln.lstrip().startswith("```"):
            flush()
            fence = not fence
            out.append(ln)
        elif fence or not ln.strip():
            flush()
            out.append(ln)
        else:
            block.append(ln)
    flush()
    new = "\n".join(out)
    return (text if new == text else re.sub(r"\n{3,}", "\n\n", new)), dropped


_AUTO_SECTIONS = ("## Bổ sung định lượng từ nguồn", "## Cập nhật từ truy vấn")


def _dedupe_passages(pages: list, bodies: dict, min_shared: int = 3) -> dict:
    """Khử trùng ZERO-LOSS giữa trang: khối ≥`min_shared` câu nằm nguyên văn ở 2–5 trang → giữ ở
    trang hợp chủ đề nhất (khớp từ với tên/alias/summary), gỡ các DÒNG mà MỌI câu đều đã có ở trang
    giữ khỏi các trang còn lại. Không bao giờ gỡ câu chỉ có ở một trang → không mất thông tin.

    Đo vault 2026-10-03: 16 cặp trang trùng, gom thành 4 khối (39/37/35/13 câu) — đều do `enrich`
    và write-back Reactive CEGAR dán cùng khối của một nguồn vào mọi trang trích nguồn đó (đã chặn
    ở gốc bằng `memory.drop_owned_elsewhere`). Luật này dọn nợ cũ và bắt mọi ca lọt về sau.
    """
    from .wiki import _is_active
    from .wiki.text import _tok, prose_sentences, sentence_owners

    live = [p for p in pages if _is_active(p) and _knowledge_page(p)]
    body_of = {p.title: bodies.get(p.path) or p.body for p in live}
    path_of = {p.title: p.path for p in live}
    owners = sentence_owners(body_of)
    groups: dict[frozenset, set[str]] = {}
    for s, ts in owners.items():
        if 2 <= len(ts) <= 5:
            groups.setdefault(frozenset(ts), set()).add(s)
    by_title = {p.title: p for p in live}
    out: dict = {}
    for ts, sents in groups.items():
        if len(sents) < min_shared:
            continue
        block = set(_tok(" ".join(sents)))

        def score(t: str, block: set = block) -> tuple:
            # TÊN + alias (không dùng summary: summary dài khớp vô tình nhiều từ — đo trên vault, nó
            # kéo khối paper OnlineWiCER sang trang lạc đề). Tỷ lệ khớp → số từ khớp → trang dài hơn
            # (thường là hub, giữ các khối cùng nguồn ở chung một chỗ).
            names = set(_tok(" ".join([t, *map(str, _as_list(by_title[t].meta.get("aliases")))])))
            hit = len(block & names)
            return (hit / max(len(names), 1), hit, len(body_of[t]), t)

        keep = max(ts, key=score)
        for t in ts - {keep}:
            cur = out.get(path_of[t], body_of[t])
            lines = [ln for ln in cur.split("\n")
                     if not ((ss := prose_sentences(ln)) and ss <= sents)]
            out[path_of[t]] = _drop_empty_auto_sections("\n".join(lines))
    return out


def _drop_empty_auto_sections(text: str) -> str:
    """Mục do tool tự chèn ('Bổ sung định lượng…', 'Cập nhật từ truy vấn…') trống sau khi khử trùng
    (chỉ còn dòng trống / '> Câu hỏi:' / '**Fact đã pin:**') → gỡ luôn heading, khỏi để vỏ rỗng."""
    parts = re.split(r"(?m)^(?=## )", text)
    kept = []
    for part in parts:
        head, _, rest = part.partition("\n")
        filler = [ln for ln in rest.split("\n") if ln.strip() and not ln.startswith("> Câu hỏi:")
                  and ln.strip() != "**Fact đã pin:**"]
        if head.startswith(_AUTO_SECTIONS) and not filler:
            continue
        kept.append(part)
    return re.sub(r"\n{3,}", "\n\n", "".join(kept)).rstrip() + "\n"


def strip_legacy_meta(text: str) -> str:
    """Gỡ khối metadata di sản trong thân (xem docstring module)."""
    return _legacy_split(text)[0]


def _keep_links(new: str, dropped: list[str], resolve, self_title: str) -> str:
    """Link [[X]] chỉ nằm trong dòng bị bỏ (cascade từng nối vào `Type:`/`Aliases:`) → chuyển
    xuống `## Liên quan` để KHÔNG mất cạnh đồ thị (trang đích khỏi mồ côi). `resolve`: tên →
    tiêu đề trang thật (None = không tồn tại, bỏ). Bỏ link về chính trang (tên cũ nay là alias)."""
    have = {resolve(t) for t in _LINK_TARGET.findall(new)} | {self_title}
    lost = list(dict.fromkeys(
        t for t in map(resolve, _LINK_TARGET.findall("\n".join(dropped))) if t and t not in have))
    if not lost:
        return new
    bullets = "\n".join(f"- [[{t}]]" for t in lost)
    if m := re.search(r"^## Liên quan[ \t]*$", new, re.M):
        return f"{new[:m.end()]}\n{bullets}{new[m.end():]}"
    return f"{new.rstrip()}\n\n## Liên quan\n{bullets}\n"


def _clean_alias(raw: str) -> str:
    return raw.strip().strip("*`'\" ").rstrip(".").strip()


def _alias_ok(a: str, page, owner_of, blocked) -> bool:
    """Alias hợp lệ cho `page`: không mảnh vỡ (ngoặc [ ] / ngoặc tròn lệch — dòng bị cắt giữa
    link), khác tiêu đề + alias sẵn có, không thuộc trang KHÁC (`owner_of`), không bị gỡ vì chung
    chung (`_meta/_data/blocklist.txt`); tên ≤3 ký tự (viết tắt) phải CÓ trong trang."""
    from .wikilink import _norm

    have = {str(x).casefold() for x in _as_list(page.meta.get("aliases"))}
    if (len(a) < 2 or "[" in a or "]" in a or a.count("(") != a.count(")")
            or a.casefold() in have or a.casefold() == page.title.casefold()
            or _norm(a).strip() in blocked or owner_of(a) not in (None, page.title)):
        return False
    grounded = re.search(rf"(?<!\w){re.escape(a)}(?!\w)", f"{page.title}\n{page.body}")
    return len(a) > 3 or bool(grounded)


def _body_aliases(page, owner_of, blocked: set[str] = frozenset()) -> list[str]:
    """Ứng viên alias MỚI từ các dòng `Aliases:` trong thân (lọc bằng `_alias_ok`)."""
    out: dict[str, str] = {}
    for line in _ALIAS_LINE.findall(page.body):
        for raw in line.split(","):
            if _alias_ok(a := _clean_alias(raw), page, owner_of, blocked):
                out.setdefault(a.casefold(), a)
    return list(out.values())[:6]


def _suggest_aliases(pages: list) -> dict:
    """1 call LLM cho cả lô → {path: [tên khác]} (khoá SỐ như `_summarize`). Trang LLM không
    trả về thì vắng mặt → lần sau hỏi lại (khác `[]` = đã rà, không có)."""
    from . import llm

    blocks = "\n\n".join(
        f"## [{i}] {p.title}\n{str(p.meta.get('summary') or '').strip()}\n{p.body.strip()[:400]}"
        for i, p in enumerate(pages, 1))
    data = llm.parse_json(llm.complete(_ALIAS_PROMPT + blocks, task="cheap", temperature=0.0),
                          dict) or {}
    by_key = {str(i): p for i, p in enumerate(pages, 1)}
    out: dict[Path, list[str]] = {}
    for key, names in data.items():
        page = by_key.get(str(key).strip("[] "))
        if page is not None and isinstance(names, list):
            out[page.path] = [_clean_alias(str(n)) for n in names if str(n).strip()][:3]
    return out


def _filter_aliases(cands: dict, min_sim: float = _ALIAS_MIN_SIM) -> dict[Path, list[str]]:
    """{path: (title, [ứng viên])} → giữ alias là TÊN KHÁC của chính trang: bỏ alias rơi vào ≥2
    trang (nhập nhằng) và alias kém giống tiêu đề (thường là thuật ngữ LIÊN QUAN, không phải
    tên)."""
    from collections import Counter

    from . import embeddings

    seen = Counter(a.casefold() for _, al in cands.values() for a in al)
    pairs = [(p, t, a) for p, (t, al) in cands.items() for a in al if seen[a.casefold()] == 1]
    if not pairs:
        return {}
    v = embeddings.similarity_vectors([t for _, t, _ in pairs] + [a for *_, a in pairs])
    out: dict[Path, list[str]] = {}
    for i, (p, _t, a) in enumerate(pairs):
        if embeddings.cosine(v[i], v[len(pairs) + i]) >= min_sim:
            out.setdefault(p, []).append(a)
    return out


_PAREN_SUFFIX = re.compile(r"\s*\([^)]*\)\s*$")


def _title_owners(pages: list) -> dict[str, set[str]]:
    """Tên chuẩn hoá → các trang có TIÊU ĐỀ đó, kể cả tên gốc bỏ hậu tố '(...)': 'Cache-Augmented
    Generation (CAG)' sở hữu cả 'Cache-Augmented Generation'."""
    from . import wiki

    owners: dict[str, set[str]] = {}
    for q in pages:
        for n in {q.title, _PAREN_SUFFIX.sub("", q.title)}:
            if key := wiki._norm_name(n):
                owners.setdefault(key, set()).add(q.title)
    return owners


def _title_collisions(pages: list, owners: dict[str, set[str]]) -> dict[Path, list[str]]:
    """Alias trùng TIÊU ĐỀ (hoặc tên gốc) của trang KHÁC → tiêu đề thắng, gỡ alias. Vd alias
    'Cache-Augmented Generation' ở trang khác trong khi đã có trang '… (CAG)'; chủ đề radar mang
    alias 'AI Agent' = tên trang khái niệm → search/auto-link kéo nhầm. {path: alias còn lại}."""
    from . import wiki

    out: dict[Path, list[str]] = {}
    by_title = {q.title: q for q in pages}
    moved: dict[str, list[str]] = {}
    for p in pages:
        al = [str(a) for a in _as_list(p.meta.get("aliases"))]
        keep = []
        for a in al:
            other = owners.get(wiki._norm_name(a), set()) - {p.title}
            if not other:
                keep.append(a)
            elif len(other) == 1 and (q := next(iter(other))) and \
                    wiki._norm_name(a) != wiki._norm_name(q):
                moved.setdefault(q, []).append(a)     # chỉ khớp TÊN GỐC → alias chuyển sang chủ
        if len(keep) != len(al):
            out[p.path] = keep
    # Chuyển (không chỉ gỡ): `[[WiCER]]` vốn resolve nhờ alias ở trang SAI — gỡ trơn làm 11 link
    # gãy. Alias sang trang sở hữu tên gốc ('WiCER (…)') → link vẫn resolve, và resolve ĐÚNG trang.
    for q, names in moved.items():
        cur = out.get(by_title[q].path, [str(a) for a in _as_list(by_title[q].meta.get("aliases"))])
        add = [n for n in dict.fromkeys(names) if n.casefold() not in {c.casefold() for c in cur}]
        if add:
            out[by_title[q].path] = [*cur, *add]
    return out


def _safe_stub_alias(a: str) -> bool:
    """Alias chép sang STUB radar phải an toàn với văn bản TIN: ≥2 từ, ≥5 ký tự. Loại viết tắt
    ngắn (`CV` = sơ yếu lý lịch trong tin tuyển dụng, `RL`, `HF`) và từ đơn chung (`Multimodal`)."""
    a = a.strip()
    return len(a) >= 5 and " " in a


def _sync_stubs(vault: str | Path, pages: list, owner_of, rp: RepairPlan) -> None:
    """Stub radar ← trang đầy đủ ở vault cá nhân (qua deep-link): summary, alias an toàn, và trỏ
    lại deep-link khi trang đích đã bị gộp (tên cũ còn là alias của trang giữ)."""
    from . import concepts, vault_io, wiki

    amaps: dict[Path, dict] = {}
    for p in pages:
        if "concept-stub" not in _as_list(p.meta.get("tags")):
            continue
        body = vault_io.read_body(p.path)
        full = None
        if m := wiki.DEEPLINK_RE.search(body):
            name, rel = wiki.deeplink_target(m)
            root = Path(vault).resolve().parent / name
            full = root / rel
            if not full.exists() and wiki.wiki_dir(root).is_dir():
                if root not in amaps:
                    amaps[root] = wiki._alias_map(wiki.iter_wiki_pages(root))
                if owner := amaps[root].get(wiki._norm_name(Path(rel).stem)):
                    label = owner if m.group(1) == Path(rel).stem else m.group(1)
                    rp.body[p.path] = body.replace(
                        m.group(0), f"[{label}]({wiki.deeplink(name, owner)})")
                    full = wiki.wiki_dir(root) / f"{owner}.md"
        src = wiki.load_note(full) if full and full.exists() else None
        before = (len(rp.summary), len(rp.aliases), len(rp.body))
        if not str(p.meta.get("summary") or "").strip():
            s = str(src.meta.get("summary") or "").strip() if src else ""
            rp.summary[p.path] = s or concepts._summary(p.body)
        if src and not p.meta.get("aliases"):
            safe = [a for a in map(str, _as_list(src.meta.get("aliases")))
                    if _safe_stub_alias(a) and a.casefold() != p.title.casefold()
                    and owner_of(a) in (None, p.title)]
            if safe or p.meta.get("aliases") is None:      # [] = đã rà, không có alias an toàn
                rp.aliases[p.path] = safe
        rp.stubs += (len(rp.summary), len(rp.aliases), len(rp.body)) != before


def _summarize(pages: list) -> dict[Path, str]:
    """1 call LLM cho cả lô → {path: summary}. Khoá bằng SỐ thứ tự: LLM chép lại tiêu đề có ký tự
    đặc biệt hay sai → mất trang. Khoá lạ bị bỏ qua."""
    from . import llm

    blocks = "\n\n".join(f"## [{i}] {p.title}\n{p.body.strip()[:_BODY_CHARS]}"
                         for i, p in enumerate(pages, 1))
    data = llm.parse_json(llm.complete(_SUMMARY_PROMPT + blocks, task="cheap", temperature=0.0),
                          dict) or {}
    by_key = {str(i): p for i, p in enumerate(pages, 1)}
    out: dict[Path, str] = {}
    for key, s in data.items():
        page = by_key.get(str(key).strip("[] "))
        if page and str(s).strip():
            out[page.path] = " ".join(str(s).split())[:200]
    return out


def plan(vault: str | Path, *, summaries: bool = False, aliases: bool = False, batch: int = 20,
         limit: int = 0) -> RepairPlan:
    """Lập kế hoạch sửa (KHÔNG ghi). `summaries=True` gọi LLM sinh summary, `aliases=True` gọi LLM
    đề xuất tên khác cho concept/entity CHƯA có key `aliases` (≤ `limit` trang mỗi loại)."""
    from . import concepts, vault_io, wiki, wikilink

    wd = wiki.wiki_dir(vault)
    rp = RepairPlan(stray=[wd / n for n in _STRAY if (wd / n).is_file()])
    pages = wiki.iter_wiki_pages(vault)
    amap = wiki._alias_map(pages)
    owners = _title_owners(pages)

    def owner_of(name: str) -> str | None:
        titled = sorted(owners.get(wiki._norm_name(name), ()))     # tiêu đề/tên gốc thắng alias
        return (titled[0] if len(titled) == 1 else None) or amap.get(wiki._norm_name(name)) \
            or wiki._acro_lookup(amap, name)

    _sync_stubs(vault, pages, owner_of, rp)
    blocked = wikilink._load_blocklist(vault)
    need, alias_cands = [], {}
    titles = {p.title for p in pages}

    def resolve(name: str) -> str | None:
        name = name.strip()
        return name if name in titles else owner_of(name)

    from .wiki.memory import _normalize_sources
    from .wiki.pages import split_embedded_frontmatter
    from .wiki.text import consolidate_related

    ctx = wiki.build_link_sanitize_ctx(vault)      # tên trang + note thô + URL nguồn (quét 1 lần)
    for p in pages:
        raw = rp.body.get(p.path) or vault_io.read_body(p.path)
        new, dropped = _legacy_split(raw)
        if new != raw:
            rp.body[p.path] = _keep_links(new, dropped, resolve, p.title)
        # Khối frontmatter LỒNG trong thân (agent dán nguyên note Obsidian vào wiki_save) → gỡ, và
        # MANG alias của nó lên frontmatter thật (alias trong khối lồng không có hiệu lực).
        cur = rp.body.get(p.path, raw)
        cleaned, emb_aliases = split_embedded_frontmatter(cur)
        if cleaned != cur:
            rp.body[p.path] = cleaned
            if extra := [a for a in emb_aliases if a != p.title]:
                have = [*map(str, _as_list(p.meta.get("aliases")))]
                rp.aliases[p.path] = list(dict.fromkeys([*have, *extra]))
        cur = rp.body.get(p.path, raw)
        if (merged := consolidate_related(cur)) != cur:   # nhiều '## Liên quan' → một
            rp.body[p.path] = merged
        # Wiki chỉ link wiki: `[[note-thô|nhãn]]` trong thân → `[nhãn](URL gốc)`. Note radar giữ
        # danh sách [[tin]] của nó (pipeline radar sở hữu, là provenance của bản tin).
        if _PIPELINE_TAG not in _as_list(p.meta.get("tags")):
            cur = rp.body.get(p.path, raw)
            if (conv := wiki.raw_cites_to_urls(cur, ctx)) != cur:
                rp.body[p.path] = conv
        srcs = [str(s) for s in _as_list(p.meta.get("sources"))]
        if srcs and (norm := _normalize_sources(vault, srcs)[0]) != srcs:
            rp.sources[p.path] = norm                 # 1 kiểu trích nguồn cho lint/provenance
        for prefix, nav in _NAV_PREFIX.items():
            if p.title.startswith(prefix) and p.meta.get("type") != nav:
                rp.page_type[p.path] = nav
        if not _knowledge_page(p):
            continue
        if not p.meta.get("source_count") and _as_list(p.meta.get("sources")):
            rp.source_count[p.path] = len(_as_list(p.meta.get("sources")))
        if wiki._is_active(p) and (found := _body_aliases(p, owner_of, blocked)):
            alias_cands[p.path] = (p.title, found)
        if str(p.meta.get("summary") or "").strip() or p.path in rp.summary:
            continue
        if wiki.is_sensitive_note(p):
            rp.skipped_sensitive += 1
        else:
            need.append(p)
    rp.body.update(_dedupe_passages(pages, rp.body))     # trùng lặp giữa trang (zero-loss)
    try:
        kept = _filter_aliases(alias_cands)
    except Exception:  # noqa: BLE001 — thiếu model embed → bỏ bước alias, phần còn lại vẫn chạy
        kept = {}
    by_path = {p.path: p for p in pages}
    for path, new_aliases in kept.items():             # GỘP: giữ alias cũ, thêm alias mới
        base = rp.aliases.get(path) or [*map(str, _as_list(by_path[path].meta.get("aliases")))]
        rp.aliases[path] = list(dict.fromkeys([*base, *new_aliases]))
    rp.hub = concepts.refresh_concept_hub(vault, apply=False)["changed"]
    rp.missing_summary = len(need)
    if summaries:
        need = need[:limit] if limit else need
        for i in range(0, len(need), batch):
            try:
                rp.summary.update(_summarize(need[i:i + batch]))
            except Exception:  # noqa: BLE001 — 1 lô lỗi (quota…) không bỏ cả kế hoạch
                rp.failed_batches += 1
    todo = [p for p in pages if _knowledge_page(p) and wiki._is_active(p)
            and p.meta.get("aliases") is None and p.path not in rp.aliases
            and not wiki.is_sensitive_note(p)]
    rp.missing_aliases = len(todo)
    if aliases:
        _plan_llm_aliases(todo[:limit] if limit else todo, owner_of, blocked, batch, rp)
    for path, want in _title_collisions(pages, owners).items():       # sau cùng: lọc cả bản vừa gộp
        existing = [str(a) for a in _as_list(by_path[path].meta.get("aliases"))]
        planned = rp.aliases.get(path, existing)
        res = [a for a in planned if a in want or a not in existing]   # bỏ alias gỡ, giữ alias mới
        rp.aliases[path] = res + [a for a in want if a not in res]     # + alias chuyển tới
    return rp


def _plan_llm_aliases(todo: list, owner_of, blocked, batch: int, rp: RepairPlan) -> None:
    """LLM đề xuất → lọc `_alias_ok` + `_filter_aliases` (duy nhất, cosine ≥ 0.60 với tiêu đề).
    Trang LLM đã rà mà không còn tên nào qua lọc → `[]` (đã rà — lint thôi báo)."""
    suggested: dict[Path, list[str]] = {}
    for i in range(0, len(todo), batch):
        try:
            suggested.update(_suggest_aliases(todo[i:i + batch]))
        except Exception:  # noqa: BLE001 — 1 lô lỗi (quota…) → trang đó hỏi lại lần sau
            rp.failed_batches += 1
    by_path = {p.path: p for p in todo}
    cands = {}
    for path, names in suggested.items():
        page = by_path[path]
        cands[path] = (page.title,
                       [a for a in dict.fromkeys(names) if _alias_ok(a, page, owner_of, blocked)])
    try:
        kept = _filter_aliases({k: v for k, v in cands.items() if v[1]})
    except Exception:  # noqa: BLE001 — thiếu model embed → không ghi gì (hỏi lại lần sau)
        return
    for path in suggested:
        rp.aliases[path] = kept.get(path, [])


def apply(vault: str | Path, rp: RepairPlan) -> int:
    """Ghi kế hoạch → số trang đã sửa. Dựng lại index + ghi log nếu có thay đổi."""
    from . import concepts, vault_io, wiki

    for f in rp.stray:
        f.unlink(missing_ok=True)
    for path, body in rp.body.items():                  # thân trước: patch_frontmatter đọc lại file
        vault_io.write_body(path, body)
    edits = rp.edits
    for path, fields in edits.items():
        vault_io.patch_frontmatter(path, fields)
    hub = concepts.refresh_concept_hub(vault)["changed"]   # sau summary stub (danh mục đọc nó)
    changed = set(edits) | set(rp.body)
    if changed or rp.stray or hub:
        wiki.rebuild_index(vault)
        wiki.log_event(vault, "repair",
                       f"{len(changed)} trang · gỡ {len(rp.stray)} file lạ"
                       + (" · dựng lại danh mục khái niệm" if hub else ""))
    return len(changed)
