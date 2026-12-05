"""Bảo trì: lint, pre-commit gate, dream (weak-tie), measure, autolink, archive."""

from __future__ import annotations

import datetime
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note, save_note
from .base import (
    _NAV_TYPES,
    DEEPLINK_RE,
    MAX_PAGE_CHARS,
    _is_active,
    deeplink_target,
    iter_wiki_pages,
    log_event,
    vault_root,
    wiki_dir,
)
from .ledger import is_source_ingested
from .pages import (
    _acro_lookup,
    _alias_map,
    _page_aliases,
    rebuild_index,
    safe_title,
    write_page,
)
from .privacy import is_sensitive_note
from .retrieval import _link_graph
from .text import _norm_name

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
    outdated_sources: list[str] = field(default_factory=list)  # NGUỒN đổi sau khi trang biên dịch
    unstamped_sources: list[str] = field(default_factory=list)  # nguồn chưa neo hash → mù drift
    sensitive_notes: list[str] = field(default_factory=list)  # bị loại khỏi retrieval/persona
    missing_meta: list[str] = field(default_factory=list)  # entity/concept thiếu aliases/summary
    review_overdue: list[str] = field(default_factory=list)  # review_by quá hạn → đề xuất archive
    weak_support: list[str] = field(default_factory=list)  # provenance yếu (epistemic per-page)
    unsupported_numbers: list[str] = field(default_factory=list)  # số đo KHÔNG có trong nguồn
    duplicated_passages: list[str] = field(default_factory=list)  # ≥3 câu nguyên văn ở 2 trang
    oversized_pages: list[str] = field(default_factory=list)      # thân > trần → phải tách
    vanished_pages: list[str] = field(default_factory=list)       # bị xoá NGOÀI tool → link gãy
    unsourced_numbers: list[str] = field(default_factory=list)    # nhiều số đo mà KHÔNG nguồn
    same_concept_pages: list[str] = field(default_factory=list)   # 2 trang cùng tên lõi + nguồn
    stub_pages: list[str] = field(default_factory=list)           # trang khái niệm < 40 từ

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
            ("NGUỒN ĐÃ ĐỔI sau khi trang biên dịch (→ `sb wiki ingest <nguồn> --force`"
             " hoặc `sb wiki enrich <trang>`)", self.outdated_sources),
            ("Nguồn chưa NEO hash nạp (không phát hiện được drift về sau)", self.unstamped_sources),
            ("Sensitive note (bị loại khỏi retrieval/persona)", self.sensitive_notes),
            ("Entity/concept thiếu aliases/summary (nền auto-link đa ngữ)", self.missing_meta),
            ("review_by quá hạn (đề xuất archive — temporal hygiene)", self.review_overdue),
            ("Provenance yếu (epistemic: 0 nguồn + 0 trích inline)", self.weak_support),
            ("Số ĐO không thấy trong nguồn của trang (chép sai? nguồn chưa khai?)",
             self.unsupported_numbers),
            ("TRÙNG LẶP: cặp trang chung ≥3 câu nguyên văn (mỗi ý chỉ nên ở 1 trang)",
             self.duplicated_passages),
            ("Trang QUÁ LỚN (phải tách thành nhiều trang khái niệm)", self.oversized_pages),
            ("Trang BIẾN MẤT ngoài tool (log có tạo, không có merge/rename/archive → link gãy)",
             self.vanished_pages),
            ("Trang nhiều SỐ ĐO mà KHÔNG có nguồn (không kiểm được — gắn nguồn hoặc khai 'nội bộ')",
             self.unsourced_numbers),
            ("Trang CÙNG KHÁI NIỆM (tên lõi trùng + chung nguồn → sb wiki merge)",
             self.same_concept_pages),
            ("Trang MỎNG (< 40 từ văn xuôi — bổ sung từ nguồn hoặc gộp vào trang anh em)",
             self.stub_pages),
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


# Số ĐO LƯỜNG trên trang: có phần thập phân, hoặc dính đơn vị/%/×/k/M/B ngay sau. Số nguyên trần
# ('3 tầng', '52' rơi vãi từ chú thích nguồn) KHÔNG tính — đo trên vault thật: siết như vậy hạ
# nhiễu từ 8,8% xuống 4,5% số bị cờ mà vẫn giữ nguyên các ca THẬT (F1 46.6, 405B, 11,656 câu hỏi).
_MEASURE_RE = re.compile(
    r"(?<![\w.,])(\d+[.,]\d+|\d+(?=\s?(?:%|×|x\b|k\b|M\b|B\b|GB\b|MB\b|ms\b|tok)))")
