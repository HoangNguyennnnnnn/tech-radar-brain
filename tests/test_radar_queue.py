"""Radar: hàng đợi tổng hợp + nhãn ⚠️ có thật + gộp chủ đề chung nguồn + sức khoẻ (0 mạng).

Khoá các bất biến mà lỗi chọn tin cũ ('60 tin mới nhất theo ngày', ngày dự phòng = mtime) từng phá:
1 tin bị gom lại hàng chục đêm → chủ đề trùng; arXiv gần như không bao giờ được tổng hợp.
"""

from __future__ import annotations

import os
import time
from datetime import date, timedelta
from pathlib import Path

import pytest
from secondbrain import radar, wiki
from secondbrain.wiki.retrieval import _collapse_pairs, _pair_key

TODAY = date.today()


def _raw(vault: Path, slug: str, *, source: str, title: str = "", published: str = "",
         body: str = "Nội dung tin.") -> Path:
    inbox = vault / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    pub = f'published: "{published}"\n' if published else ""
    fp = inbox / f"{slug}.md"
    fp.write_text(
        "---\ntype: rss-capture\ntags: [type/rss-capture, radar]\n"
        f"source: {source}\n{pub}---\n\n# {title or slug}\n\n> Nguồn: {source}\n\n{body}\n",
        encoding="utf-8")
    return fp


def _slug(days_ago: int, name: str) -> str:
    return f"{(TODAY - timedelta(days=days_ago)).isoformat()}_radar_{name}"


def _summary(vault: Path, title: str, cites: list[str], *, kind: str = "thông tin",
             updated: str | None = None, extra: str = "") -> Path:
    wdir = vault / "_Wiki"
    wdir.mkdir(parents=True, exist_ok=True)
    badge = radar._KIND_BADGE[kind]
    lines = [
        "---", "type: note",
        f"tags: [type/radar, domain/tech, radar-kind/{kind.replace(' ', '-')}, radar-summary]",
        f"updated: {updated or TODAY.isoformat()}", "status: draft",
        f"source_count: {len(cites)}", "---", "", f"# {title}", "",
        f"> {badge} · {len(cites)} nguồn · 🗓 🆕 Mới {updated or TODAY.isoformat()}", "",
        *([extra, ""] if extra else []),
        "## Điểm chính", "", f"- Điểm về {title}.", "",
        f"## Nguồn ({len(cites)})", *[f"- [[{c}|{c}]] · [link](http://x/{c})" for c in cites],
    ]
    fp = wdir / f"Radar — {title}.md"
    fp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return fp


# ── 1. Gốc lỗi: ngày dự phòng KHÔNG được là mtime ──────────────────────────────────────────────
def test_undated_item_uses_capture_date_not_mtime(tmp_path: Path):
    old = _raw(tmp_path, _slug(20, "repo-undated"), source="https://github.com/a/b")
    _raw(tmp_path, _slug(1, "paper"), source="https://arxiv.org/abs/1",
         published=(TODAY - timedelta(days=1)).strftime("%a, %d %b %Y 00:00:00 -0500"))
    now = time.time()
    os.utime(old, (now, now))        # CI checkout mới: mtime = lúc chạy
    recs = radar._recent_radar_records(tmp_path, 0)
    assert recs[0]["file"].endswith("_radar_paper")   # tin GitHub cũ KHÔNG còn "mới nhất" mãi


# ── 2. Hàng đợi: không gom lại tin đã xử lý, không bỏ đói nguồn nào ──────────────────────────
def test_queue_skips_cited_and_logged(tmp_path: Path):
    a, b, c = (_slug(0, n) for n in ("a", "b", "c"))
    for s in (a, b, c):
        _raw(tmp_path, s, source=f"https://ex.com/{s}")
    _summary(tmp_path, "Chủ đề A", [a])
    radar.log_slugs(tmp_path, [b], "unassigned", TODAY.isoformat())
    recs, _ = radar.queue_records(tmp_path, max_age_days=14)
    # 1 lần: thử lại
    assert sorted(r["file"] for r in recs) == sorted([b, c])
    radar.log_slugs(tmp_path, [b], "unassigned", TODAY.isoformat())   # bỏ sót lần 2 → chốt
    recs, st = radar.queue_records(tmp_path, max_age_days=14)
    assert [r["file"] for r in recs] == [c]
    assert st["done"] == 2 and st["eligible"] == 1


