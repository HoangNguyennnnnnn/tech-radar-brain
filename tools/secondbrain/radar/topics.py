"""Chủ đề ổn định: khớp chủ đề cũ (cosine), tìm trùng nghĩa, gộp 2 chủ đề zero-loss."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from .feeds import logger
from .notes import (
    _DETAIL_SUFFIX,
    _KIND_BADGE,
    _PROBLEM_HEADER,
    _has_recent_problem,
    _kind_from_post,
    _kind_from_text,
    _resolve_kind,
    _union_problem_lines,
)

# ≥ ngưỡng → coi là CÙNG chủ đề (khớp về note cũ, không tạo trùng). NÂNG 0.82→0.86 (2026-07-23):
# QC thấy cluster tin OpenAI bị hút vào chủ đề 'Thiết bị Phần cứng AI' (cosine ~0.83, cùng "vùng
# công nghệ" nhưng KHÁC chủ đề) → Điểm chính lạc đề. 0.86 ngặt hơn: thà thêm 1 chủ đề mới còn hơn
# trộn sai (dedupe/merge dọn trùng sau được, chứ trộn sai thì fact lạc vĩnh viễn trong note cũ).
_TOPIC_MATCH_THRESHOLD = 0.86
# Vùng XÁM [0.74, 0.86): không tự khớp (tránh trộn sai như trên) nhưng cũng KHÔNG tự tạo chủ đề mới
# — hỏi LLM (rẻ) "cụm tin này có nằm trong phạm vi chủ đề cũ không". Đêm 2026-12-04 chỉ có ngưỡng
# cứng 0.86 → 51 chủ đề mới · 0 cập nhật, nhiều trang trùng nghĩa chủ đề có sẵn (381 → 430 trang).
_MATCH_JUDGE_LOW = 0.74


def _summary_topic_texts(wdir: Path) -> tuple[list[tuple[str, str, int, str]], list[str]]:
    """Đọc mọi note TÓM TẮT radar (bỏ detail/archived) → (metas, texts) để embed.

    metas = [(stem, title, source_count, updated)]; texts song song để `embeddings.embed`.
    """
    import frontmatter

    metas: list[tuple[str, str, int, str]] = []
    texts: list[str] = []
    for f in sorted(wdir.glob("Radar — *.md")):
        if f.stem.endswith(_DETAIL_SUFFIX):
            continue
        try:
            post = frontmatter.load(f)
        except Exception:  # noqa: BLE001 — file hỏng → bỏ qua
            continue
        if str(post.get("status")) == "archived":
            continue
        title = next(
            (ln.lstrip("# ").strip() for ln in post.content.splitlines() if ln.startswith("# ")),
            f.stem,
        )
        sc = int(post.get("source_count") or 0)
        metas.append((f.stem, title, sc, str(post.get("updated") or "")))
        texts.append(f"{title}\n{post.content[:400]}")
    return metas, texts


def _existing_summary_index(wdir: Path) -> list[tuple[str, list[float]]]:
    """[(title, vector)] cho mọi chủ đề đã có → khớp chủ đề tái xuất về ĐÚNG note (chống trùng)."""
    from .. import embeddings

    metas, texts = _summary_topic_texts(wdir)
    if not texts:
        return []
    try:
        vecs = embeddings.embed(texts)
    except Exception:  # noqa: BLE001 — offline/không model → bỏ khớp (vẫn tạo theo tiêu đề LLM)
        return []
    return [(m[1], v) for m, v in zip(metas, vecs, strict=False)]


def _match_existing_topic(
    title: str, points: str | None, index: list[tuple[str, list[float]]],
    *, threshold: float = _TOPIC_MATCH_THRESHOLD, register: bool = False,
    judge=None, judge_low: float = _MATCH_JUDGE_LOW,
) -> str | None:
    """Khớp cluster (title + points) với chủ đề đã có (cosine). Trả TITLE cũ nếu ≥ threshold.

    `register=True`: không khớp → THÊM chủ đề mới vào `index` ngay, để cluster SAU (cùng lô hoặc lô
    kế) khớp về nó. Thiếu bước này, chủ đề tạo trong lượt chạy không có trong index → LLM đặt tên
    hơi khác ở lô sau là sinh trang trùng (họ 'Hệ sinh thái AI Agent…' 160 cặp nghi trùng).
    """
    from .. import embeddings

    try:
        qv = embeddings.embed([f"{title}\n{(points or '')[:400]}"])[0]
    except Exception:  # noqa: BLE001
        return None
    best_t, best_s = None, 0.0
    for t, v in index:
        s = embeddings.cosine(qv, v)
        if s > best_s:
            best_t, best_s = t, s
    if best_s >= threshold:
        return best_t
    # Vùng xám: chỉ khớp khi LLM xác nhận cụm tin NẰM TRONG phạm vi chủ đề cũ
    # (lỗi/không chắc → mới).
    if judge is not None and best_t is not None and best_s >= judge_low:
        try:
            if judge(title, points or "", best_t):
                return best_t
        except Exception:  # noqa: BLE001
            pass
    if register:
        index.append((title, qv))
    return None


_FIT_PROMPT = (
    "Một cụm tin công nghệ MỚI và một trang chủ đề CŨ trong wiki. Cụm mới có nằm TRONG phạm vi chủ "
    "đề cũ không (gắn vào trang cũ thì người đọc vẫn thấy hợp lý, không lạc đề)? Trả 'CÙNG' nếu "
    "cùng phạm vi hoặc là một nhánh hẹp hiển nhiên của nó; chỉ liên quan lỏng / khác mảng → 'KHÁC'."
    "\n\n# MỚI: {a}\n{a_pts}\n\n# CŨ: {b}\n{b_pts}\n\n"
    "Trả đúng 1 dòng: CÙNG hoặc KHÁC, rồi ' — ' + lý do ≤15 từ."
)


def judge_cluster_fits(vault: str | Path, title: str, points: str, cand_title: str) -> bool:
    """LLM phán cụm tin mới (title + points) có thuộc chủ đề cũ ``cand_title`` không. Lỗi → KHÁC."""
    from .. import llm, wiki

    wdir = wiki.wiki_dir(vault)
    stem = wiki.canonical_title(vault, wiki.safe_title(f"Radar — {cand_title}"))
    fp = wdir / f"{stem}.md"
    old = "\n".join(_section_after(fp.read_text("utf-8"), "## Điểm chính")[:12])[:1500] \
        if fp.exists() else ""
    try:
        out = llm.complete(_FIT_PROMPT.format(a=title, a_pts=(points or "")[:1500],
                                              b=cand_title, b_pts=old),
                           task="cheap", temperature=0.0).strip()
    except Exception:  # noqa: BLE001 — không phán được → tạo chủ đề mới (an toàn)
        return False
    return (out.splitlines()[0] if out else "").upper().startswith("CÙNG")


def topic_dupes(vault: str | Path, *, threshold: float = 0.85) -> list[dict]:
    """Cặp note TÓM TẮT radar TRÙNG NGHĨA (cosine ≥ threshold) → đề xuất gộp (0 LLM, DRY-RUN).

    'keep' = note nhiều nguồn hơn (tie: mới hơn) — giữ; 'drop' = bản trùng nên gộp vào keep.
    """
    from .. import embeddings, wiki

    wdir = wiki.wiki_dir(vault)
    metas, texts = _summary_topic_texts(wdir)
    if len(texts) < 2:
        return []
    try:
        vecs = embeddings.embed(texts)
    except Exception:  # noqa: BLE001
        return []
    out: list[dict] = []
    for i, j, s in embeddings.similar_pairs(vecs, threshold):   # numpy theo khối thay O(N²) Python
        a, b = metas[i], metas[j]
        keep, drop = (a, b) if (a[2], a[3]) >= (b[2], b[3]) else (b, a)
        out.append({
            "score": round(s, 3),
            "keep": keep[1], "keep_stem": keep[0],
            "drop": drop[1], "drop_stem": drop[0],
        })
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


# ── Gộp chủ đề trùng nghĩa (nửa còn thiếu của `dedupe`: DETECT → APPLY) ─────────
# `topic_dupes` chỉ PHÁT HIỆN; đây là bước GỘP: deterministic, zero-loss, 0 LLM. Union Điểm
# chính + nguồn + chi tiết (cả 2 lớp summary+detail), redirect [[link]] khắp vault, xoá bản
# trùng. Trùng near-dup còn lại nhẹ (nightly `radar notes` chat-lọc lại). Đối xứng recipe tay
# của commit 266ec15 nhưng có TEST + 1 lệnh → an toàn lặp lại mỗi vòng dedup.
_CITE_KEY_RE = re.compile(r"^- \[\[([^\]|]+)")


def _stemify(name: str) -> str:
    """Chấp nhận tên chủ đề có/không tiền tố 'Radar — ' → stem file chuẩn."""
    name = name.strip()
    return name if name.startswith("Radar — ") else f"Radar — {name}"


def _section_after(text: str, prefix: str) -> list[str]:
    """Dòng non-empty dưới heading BẮT ĐẦU bằng `prefix` (## …) tới '## ' kế. [] nếu không có.

    Khớp theo prefix (không exact) để bắt cả '## Nguồn (5)' lẫn '## Điểm chính'.
    """
    out, grab = [], False
    for ln in text.splitlines():
        if not grab and ln.strip().startswith(prefix):
            grab = True
            continue
        if grab and ln.startswith("## "):
            break
        if grab and ln.strip():
            out.append(ln.rstrip())
    return out


def _union_lines(base: list[str], extra: list[str]) -> list[str]:
    """base + dòng trong extra CHƯA có (dedup nguyên văn, giữ thứ tự) → zero-loss."""
    seen = set(base)
    out = list(base)
    for ln in extra:
        if ln not in seen:
            seen.add(ln)
            out.append(ln)
    return out


def _union_cites(base: list[str], extra: list[str]) -> list[str]:
    """Union cite theo raw-slug ([[slug|…]]); dòng không parse được → dedup nguyên văn."""
    def key(ln: str) -> str:
        m = _CITE_KEY_RE.match(ln)
        return m.group(1) if m else ln
    seen = {key(ln) for ln in base}
    out = list(base)
    for ln in extra:
        k = key(ln)
        if k not in seen:
            seen.add(k)
            out.append(ln)
    return out


def _read_aliases(fp: Path) -> list[str]:
    if not fp.exists():
        return []
    import frontmatter
    try:
        a = frontmatter.load(fp).get("aliases") or []
        return [str(x) for x in (a if isinstance(a, list) else [a])]
    except Exception:  # noqa: BLE001 — frontmatter hỏng → coi như chưa có alias
        return []


def _topic_ref_pat(stem: str) -> re.Pattern:
    """Regex khớp [[stem]] / [[stem|…]] / [[stem (chi tiết)…]]. MỘT NGUỒN SỰ THẬT dùng chung cho
    redirect VÀ kiểm-dangling → bộ đếm không bao giờ lệch bộ sửa.

    Lookahead (?=]]|\\||\\ \\(chi tiết\\)) chặn over-match tiêu đề DÀI hơn (vd 'Radar — AI' KHÔNG
    nuốt 'Radar — AI trong Y tế'); cùng tiền tố stem phủ cả trang tóm tắt lẫn '(chi tiết)'.
    """
    return re.compile(r"\[\[" + re.escape(stem) + r"(?=\]\]|\||\ \(chi tiết\))")


def _redirect_links(
    wdir: Path, drop_stem: str, keep_stem: str, *, skip: set[str], apply: bool
) -> int:
    """Đổi mọi tham chiếu [[drop_stem…]] → keep_stem khắp _Wiki (trả số link đã đổi)."""
    pat = _topic_ref_pat(drop_stem)
    repl = "[[" + keep_stem
    count = 0
    for f in wdir.glob("*.md"):
        if f.stem in skip:
            continue
        txt = f.read_text(encoding="utf-8")
        new, n = pat.subn(repl, txt)
        if n:
            count += n
            if apply:
                f.write_text(new, encoding="utf-8")
    return count


def _count_topic_refs(wdir: Path, stem: str) -> int:
    """Đếm [[stem…]] còn sót trong _Wiki (glob non-recursive → BỎ _meta/log.md = audit '← [[drop]]',
    KHÔNG phải link gãy). Sau merge, bất biến = 0; >0 ⇒ redirect sót ⇒ BÁO HIỆU bug."""
    pat = _topic_ref_pat(stem)
    return sum(len(pat.findall(f.read_text(encoding="utf-8"))) for f in wdir.glob("*.md"))


def _build_summary(
    *, title: str, kind: str, detail_stem: str | None, points: list[str],
    cites: list[str], rel: list[str], aliases: list[str], today: str,
    problems: list[str] | None = None,
) -> str:
    """Dựng lại note TÓM TẮT (khớp layout `_upsert_summary_note`) với các section ĐÃ union."""
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-summary]",
        *([f"aliases: {json.dumps(aliases, ensure_ascii=False)}"] if aliases else []),
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {title}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 🔄 Cập nhật {today}",
    ]
    if problems:
        lines += ["", _PROBLEM_HEADER, "", *problems]
    lines += [
        "", "## Điểm chính", "", *(points or ["_(chưa tổng hợp — xem nguồn bên dưới)_"]),
    ]
    if detail_stem:
        lines += ["", "## Chi tiết", "",
                  f"📖 Đọc bản đầy đủ: [[{detail_stem}|{title} — chi tiết]]"]
    lines += ["", f"## Nguồn ({len(cites)})", *cites]
    if rel:
        lines += ["", "## Liên quan", *rel]
    return "\n".join(lines) + "\n"


def _build_detail(
    *, title: str, kind: str, summary_stem: str, body: str, cites: list[str], today: str,
) -> str:
    """Dựng lại note CHI TIẾT (khớp layout `_write_detail_note`) với body+nguồn đã union."""
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-detail]",
        f"updated: {today}", "status: draft", f"source_count: {len(cites)}", "---", "",
        f"# {title} — Chi tiết", "",
        f"> 📋 Bản chi tiết · tóm tắt nhanh: [[{summary_stem}]] · {len(cites)} nguồn · 🗓 {today}",
        "", "## Tổng hợp đầy đủ", "", body,
        "", f"## Nguồn ({len(cites)})", *cites,
    ]
    return "\n".join(lines) + "\n"


def merge_topics(
    vault: str | Path, keep: str, drop: str, *, apply: bool = False,
) -> dict:
    """GỘP chủ đề `drop` vào `keep` (zero-loss, 0 LLM). Bổ trợ `topic_dupes` (detect→apply).

    Union Điểm chính + nguồn + chi tiết ở CẢ hai lớp (tóm tắt + '(chi tiết)') vào trang keep,
    redirect mọi [[link]] trỏ drop → keep khắp _Wiki, rồi xoá 2 file của drop. `apply=False`
    (mặc định) = DRY-RUN chỉ đếm. Trả report để kiểm chứng zero-loss.
    """
    import frontmatter

    from .. import wiki

    wdir = wiki.wiki_dir(vault)
    keep_stem, drop_stem = _stemify(keep), _stemify(drop)
    if keep_stem == drop_stem:
        return {"error": "keep và drop trùng nhau"}
    keep_fp, drop_fp = wdir / f"{keep_stem}.md", wdir / f"{drop_stem}.md"
    if not keep_fp.exists():
        return {"error": f"không thấy trang giữ: {keep_stem}"}
    if not drop_fp.exists():
        return {"error": f"không thấy trang gộp: {drop_stem}"}

    today = date.today().isoformat()
    keep_txt, drop_txt = keep_fp.read_text("utf-8"), drop_fp.read_text("utf-8")
    keep_post = frontmatter.load(keep_fp)
    title = str(keep_post.get("title") or keep_stem.replace("Radar — ", "", 1))
    kind = _kind_from_post(keep_post)

    # 1) Union các section của TÓM TẮT.
    keep_pts = _section_after(keep_txt, "## Điểm chính")
    merged_pts = _union_lines(keep_pts, _section_after(drop_txt, "## Điểm chính"))
    keep_cites = _section_after(keep_txt, "## Nguồn")
    merged_cites = _union_cites(keep_cites, _section_after(drop_txt, "## Nguồn"))
    # Liên quan: union, BỎ mọi link tự trỏ keep/drop (khỏi self-loop sau khi gộp).
    def _no_self(lines: list[str]) -> list[str]:
        return [ln for ln in lines if keep_stem not in ln and drop_stem not in ln]
    merged_rel = _union_lines(
        _no_self(_section_after(keep_txt, "## Liên quan")),
        _no_self(_section_after(drop_txt, "## Liên quan")),
    )
    aliases = list(dict.fromkeys([*_read_aliases(keep_fp), *_read_aliases(drop_fp)]))[:10]
    # Mục Vấn đề: union theo nội dung (giữ ngày mới nhất) → nhãn tính lại theo bất biến ⚠️.
    problems = _union_problem_lines(
        _section_after(keep_txt, _PROBLEM_HEADER), _section_after(drop_txt, _PROBLEM_HEADER))
    if problems:
        kind = _resolve_kind(kind, problems, today)
    elif "vấn đề" in (kind, _kind_from_text(drop_txt)):
        kind = "vấn đề"      # nhãn ⚠️ CŨ chưa kiểm (không mục Vấn đề) → để `rekind` phán bản đã gộp

    # 2) Union lớp CHI TIẾT (nếu có).
    keep_det_fp = wdir / f"{keep_stem}{_DETAIL_SUFFIX}.md"
    drop_det_fp = wdir / f"{drop_stem}{_DETAIL_SUFFIX}.md"
    detail_stem = f"{keep_stem}{_DETAIL_SUFFIX}" if (
        keep_det_fp.exists() or drop_det_fp.exists()) else None
    det_body = ""
    det_cites: list[str] = []
    if detail_stem:
        keep_det = keep_det_fp.read_text("utf-8") if keep_det_fp.exists() else ""
        drop_det = drop_det_fp.read_text("utf-8") if drop_det_fp.exists() else ""
        keep_body_lines = _section_after(keep_det, "## Tổng hợp đầy đủ")
        merged_body = _union_lines(keep_body_lines, _section_after(drop_det, "## Tổng hợp đầy đủ"))
        det_body = "\n".join(merged_body) or "_(mở nguồn bên dưới để đọc)_"
        det_cites = _union_cites(
            _section_after(keep_det, "## Nguồn"), _section_after(drop_det, "## Nguồn"))

    # 3) Report; DRY-RUN → ước lượng redirect (bỏ 2 file drop sắp xoá) rồi trả sớm, KHÔNG ghi.
    report = {
        "keep": keep_stem, "drop": drop_stem,
        "points_added": len(merged_pts) - len(keep_pts),
        "sources_added": len(merged_cites) - len(keep_cites),
        "files_deleted": 1 + int(drop_det_fp.exists()),
        "applied": apply,
    }
    if not apply:
        skip = {drop_stem, f"{drop_stem}{_DETAIL_SUFFIX}"}
        report["links_redirected"] = _redirect_links(
            wdir, drop_stem, keep_stem, skip=skip, apply=False)
        return report

    # 4) Ghi keep (tóm tắt + chi tiết) rồi xoá drop.
    keep_fp.write_text(_build_summary(
        title=title, kind=kind, detail_stem=detail_stem, points=merged_pts,
        cites=merged_cites, rel=merged_rel, aliases=aliases, today=today,
        problems=problems), "utf-8")
    if detail_stem:
        keep_det_fp.write_text(_build_detail(
            title=title, kind=kind, summary_stem=keep_stem, body=det_body,
            cites=det_cites, today=today), "utf-8")
    drop_fp.unlink(missing_ok=True)
    drop_det_fp.unlink(missing_ok=True)
    # 5) Redirect SAU KHI ghi+xoá: quét MỌI file còn lại — kể cả keep vừa HÚT body drop (có thể
    # chứa [[drop|…]] tự-trỏ) → keep. drop đã xoá nên khỏi skip; nếu redirect trước bước 4 thì
    # link tự-trỏ trong body drop lọt vào keep sẽ TRỎ trang đã xoá (broken). (root-cause fix.)
    report["links_redirected"] = _redirect_links(wdir, drop_stem, keep_stem, skip=set(), apply=True)
    # 6) Redirect [[drop]]→[[keep]] trên chính trang keep có thể tạo SELF-LINK (body drop từng
    # tự-trỏ). Gỡ self + dangling còn sót — khớp sanitize của wiki.write_page.
    ctx = wiki.build_link_sanitize_ctx(vault)
    for stem in (keep_stem, *( [detail_stem] if detail_stem else [] )):
        fp = wdir / f"{stem}.md"
        if not fp.exists():
            continue
        post = frontmatter.load(fp)
        cleaned = wiki.sanitize_wikilinks(
            post.content, page_title=stem,
            allowed=ctx.allowed | {keep_stem, *( [detail_stem] if detail_stem else [] )},
            alias_map=ctx.alias_map,
        )
        if cleaned != post.content:
            post.content = cleaned
            fp.write_text(frontmatter.dumps(post), encoding="utf-8")
    # BẤT BIẾN hậu điều kiện: sau merge KHÔNG còn tham chiếu [[drop]] nào (drop đã xoá). Tự kiểm
    # → nếu >0 (ordering-bug tái phát / dạng link regex chưa phủ) thì BÁO ĐỘNG NGAY, không ship
    # âm thầm vault gãy. Đây là lưới an toàn cho CẢ LỚP lỗi 'thao tác cấu trúc để lại link treo'.
    report["dangling_after"] = _count_topic_refs(wdir, drop_stem)
    if report["dangling_after"]:
        logger.warning(
            "radar merge: %d tham chiếu [[%s]] CÒN SÓT sau redirect — vault có link treo, "
            "chạy `sb wiki lint` + `sb wiki fix-links --apply` để dọn (redirect có lỗ hổng).",
            report["dangling_after"], drop_stem,
        )
    wiki.rebuild_index(vault)
    wiki.log_event(vault, "radar", "merge", f"[[{keep_stem}]] ← [[{drop_stem}]]")
    return report


# ── Dedupe có GIÁM KHẢO: cosine chỉ là ỨNG VIÊN, LLM xác nhận CÙNG chủ đề mới gộp ─────────────
# Đo radar-vault 2026-12-03: 92 cặp cos≥0.92 tồn đọng vì `dedupe` chỉ phát hiện. Không gộp mù theo
# cosine được: cặp cao nhất 'Trình duyệt và Giao diện…' ↔ 'Công cụ Hỗ trợ Lập trình' (0.956) là 2
# chủ đề KHÁC — tin radar cùng "vùng công nghệ" nên embedding gần nhau. Gộp lại không đảo được
# (xoá file drop) → hướng "audited merge" của LLM-Wiki v2: phán xử từng cặp, ghi log, có DRY-RUN.
_JUDGE_PROMPT = (
    "Hai trang chủ đề tin công nghệ dưới đây có phải CÙNG MỘT chủ đề (gộp làm một trang thì không "
    "mất phạm vi, người đọc không bị lẫn) không? Chỉ trả 'CÙNG' nếu phạm vi gần như trùng khít "
    "(khác cách gọi tên). Liên quan / chồng lấn một phần / một bên rộng hơn hẳn → 'KHÁC'.\n\n"
    "# A: {a}\n{a_pts}\n\n# B: {b}\n{b_pts}\n\n"
    "Trả đúng 1 dòng: CÙNG hoặc KHÁC, rồi ' — ' + lý do ≤15 từ."
)


def judge_same_topic(vault: str | Path, a_stem: str, b_stem: str) -> tuple[bool, str]:
    """LLM phán 2 chủ đề radar có CÙNG phạm vi không (đọc tiêu đề + Điểm chính). Lỗi → KHÁC."""
    from .. import llm, wiki

    wdir = wiki.wiki_dir(vault)

    def _pts(stem: str) -> str:
        fp = wdir / f"{stem}.md"
        txt = fp.read_text("utf-8") if fp.exists() else ""
        return "\n".join(_section_after(txt, "## Điểm chính")[:12])[:1500]

    try:
        out = llm.complete(_JUDGE_PROMPT.format(
            a=a_stem.removeprefix("Radar — "), a_pts=_pts(a_stem),
            b=b_stem.removeprefix("Radar — "), b_pts=_pts(b_stem)),
            task="cheap", temperature=0.0).strip()
    except Exception as e:  # noqa: BLE001 — không phán được → KHÔNG gộp (an toàn)
        return False, f"LLM lỗi: {type(e).__name__}"
    head = out.splitlines()[0] if out else ""
    return head.upper().startswith("CÙNG"), head[:160]


def wiki_max_chars() -> int:
    from ..wiki.base import MAX_PAGE_CHARS

    return MAX_PAGE_CHARS


def _merged_chars(vault: str | Path, keep: str, drop: str) -> int:
    """Ước lượng ký tự trang LỚN NHẤT sau gộp (lớp tóm tắt hoặc '(chi tiết)', cộng 2 bên)."""
    from .. import wiki

    wdir = wiki.wiki_dir(vault)

    def _n(stem: str) -> int:
        fp = wdir / f"{stem}.md"
        return len(fp.read_text("utf-8")) if fp.exists() else 0

    return max(_n(keep) + _n(drop),
               _n(f"{keep}{_DETAIL_SUFFIX}") + _n(f"{drop}{_DETAIL_SUFFIX}"))


def judged_dedupe(
    vault: str | Path, *, threshold: float = 0.90, apply: bool = False, limit: int = 0,
) -> list[dict]:
    """`topic_dupes` → LLM phán từng cặp → (apply) `merge_topics` cặp CÙNG. Xử lý chuỗi: trang đã
    bị gộp đi thì cặp sau trỏ về trang giữ cuối cùng (A←B, B~C ⇒ A←C), bỏ cặp tự-trùng."""
    pairs = topic_dupes(vault, threshold=threshold)
    if limit:
        pairs = pairs[:limit]
    moved: dict[str, str] = {}

    def _final(stem: str) -> str:
        while stem in moved:
            stem = moved[stem]
        return stem

    out = []
    for p in pairs:
        keep, drop = _final(p["keep_stem"]), _final(p["drop_stem"])
        if keep == drop:
            continue
        same, why = judge_same_topic(vault, keep, drop)
        row = {"score": p["score"], "keep": keep, "drop": drop, "same": same, "why": why}
        if same and _merged_chars(vault, keep, drop) > wiki_max_chars():
            # Gộp theo chuỗi dễ dồn mọi thứ vào 1 trang 'AI Agent' khổng lồ → vượt trần thì GIỮ 2
            # trang (trùng nhẹ còn hơn trang không ai đọc trọn được trong một lượt truy hồi).
            row.update(same=False, why=f"{why} · bỏ gộp: vượt trần {wiki_max_chars():,} ký tự")
        if row["same"] and apply:
            rep = merge_topics(vault, keep, drop, apply=True)
            row["merged"] = "error" not in rep
            if row["merged"]:
                moved[drop] = keep
            from .. import wiki

            wiki.log_event(vault, "radar", "dedupe-judge",
                           f"[[{keep}]] ← {drop} · cos {p['score']} · {why}")
        out.append(row)
    return out


# ── Trùng chủ đề do GOM LẶP: phát hiện bằng NGUỒN CHUNG (dấu vân tay chắc hơn cosine) ─────────
# Lỗi chọn tin cũ (xem `radar.queue`) gom CÙNG một nhóm tin nhiều đêm dưới tên khác nhau → các trang
# có TẬP NGUỒN gần như trùng khít (đo 2026-12-02: 169 cặp Jaccard ≥ 0.5, nhiều cặp = 1.00) trong
# khi cosine tiêu đề lại thấp ('Nền tảng xử lý đồ hoạ…' ↔ 'Thư viện đồ hoạ…' chung 9/9 nguồn).
# Jaccard cao + chung ≥3 nguồn ⇒ cùng nhóm tin viết 2 lần ⇒ gộp KHÔNG cần LLM. Vùng giữa → LLM phán
# (`judge_same_topic`) trong ngân sách ``limit`` mỗi lần chạy → hội tụ dần, không tái phát.
_RAW_CITE_RE = re.compile(r"^- \[\[(\d{4}-\d{2}-\d{2}_radar_[^\]|]+)", re.M)
_STATUS_ARCHIVED_RE = re.compile(r"^status:\s*['\"]?archived", re.M)
_UPDATED_RE = re.compile(r"^updated:\s*['\"]?(\d{4}-\d{2}-\d{2})", re.M)


DEDUPE_LOG = "radar_dedupe.tsv"


def _dedupe_log_path(vault: str | Path) -> Path:
    from .. import wiki

    return wiki.meta_dir(vault) / DEDUPE_LOG


def known_distinct(vault: str | Path) -> set[frozenset]:
    """Cặp đã được LLM phán KHÁC (sổ append-only) → không hỏi lại mỗi đêm, không tính tồn đọng."""
    p = _dedupe_log_path(vault)
    out: set[frozenset] = set()
    if not p.exists():
        return out
    for ln in p.read_text(encoding="utf-8").splitlines():
        parts = ln.split("\t")
        if len(parts) >= 4 and parts[1] == "distinct":
            out.add(frozenset((parts[2], parts[3])))
    return out


def _log_distinct(vault: str | Path, a: str, b: str, today: str, why: str) -> None:
    p = _dedupe_log_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(f"{today}\tdistinct\t{a}\t{b}\t{why[:120]}\n")


def _active_summaries(wdir: Path) -> dict[str, dict]:
    """stem → {cites:set[slug], updated, text} cho mọi trang TÓM TẮT radar đang hoạt động."""
    out: dict[str, dict] = {}
    for f in sorted(wdir.glob("Radar — *.md")):
        if f.stem.endswith(_DETAIL_SUFFIX):
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except OSError:
            continue
        head = text[:1200]
        if _STATUS_ARCHIVED_RE.search(head):
            continue
        upd = _UPDATED_RE.search(head)
        out[f.stem] = {"cites": set(_RAW_CITE_RE.findall(text)),
                       "updated": upd.group(1) if upd else "", "text": text}
    return out


def _keep_drop(a: str, b: str, pages: dict[str, dict]) -> tuple[str, str]:
    """Giữ trang nhiều nguồn hơn (hoà: cập nhật mới hơn) — cùng quy ước `topic_dupes`."""
    ka = (len(pages[a]["cites"]), pages[a]["updated"])
    kb = (len(pages[b]["cites"]), pages[b]["updated"])
    return (a, b) if ka >= kb else (b, a)


def source_dupes(
    vault: str | Path, *, min_jaccard: float = 0.5, min_shared: int = 2,
    pages: dict[str, dict] | None = None, skip_known: bool = True,
) -> list[dict]:
    """Cặp trang tóm tắt CHUNG NGUỒN (Jaccard tập tin thô ≥ ``min_jaccard``, chung ≥ min_shared).

    0 LLM, 0 embedding. Sort Jaccard giảm dần → gộp chắc chắn nhất trước. ``skip_known``: bỏ cặp đã
    được phán KHÁC (sổ `radar_dedupe.tsv`).
    """
    import itertools
    from collections import Counter, defaultdict

    from .. import wiki

    pages = pages if pages is not None else _active_summaries(wiki.wiki_dir(vault))
    inv: dict[str, set[str]] = defaultdict(set)
    for stem, info in pages.items():
        for c in info["cites"]:
            inv[c].add(stem)
    inter: Counter = Counter()
    for stems in inv.values():
        for a, b in itertools.combinations(sorted(stems), 2):
            inter[(a, b)] += 1
    distinct = known_distinct(vault) if skip_known else set()
    out: list[dict] = []
    for (a, b), n in inter.items():
        if n < min_shared or frozenset((a, b)) in distinct:
            continue
        j = n / len(pages[a]["cites"] | pages[b]["cites"])
        if j < min_jaccard:
            continue
        keep, drop = _keep_drop(a, b, pages)
        out.append({"jaccard": round(j, 3), "shared": n, "keep_stem": keep, "drop_stem": drop})
    out.sort(key=lambda x: (x["jaccard"], x["shared"], x["keep_stem"]), reverse=True)
    return out


def dedupe_by_sources(
    vault: str | Path, *, auto_jaccard: float = 0.8, auto_min_shared: int = 3,
    judge_jaccard: float = 0.5, min_shared: int = 2, limit: int = 20, apply: bool = False,
) -> list[dict]:
    """Gộp chủ đề trùng theo NGUỒN CHUNG. Hai tầng:

    - ``auto``: Jaccard ≥ ``auto_jaccard`` và chung ≥ ``auto_min_shared`` tin → cùng nhóm tin viết 2
      lần → gộp thẳng (0 LLM, zero-loss qua `merge_topics`).
    - ``judge``: ``judge_jaccard`` ≤ Jaccard < ``auto_jaccard`` → LLM phán CÙNG/KHÁC, tối đa
      ``limit`` lần gọi mỗi lần chạy (phần còn lại 'deferred' → đêm sau làm tiếp). Cặp phán KHÁC
      ghi sổ `radar_dedupe.tsv` → không hỏi lại.
    Chuỗi gộp (A←B, rồi B~C) tự trỏ về trang giữ cuối; Jaccard TÍNH LẠI trên tập nguồn hiện tại
    trước mỗi lần gộp. Vượt trần ký tự 1 trang → giữ 2 trang. ``apply=False`` = DRY-RUN.
    """
    from .. import wiki

    wdir = wiki.wiki_dir(vault)
    pages = _active_summaries(wdir)
    pairs = source_dupes(vault, min_jaccard=judge_jaccard, min_shared=min_shared, pages=pages)
    moved: dict[str, str] = {}

    def _final(stem: str) -> str:
        while stem in moved:
            stem = moved[stem]
        return stem

    judged = 0
    out: list[dict] = []
    for p in pairs:
        a, b = _final(p["keep_stem"]), _final(p["drop_stem"])
        if a == b or a not in pages or b not in pages:
            continue
        sa, sb = pages[a]["cites"], pages[b]["cites"]
        shared = len(sa & sb)
        j = shared / len(sa | sb) if (sa | sb) else 0.0
        if j < judge_jaccard or shared < min_shared:
            continue
        keep, drop = _keep_drop(a, b, pages)
        row = {"jaccard": round(j, 3), "shared": shared, "keep": keep, "drop": drop}
        if j >= auto_jaccard and shared >= auto_min_shared:
            row.update(tier="auto", same=True, why=f"chung {shared} nguồn (Jaccard {j:.2f})")
        elif judged >= limit:
            row.update(tier="deferred", same=False, why="hết ngân sách LLM lượt này")
            out.append(row)
            continue
        else:
            same, why = judge_same_topic(vault, keep, drop)
            judged += 1
            row.update(tier="judge", same=same, why=why)
            if apply and not same and not why.startswith("LLM lỗi"):
                _log_distinct(vault, keep, drop, date.today().isoformat(), why)   # không hỏi lại
        if row["same"] and _merged_chars(vault, keep, drop) > wiki_max_chars():
            row.update(same=False,
                       why=f"{row['why']} · bỏ gộp: vượt trần {wiki_max_chars():,} ký tự")
        if row["same"]:
            ok = True
            if apply:
                rep = merge_topics(vault, keep, drop, apply=True)
                ok = row["merged"] = "error" not in rep
                if ok:
                    wiki.log_event(vault, "radar", "dedupe-sources",
                                   f"[[{keep}]] ← {drop} · {row['tier']} · {row['why']}")
            if ok:      # DRY-RUN cũng mô phỏng chuỗi gộp → báo trước khớp số gộp thật
                moved[drop] = keep
                pages[keep]["cites"] |= pages[drop]["cites"]
                pages.pop(drop, None)
        out.append(row)
    return out


# ── Nhãn ⚠️ CŨ (trước bất biến): LLM phán lại trên nội dung trang, hội tụ theo ngân sách ─────────
_REKIND_PROMPT = (
    "Trang chủ đề tin công nghệ dưới đây đang gắn nhãn 'vấn đề'. Đọc tiêu đề + Điểm chính rồi "
    "trả lời CHỈ dựa trên nội dung này (không bịa):\n"
    "- Nếu trang chủ yếu GIỚI THIỆU công cụ / dự án / sản phẩm (kể cả công cụ bảo mật, công cụ "
    "'giải quyết vấn đề X') → trả đúng 1 dòng: KHÔNG\n"
    "- Nếu trang nêu sự cố / rủi ro / hạn chế CÒN TỒN TẠI → trả 1–3 dòng, mỗi dòng bắt đầu '- ' "
    "nêu rõ một vấn đề (cái gì hỏng hoặc chưa giải quyết được, ai bị ảnh hưởng).\n\n"
    "# {title}\n{points}\n"
)


def _rewrite_kind(wdir: Path, stem: str, kind: str, problems: list[str]) -> None:
    """Đổi nhãn trang tóm tắt (tag + huy hiệu) + chèn mục Vấn đề; đồng bộ tag bản chi tiết."""
    tag = f"radar-kind/{kind.replace(' ', '-')}"
    fp = wdir / f"{stem}.md"
    txt = fp.read_text(encoding="utf-8")
    txt = re.sub(r"radar-kind/[^\s,\]'\"]+", tag, txt)
    badges = "|".join(map(re.escape, _KIND_BADGE.values()))
    badge = _KIND_BADGE.get(kind, "📄 Thông tin")
    txt = re.sub(rf"^(> )(?:{badges})", lambda m: m.group(1) + badge, txt, count=1, flags=re.M)
    if problems and f"\n{_PROBLEM_HEADER}\n" not in txt:
        block = f"\n{_PROBLEM_HEADER}\n\n" + "\n".join(problems) + "\n"
        for anchor in ("\n## Điểm chính", "\n## Chi tiết", "\n## Nguồn"):
            if anchor in txt:
                txt = txt.replace(anchor, block + anchor, 1)
                break
        else:
            txt = txt.rstrip("\n") + "\n" + block
    fp.write_text(txt, encoding="utf-8")
    det = wdir / f"{stem}{_DETAIL_SUFFIX}.md"
    if det.exists():
        dtxt = det.read_text(encoding="utf-8")
        det.write_text(re.sub(r"radar-kind/[^\s,\]'\"]+", tag, dtxt), encoding="utf-8")


def rekind_legacy(
    vault: str | Path, *, limit: int = 30, apply: bool = False, today: str | None = None,
) -> list[dict]:
    """Trang ⚠️ CŨ (không có mục '## Vấn đề') → LLM phán: 'KHÔNG' → hạ nhãn; có vấn đề → chèn mục.

    Mới nhất trước, tối đa ``limit`` lần gọi/lượt. LLM lỗi/trả rác → BỎ QUA (lượt sau thử lại).
    Dòng vấn đề mang ngày cập nhật của trang → vấn đề cũ quá hạn thì nhãn không còn ⚠️.
    Idempotent: trang đã có mục Vấn đề hoặc đã hạ nhãn không bị hỏi lại.
    """
    from datetime import date as _date

    from .. import llm, wiki

    today = today or _date.today().isoformat()
    wdir = wiki.wiki_dir(vault)
    pages = _active_summaries(wdir)
    todo = sorted(
        (s for s, i in pages.items()
         if _kind_from_text(i["text"]) == "vấn đề"
         and not _section_after(i["text"], _PROBLEM_HEADER)),
        key=lambda s: (pages[s]["updated"], s), reverse=True)
    if limit > 0:
        todo = todo[:limit]
    out: list[dict] = []
    for stem in todo:
        info = pages[stem]
        pts = "\n".join(_section_after(info["text"], "## Điểm chính")[:12])[:2000]
        try:
            ans = llm.complete(_REKIND_PROMPT.format(
                title=stem.removeprefix("Radar — "), points=pts), task="cheap", temperature=0.0)
        except Exception as e:  # noqa: BLE001 — không phán được → giữ nguyên, lượt sau thử lại
            out.append({"page": stem, "error": f"LLM lỗi: {type(e).__name__}"})
            continue
        lines = [ln.strip() for ln in (ans or "").splitlines() if ln.strip()]
        bullets = [ln[2:].strip() for ln in lines if ln.startswith("- ") and ln[2:].strip()]
        if lines and lines[0].upper().startswith("KHÔNG") and not bullets:
            problems: list[str] = []
        elif bullets:
            when = info["updated"] or today
            problems = [f"- {b} · 🗓 {when}" for b in bullets[:3]]
        else:
            out.append({"page": stem, "error": "không đọc được câu trả lời"})
            continue
        kind = "vấn đề" if _has_recent_problem(problems, today) else "thông tin"
        out.append({"page": stem, "kind": kind, "problems": len(problems)})
        if apply:
            _rewrite_kind(wdir, stem, kind, problems)
            wiki.log_event(vault, "radar", "rekind",
                           f"[[{stem}]] → {kind} · {len(problems)} vấn đề")
    return out