_ANY_NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")              # bên NGUỒN: mọi số, kể cả 1 chữ số
# Bản trích PDF hay chèn dấu cách vào GIỮA số: bảng HippoRAG ra `11, 656`, `6 , 119`, `79 .2`.
# Dán lại trước khi đọc số ở phía NGUỒN (chỉ phía nguồn: nối nhầm ở đó chỉ làm tập nguồn rộng hơn
# = ít báo oan hơn; làm vậy với THÂN TRANG thì ngược lại, sẽ đẻ ra claim không có thật).
_NUM_GLUE_RE = re.compile(r"(?<=\d)\s*([.,])\s*(?=\d)")
_ARXIV_ID_RE = re.compile(r"\b\d{4}\.\d{4,5}\b")          # 2309.11495 = ID paper, không phải số đo
# Số trong URL/đích link/TÊN TRANG wikilink không phải claim định lượng — `[[Llama 3.1 8B]]`,
# `[[GLM 5.2 vs. Opus]]` là TÊN RIÊNG, đòi nguồn phải chứa chúng là báo oan.
_LINK_TARGET_RE = re.compile(r"\[\[[^\]]*\]\]|\]\([^)]*\)|https?://\S+")
# Số thứ tự MỤC ở đầu heading ('### 5.1. So với…') không phải số đo. Bị báo oan khi viết lại trang
# FGI-Net 2026-10-03 (5.1/5.2/5.4); trang ERCF lọt qua chỉ vì nguồn tình cờ có cùng số mục.
_HEADING_NUM_RE = re.compile(r"^(#{1,6}\s*)[\d.]+\s", re.M)
# Callout KHAI BÁO số của chính dự án ('> [!note] Kết quả nội bộ …' + các dòng '>' theo sau): số đo
# trong đó KHÔNG đến từ nguồn trang trích mà từ thí nghiệm của người dùng — đã khai minh bạch nên
# không phải "chép sai / nguồn chưa khai". Ca FGI-Net: 2.86°/3.25° của ROI-CA bị báo mãi.
_INTERNAL_CALLOUT = re.compile(
    r"^>\s*\[![\w-]+\][^\n]*(?:nội bộ|internal)[^\n]*\n(?:>[^\n]*\n?)*", re.M | re.I)


def measurement_numbers(body: str) -> list[str]:
    """Các SỐ ĐO (thập phân / có đơn vị) trên thân trang, đã bỏ: ID arXiv, số trong URL/tên trang
    wikilink, số thứ tự mục ở heading, và số trong callout 'Kết quả nội bộ'. Dùng chung cho lint
    `unsupported_numbers`/`unsourced_numbers` và guard ghi `content_guard`."""
    body = _INTERNAL_CALLOUT.sub("", body)
    body = _HEADING_NUM_RE.sub("", _LINK_TARGET_RE.sub(" ", _ARXIV_ID_RE.sub(" ", body)))
    return list(dict.fromkeys(_MEASURE_RE.findall(body)))


def _number_readings(tok: str) -> set[float]:
    """Mọi CÁCH ĐỌC của một token số: '11,92' = 11.92 (kiểu Việt) hoặc 1192 (kiểu Anh, nghìn).

    Phải so theo GIÁ TRỊ chứ không theo chuỗi: trang viết tiếng Việt dùng dấu phẩy thập phân còn
    paper dùng dấu chấm — đo trên vault thật, riêng khác biệt này đã tạo 40% số cờ oan.
    """
    out: set[float] = set()
    for cand in {tok, tok.replace(",", "."), tok.replace(",", ""), tok.replace(".", "")}:
        try:
            out.add(float(cand))
        except ValueError:
            continue
    return out


def _source_number_readings(text: str) -> set[float]:
    """Mọi giá trị số đọc được ở phía NGUỒN — HỢP của bản dán-số (vá PDF `11, 656`) và bản gốc
    (danh sách `1,251,983, 59,480` dán vào nhau thì mất 59,480); `{,}` của LaTeX = ','. Tập nguồn
    chỉ RỘNG thêm → chỉ bớt báo oan (2026-12-06: `98{,}844`, `59,480` bị báo 'không có trong
    nguồn' dù nguồn có)."""
    text = text.replace("{,}", ",")
    vals: set[float] = set()
    for t in {*_ANY_NUM_RE.findall(_NUM_GLUE_RE.sub(r"\1", text)), *_ANY_NUM_RE.findall(text)}:
        vals |= _number_readings(t)
    return vals


def numbers_missing_from(body: str, reference: str) -> list[str]:
    """Số ĐO trên `body` (như `measurement_numbers`) mà `reference` KHÔNG chứa — so theo GIÁ TRỊ,
    mọi cách đọc ',' '.', dán số PDF chèn cách (0 LLM). Rỗng = mọi số của body đều có gốc."""
    ref = _source_number_readings(reference)
    return [t for t in measurement_numbers(body) if not (_number_readings(t) & ref)]


def _unsupported_numbers(
    vault: str | Path, p: Note, cache: dict[str, set[float]], limit: int = 6
) -> list[str]:
    """Số ĐO LƯỜNG trên trang mà KHÔNG nguồn nào của trang chứa (0 LLM, precision-first).

    Đây là mảnh fact-check duy nhất làm được không cần LLM: `unsupported_fact` bằng LLM đã phải TẮT
    vì gắn cờ nhầm synthesis hợp lệ (docs/diem-yeu-va-gioi-han §4), nhưng một CON SỐ thì kiểm được
    máy móc — nó phải có mặt trong nguồn đang trích, nếu không thì hoặc chép sai, hoặc lấy từ nguồn
    chưa khai. Đo trên vault thật: 20/399 trang bị cờ, gồm ca đúng kiểu "trang ghi R@5 46.6 mà note
    nguồn 103 KB không hề có 46.6" và "trang MuSiQue trích nhầm nguồn memcached".
    """
    from .ledger import _resolve_source_cite, cite_slug

    # Trang TỰ TÀI LIỆU HOÁ hệ này (`project/…`) mang số ĐO TẠI CHỖ của chính repo (docs/eval/…),
    # nguồn nghiên cứu bên ngoài không đời nào chứa chúng → đòi hỏi đó là báo oan có hệ thống.
    if any(str(t).startswith("project/") for t in (p.meta.get("tags") or [])):
        return []
    src: set[float] = set()
    for s in p.meta.get("sources") or []:
        slug = cite_slug(str(s))
        if slug not in cache:
            path = _resolve_source_cite(vault, slug)
            try:
                text = path.read_text(encoding="utf-8", errors="ignore") if path else ""
            except OSError:
                text = ""
            # Bên NGUỒN lấy MỌI số (kể cả 1 chữ số): `facts._metric_nums` cố tình bỏ số 1 chữ số
            # cho việc khác, dùng ở đây thì '4×' trên trang không bao giờ khớp nổi '4x' trong nguồn.
            cache[slug] = _source_number_readings(text)
        src |= cache[slug]
    if not src:
        return []                    # không nguồn nào đọc được → rule `weak_support` lo, đừng đoán
    miss = [t for t in measurement_numbers(p.body)
            if not (_number_readings(t) & src)]
    return miss[:limit]