def test_queue_window_newest_first_and_interleaves_sources(tmp_path: Path):
    for i in range(5):
        _raw(tmp_path, _slug(0, f"paper{i}"), source=f"https://arxiv.org/abs/{i}")
    _raw(tmp_path, _slug(0, "repo1"), source="https://github.com/x/1")
    _raw(tmp_path, _slug(0, "repo2"), source="https://github.com/x/2")
    _raw(tmp_path, _slug(1, "hn"), source="https://news.example/1")
    _raw(tmp_path, _slug(30, "oldpaper"), source="https://arxiv.org/abs/old")
    recs, st = radar.queue_records(tmp_path, limit=4, max_age_days=14)
    classes = [radar.source_class(r["source"]) for r in recs]
    assert classes[:3] == ["news", "github", "arxiv"]      # xen kẽ: arXiv không lấn, không bị đói
    assert st["expired"] == 1 and st["eligible"] == 8
    assert st["selected"] == 4 and st["pending_after"] == 4
    all_recs, _ = radar.queue_records(tmp_path, max_age_days=0)   # 0 = mọi tuổi (tổng hợp bù)
    assert len(all_recs) == 9


# ── 3. Pipeline: bỏ sót → ghi sổ; lỗi → giữ trong hàng đợi; không bao giờ gửi lại ─────────────
_ONLY_FIRST = """### Chip AI
BÀI: 1
LOẠI: thông tin
ĐIỂM CHÍNH:
- Chip mới.
CHI TIẾT: —
"""


def _two_items(vault: Path) -> tuple[str, str]:
    a, b = _slug(0, "chip"), _slug(0, "llm")
    _raw(vault, a, source="https://ex.com/chip", title="AI chip ships")
    _raw(vault, b, source="https://ex.com/llm", title="Open LLM released")
    return a, b


def test_unassigned_items_retried_once_then_settled(tmp_path: Path, monkeypatch):
    a, b = _two_items(tmp_path)
    import secondbrain.llm as llm
    calls: list[str] = []
    monkeypatch.setattr(llm, "complete", lambda p, *x, **k: (calls.append(p), _ONLY_FIRST)[1])
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["assigned"] == 1 and res["unassigned"] == 1
    logged, cited = radar.logged_slugs(tmp_path), radar.cited_slugs(tmp_path)
    assert len(logged) == 1 and set(logged.values()) == {"unassigned"}
    assert {a, b} == set(logged) | (cited & {a, b}) and not set(logged) & cited
    missed = next(iter(logged))
    res2 = radar.synthesize_notes(tmp_path, limit=10, link=False)   # đêm 2: tin sót được hỏi lại
    assert len(calls) == 2 and res2["assigned"] == 1 and missed in radar.cited_slugs(tmp_path)
    radar.log_slugs(tmp_path, [missed], "unassigned", TODAY.isoformat())  # giả sử sót tiếp…
    # sót 2 lần → chốt, không hỏi nữa
    res3 = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res3["mode"] == "idle" and len(calls) == 2


def test_llm_failure_keeps_items_in_queue(tmp_path: Path, monkeypatch):
    _two_items(tmp_path)
    import secondbrain.llm as llm

    def boom(*a, **k):
        raise RuntimeError("503")

    monkeypatch.setattr(llm, "complete", boom)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert "error" in res
    recs, _ = radar.queue_records(tmp_path)
    assert len(recs) == 2 and not radar.logged_slugs(tmp_path)   # không mất, không ghi sổ


def test_garbage_llm_output_keeps_items_in_queue(tmp_path: Path, monkeypatch):
    _two_items(tmp_path)
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "xin lỗi, tôi không hiểu")
    radar.synthesize_notes(tmp_path, limit=10, link=False)
    recs, _ = radar.queue_records(tmp_path)
    assert len(recs) == 2 and not radar.logged_slugs(tmp_path)


