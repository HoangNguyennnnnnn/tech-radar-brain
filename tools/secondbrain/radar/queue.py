"""Hàng đợi tổng hợp: mỗi tin thô được gom chủ đề ĐÚNG MỘT LẦN, không nguồn nào bị bỏ đói.

Vì sao có module này (đo radar-vault 2026-12-02): `notes --limit 60` từng lấy "60 tin MỚI NHẤT theo
ngày đăng" trong TOÀN inbox mỗi đêm. 1.699 tin GitHub Trending không có `published` nên ngày rơi về
mtime file, mà CI checkout mới thì mtime = lúc chạy → nhóm này LUÔN "mới nhất", chiếm trọn lô:
  • cùng 1 tin bị gom lại hàng chục đêm dưới TÊN CHỦ ĐỀ KHÁC NHAU (1 note thô bị tới 15 trang tóm
    tắt trích; 51% note được trích nằm ở ≥2 trang) → chủ đề trùng lặp sinh ra mỗi đêm;
  • paper arXiv (có ngày đăng thật) gần như KHÔNG BAO GIỜ lọt lô → 3% trong 19.095 paper được tổng
    hợp; tin HN/blog 30%.
Chữa tận gốc: chọn theo TRẠNG THÁI, không theo ngày. Tin đã có trang wiki trích (hoặc đã qua LLM mà
không được xếp chủ đề nào — ghi sổ) KHÔNG đưa lại. Tin chưa xử lý trong cửa sổ ``max_age_days`` vào
hàng đợi: mới trước, XEN KẼ theo nguồn (tin/GitHub/arXiv) để không nguồn nào lấn nguồn nào.

Trạng thái suy từ chính nội dung wiki (dòng trích nguồn) + 1 sổ append-only `_meta/radar_queue.tsv`
(`merge=union`) → không có file state máy; CI checkout mới vẫn đúng; merge git không xung đột.
"""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from . import score as _score
from .feeds import _capture_dt, _raw_record

QUEUE_LOG = "radar_queue.tsv"
# Mọi dạng [[slug]] / [[slug|…]] trỏ tin thô radar — dòng '## Nguồn' lẫn link nội tuyến.
_RAW_REF_RE = re.compile(r"\[\[(\d{4}-\d{2}-\d{2}_radar_[^\]|#]+)")
# Thứ tự xen kẽ: nguồn ít tin đi trước để không bao giờ bị nguồn nhiều tin (arXiv) đè.
_CLASS_ORDER = ("news", "github", "arxiv")


def source_class(source: str) -> str:
    """Nhóm nguồn của 1 tin: 'arxiv' · 'github' · 'news' (HN, blog hãng, mọi nguồn khác)."""
    s = (source or "").lower()
    if "arxiv.org" in s:
        return "arxiv"
    if "github.com" in s:
        return "github"
    return "news"


def capture_date(stem: str) -> date | None:
    dt = _capture_dt(stem)
    return dt.date() if dt else None


def _queue_log_path(vault: str | Path) -> Path:
    from .. import wiki

    return wiki.meta_dir(vault) / QUEUE_LOG


def logged_slugs(vault: str | Path) -> dict[str, str]:
    """slug → trạng thái cuối trong sổ hàng đợi (vd 'unassigned', 'raw')."""
    p = _queue_log_path(vault)
    out: dict[str, str] = {}
    if not p.exists():
        return out
    for ln in p.read_text(encoding="utf-8").splitlines():
        parts = ln.split("\t")
        if len(parts) == 3 and parts[2]:
            out[parts[2]] = parts[1]
    return out


def log_slugs(vault: str | Path, slugs: list[str], status: str, today: str) -> int:
    """Ghi NỐI (append-only) trạng thái tin vào sổ → lần sau không đưa lại vào LLM."""
    slugs = [s for s in dict.fromkeys(slugs) if s]
    if not slugs:
        return 0
    p = _queue_log_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        for s in slugs:
            fh.write(f"{today}\t{status}\t{s}\n")
    return len(slugs)


def cited_slugs(vault: str | Path) -> set[str]:
    """Slug tin thô đang được BẤT KỲ trang wiki nào trích (tóm tắt, chi tiết, lưu trữ, archived).

    Gộp chủ đề (`merge_topics`) union dòng nguồn vào trang giữ → tin vẫn tính là đã xử lý.
    """
    from .. import wiki

    wdir = wiki.wiki_dir(vault)
    out: set[str] = set()
    if not wdir.exists():
        return out
    for f in wdir.rglob("*.md"):
        if "_meta" in f.parts:
            continue
        try:
            out.update(_RAW_REF_RE.findall(f.read_text(encoding="utf-8")))
        except OSError:
            continue
    return out