def _source_drift(vault: str | Path, cite: str, cache: dict[str, str | None]) -> str | None:
    """Nguồn `cite` có ĐỔI NỘI DUNG sau lần nạp cuối không? Trả mô tả ngắn, hoặc None nếu còn khớp.

    Đối chiếu sha1 thân note thô hiện tại với `ingested_hash` đã đóng dấu lúc nạp (0 LLM). Bắt ca
    mà 'stale theo NGÀY' mù: note arXiv chỉ-abstract được NÂNG CẤP toàn văn tại chỗ, hoặc người
    dùng sửa/bổ sung note thô — trang wiki vẫn giữ nội dung biên dịch từ bản cũ.
    """
    from .ledger import _ledger_key, _load_ledger, _resolve_source_cite, _src_hash, cite_slug

    slug = cite_slug(cite)
    if slug in cache:
        return cache[slug]
    cache[slug] = None
    p = _resolve_source_cite(vault, cite)
    # p dựng từ gốc vault đã resolve (_resolve_source_cite) → so parents, khỏi realpath mỗi nguồn.
    if p is None or vault_root(vault) / wiki_dir(vault).name in p.parents:
        return None                      # nguồn không phải note thô (hoặc đã mất) → rule khác lo
    try:
        raw = load_note(p)
    except (OSError, ValueError):
        return None
    # Hash lúc nạp lấy từ LEDGER trước: khi nguồn được ghi đè CẢ frontmatter (capture nâng cấp
    # arXiv abstract → toàn văn tại chỗ) thì `ingested_hash` trên note bay mất — đúng ca cần bắt.
    stamped = _load_ledger(vault, rewrite=False).get(_ledger_key(vault, p)) or ""
    stamped = stamped or str(raw.meta.get("ingested_hash") or "")
    if not stamped:
        # Chưa NEO: trang trích nguồn này nhưng nguồn chưa từng đóng dấu nạp → không có mốc để so,
        # drift về sau sẽ KHÔNG phát hiện được. Tiền tố '?' để caller tách sang mục riêng.
        cache[slug] = f"?{slug} (chưa neo hash nạp — `sb wiki ingest` hoặc lưu lại trang)"
    elif stamped != _src_hash(raw):
        cache[slug] = f"{slug} (đã đổi sau lần nạp {raw.meta.get('ingested_at') or '?'})"
    return cache[slug]