# ── 4. Nhãn ⚠️ phải có vấn đề thật ────────────────────────────────────────────────────────────
def test_parse_clusters_problem_contract():
    txt = """### Lỗ hổng plugin
BÀI: 1
LOẠI: vấn đề
VẤN ĐỀ:
- Plugin X bị khai thác, chưa có bản vá.
ĐIỂM CHÍNH:
- a
### Bộ công cụ red-team
BÀI: 2
LOẠI: vấn đề
VẤN ĐỀ: —
ĐIỂM CHÍNH:
- b
### Ra mắt model
BÀI: 3
LOẠI: thông tin
VẤN ĐỀ:
- nhầm chỗ
ĐIỂM CHÍNH:
- c
"""
    cs = {c["title"]: c for c in radar._parse_clusters(txt, 3)}
    assert cs["Lỗ hổng plugin"]["kind"] == "vấn đề"
    assert "chưa có bản vá" in cs["Lỗ hổng plugin"]["problem"]
    assert cs["Bộ công cụ red-team"]["kind"] == "thông tin"     # ⚠️ suông → hạ nhãn
    assert cs["Ra mắt model"]["problem"] == ""                   # VẤN ĐỀ sai chỗ → bỏ


def test_parse_clusters_accepts_nfd_labels():
    import unicodedata
    txt = unicodedata.normalize(
        "NFD", "### T\nBÀI: 1\nLOẠI: vấn đề\nVẤN ĐỀ:\n- Sự cố Y.\nĐIỂM CHÍNH:\n- z\n")
    c = radar._parse_clusters(txt, 1)[0]
    assert c["kind"] == "vấn đề" and "Sự cố Y" in c["problem"]


def test_summary_problem_section_unions_and_expires(tmp_path: Path):
    wdir = tmp_path / "_Wiki"
    wdir.mkdir()
    src = [{"file": _slug(0, "s1"), "title": "s1", "source": "http://x", "published": ""}]
    c = {"title": "Sự cố X", "kind": "vấn đề", "points": "- p", "problem": "- Lỗi X chưa vá."}
    radar._upsert_summary_note(wdir, "Radar — Sự cố X", None, c, src, "2026-01-01")
    txt = (wdir / "Radar — Sự cố X.md").read_text(encoding="utf-8")
    assert "## Vấn đề" in txt and "· 🗓 2026-01-01" in txt and "⚠️ Vấn đề" in txt
    assert c["kind"] == "vấn đề"                               # nhãn cuối ghi lại cho bản chi tiết
    # 70 ngày sau, tin mới không nêu vấn đề → hết ⚠️ nhưng dòng cũ vẫn giữ (0 mất mát)
    c2 = {"title": "Sự cố X", "kind": "thông tin", "points": "- p2", "problem": ""}
    radar._upsert_summary_note(wdir, "Radar — Sự cố X", None, c2, src, "2026-03-12")
    txt = (wdir / "Radar — Sự cố X.md").read_text(encoding="utf-8")
    assert "Lỗi X chưa vá" in txt and "📄 Thông tin" in txt and "radar-kind/thông-tin" in txt


def test_merge_topics_keeps_problem_section(tmp_path: Path):
    a, b, c = (_slug(0, n) for n in ("a", "b", "c"))
    prob = f"## Vấn đề\n\n- Rò rỉ dữ liệu ở Z. · 🗓 {TODAY.isoformat()}"
    _summary(tmp_path, "Giữ", [a, b])
    _summary(tmp_path, "Bỏ", [c], kind="vấn đề", extra=prob)
    radar.merge_topics(tmp_path, "Giữ", "Bỏ", apply=True)
    txt = (tmp_path / "_Wiki" / "Radar — Giữ.md").read_text(encoding="utf-8")
    assert "Rò rỉ dữ liệu ở Z" in txt and "radar-kind/vấn-đề" in txt