# Tin LLM bỏ sót ('unassigned') được thử lại ở đêm sau — 1 lần bỏ sót thường do lô đông / model dự
# phòng yếu (đêm 2026-12-04: 18 tin), không phải tin vô giá trị. Bỏ sót đủ số lần này mới chốt.
_UNASSIGNED_MAX_TRIES = 2


def settled_logged(vault: str | Path) -> set[str]:
    """Slug đã ghi sổ ở trạng thái CHỐT (không đưa lại hàng đợi).

    'unassigned' chỉ chốt khi đã bị bỏ sót ≥ ``_UNASSIGNED_MAX_TRIES`` lần;
    trạng thái khác chốt ngay.
    """
    p = _queue_log_path(vault)
    if not p.exists():
        return set()
    misses: Counter = Counter()
    last: dict[str, str] = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        parts = ln.split("\t")
        if len(parts) == 3 and parts[2]:
            last[parts[2]] = parts[1]
            if parts[1] == "unassigned":
                misses[parts[2]] += 1
    return {s for s, st in last.items()
            if st != "unassigned" or misses[s] >= _UNASSIGNED_MAX_TRIES}


def processed_slugs(vault: str | Path) -> set[str]:
    return cited_slugs(vault) | settled_logged(vault)


def _interleave(groups: dict[str, list[dict]]) -> list[dict]:
    """Xen kẽ vòng tròn theo nhóm nguồn (mỗi nhóm đã sort mới trước) → mỗi lô có đủ loại."""
    order = [c for c in _CLASS_ORDER if c in groups] + sorted(
        c for c in groups if c not in _CLASS_ORDER)
    iters = {c: iter(groups[c]) for c in order}
    out: list[dict] = []
    while iters:
        for c in list(iters):
            nxt = next(iters[c], None)
            if nxt is None:
                del iters[c]
            else:
                out.append(nxt)
    return out


def queue_records(
    vault: str | Path, *, limit: int = 0, max_age_days: int = 14, today: date | None = None,
) -> tuple[list[dict], dict]:
    """Tin radar CHƯA tổng hợp, trong cửa sổ ``max_age_days`` ngày nạp → (records, thống kê).

    - Bỏ tin đã được trang wiki trích / đã ghi sổ (không bao giờ gom lại lần 2).
    - Quá cửa sổ mà chưa xử lý → 'expired' (tính vào thống kê, KHÔNG tổng hợp; vẫn tra được ở raw).
      ``max_age_days`` ≤ 0 → không giới hạn tuổi (dùng để tổng hợp bù tồn kho cũ).
    - Mới trước theo NGÀY NẠP; trong cùng một ngày thì tin ĐIỂM CAO trước (`radar.score`) rồi
      mới tới ngày đăng → lượt LLM có hạn mỗi đêm dành cho tin đáng tổng hợp nhất; xen kẽ theo
      nguồn; ``limit`` ≤ 0 → lấy hết.
    """
    today = today or date.today()
    inbox = Path(vault) / "00_Inbox"
    done = processed_slugs(vault)
    stats: Counter = Counter()
    picked: list[tuple[date, Path]] = []
    for f in inbox.glob("*_radar_*.md"):
        d = capture_date(f.stem)
        if d is None:
            stats["undated"] += 1
            continue
        if f.stem in done:
            stats["done"] += 1
            continue
        if max_age_days > 0 and (today - d).days > max_age_days:
            stats["expired"] += 1
            continue
        picked.append((d, f))
    groups: dict[str, list[dict]] = defaultdict(list)
    for d, f in picked:
        rec = _raw_record(f)
        rec["_cap"] = d
        rec["_score"] = _score.score_item(
            rec["title"], rec["summary"], rec["source"], signal=rec["signal"], also=rec["also"])
        groups[source_class(rec["source"])].append(rec)
    for recs in groups.values():
        recs.sort(key=lambda r: (r["_cap"], r["_score"], r["_dt"], r["file"]), reverse=True)
    ordered = _interleave(groups)
    out = ordered if limit <= 0 else ordered[:limit]
    for r in ordered:
        r.pop("_cap", None)
        r.pop("_dt", None)
        r.pop("_score", None)
    sel = Counter(source_class(r["source"]) for r in out)
    stats.update({
        "eligible": len(ordered), "selected": len(out), "pending_after": len(ordered) - len(out),
        **{f"selected_{c}": n for c, n in sel.items()},
    })
    return out, dict(stats)