def lint(vault: str | Path, *, stale_days: int = 120) -> LintReport:
    pages = iter_wiki_pages(vault)
    titles = {p.title for p in pages}
    from .rawindex import raw_entries

    # Chỉ mục BỀN: tên/URL nguồn/cờ nhạy cảm note thô không parse + quét privacy lại mỗi lần
    # (radar-vault 18,5k note: 12 s parse + 13 s quét secret mỗi lần lint).
    raw_notes = raw_entries(vault)
    # Link tới nguồn raw (ngoài _Wiki) là HỢP LỆ — chỉ broken nếu không tồn tại ở đâu cả.
    all_titles = titles | {n.title for n in raw_notes}
    # Alias/viết tắt: link [[AI]] tới trang 'Artificial Intelligence' (alias/acronym) là HỢP LỆ
    # — đúng cách Obsidian resolve alias. Tránh false-broken (Todo wiki_save: alias auto-link).
    amap = _alias_map(pages)
    # Provenance audit (D2): URL nào ĐÃ capture (có note inbox với source: == URL đó).
    captured_urls = {n.source for n in raw_notes}
    hash_cache: dict[str, str | None] = {}      # slug nguồn → mô tả drift (None = còn khớp)
    num_cache: dict[str, set[float]] = {}       # slug nguồn → mọi GIÁ TRỊ số đọc được trong nguồn
    captured_urls.discard("")
    inbound: Counter = Counter()
    rep = LintReport(total_pages=len(pages))
    today = datetime.date.today()
    # Đếm broken-link target theo số trang trỏ tới → khái niệm nhắc nhiều nhưng chưa có trang.
    broken_by: Counter = Counter()

    # Dò "nhắc tên nhưng chưa link": gộp mọi tên trang ≥4 ký tự thành 1 regex alternation
    # → quét mỗi body ĐÚNG MỘT LẦN (O(n) thay cho O(n²) vòng lồng vòng ở quy mô lớn).
    mentionable = {p.title.replace("_", " ").lower(): p.title for p in pages if len(p.title) >= 4}
    # Automaton Aho-Corasick: regex alternation N tên quét N trang là O(N²) (re thử lần lượt từng
    # nhánh ở mỗi vị trí). Thiếu pyahocorasick → regex cũ (đúng, chỉ chậm).
    xref_auto = _surface_automaton(list(mentionable))
    xref_re = None
    if mentionable and xref_auto is None:
        alt = "|".join(re.escape(d) for d in sorted(mentionable, key=len, reverse=True))
        xref_re = re.compile(rf"\b(?:{alt})\b")

    for p in pages:
        if is_sensitive_note(p):
            rep.sensitive_notes.append(p.title)
        link_targets = {t.split("|")[0].strip() for t in p.wikilinks}
        for t in link_targets:
            # Quy về title chuẩn: trùng tên, hoặc khớp alias/acronym/ký-hiệu của 1 trang.
            canon = t if t in titles else (amap.get(_norm_name(t)) or _acro_lookup(amap, t))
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
        # Trang ĐÃ ARCHIVE: link vẫn phải resolve (kiểm ở trên, gate cần), nhưng KHÔNG vào các hàng
        # đợi rà/duyệt bên dưới — đã loại khỏi truy hồi rồi. Trước đây trang dump ERCF và trang FGI
        # sai số đã lưu trữ vẫn nằm trong 'Write-back chưa review', bắt người dùng duyệt thứ đã bỏ.
        if not _is_active(p):
            continue
        if not p.meta.get("type") or not p.meta.get("updated"):
            rep.missing_frontmatter.append(p.title)
        # Entity/concept nên có aliases (đa ngữ T0) + summary (profile T1 + index) — _SCHEMA §2.4.
        # `aliases: []` = ĐÃ RÀ, không có tên khác thật (repair --aliases ghi) → không báo mãi.
        # Trang archived đã loại khỏi truy hồi → thiếu meta không còn ý nghĩa.
        if str(p.meta.get("type")) in ("entity", "concept") and _is_active(p) and (
            p.meta.get("aliases") is None or not str(p.meta.get("summary", "")).strip()
        ):
            rep.missing_meta.append(p.title)
        # Epistemic (per-page confidence): trang concept/entity provenance YẾU (0 nguồn + không
        # trích [[nguồn]] inline) → claim treo, đề xuất củng cố. 0 LLM, ít nhiễu (radar/nav bỏ qua).
        # Stub radar (`sb radar concepts`) chỉ trỏ sang trang đầy đủ ở vault cá nhân → provenance
        # nằm ở đó, không báo yếu.
        if str(p.meta.get("type")) in ("entity", "concept") and \
                "concept-stub" not in (p.meta.get("tags") or []) and \
                epistemic_status(p.meta, p.body) == "weak":
            rep.weak_support.append(p.title)
        # Fact-check 0-LLM (mảnh làm được máy móc): con số ĐO LƯỜNG trên trang phải có trong nguồn
        # trang đang trích. Không có ⇒ chép sai HOẶC lấy từ nguồn chưa khai — cả hai đều đáng rà.
        if (str(p.meta.get("type")) in ("entity", "concept") and _is_active(p)
                and (bad := _unsupported_numbers(vault, p, num_cache))):
            rep.unsupported_numbers.append(f"{p.title} → {' · '.join(bad)}")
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
            elif (drift := _source_drift(vault, s, hash_cache)) is not None:
                # Trang được biên dịch từ BẢN CŨ của nguồn (vd note arXiv abstract sau được nâng
                # cấp toàn văn tại chỗ) — 'stale theo NGÀY' không thấy được ca này.
                if drift.startswith("?"):
                    rep.unstamped_sources.append(f"{p.title} ← {drift[1:]}")
                else:
                    rep.outdated_sources.append(f"{p.title} ← {drift}")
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
        # Che link/code/URL/heading như autolink: 'Matryoshka Representation Learning' NẰM TRONG
        # [[Matryoshka Representation Learning (MRL)]] hay 'GraphRAG' trong khối code không phải
        # "nhắc mà chưa link" — 76 cờ đo 2026-10-03 phần lớn là kiểu này, autolink bỏ qua là đúng.
        if mentionable:
            from ..wikilink import _mask_regions

            seen: set[str] = set()
            # Dòng BẢNG cũng che: autolink không nối trong bảng (`_autolink_body` bỏ dòng '|') →
            # đòi link ở đó là cờ không bao giờ tự hết (2026-12-06: 55 cờ, gần hết ở trang bảng).
            text = _mask_regions(re.sub(r"(?m)^\s*\|.*$", "", p.body)).lower()
            found = (_leftmost_longest(text, xref_auto) if xref_auto is not None
                     else [m.group(0) for m in xref_re.finditer(text)])
            for surf in found:
                slug = mentionable.get(surf)
                if not slug or slug == p.title or slug in link_targets or slug in seen:
                    continue
                seen.add(slug)
                rep.missing_xrefs.append(
                    f"{p.title} nhắc '{slug.replace('_', ' ')}' → nên [[{slug}]]"
                )

    for n in raw_notes:
        if n.sensitive:
            try:
                rel = n.path.relative_to(Path(vault))
            except ValueError:
                rel = n.path
            rep.sensitive_notes.append(str(rel).replace("\\", "/"))

    rep.orphans = [       # trang archived CỐ Ý ra khỏi đồ thị → không phải orphan
        p.title for p in pages
        if inbound[p.title] == 0 and str(p.meta.get("type")) not in _NAV_TYPES and _is_active(p)
    ]
    rep.missing_pages = [f"{t} ({c} trang trỏ tới)" for t, c in broken_by.most_common() if c >= 2]
    rep.duplicated_passages = _duplicated_passages(pages)
    rep.oversized_pages = [f"{p.title} ({len(p.body):,} ký tự)" for p in pages
                           if len(p.body) > MAX_PAGE_CHARS and _is_active(p)]
    rep.vanished_pages = _vanished_pages(vault, pages)
    rep.unsourced_numbers = [
        f"{p.title} ({len(nums)} số: {' · '.join(nums[:5])}…)" for p in pages
        if len(nums := numbers_needing_source(vault, p)) >= MIN_UNSOURCED_NUMBERS]
    rep.same_concept_pages, rep.stub_pages = _concept_shape(pages)
    return rep


