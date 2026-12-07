"""`synthesize_notes`: gom tin mới thành chủ đề (LLM) → ghi 2 lớp → relink → decay."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from .feeds import logger
from .links import _relink_inline_sources, backfill_aliases, relink_pages
from .notes import (
    _DETAIL_SUFFIX,
    _LINK_GATE,
    _NOTES_PROMPT,
    _archive_cold_topics,
    _parse_clusters,
    _render_raw_note,
    _upsert_summary_note,
    _write_detail_note,
)
from .queue import log_slugs, queue_records
from .topics import _existing_summary_index, _match_existing_topic, judge_cluster_fits
from .trends import _build_trending_topics


def _kmeans_groups(vecs, k: int, *, iters: int = 25, seed: int = 0) -> list[list[int]]:
    """Spherical k-means (cosine) bằng numpy — nhóm chỉ số theo cụm, cụm rỗng bị bỏ.

    Quy mô radar (≤ vài trăm tin/đêm) thì Lloyd thường hội tụ < 25 vòng trong vài ms; e-means
    (Faiss ≥ 1.16) chỉ có lợi ở hàng triệu vector nên không kéo thêm dependency."""
    import numpy as np

    x = np.asarray(vecs, dtype=np.float32)
    x /= np.linalg.norm(x, axis=1, keepdims=True) + 1e-9
    n = len(x)
    k = max(1, min(k, n))
    rng = np.random.default_rng(seed)
    # k-means++ trên khoảng cách cosine → tâm ban đầu trải đều các mảng.
    cent = [x[rng.integers(n)]]
    for _ in range(1, k):
        d = 1.0 - np.max(x @ np.stack(cent).T, axis=1)
        d = np.clip(d, 0, None)
        p = d / d.sum() if d.sum() > 0 else None
        cent.append(x[rng.choice(n, p=p)])
    c = np.stack(cent)
    lab = np.zeros(n, dtype=int)
    for _ in range(iters):
        new = np.argmax(x @ c.T, axis=1)
        if _ and np.array_equal(new, lab):
            break
        lab = new
        for j in range(k):
            m = x[lab == j]
            if len(m):
                v = m.sum(axis=0)
                c[j] = v / (np.linalg.norm(v) + 1e-9)
    return [list(np.flatnonzero(lab == j)) for j in range(k) if (lab == j).any()]


def _semantic_order(recs: list[dict], *, group_size: int = 8) -> list[dict]:
    """Xếp tin theo CỤM NGHĨA (k-means trên embedding) trước khi chia lô.

    Hàng đợi xếp tin cùng ngày theo TÊN FILE → mỗi lô là một lát A–Z; model dự phòng yếu gom luôn
    các tin KỀ NHAU thành chủ đề kiểu '1. Hệ thống AI…' (đêm 2026-12-04: tin W/T/S chung một trang).
    k-means (~``group_size`` tin/cụm) đặt tin cùng mảng liền nhau; các cụm nối theo láng giềng gần
    nhất giữa tâm cụm nên ranh giới lô (60 tin) ít cắt ngang một mảng. Không có model/numpy → giữ
    nguyên (thứ tự cũ), không chặn pipeline.
    """
    if len(recs) < 3:
        return recs
    try:
        from .. import embeddings

        vecs = embeddings.embed([f"{r['title']}\n{(r.get('summary') or '')[:300]}" for r in recs])
        groups = _kmeans_groups(vecs, -(-len(recs) // max(group_size, 1)))
    except Exception:  # noqa: BLE001 — offline / không model / không numpy
        return recs
    import numpy as np

    x = np.asarray(vecs, dtype=np.float32)
    x /= np.linalg.norm(x, axis=1, keepdims=True) + 1e-9
    cents = [x[g].mean(axis=0) for g in groups]
    order_g, rest = [0], list(range(1, len(groups)))
    while rest:                                   # nối cụm theo tâm gần nhất
        last = cents[order_g[-1]]
        nxt = max(rest, key=lambda j: float(last @ cents[j]))
        order_g.append(nxt)
        rest.remove(nxt)
    return [recs[i] for j in order_g for i in groups[j]]


def synthesize_notes(
    vault: str | Path, *, limit: int = 120, analyze: bool = True, link: bool = True,
    decay_days: int = 21, archive_days: int = 60, batch_size: int = 60, max_age_days: int = 14,
    max_judge: int = 40,
) -> dict:
    """Lấy tin CHƯA tổng hợp từ hàng đợi → AI GOM thành topic note (CHỈ thông tin, không ý tưởng).

    HAI LỚP mỗi chủ đề: note TÓM TẮT 'Radar — X' (chắt lọc Điểm chính) link sang note CHI TIẾT
    'Radar — X (chi tiết)' (bản tổng hợp đầy đủ). Cả hai do AI quản lý trong _Wiki.
    Hàng đợi (`radar.queue.queue_records`): tin đã có trang trích / đã ghi sổ KHÔNG bao giờ gom lại;
    tin chưa xử lý trong ``max_age_days`` ngày, mới trước, xen kẽ nguồn; tối đa ``limit`` tin/lượt
    (≤0 = hết). Phân tích theo LÔ ``batch_size`` tin/lần gọi. Tin LLM bỏ sót (không thuộc chủ đề
    nào) → ghi sổ 'unassigned' (không hỏi lại mãi). Lô lỗi → tin giữ nguyên trong hàng đợi.
    ``decay_days`` chủ đề nguội rơi khỏi 'Bảng tin nổi cộm'; ``archive_days`` quá lâu → archived.
    """
    from .. import capture, wiki

    recs, qstats = queue_records(vault, limit=limit, max_age_days=max_age_days)
    today = date.today().isoformat()
    wdir = wiki.wiki_dir(vault)
    wdir.mkdir(parents=True, exist_ok=True)
    if not recs:
        # Không còn tin mới chưa xử lý: KHÔNG gọi LLM, chỉ cho decay/bảng nổi cộm chạy tiếp (0 LLM).
        archived = _archive_cold_topics(vault, today, archive_days=archive_days)
        _build_trending_topics(vault, today, decay_days=decay_days)
        wiki.log_event(vault, "radar", "0 note", f"→ hàng đợi trống · {archived} archived")
        return {"notes": 0, "mode": "idle", "updated": 0, "archived": archived, "linked": 0,
                "wikilinks": 0, "titles": [], "queue": qstats, "assigned": 0, "unassigned": 0}
    created: list[str] = []
    updated = archived = 0
    assigned_total = unassigned_total = 0
    mode = "raw"
    if analyze:
        from .. import llm
        seen: set[str] = set()
        existing_index = _existing_summary_index(wdir)   # chủ đề đã có → khớp về, không tạo trùng
        recs = _semantic_order(recs)                    # lô theo mảng, không theo A–Z
        judge_budget = [max_judge]                      # trần lượt LLM phán vùng xám / đêm

        def _judge(title: str, points: str, cand: str) -> bool:
            if judge_budget[0] <= 0:
                return False
            judge_budget[0] -= 1
            return judge_cluster_fits(vault, title, points, cand)
        for start in range(0, len(recs), max(batch_size, 1)):   # chia lô → tránh call quá lớn
            batch = recs[start:start + max(batch_size, 1)]
            # ~1500 ký tự/tin: đủ để AI gom + phân tích; ≤60 tin gọn trong 1 lần gọi nên chủ đề
            # KHÔNG bị tách trùng giữa các lô (full nội dung vẫn nằm ở 00_Inbox).
            digest = "\n".join(
                f"{i + 1}. {r['title']} — {r['summary'][:1500]}" for i, r in enumerate(batch)
            )
            try:
                clusters = _parse_clusters(
                    llm.complete(_NOTES_PROMPT.format(digest=digest), task="cheap"), len(batch)
                )
            except Exception as e:  # noqa: BLE001 — lô lỗi không chặn lô khác
                logger.warning(f"radar notes: lô {start // max(batch_size, 1)} lỗi ({e})")
                continue
            if not clusters:      # LLM trả rác → coi như lô lỗi: tin GIỮ trong hàng đợi, thử lại
                logger.warning(f"radar notes: lô {start // max(batch_size, 1)} không ra chủ đề nào")
                continue
            in_topic = {a for c in clusters for a in c["articles"]}
            left = [batch[i]["file"] for i in range(len(batch)) if i + 1 not in in_topic]
            assigned_total += len(batch) - len(left)
            # Tin LLM bỏ sót → ghi sổ; được đưa lại hàng đợi tới `_UNASSIGNED_MAX_TRIES` lần rồi mới
            # tính 'LLM bỏ qua' (vẫn thấy trong `radar health`).
            unassigned_total += log_slugs(vault, left, "unassigned", today)
            for c in clusters:
                canon = _match_existing_topic(c["title"], c.get("points"), existing_index,
                                              register=True, judge=_judge)
                if canon:                        # tái xuất → gắn về note cũ (không tạo trùng)
                    c = {**c, "title": canon}
                # Chuẩn hoá link LLM tự bịa ([[Tin N]]/[[arXiv:ID]]) → [[raw-slug]] NGAY khi sinh
                c = {**c,
                     "points": _relink_inline_sources(c.get("points"), batch=batch),
                     "detail": _relink_inline_sources(c.get("detail"), batch=batch),
                     "problem": _relink_inline_sources(c.get("problem"), batch=batch)}
                # canonical_title: ngăn case-collision (LLM tạo 'Radar — X' rồi 'Radar — x')
                stem = wiki.canonical_title(vault, wiki.safe_title(f"Radar — {c['title']}"))
                srcs = [batch[i - 1] for i in c["articles"]]
                detail_stem = (
                    wiki.canonical_title(
                        vault, wiki.safe_title(f"Radar — {c['title']}{_DETAIL_SUFFIX}"))
                    if c.get("detail") else None
                )
                if _upsert_summary_note(wdir, stem, detail_stem, c, srcs, today) == "update":
                    updated += 1
                if detail_stem:             # bản chi tiết đi kèm (note tóm tắt link sang)
                    _write_detail_note(wdir, detail_stem, stem, c, srcs, today)
                if stem not in seen:        # chủ đề trùng giữa các lô → đã gộp, không đếm lại
                    seen.add(stem)
                    created.append(stem)
        mode = "llm" if created else "raw"
    if mode == "llm":                         # có phân tích → decay + bảng nổi cộm
        archived = _archive_cold_topics(vault, today, archive_days=archive_days)
        _build_trending_topics(vault, today, decay_days=decay_days)
        relink_pages(vault, apply=True)       # dọn link bịa còn sót ở trang KHÔNG regenerate lô này
    elif not analyze:                         # --no-analyze: chủ ý lấy note thô 1 tin/file
        for r in recs:
            stem = wiki.safe_title(f"Radar — {capture._slugify(r['title'], 50)}")
            (wdir / f"{stem}.md").write_text(_render_raw_note(r, today), "utf-8")
            created.append(stem)
        log_slugs(vault, [r["file"] for r in recs], "raw", today)   # không đưa lại vào hàng đợi
    else:                                     # analyze=True nhưng LLM lỗi toàn bộ lô (vd 503)
        logger.warning("radar notes: mọi lô LLM lỗi → GIỮ topic note cũ, không tạo note thô")
        wiki.log_event(vault, "radar", "0 note", "→ LLM tạm lỗi, giữ note cũ")
        return {
            "error": "LLM tạm lỗi (vd 503 quá tải) — giữ note cũ, tin vẫn chờ trong hàng đợi",
            "mode": "raw", "notes": 0, "updated": 0, "archived": 0, "linked": 0, "titles": [],
            "queue": qstats,
        }
    wiki.rebuild_index(vault)
    wiki.log_event(
        vault, "radar", f"{len(created)} note",
        f"→ mode={mode} · {updated} cập nhật · {archived} archived · hàng đợi: "
        f"{len(recs)} tin ({assigned_total} vào chủ đề, {unassigned_total} bỏ sót) · "
        f"còn chờ {qstats.get('pending_after', 0)}",
    )
    linked = 0
    if link and mode == "llm":                # nối topic note tương tự (cosine); offline → bỏ
        for t in created:
            try:
                linked += len(wiki.evolve_neighbors(vault, t))
            except Exception:  # noqa: BLE001 — không có model/offline → không nối, không sập
                break
    wikilinks = 0
    if link and mode == "llm":                # từ khoá → [[link]] kiểu Wikipedia (0 LLM)
        try:
            from .. import wikilink

            backfill_aliases(vault)           # trang cũ chưa có alias → suy từ tiêu đề
            wikilinks = wikilink.run(
                vault, apply=True, review=False, gate=_LINK_GATE,
            )["links"]
        except Exception as e:  # noqa: BLE001 — thiếu dep/model → bỏ qua, không chặn notes
            logger.warning(f"radar autolink bỏ qua ({e})")
    return {
        "notes": len(created), "mode": mode, "updated": updated, "archived": archived,
        "linked": linked, "wikilinks": wikilinks, "titles": created,
        "queue": qstats, "assigned": assigned_total, "unassigned": unassigned_total,
    }