def test_rekind_legacy_relabels_or_adds_section_idempotent(tmp_path: Path, monkeypatch):
    _summary(tmp_path, "Danh sách công cụ", [_slug(0, "t")], kind="vấn đề")
    _summary(tmp_path, "Sự cố thật", [_slug(0, "u")], kind="vấn đề")
    _summary(tmp_path, "Trả lời rác", [_slug(0, "v")], kind="vấn đề")
    import secondbrain.llm as llm
    calls: list[str] = []

    def fake(prompt, *a, **k):
        calls.append(prompt)
        if "Danh sách công cụ" in prompt:
            return "KHÔNG"
        if "Sự cố thật" in prompt:
            return "- Dịch vụ Q sập 3 ngày, chưa rõ nguyên nhân."
        return "ừm"

    monkeypatch.setattr(llm, "complete", fake)
    rows = radar.rekind_legacy(tmp_path, limit=10, apply=True)
    by = {r["page"]: r for r in rows}
    assert by["Radar — Danh sách công cụ"]["kind"] == "thông tin"
    assert by["Radar — Sự cố thật"]["kind"] == "vấn đề"
    assert "error" in by["Radar — Trả lời rác"]                  # rác → bỏ qua, lượt sau thử lại
    wdir = tmp_path / "_Wiki"
    tool = (wdir / "Radar — Danh sách công cụ.md").read_text(encoding="utf-8")
    assert "📄 Thông tin" in tool and "radar-kind/thông-tin" in tool and "## Vấn đề" not in tool
    real = (wdir / "Radar — Sự cố thật.md").read_text(encoding="utf-8")
    assert real.index("## Vấn đề") < real.index("## Điểm chính") and "⚠️ Vấn đề" in real
    n = len(calls)
    radar.rekind_legacy(tmp_path, limit=10, apply=True)
    assert len(calls) == n + 1                                    # chỉ hỏi lại trang trả rác


# ── 5. Gộp chủ đề chung nguồn ──────────────────────────────────────────────────────────────────
def test_source_dupes_auto_merge_without_llm(tmp_path: Path, monkeypatch):
    s = [_slug(0, f"s{i}") for i in range(8)]
    for x in s:
        _raw(tmp_path, x, source=f"https://ex.com/{x}")
    _summary(tmp_path, "Hạ tầng AI", s[:4])
    _summary(tmp_path, "Tối ưu hạ tầng AI", s[:4])                # cùng 4 nguồn, tên khác (gom lặp)
    _summary(tmp_path, "Chủ đề khác", [s[0], s[5], s[6], s[7]])   # chung 1/7 → không ứng viên
    import secondbrain.llm as llm

    def no_llm(*a, **k):
        raise AssertionError("tầng auto KHÔNG được gọi LLM")

    monkeypatch.setattr(llm, "complete", no_llm)
    rows = radar.dedupe_by_sources(tmp_path, apply=True, limit=5)
    assert len(rows) == 1 and rows[0]["tier"] == "auto" and rows[0].get("merged")
    names = {p.stem for p in (tmp_path / "_Wiki").glob("Radar — *.md")}
    assert len(names) == 2                                        # 1 trang trùng đã gộp
    assert wiki.lint(tmp_path).broken_links == []                 # 0 link gãy sau gộp
    assert set(s[:4]) <= radar.cited_slugs(tmp_path)              # nguồn vẫn tính 'đã xử lý'