def _concept_shape(pages: list[Note]) -> tuple[list[str], list[str]]:
    """(cặp trang cùng khái niệm, trang mỏng) trên trang tri thức đang hiệu lực — O(N): gom theo
    tên lõi một lượt. Bỏ radar/điều hướng/project (không phải trang khái niệm biên dịch)."""
    from .text import MIN_PAGE_WORDS, concept_core, prose_word_count

    know = [p for p in pages if _is_active(p) and str(p.meta.get("type")) in ("concept", "entity")
            and not any(str(t) in ("type/radar", "type/source-tables")
                        or str(t).startswith("project/") for t in (p.meta.get("tags") or []))]
    # type/source-tables: trang bảng nguyên văn tách (2),(3) vì >20k là CỐ Ý, không phải trùng khái
    # niệm; thân là bảng nên 'mỏng văn xuôi' là đúng bản chất.
    by_core: dict[str, list[Note]] = {}
    for p in know:
        by_core.setdefault(concept_core(p.title), []).append(p)
    pairs = []
    for group in by_core.values():
        for i, a in enumerate(group):
            sa = {str(s) for s in (a.meta.get("sources") or [])}
            pairs += [" ↔ ".join(sorted((a.title, b.title))) for b in group[i + 1:]
                      if sa & {str(s) for s in (b.meta.get("sources") or [])}]
    stubs = [f"{p.title} ({n} từ)" for p in know
             if (n := prose_word_count(p.body)) < MIN_PAGE_WORDS]
    return pairs, stubs


MIN_UNSOURCED_NUMBERS = 5   # đo vault: chỉ 1 trang ngoài project/ chạm ngưỡng (AWQ hay GPTQ, 20 số)


def numbers_needing_source(vault: str | Path, p: Note) -> list[str]:
    """Số đo KHÔNG kiểm được vì trang không có nguồn thô nào đọc được (rỗng nếu được miễn).

    Lỗ mà `unsupported_numbers` không phủ: luật đó chỉ chạy khi trang CÓ nguồn. Trang FGI-Net tiếng
    Việt (Gemini 2026-10-01) có ~100 số và bảng benchmark bịa — lọt hoàn toàn vì `sources: []`.
    Miễn: trang điều hướng, trang `project/…` (số đo-tại-chỗ của repo), tin radar (nguồn ghi trong
    thân, pipeline radar sở hữu), trang đã archive; số trong callout 'Kết quả nội bộ' không tính.
    """
    from .ledger import _resolve_source_cite, cite_slug

    tags = [str(t) for t in (p.meta.get("tags") or [])]
    if (not _is_active(p) or str(p.meta.get("type")) in _NAV_TYPES or "type/radar" in tags
            or any(t.startswith("project/") for t in tags) or p.title.startswith("Radar")):
        return []
    if any(_resolve_source_cite(vault, cite_slug(str(s))) for s in (p.meta.get("sources") or [])):
        return []
    return measurement_numbers(p.body)


def _duplicated_passages(pages: list[Note], min_shared: int = 3) -> list[str]:
    """Cặp trang dùng chung ≥`min_shared` câu NGUYÊN VĂN (≥8 từ, bỏ dòng điều hướng).

    Đo vault thật 2026-10-03: 13/449 trang dính, nặng nhất là một khối 39 câu tiếng Anh dán vào 5
    trang. Câu xuất hiện ở ≥6 trang thường là khuôn mẫu chung chứ không phải chép nội dung → bỏ.
    """
    from .text import sentence_owners

    # Trang bảng nguyên văn (type/source-tables): chú thích bảng chép từ nguồn lặp ở các phần
    # (1)/(2)/(3) của CÙNG paper là bản chất dữ liệu, không phải chép trùng ý.
    owners = sentence_owners({p.title: p.body for p in pages
                              if _is_active(p) and str(p.meta.get("type")) not in _NAV_TYPES
                              and "type/source-tables" not in (p.meta.get("tags") or [])})
    pair: Counter = Counter()
    for ts in owners.values():
        if 2 <= len(ts) <= 5:
            ts_sorted = sorted(ts)
            for i, a in enumerate(ts_sorted):
                for b in ts_sorted[i + 1:]:
                    pair[(a, b)] += 1
    return [f"{a} ⟷ {b}: {n} câu" for (a, b), n in pair.most_common() if n >= min_shared]


_LOG_HEAD = re.compile(r"^## \[[^\]]+\] ([a-z-]+) \| (.+?)\s*$", re.M)
_LOG_CREATED = re.compile(r"→ \[\[([^\]]+)\]\] \(created\)")