# ── Sức khoẻ radar (0 LLM): các BẤT BIẾN mà lỗi cũ từng phá — đo mỗi đêm để không tái phát ────
def _section_lines(text: str, prefix: str) -> list[str]:
    from .topics import _section_after

    return _section_after(text, prefix)


def radar_health(
    vault: str | Path, *, window_days: int = 14, today: date | None = None,
    recite_min: int = 3, dup_jaccard: float = 0.5,
) -> dict:
    """Đo 4 bất biến (0 LLM). Trả dict số liệu + ``checks`` [(tên, ok, chi tiết)].

    1. Phủ: tin trong ``window_days`` ngày được tổng hợp/ghi sổ hết, theo TỪNG nguồn (arXiv ≠ 0).
    2. Không gom lặp: không tin nào bị ≥ ``recite_min`` trang tóm tắt đang hoạt động trích.
    3. Không trùng chủ đề: không cặp trang chung nguồn Jaccard ≥ ``dup_jaccard``.
    4. Nhãn ⚠️ Vấn đề có thật: trang ⚠️ phải có mục '## Vấn đề' còn hạn.
    """
    from .. import wiki
    from .notes import _has_recent_problem, _kind_from_text
    from .topics import _active_summaries, source_dupes

    today = today or date.today()
    inbox = Path(vault) / "00_Inbox"
    cited = cited_slugs(vault)
    logged = settled_logged(vault)
    per: dict[str, Counter] = defaultdict(Counter)
    expired_recent = 0
    for f in inbox.glob("*_radar_*.md"):
        d = capture_date(f.stem)
        if d is None:
            continue
        age = (today - d).days
        if age > window_days:
            if age <= window_days + 30 and f.stem not in cited and f.stem not in logged:
                expired_recent += 1
            continue
        try:
            head = f.read_text(encoding="utf-8")[:1500]
        except OSError:
            continue
        m = re.search(r"^source:[ \t]*(\S+)", head, re.M)
        c = per[source_class(m.group(1) if m else "")]
        c["total"] += 1
        if f.stem in cited:
            c["synthesized"] += 1
        elif f.stem in logged:
            c["skipped"] += 1
        else:
            c["pending"] += 1

    pages = _active_summaries(wiki.wiki_dir(vault))
    by_raw: Counter = Counter()
    for info in pages.values():
        by_raw.update(info["cites"])
    # Gom lặp MỚI (bất biến): tin nạp trong cửa sổ bị ≥ recite_min trang trích. Tin cũ bị trích lặp
    # (di chứng lỗi trước) chỉ báo số — giảm dần khi gộp chủ đề / chủ đề nguội bị archive.
    def _recent(slug: str) -> bool:
        d = capture_date(slug)
        return d is not None and (today - d).days <= window_days

    recited = sum(1 for s, n in by_raw.items() if n >= recite_min and _recent(s))
    legacy_recited = sum(1 for s, n in by_raw.items() if n >= recite_min and not _recent(s))
    dups = source_dupes(vault, min_jaccard=dup_jaccard, min_shared=2, pages=pages)
    bad_kind = sorted(
        stem for stem, info in pages.items()
        if _kind_from_text(info["text"]) == "vấn đề"
        and not _has_recent_problem(_section_lines(info["text"], "## Vấn đề"), today)
    )
    pending = sum(c["pending"] for c in per.values())
    numbered, new_dups, dup_note = _title_hygiene(pages, today, window_days)
    checks = [
        ("Phủ tin mới", pending == 0 and all(c["synthesized"] + c["skipped"] > 0
                                             for c in per.values() if c["total"]),
         f"{pending} tin còn chờ trong {window_days} ngày"),
        ("Không gom lặp", recited == 0,
         f"{recited} tin mới (≤{window_days} ngày) bị ≥{recite_min} trang trích"),
        ("Không trùng chủ đề", not dups, f"{len(dups)} cặp chung nguồn (Jaccard ≥ {dup_jaccard})"),
        ("Nhãn ⚠️ có thật", not bad_kind, f"{len(bad_kind)} trang ⚠️ thiếu mục Vấn đề"),
        ("Chủ đề mới không trùng nghĩa", not numbered and not new_dups,
         f"{len(new_dups)} cặp chủ đề mới (≤{window_days} ngày) trùng nghĩa chủ đề khác{dup_note}"
         f" · {len(numbered)} tên chủ đề có số thứ tự"),
    ]
    return {
        "today": today.isoformat(), "window_days": window_days,
        "per_source": {k: dict(v) for k, v in sorted(per.items())},
        "expired_recent": expired_recent, "recited": recited, "legacy_recited": legacy_recited,
        "dup_pairs": len(dups),
        "bad_kind": bad_kind, "active_summaries": len(pages), "checks": checks,
        "numbered_titles": numbered, "new_topic_dups": new_dups,
    }