def test_source_dupes_judge_tier_respects_budget(tmp_path: Path, monkeypatch):
    s = [_slug(0, f"s{i}") for i in range(12)]
    _summary(tmp_path, "A", s[0:4])
    _summary(tmp_path, "B", s[0:3] + [s[4]])        # chung 3/5 = 0.6 → vùng giữa
    _summary(tmp_path, "C", s[6:10])
    _summary(tmp_path, "D", s[6:9] + [s[10]])       # chung 3/5 = 0.6 → vùng giữa
    import secondbrain.llm as llm
    calls: list[str] = []
    monkeypatch.setattr(llm, "complete",
                        lambda p, *a, **k: (calls.append(p), "KHÁC — khác phạm vi")[1])
    rows = radar.dedupe_by_sources(tmp_path, apply=True, limit=1)
    assert len(calls) == 1
    assert sorted(r["tier"] for r in rows) == ["deferred", "judge"]
    assert len(list((tmp_path / "_Wiki").glob("Radar — *.md"))) == 4   # KHÁC → không gộp
    radar.dedupe_by_sources(tmp_path, apply=True, limit=1)              # đêm 2: cặp còn lại
    assert len(calls) == 2
    rows3 = radar.dedupe_by_sources(tmp_path, apply=True, limit=1)      # đêm 3: hội tụ
    assert len(calls) == 2 and rows3 == []             # cặp đã phán KHÁC: không hỏi lại
    assert radar.radar_health(tmp_path)["dup_pairs"] == 0


# ── 6. Sức khoẻ: đo đúng các bất biến ────────────────────────────────────────────────────────
def test_radar_health_measures_invariants(tmp_path: Path, monkeypatch):
    import secondbrain.embeddings as emb
    monkeypatch.setattr(
        emb, "embed", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("offline"))
    )
    p1, p2, g1 = _slug(0, "p1"), _slug(0, "p2"), _slug(0, "g1")
    _raw(tmp_path, p1, source="https://arxiv.org/abs/1")
    _raw(tmp_path, p2, source="https://arxiv.org/abs/2")
    _raw(tmp_path, g1, source="https://github.com/a/b")
    _summary(tmp_path, "X", [g1, p1])
    _summary(tmp_path, "Y", [g1, p1])                             # trùng nguồn (gom lặp cũ)
    _summary(tmp_path, "Z", [g1], kind="vấn đề")                  # ⚠️ suông
    h = radar.radar_health(tmp_path)
    assert h["per_source"]["arxiv"] == {"total": 2, "synthesized": 1, "pending": 1}
    assert h["recited"] == 1 and h["dup_pairs"] == 1
    assert h["bad_kind"] == ["Radar — Z"]
    assert [ok for _, ok, _ in h["checks"]] == [False, False, False, False, True]
    assert "chưa đo trùng nghĩa" in h["checks"][4][2]
    md = radar.render_health(h)
    assert "| arXiv | 2 | 1 | 0 | 1 | 50% |" in md


# ── 7. Tìm kiếm: cặp tóm tắt/chi tiết chỉ chiếm 1 chỗ ──────────────────────────────────────────
def test_collapse_pairs_keeps_best_of_each_topic():
    stems = ["Radar — A (chi tiết)", "Radar — A", "Radar — B", "Radar — B (chi tiết)"]
    keys = [_pair_key(s) for s in stems]
    assert _collapse_pairs([0, 1, 2, 3], keys) == [0, 2]
    assert _collapse_pairs([1, 0, 3, 2], keys) == [1, 3]


@pytest.mark.parametrize("adaptive", [False, True])
def test_search_returns_one_page_per_summary_detail_pair(tmp_path: Path, adaptive: bool):
    wdir = tmp_path / "_Wiki"
    wdir.mkdir()
    body = "quantum lattice cryptography attack module lattice"
    for stem in ("Radar — Lattice", "Radar — Lattice (chi tiết)"):
        (wdir / f"{stem}.md").write_text(
            f"---\ntype: note\nstatus: draft\nupdated: {TODAY.isoformat()}\n---\n\n# {stem}\n\n"
            f"{body} {body}\n", encoding="utf-8")
    (wdir / "Radar — Mật mã khác.md").write_text(
        f"---\ntype: note\nstatus: draft\nupdated: {TODAY.isoformat()}\n---\n\n# Mật mã khác\n\n"
        "lattice cryptography standards overview\n", encoding="utf-8")
    hits = wiki.search(tmp_path, "lattice cryptography", k=3, use_vector=False, adaptive=adaptive)
    keys = [_pair_key(Path(h.path).stem) for h in hits]
    assert len(keys) == len(set(keys))                            # không còn cả 2 lớp 1 chủ đề
    if not adaptive:                       # top-k cố định: chỗ trống được nhường cho chủ đề KHÁC
        assert "Radar — Mật mã khác" in {Path(h.path).stem for h in hits}