def _vanished_pages(vault: str | Path, pages: list[Note], recent_days: int = 14) -> list[str]:
    """Trang log ghi ĐÃ TẠO mà nay mất file, KHÔNG có sự kiện merge/rename/archive nào cho nó.

    Đúng dấu vết ca 2026-10-03: Gemini (agent IDE, có quyền filesystem) tạo 4 trang ERCF qua
    `wiki_save` rồi XOÁ thẳng file — không tool nào ghi log, index vẫn liệt kê, trang khác vẫn
    link tới → link gãy mà không ai biết vì sao. Mọi đường xoá hợp lệ đều đi qua tool có log.

    Chỉ báo khi CÒN GÂY HẠI (trang khác/index còn trỏ tới) hoặc CÒN MỚI (≤`recent_days` — còn kịp
    hỏi lại agent/khôi phục). Đo vault: 16 trang dọn từ đợt pivot 2026-06-20 không còn ai trỏ
    tới — báo chúng mãi chỉ làm hàng đợi nhiễu, che mất ca thật.
    """
    from .base import index_path, log_path

    lp = log_path(vault)
    if not lp.exists():
        return []
    live = [p for p in pages if _is_active(p)]
    titles = {p.title for p in pages}
    # Tên cũ đã thành ALIAS của trang đang có = đã chuyển hướng (link cũ vẫn resolve) → không hại.
    titles |= {str(a) for p in live for a in (p.meta.get("aliases") or [])}
    # Chỉ link từ trang CÒN HIỆU LỰC mới gây hại; trang đã archive nằm ngoài đồ thị.
    refs = {safe_title(t.split("|")[0]) for p in live for t in p.wikilinks}
    ip = index_path(vault)
    if ip.exists():
        refs |= {safe_title(t) for t in
                 re.findall(r"\[\[([^\]|]+)", ip.read_text(encoding="utf-8", errors="ignore"))}
    cutoff = (datetime.date.today() - datetime.timedelta(days=recent_days)).isoformat()
    text = lp.read_text(encoding="utf-8", errors="ignore")
    created: dict[str, str] = {}
    gone_ok: set[str] = set()
    for m in _LOG_HEAD.finditer(text):
        op, title = m.group(1), m.group(2)
        if op in ("merge", "rename", "archive", "delete"):
            gone_ok.add(safe_title(title))
        elif op == "save":
            nxt = text[m.end():m.end() + 400].split("\n## ", 1)[0]
            if c := _LOG_CREATED.search(nxt):
                created.setdefault(safe_title(c.group(1)), text[m.start() + 4:m.start() + 14])
    have = {safe_title(t) for t in titles}
    return [f"{t} (tạo {d}{', còn bị trỏ tới' if t in refs else ''})"
            for t, d in created.items()
            if t not in have and t not in gone_ok and (t in refs or d >= cutoff)]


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
    invalid: list[str] = []
    total = 0
    for v in vaults:
        wd = wiki_dir(v)
        if not wd.exists():
            continue
        vname = Path(v).name
        # (0) frontmatter YAML hỏng: 1 trang hỏng làm SẬP mọi đường đọc (search/lint/MCP) → chặn.
        bad = []
        for f in sorted(wd.rglob("*.md")):
            try:
                load_note(f)
            except Exception as e:  # noqa: BLE001 — mọi lỗi parse đều là lỗi cấu trúc
                bad.append(f"{vname}: {f.relative_to(wd).as_posix()} ({type(e).__name__})")
        if bad:
            invalid.extend(bad)
            continue                                   # lint sẽ ném lỗi trên chính trang hỏng
        rep = lint(v)
        total += rep.total_pages
        broken.extend(f"{vname}: {e}" for e in rep.broken_links)
        # canonical_title đã CHẶN ở write; đây là lưới an toàn (checkout case-sensitive / sửa tay).
        collisions.extend(
            f"{vname}: {c}" for c in _casefold_collisions([p.stem for p in sorted(wd.glob("*.md"))])
        )
    broken.extend(_broken_deeplinks(vaults))
    return {"broken": broken, "collisions": collisions, "invalid": invalid, "pages": total}


def _broken_deeplinks(vaults: list[str | Path]) -> list[str]:
    """Link chéo vault `obsidian://open?vault=X&file=Y` (stub radar → trang vault cá nhân) mà Y
    không còn (merge/rename thủ công, sửa tay). Chỉ xét X là vault đang gác cổng."""
    roots = {Path(v).name: Path(v) for v in vaults}
    out: list[str] = []
    for v in vaults:
        for f in sorted(wiki_dir(v).glob("*.md")) if wiki_dir(v).exists() else ():
            for m in DEEPLINK_RE.finditer(f.read_text(encoding="utf-8")):
                name, rel = deeplink_target(m)
                if name in roots and not (roots[name] / rel).exists():
                    out.append(f"{Path(v).name}: {f.stem} → obsidian://{name}/{rel}")
    return out


def _link_repair_target(target: str, titles: list[str]) -> str | None:
    """Link gãy trỏ TÊN BIẾN THỂ của 1 trang có thật → tiêu đề đó (0 LLM), chỉ khi DUY NHẤT:
    tên gốc bỏ hậu tố '(...)' ('Re-ranking' → 'Re-ranking (RAG)') hoặc gần trùng tên (difflib
    ≥0.9 trên tên chuẩn hoá: 'Retrieval encoder' → 'Retrieval Encoders', 'Agent Shield' →
    'AgentShield')."""
    import difflib

    key = _norm_name(target)
    if not key:
        return None
    strip = re.compile(r"\s*\([^)]*\)\s*$")
    base = [t for t in titles if _norm_name(strip.sub("", t)) == key]
    if len(base) == 1:
        return base[0]
    if (bare := _norm_name(strip.sub("", target))) != key:     # link có hậu tố 'RepLiQA (…)'
        exact = [t for t in titles if _norm_name(t) == bare]
        if len(exact) == 1:
            return exact[0]
    norm = {_norm_name(t): t for t in titles}
    near = difflib.get_close_matches(key, list(norm), n=2, cutoff=0.9)
    return norm[near[0]] if len(near) == 1 else None


