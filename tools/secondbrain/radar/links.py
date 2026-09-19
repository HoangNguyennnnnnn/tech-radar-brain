"""Vệ sinh link: [[Tin N]]/arXiv → [[raw-slug]] thật, alias 0-LLM, gỡ alias phổ thông."""

from __future__ import annotations

import os
import re
from pathlib import Path

from .feeds import _recent_radar_records
from .notes import _DETAIL_SUFFIX

# LLM khi gom tin hay TỰ BỊA link tham chiếu trong body: [[Tin 28]] / [[Bài 5]] (số thứ tự
# trong digest) hoặc [[arXiv:2606.24051v1]] (ID thấy trong tin). Đó KHÔNG phải trang wiki nào →
# lint báo broken, và mỗi nightly regenerate lại tái tạo. Chuẩn hoá NGAY khi sinh về [[raw-slug]]
# THẬT (truy nguyên được) — root-cause fix thay vì vá tay từng nightly.
_REF_NUM_RE = re.compile(r"\[\[\s*(?:Tin|Bài)\s+(\d+)\s*\]\]", re.IGNORECASE)
_REF_ARXIV_RE = re.compile(r"\[\[\s*ar[Xx]iv:\s*(\d{4}\.\d{4,5})(?:v\d+)?\s*\]\]")


def _relink_inline_sources(
    text: str, *, batch: list[dict] | None = None, arxiv_pool: list[dict] | None = None,
) -> str:
    """Sửa link nội-dòng LLM tự bịa → [[raw-slug]] thật (0 LLM, deterministic).

    ``batch`` (sinh mới): [[Tin N]] map theo SỐ THỨ TỰ digest → file note raw. ``batch=None``
    (backfill trang cũ): mất ngữ cảnh số → BỎ [[..]] (giữ chữ 'nguồn', hết dangling).
    ``arxiv_pool`` (mặc định = batch): [[arXiv:ID]] map bằng tìm ID trong title/summary/source/file
    của record. Không map được → bỏ link (giữ 'arXiv:ID' dạng chữ). An toàn: chỉ đụng 2 mẫu này.
    """
    if not text or "[[" not in text:
        return text
    pool = arxiv_pool if arxiv_pool is not None else (batch or [])

    def _num(m: re.Match) -> str:
        n = int(m.group(1))
        if batch and 1 <= n <= len(batch):
            return f"[[{batch[n - 1]['file']}|nguồn]]"
        return "nguồn"

    def _arx(m: re.Match) -> str:
        aid = m.group(1)
        for r in pool:
            hay = f"{r.get('file', '')} {r.get('title', '')} {r.get('summary', '')} " \
                  f"{r.get('source', '')}"
            if aid in hay:
                return f"[[{r['file']}|arXiv:{aid}]]"
        return f"arXiv:{aid}"

    return _REF_ARXIV_RE.sub(_arx, _REF_NUM_RE.sub(_num, text))


def relink_pages(vault: str | Path, *, apply: bool = False) -> dict:
    """Backfill 0 LLM: dọn link [[Tin N]]/[[arXiv:ID]] còn sót trong MỌI trang radar → [[raw-slug]]
    (arXiv map toàn kho) hoặc bỏ link. Trả {pages, links, applied}. DRY-RUN nếu apply=False.
    """
    from .. import wiki

    pool = _recent_radar_records(vault, 0)          # toàn bộ raw để map arXiv
    pages = links = 0
    for f in sorted(wiki.wiki_dir(vault).glob("Radar — *.md")):
        text = f.read_text(encoding="utf-8")
        n_ref = len(_REF_NUM_RE.findall(text)) + len(_REF_ARXIV_RE.findall(text))
        if not n_ref:
            continue
        new = _relink_inline_sources(text, batch=None, arxiv_pool=pool)
        if new != text:
            pages += 1
            links += n_ref
            if apply:
                tmp = f.with_suffix(".md.tmp")
                tmp.write_text(new, encoding="utf-8")
                os.replace(tmp, f)                   # ghi-tạm-rồi-thay: không mất file nếu đứt
    return {"pages": pages, "links": links, "applied": apply}


def _brandish(tok: str) -> bool:
    """Token dạng TÊN RIÊNG Latin: OpenAI/NVIDIA/GPT-5/GhostApproval — không vơ từ tiếng
    Việt không dấu viết hoa ('Thay', 'Trang'…)."""
    import re

    return bool(re.fullmatch(r"[A-Z][A-Za-z0-9.-]*", tok)) and (
        tok.isupper() or any(ch.isdigit() for ch in tok)
        or bool(re.search(r"[a-z][A-Z]|\.[A-Za-z]", tok))
    )


def _title_aliases(title: str) -> list[str]:
    """Alias 0-LLM từ tiêu đề chủ đề: cụm tách theo dấu câu + tên riêng Latin (OpenAI, NVIDIA…).

    Fallback cho trang CŨ chưa có TỪ KHOÁ từ LLM.
    """
    import re

    base = title.removeprefix("Radar — ").strip()
    parts = [p.strip(" .") for p in re.split(r"\s*[&,;:–—-]\s+|\s+và\s+", base)]

    ents, run = [], []
    for tok in re.split(r"\s+", base):
        if _brandish(tok):
            run.append(tok)
        else:
            if run:
                ents.append(" ".join(run))
            run = []
    if run:
        ents.append(" ".join(run))
    out = [a for a in dict.fromkeys([*parts, *ents]) if 4 <= len(a) <= 40 and a != base]
    return out[:8]