# ── 8. Chống chủ đề trùng/tên rác (đêm 2026-12-04: 51 chủ đề mới · 0 cập nhật · 6 tên đánh số) ──
@pytest.mark.parametrize("raw,clean", [
    ("1. Hệ thống AI cho Robot", "Hệ thống AI cho Robot"),
    ("**2) Tối ưu hoá suy luận**", "Tối ưu hoá suy luận"),
    ("Chủ đề 3: Y tế số", "Y tế số"),
    ("<IV. Bảo mật>", "Bảo mật"),
    ("3D Gaussian Splatting", "3D Gaussian Splatting"),      # không phải số thứ tự
    ("5G và Open RAN", "5G và Open RAN"),
    ("1.5B model nhỏ", "1.5B model nhỏ"),
    ("2026: năm của agent", "2026: năm của agent"),
])
def test_cluster_title_numbering_stripped(raw: str, clean: str):
    from secondbrain.radar.notes import _clean_title, _parse_clusters

    assert _clean_title(raw) == clean
    out = _parse_clusters(f"### {raw}\nBÀI: 1\nLOẠI: thông tin\nĐIỂM CHÍNH:\n- x\n", 1)
    assert out[0]["title"] == clean


def _fake_embed(table: dict[str, list[float]]):
    def embed(texts, *a, **k):
        return [next((v for key, v in table.items() if key in t), [0.0, 0.0, 1.0]) for t in texts]
    return embed


def test_gray_zone_match_asks_judge(monkeypatch):
    import math

    import secondbrain.embeddings as emb
    from secondbrain.radar.topics import _match_existing_topic

    c80 = [0.8, math.sqrt(1 - 0.64), 0.0]                 # cosine 0.80 với [1,0,0]: vùng xám
    monkeypatch.setattr(emb, "embed", _fake_embed({"Phục vụ LLM": c80}))
    index = [("Tăng tốc phục vụ LLM", [1.0, 0.0, 0.0])]
    asked: list[tuple] = []
    yes = lambda t, p, cand: (asked.append((t, cand)), True)[1]   # noqa: E731
    no = lambda t, p, cand: False                                 # noqa: E731
    got = _match_existing_topic("Phục vụ LLM", "", list(index), judge=yes)
    assert got == "Tăng tốc phục vụ LLM"
    assert asked == [("Phục vụ LLM", "Tăng tốc phục vụ LLM")]
    assert _match_existing_topic("Phục vụ LLM", "", list(index), judge=no) is None
    assert _match_existing_topic("Phục vụ LLM", "", list(index)) is None        # không judge → mới
    far = [0.5, math.sqrt(0.75), 0.0]                     # 0.50 < vùng xám → không hỏi
    monkeypatch.setattr(emb, "embed", _fake_embed({"Phục vụ LLM": far}))
    asked.clear()
    assert _match_existing_topic("Phục vụ LLM", "", list(index), judge=yes) is None and not asked


def test_pipeline_gray_zone_updates_existing_topic(tmp_path: Path, monkeypatch):
    import math

    import secondbrain.embeddings as emb
    import secondbrain.llm as llm

    a, _ = _two_items(tmp_path)
    _summary(tmp_path, "Chip AI và phần cứng suy luận", [_slug(3, "old")])
    c80 = [0.8, math.sqrt(1 - 0.64), 0.0]
    monkeypatch.setattr(emb, "embed", _fake_embed({"Chip AI và phần cứng": [1.0, 0.0, 0.0],
                                                   "Chip mới": c80}))
    two = _ONLY_FIRST.replace("### Chip AI", "### Chip mới") + (
        "### LLM mở\nBÀI: 2\nLOẠI: thông tin\nĐIỂM CHÍNH:\n- LLM.\nCHI TIẾT: —\n")
    prompts: list[str] = []

    def fake(p, *x, **k):
        prompts.append(p)
        return "CÙNG — cùng phạm vi" if p.startswith("Một cụm tin") else two
    monkeypatch.setattr(llm, "complete", fake)
    res = radar.synthesize_notes(tmp_path, limit=10, link=False)
    assert res["updated"] == 1 and any(p.startswith("Một cụm tin") for p in prompts)
    page = (tmp_path / "_Wiki" / "Radar — Chip AI và phần cứng suy luận.md").read_text("utf-8")
    assert "source_count: 2" in page and a[:10] in page          # tin mới gắn vào trang cũ
    assert not (tmp_path / "_Wiki" / "Radar — Chip mới.md").exists()