def unlink_broken_links(vault: str | Path, *, apply: bool = False) -> dict:
    """Sửa [[wikilink]] gãy (0 LLM): link trỏ TÊN BIẾN THỂ của trang có thật → NỐI LẠI đúng trang
    (`_link_repair_target`); còn lại (dangling thật / self-link) → chữ thường.

    Root-cause: ingest/LLM hay tạo [[Khái niệm chưa có]] hoặc bọc [[Tên trang đang viết]]; trước
    đây mọi link gãy đều bị gỡ — kể cả [[Re-ranking]] vốn chỉ viết thiếu '(RAG)' → mất cạnh đúng.
    Dùng broken-list của ``lint`` (đã loại link nguồn raw + alias hợp lệ). Dry-run mặc định.
    """
    from ..vault_io import read_body, write_body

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
    titles = [p.title for p in iter_wiki_pages(vault)]
    changed_pages = unlinked = 0
    redirected: dict[str, str] = {}
    for page, targets in per_page.items():
        fp = wdir / f"{page}.md"
        if not fp.exists():
            continue
        body = new = read_body(fp)
        for tgt in targets:
            esc = re.escape(tgt)
            dest = _link_repair_target(tgt, titles)
            if dest and dest.casefold() != page.casefold():          # nối lại (giữ chữ hiển thị)
                def relink(m: re.Match[str], d: str = dest, t: str = tgt) -> str:
                    return f"[[{d}{m.group(1) or ''}|{m.group(2) or t}]]"

                new2 = re.sub(rf"\[\[{esc}(#[^\]|]*)?(?:\|([^\]]+))?\]\]", relink, new)
                if new2 != new:
                    redirected[tgt] = dest
            else:
                new2 = re.sub(rf"\[\[{esc}\|([^\]]+)\]\]", r"\1", new)   # [[t|nhãn]] → nhãn
                new2 = new2.replace(f"[[{tgt}]]", tgt)                    # [[t]] → t
                if new2 != new:
                    unlinked += 1
            new = new2
        if new != body:
            changed_pages += 1
            if apply:
                write_body(fp, new)                   # giữ nguyên văn khối YAML (không dump lại)

    if apply and changed_pages:
        rebuild_index(vault)
        log_event(vault, "fix-links", f"{changed_pages} trang",
                  f"nối lại {len(redirected)} · gỡ {unlinked} link gãy/self")
    return {"pages": changed_pages, "unlinked": unlinked, "redirected": redirected,
            "targets": sorted({t for s in per_page.values() for t in s})}


def weak_ties(
    vault: str | Path, *, threshold: float = 0.55, limit: int = 15
) -> list[tuple[str, str, float]]:
    """Cặp trang GIỐNG nhau (cosine ≥ threshold) nhưng CHƯA [[link]] → gợi ý nối (serendipity).

    Lõi 'Nightly Dreaming': 0 LLM, dùng lại vector cache của search. Trang `moc` bỏ qua (bản đồ
    nối mọi thứ → nhiễu). Embedding lỗi/offline → trả [] (degrade, không sập).
    """
    from .. import embeddings

    pages = [p for p in iter_wiki_pages(vault) if str(p.meta.get("type")) not in _NAV_TYPES]
    if len(pages) < 2:
        return []
    try:
        vecs = _w._page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / no model
        return []
    links = _link_graph(pages)
    out: list[tuple[str, str, float]] = []
    for i, j, sim in embeddings.similar_pairs(vecs, threshold):  # numpy theo khối
        ti, tj = pages[i].title, pages[j].title
        if tj in links[ti] or ti in links[tj]:
            continue                              # đã nối rồi
        out.append((ti, tj, round(sim, 3)))
    out.sort(key=lambda x: x[2], reverse=True)
    return out[:limit]


def forgotten_sources(vault: str | Path, *, limit: int = 30) -> list[str]:
    """Note raw trong 00_Inbox CHƯA từng ingest (frontmatter/ledger) → 'bị bỏ quên'."""
    from .rawindex import raw_entries

    inbox = (Path(vault) / "00_Inbox").resolve()
    out: list[str] = []
    for n in raw_entries(vault):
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
        from .. import llm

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
    from .rawindex import raw_entries

    m.raw_notes = len(raw_entries(vault))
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
        top = [h.title for h in _w.search(vault, words, k=5)]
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
> biên dịch không chỉ nén mà còn TỔNG HỢP thêm (trang concept/MOC nối các nguồn rời). Chất
> lượng truy hồi + câu trả lời: `sb eval qa` (recall@k) · `sb eval ragas` (RAGAS).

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


def _is_word(c: str) -> bool:
    return c.isalnum() or c == "_"                 # đúng định nghĩa \w của `re` với str


def _surface_automaton(surfaces: list[str]):
    """Automaton Aho-Corasick của mọi tên/alias (khớp chồng lấn, O(độ dài đoạn)); None nếu thiếu
    pyahocorasick → `_autolink_segment` rơi về vòng `re.search` cũ (đúng, chỉ chậm)."""
    if not surfaces:
        return None
    try:
        import ahocorasick
    except ImportError:
        return None
    a = ahocorasick.Automaton()
    for s in surfaces:
        a.add_word(s, s)
    a.make_automaton()
    return a


def _first_hits(seg: str, automaton) -> dict[str, int] | None:
    """Vị trí lần xuất hiện ĐẦU của từng surface trong `seg`, cùng ngữ nghĩa
    `re.search(r'\\bS\\b', seg, re.I)` của bản cũ. None khi `lower()` đổi độ dài chuỗi (vài ký tự
    Unicode hiếm) → caller dùng vòng cũ cho đoạn đó."""
    low = seg.lower()
    if len(low) != len(seg):
        return None

    def bnd(i: int) -> bool:                       # \b tại vị trí i
        return (i > 0 and _is_word(seg[i - 1])) != (i < len(seg) and _is_word(seg[i]))

    first: dict[str, int] = {}
    for end, surf in automaton.iter(low):          # theo vị trí KẾT THÚC tăng dần
        start = end - len(surf) + 1
        if surf not in first and bnd(start) and bnd(end + 1):
            first[surf] = start
    return first