def backfill_aliases(vault: str | Path) -> int:
    """Bổ sung `aliases` 0-LLM cho note tóm tắt CHƯA có — nền cascade auto-wikilink.

    Chủ đề tái xuất sẽ được LLM cấp TỪ KHOÁ xịn hơn (gộp thêm qua _merge_aliases); hàm này
    chỉ phủ trang cũ/nguội chưa từng có alias. Hai van chống link rác: bỏ alias PHỔ THÔNG
    (xuất hiện ở >25% thân trang — 'mô hình', 'học máy'… là từ vựng chung, không phải tên
    riêng) và alias bị ≥3 trang tranh nhau (từ-loại-chủ-đề như 'An ninh mạng' → nhập nhằng
    vô vọng, chỉ spam gray). Idempotent; trả số trang đã bổ sung.
    """
    from collections import Counter

    import frontmatter

    from .. import wiki

    entries: list[tuple[Path, object, list[str]]] = []
    bodies: list[str] = []
    for fp in sorted(wiki.wiki_dir(vault).glob("*.md")):
        try:
            post = frontmatter.load(fp)
        except Exception:  # noqa: BLE001 — frontmatter hỏng → bỏ qua trang đó
            continue
        bodies.append(post.content.lower())
        tags = [str(t) for t in (post.get("tags") or [])]
        if "radar-summary" in tags and not post.get("aliases"):
            entries.append((fp, post, _title_aliases(fp.stem)))
    # 2 mức ngưỡng: tên riêng Latin (NVIDIA, AI Chip…) rộng tay 25%; cụm tiếng Việt thuần
    # ngặt ~8% — QC thực tế cho thấy 'chi phí'/'thiết kế' lọt cap 25% mà vẫn là từ vựng chung.
    df_cap_brand = max(3, len(bodies) // 4)
    df_cap_plain = max(3, len(bodies) // 12)
    claimed = Counter(a.lower() for _, _, cands in entries for a in dict.fromkeys(cands))
    n = 0
    for fp, post, cands in entries:
        keep = []
        for a in cands:
            if claimed[a.lower()] >= 3:
                continue
            cap = df_cap_brand if any(_brandish(t) for t in a.split()) else df_cap_plain
            if sum(1 for b in bodies if a.lower() in b) <= cap:
                keep.append(a)
        if not keep:
            continue
        post["aliases"] = keep
        fp.write_text(frontmatter.dumps(post), encoding="utf-8")
        n += 1
    return n


def prune_generic_links(vault: str | Path, *, min_df: int = 4, apply: bool = False) -> dict:
    """DỌN link SAI do alias PHỔ THÔNG (0 LLM). DRY-RUN mặc định.

    Gốc bệnh: 1 trang tin lẻ nhận từ khoá CHUNG ('AI Agent', 'NVIDIA', 'An ninh mạng') làm alias →
    cascade autolink nối MỌI lần nhắc từ đó về đúng trang tin lẻ (bấm 'AI Agent' ra 1 tin lạc).
    Hàm này: (1) gỡ alias xuất hiện ở ≥`min_df` thân trang khỏi frontmatter, (2) unlink
    ``[[Radar — X|từ-chung]]`` → chữ thường (giữ link Nguồn/Chi tiết/Liên quan). Trả thống kê.
    """
    import re as _re

    import frontmatter

    from .. import wiki

    wdir = wiki.wiki_dir(vault)
    posts: list[tuple[Path, object]] = []
    bodies: list[str] = []
    for fp in sorted(wdir.glob("*.md")):
        if fp.stem.startswith("_") or fp.stem.endswith(_DETAIL_SUFFIX):
            continue
        try:
            post = frontmatter.load(fp)
        except Exception:  # noqa: BLE001 — frontmatter hỏng → bỏ trang đó
            continue
        posts.append((fp, post))
        bodies.append(post.content.lower())

    alias_terms = {str(a).strip() for _, post in posts for a in (post.get("aliases") or [])}
    df = {t: sum(1 for b in bodies if t.lower() in b) for t in alias_terms if t}
    generic = {t.lower() for t, d in df.items() if d >= min_df}

    link_pat = _re.compile(r"\[\[(Radar — [^\]|]+?)(?:\|([^\]]+))?\]\]")
    rep = {"min_df": min_df, "generic_aliases": len(generic), "pages_changed": 0,
           "aliases_removed": 0, "links_unlinked": 0, "examples": [], "applied": apply}

    def _unlink(m):
        target, label = m.group(1), (m.group(2) or m.group(1))
        if target.endswith(_DETAIL_SUFFIX):            # link sang bản chi tiết → giữ
            return m.group(0)
        if label.strip().lower() in generic:
            rep["links_unlinked"] += 1
            if len(rep["examples"]) < 12:
                rep["examples"].append(f"[[{target[:34]}|{label}]] → {label}")
            return label
        return m.group(0)

    for fp, post in posts:
        new_body = link_pat.sub(_unlink, post.content)
        aliases = list(post.get("aliases") or [])
        kept = [a for a in aliases if str(a).strip().lower() not in generic]
        removed = len(aliases) - len(kept)

        if removed or new_body != post.content:
            rep["pages_changed"] += 1
            rep["aliases_removed"] += removed
            if apply:
                if removed:
                    post["aliases"] = kept
                post.content = new_body
                fp.write_text(frontmatter.dumps(post), encoding="utf-8")

    if apply:
        wiki.rebuild_index(vault)
    return rep