def test_health_flags_numbered_and_new_semantic_dup(tmp_path: Path, monkeypatch):
    import secondbrain.embeddings as emb

    g1, g2, g3 = _slug(0, "g1"), _slug(0, "g2"), _slug(0, "g3")
    for s in (g1, g2, g3):
        _raw(tmp_path, s, source=f"https://github.com/{s}")
    old = (TODAY - timedelta(days=40)).isoformat()
    _summary(tmp_path, "Tăng tốc phục vụ LLM", [g1], updated=old)
    _summary(tmp_path, "Tối ưu phục vụ LLM", [g2])                      # mới, trùng nghĩa
    _summary(tmp_path, "1. Hệ thống AI cho Robot", [g3])                # tên đánh số
    monkeypatch.setattr(emb, "embed", _fake_embed({
        "Tăng tốc phục vụ": [1.0, 0.0, 0.0], "Tối ưu phục vụ": [0.99, 0.141, 0.0],
        "Hệ thống AI": [0.0, 0.0, 1.0]}))
    h = radar.radar_health(tmp_path)
    assert h["numbered_titles"] == ["Radar — 1. Hệ thống AI cho Robot"]
    assert [(a, b) for a, b, _ in h["new_topic_dups"]] == [
        ("Radar — Tăng tốc phục vụ LLM", "Radar — Tối ưu phục vụ LLM")]
    assert h["checks"][4][1] is False
    assert "Tên chủ đề có số thứ tự: 1 · cặp chủ đề mới trùng nghĩa: 1" in radar.render_health(h)


def test_semantic_order_groups_similar_items(monkeypatch):
    import secondbrain.embeddings as emb
    from secondbrain.radar.pipeline import _semantic_order

    titles = ("zeta robot", "alpha llm", "beta robot", "gamma llm")
    recs = [{"title": t, "summary": ""} for t in titles]
    vecs = {"robot": [1.0, 0.0, 0.0], "llm": [0.0, 1.0, 0.0]}
    monkeypatch.setattr(emb, "embed", _fake_embed(vecs))
    seq = [r["title"].split()[1] for r in _semantic_order(recs, group_size=2)]
    assert seq in (["robot", "robot", "llm", "llm"], ["llm", "llm", "robot", "robot"])
    monkeypatch.setattr(emb, "embed", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("x")))
    assert _semantic_order(recs) == recs                          # offline → giữ nguyên


def test_semantic_order_kmeans_keeps_topics_contiguous(monkeypatch):
    """24 tin xen kẽ A–Z giữa 3 mảng → sau k-means mỗi mảng là MỘT đoạn liền (không cắt lát)."""
    import secondbrain.embeddings as emb
    from secondbrain.radar.pipeline import _semantic_order

    topics = {"robot": [1.0, 0.0, 0.0], "llm": [0.0, 1.0, 0.0], "crypto": [0.0, 0.0, 1.0]}
    names = list(topics)
    recs = [{"title": f"{i:02d} {names[i % 3]}", "summary": ""} for i in range(24)]
    monkeypatch.setattr(emb, "embed", _fake_embed(topics))
    seq = [r["title"].split()[1] for r in _semantic_order(recs)]
    runs = [t for i, t in enumerate(seq) if i == 0 or seq[i - 1] != t]
    assert sorted(runs) == sorted(names)              # mỗi mảng xuất hiện đúng 1 đoạn liền
    assert len(seq) == 24