def _leftmost_longest(text: str, automaton) -> list[str]:
    """Các surface khớp theo đúng ngữ nghĩa `re.finditer(r'\\b(?:dài|…|ngắn)\\b', text)`: trái
    nhất, cùng vị trí thì dài nhất (nhánh dài hỏng ranh giới → thử nhánh ngắn), không chồng lấn.
    `text` đã thường hoá (khoá automaton là chữ thường)."""
    def bnd(i: int) -> bool:
        return (i > 0 and _is_word(text[i - 1])) != (i < len(text) and _is_word(text[i]))

    out: list[str] = []
    cursor = 0
    for start, neg_len, surf in sorted((end - len(s) + 1, -len(s), s)
                                       for end, s in automaton.iter(text)):
        end = start - neg_len
        if start >= cursor and bnd(start) and bnd(end):
            out.append(surf)
            cursor = end
    return out


def _autolink_segment(
    seg: str, surfaces: list[str], surface_map: dict[str, str],
    linked: set[str], added: list[str], confirm=None, automaton=None,
) -> str:
    """Gắn `[[link]]` cho lần-nhắc-ĐẦU của mỗi trang trong 1 đoạn prose (đã tách code/link sẵn).

    Thu mọi match, chọn KHÔNG chồng lấn (trái→phải, ưu tiên surface dài: 'Knowledge Graph' trước
    'Graph'), mỗi trang đích link đúng 1 lần/trang. Giữ nguyên chữ gốc qua nhãn `[[Canon|chữ gốc]]`.
    ``confirm(canon, ctx)``: cổng tuỳ chọn — chỉ nối nếu ngữ cảnh đủ gần nghĩa trang đích.

    ``automaton``: tìm lần-đầu của MỌI surface trong một lượt quét. Bản cũ chạy `re.search` cho
    TỪNG surface trên TỪNG đoạn (O(trang × surface), vượt cache 512 regex của `re`) — đó là lý do
    `sb wiki autolink` mất nhiều phút.
    """
    hits = _first_hits(seg, automaton) if automaton is not None else None
    if hits is None:
        hits = {}
        for surf in surfaces:
            if surface_map[surf] in linked:
                continue
            if m := re.search(rf"\b{re.escape(surf)}\b", seg, re.IGNORECASE):
                hits[surf] = m.start()
    matches = []
    for surf, start in hits.items():
        canon = surface_map[surf]
        if canon in linked:
            continue
        if confirm is not None and not confirm(canon, seg):   # cổng ngữ nghĩa
            continue
        end = start + len(surf)
        matches.append((start, end, canon, seg[start:end]))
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
    page: Note, surfaces: list[str], surface_map: dict[str, str], confirm=None, automaton=None,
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
            parts[i] = _autolink_segment(parts[i], surfaces, surface_map, linked, added, confirm,
                                         automaton)
        out_lines.append("".join(parts))
    return "\n".join(out_lines), added


def _semantic_confirm(vault: str | Path, pages: list[Note], threshold: float):
    """Trả callback ``confirm(canon, ctx)`` dựa cosine(ngữ cảnh, vector trang); None nếu offline.

    'Chuẩn hơn' min_len thuần từ vựng: chỉ nối khi CÂU chứa mention thật sự gần nghĩa trang — chặn
    đồng âm khác nghĩa (vd 'Python' con rắn vs ngôn ngữ). 0 LLM (embedding cục bộ), cache ngữ cảnh.
    """
    from .. import embeddings

    try:
        vecs = _w._page_vectors(vault, pages)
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
        # Trang ĐIỀU HƯỚNG (moc/guide) không làm ĐÍCH — như wikilink.build_alias_index: alias chung
        # 'Thuật toán' của MOC 'Bản đồ — Thuật toán…' nối mọi lần nhắc chữ đó (2026-12-05, 5 chỗ).
        if str(p.meta.get("type")) in _NAV_TYPES:
            continue
        for name in (p.title, *_page_aliases(p.meta)):
            # Alias MỘT TỪ (không phải tên trang, không phải viết tắt in hoa) quá mơ hồ để tự nối:
            # ca 2026-10-04 alias 'Orca' của Orca (ADE) nối nhầm hệ thống serving Orca trong trang
            # LLM Serving. Tên trang vẫn khớp; alias nhiều từ / viết tắt (MRL, KV) vẫn khớp.
            if name != p.title and len(name.split()) == 1 and not name.isupper():
                continue
            # ≥ min_len (4): tránh nối nhầm từ ngắn (vd 'ai' tiếng Việt = đại từ).
            # Alias/acronym ngắn vẫn được resolve_action/check_links lo (dedup + validate link).
            key = name.replace("_", " ").lower()
            if len(key) >= min_len:
                surface_map.setdefault(key, p.title)
    surfaces = sorted(surface_map, key=len, reverse=True)   # dài trước để khớp cụm trước từ đơn
    confirm = _semantic_confirm(vault, pages, sem_threshold) if semantic else None
    automaton = _surface_automaton(surfaces)
    rep = AutolinkReport(scanned=len(pages), applied=apply)
    for p in pages:
        new_body, added = _autolink_body(p, surfaces, surface_map, confirm, automaton)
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