_NEW_RE = re.compile(r"🆕 Mới (\d{4}-\d{2}-\d{2})")
_H1_RE = re.compile(r"^# (.+)$", re.M)


def _title_hygiene(pages: dict[str, dict], today: date, window_days: int,
                   threshold: float | None = None) -> tuple[list[str], list[tuple], str]:
    """Bất biến 5 (0 LLM): tên chủ đề không đánh số; chủ đề MỚI (header '🆕 Mới', ≤ cửa sổ) không
    trùng nghĩa trang tóm tắt khác (cosine ≥ ngưỡng khớp chủ đề). Không có model embedding → chỉ đo
    tên, ghi chú '(chưa đo trùng nghĩa)'."""
    from .notes import _TITLE_NUM_RE
    from .topics import _TOPIC_MATCH_THRESHOLD

    thr = _TOPIC_MATCH_THRESHOLD if threshold is None else threshold
    titles: dict[str, str] = {}
    for stem, info in pages.items():
        m = _H1_RE.search(info["text"])
        titles[stem] = m.group(1).strip() if m else stem
    numbered = sorted(s for s, t in titles.items() if _TITLE_NUM_RE.match(t))
    new = set()
    for stem, info in pages.items():
        m = _NEW_RE.search(info["text"][:1500])
        if m:
            try:
                if (today - date.fromisoformat(m.group(1))).days <= window_days:
                    new.add(stem)
            except ValueError:
                pass
    if not new:
        return numbered, [], ""
    from .. import embeddings

    stems = sorted(pages)
    texts = [f"{titles[s]}\n{pages[s]['text'][:400]}" for s in stems]
    try:
        vecs = embeddings.embed(texts)
    except Exception:  # noqa: BLE001 — offline / không model
        return numbered, [], " (chưa đo trùng nghĩa: không có model)"
    dups = [(stems[i], stems[j], round(s, 3)) for i, j, s in embeddings.similar_pairs(vecs, thr)
            if stems[i] in new or stems[j] in new]
    return numbered, dups, ""


def render_health(h: dict) -> str:
    """Báo cáo markdown cho `docs/radar-health.md` (ghi đè mỗi đêm)."""
    names = {"news": "Tin (HN/blog)", "github": "GitHub", "arxiv": "arXiv"}
    lines = [
        f"# Radar — sức khoẻ ({h['today']}, 0 LLM)", "",
        "| Bất biến | Trạng thái | Chi tiết |", "|---|:--:|---|",
        *[f"| {n} | {'✅' if ok else '⚠️'} | {d} |" for n, ok, d in h["checks"]],
        "", f"## Hàng đợi tổng hợp — tin nạp trong {h['window_days']} ngày", "",
        "| Nguồn | Tin | Đã tổng hợp | LLM bỏ qua | Còn chờ | Phủ |", "|---|--:|--:|--:|--:|--:|",
    ]
    for k, c in h["per_source"].items():
        tot = c.get("total", 0)
        cov = (c.get("synthesized", 0) + c.get("skipped", 0)) / tot if tot else 1.0
        lines.append(f"| {names.get(k, k)} | {tot} | {c.get('synthesized', 0)} | "
                     f"{c.get('skipped', 0)} | {c.get('pending', 0)} | {cov:.0%} |")
    lines += [
        "", f"- Quá hạn chưa tổng hợp (rơi khỏi cửa sổ trong 30 ngày qua): {h['expired_recent']}",
        f"- Trang tóm tắt đang hoạt động: {h['active_summaries']}",
        f"- Tin CŨ bị trích ở ≥3 trang (di chứng lỗi chọn tin trước, giảm dần): "
        f"{h['legacy_recited']}",
        f"- Cặp chủ đề chung nguồn chờ gộp/phán (bỏ cặp đã phán KHÁC): {h['dup_pairs']}",
        f"- Trang ⚠️ chưa có mục Vấn đề (chờ `radar rekind`): {len(h['bad_kind'])}",
        f"- Tên chủ đề có số thứ tự: {len(h.get('numbered_titles', []))} · cặp chủ đề mới trùng "
        f"nghĩa: {len(h.get('new_topic_dups', []))}",
    ]
    return "\n".join(lines) + "\n"
