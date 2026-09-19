"""Thuật ngữ nổi bật trong tiêu đề tin (0 LLM) + bảng tin nổi cộm có decay theo tuổi."""

from __future__ import annotations

import re
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from .feeds import _parse_pub, _recent_radar_records
from .notes import _DETAIL_SUFFIX, _age_days, _kind_from_post, _topic_notes

# Học từ "comment word cloud" của MediaCrawler — phân tích ĐỊNH LƯỢNG 0-LLM: đếm tần suất từ khoá/
# cụm 2-từ trong tiêu đề tin gần đây → thấy nhanh thuật ngữ/sản phẩm đang nổi, bổ trợ note LLM.
_TERM_STOP = set(
    "the a an of to in and or is are was were be been for on at by with as that this it its from "
    "which who what when where how why new using use used via can could will would your you we our "
    "they them his her into out up down over under more most some any all not no but if then than "
    "also about after before report study show shows say says first best top make made get one two "
    "high low big small amid toward across against between within without per under above".split()
)


_TERM_RE = re.compile(r"[A-Za-z][A-Za-z0-9.+#-]{1,}")


def _term_tokens(text: str) -> list[str]:
    return [w for w in _TERM_RE.findall(text) if w.lower() not in _TERM_STOP and len(w) > 1]


def term_trends(
    vault: str | Path, *, days: int = 14, top: int = 25, limit: int = 0, min_count: int = 2,
) -> list[tuple[str, int]]:
    """Tần suất từ khoá + cụm 2-từ trong TIÊU ĐỀ tin radar ≤ ``days`` ngày → [(thuật ngữ, số lần)].

    'Word cloud' bản chữ, 0 LLM — học từ MediaCrawler: thấy ĐỊNH LƯỢNG thuật ngữ/sản phẩm đang nổi,
    bổ trợ cho tổng hợp ĐỊNH TÍNH của LLM. Bỏ stopword + thuật ngữ hiếm (< ``min_count``). Giữ dạng
    chữ hay gặp nhất (LLM/GPT/NVIDIA không bị lowercase mất nghĩa).
    """
    from collections import Counter

    cutoff = datetime.now(UTC) - timedelta(days=days) if days and days > 0 else None
    freq: Counter = Counter()
    surface: dict[str, Counter] = {}
    for r in _recent_radar_records(vault, limit):
        dt = _parse_pub(r.get("published", ""))
        if cutoff and dt and dt < cutoff:
            continue
        toks = _term_tokens(r["title"])
        grams = list(toks) + [f"{a} {b}" for a, b in zip(toks, toks[1:], strict=False)]
        for g in grams:
            key = g.lower()
            freq[key] += 1
            surface.setdefault(key, Counter())[g] += 1
    ranked = [
        (surface[k].most_common(1)[0][0], c) for k, c in freq.most_common() if c >= min_count
    ]
    return ranked[:top]


def _build_trending_topics(
    vault: str | Path, today: str, *, decay_days: int = 21, half_life: float = 10.0,
) -> None:
    """Bảng nổi cộm: quét MỌI topic note, tính độ nóng GIẢM DẦN theo tuổi (decay).

    Điểm = source_count · 0.5^(tuổi/half_life). Chủ đề quá ``decay_days`` không có tin mới rơi
    khỏi bảng (bị 'quên'); archived bỏ qua. Ghi đè mỗi lần = ảnh chụp HIỆN TẠI.
    """
    from .. import wiki

    today_dt = date.fromisoformat(today)
    rows = []   # (stem, kind, source_count, age, score)
    for f, post in _topic_notes(vault):
        if str(post.get("status")) == "archived" or f.stem.endswith(_DETAIL_SUFFIX):
            continue                         # bỏ archived + note chi tiết (chỉ xếp note tóm tắt)
        age = _age_days(post, today_dt)
        if age > decay_days:                 # nguội → quên khỏi bảng
            continue
        sc = int(post.get("source_count", 1) or 1)
        rows.append((f.stem, _kind_from_post(post), sc, age, sc * 0.5 ** (age / half_life)))
    rows.sort(key=lambda r: r[4], reverse=True)
    lines = [
        "---", "type: moc", "tags: [type/radar-trending]", f"updated: {today}", "---", "",
        f"# Bảng tin nổi cộm ({today})", "",
        "> Nhiều nguồn + mới = nóng. Lâu không có tin mới sẽ mờ dần rồi rơi khỏi bảng (decay).", "",
        "## 🔥 Chủ đề đang nóng", "",
    ]
    lines += [
        f"- [[{s}]] — {sc} nguồn · {'mới hôm nay' if age == 0 else f'{age} ngày trước'} · *{k}*"
        for s, k, sc, age, _ in rows
    ] or ["_(chưa đủ dữ liệu)_"]
    pains = [(s, k) for s, k, _, _, _ in rows if k in {"vấn đề", "xu hướng"}]
    lines += ["", "## ⚠️ Vấn đề & xu hướng đáng chú ý", ""]
    lines += [f"- [[{s}]] — *{k}*" for s, k in sorted(pains)] or ["_(không có)_"]
    terms = term_trends(vault, days=decay_days, top=25)   # word-cloud bản chữ (định lượng, 0 LLM)
    if terms:
        lines += ["", f"## 🔤 Từ khoá nổi bật ({decay_days} ngày · định lượng, 0 LLM)", ""]
        lines += [f"- **{t}** · {c}×" for t, c in terms]
    (wiki.wiki_dir(vault) / "Bảng tin nổi cộm.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
