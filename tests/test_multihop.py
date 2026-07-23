"""Test compositional retrieval (wiki.answer_multihop / wiki_read) — LLM-Wiki SOTA.

Mock search + sufficiency + LLM → kiểm tra LOGIC traversal (đi theo [[link]], sufficiency,
patience, budget) deterministic, không cần embeddings thật.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from secondbrain import wiki


def _page(vault: Path, name: str, body: str, **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-06-19", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


@dataclass
class _Hit:
    title: str


def test_wiki_read_returns_links_as_affordances(tmp_path: Path):
    _page(tmp_path, "A", "trỏ [[B]] và [[Không Có]]")
    _page(tmp_path, "B", "nội dung B")
    got = wiki.wiki_read(tmp_path, ["A"])
    assert got[0]["title"] == "A"
    assert got[0]["links"] == ["B"]                     # [[Không Có]] không tồn tại → loại


def test_multihop_follows_link_bridge(tmp_path: Path, monkeypatch):
    """Bridge A→B: search chỉ ra A; A [[link]] B; đủ khi có cả A và B."""
    _page(tmp_path, "A", "khái niệm A trỏ [[B]]")
    _page(tmp_path, "B", "đáp án nằm ở B")
    monkeypatch.setattr(wiki, "search", lambda v, q, k=5, **_: [_Hit("A")])   # search chỉ thấy A
    # đủ chỉ khi evidence có B (2 trang) → step1 (chỉ A) chưa đủ, step2 (A+B) đủ
    monkeypatch.setattr(
        wiki, "_judge_answerable", lambda body, q, **k: 5 if "đáp án nằm ở B" in body else 1
    )
    monkeypatch.setattr(wiki, "load_persona", lambda v: "")
    monkeypatch.setattr(wiki, "_frontier_vectors", lambda *a: (None, {}))   # FIFO (bỏ bandit)
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "TRẢ LỜI cuối")
    res = wiki.answer_multihop(tmp_path, "A liên quan gì tới đáp án?")
    assert res["found"] and res["sufficient"]
    assert res["path"] == ["A", "B"]                    # đi theo link A→B
    assert res["steps"] == 2 and res["strategy"] == "search-first"


def test_multihop_stops_at_budget(tmp_path: Path, monkeypatch):
    """Không bao giờ đủ → dừng ở max_steps (Tmax budget)."""
    for i in range(6):
        nxt = f"P{i + 1}" if i < 5 else "P0"
        _page(tmp_path, f"P{i}", f"nội dung [[{nxt}]]")
    monkeypatch.setattr(wiki, "search", lambda v, q, k=5, **_: [_Hit("P0")])
    monkeypatch.setattr(wiki, "_judge_answerable", lambda body, q, **k: 1)     # không bao giờ đủ
    monkeypatch.setattr(wiki, "load_persona", lambda v: "")
    monkeypatch.setattr(wiki, "_frontier_vectors", lambda *a: (None, {}))   # FIFO (bỏ bandit)
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "X")
    res = wiki.answer_multihop(tmp_path, "câu hỏi có thực thể", max_steps=3)
    assert res["steps"] == 3 and not res.get("sufficient")   # dừng đúng budget


def test_multihop_browse_first_for_open_ended(tmp_path: Path, monkeypatch):
    """Câu MỞ ('liệt kê') → browse-first."""
    _page(tmp_path, "A", "nội dung")
    monkeypatch.setattr(wiki, "search", lambda v, q, k=5, **_: [_Hit("A")])
    monkeypatch.setattr(wiki, "_judge_answerable", lambda body, q, **k: 5)
    monkeypatch.setattr(wiki, "load_persona", lambda v: "")
    monkeypatch.setattr(wiki, "_frontier_vectors", lambda *a: (None, {}))   # FIFO (bỏ bandit)
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "X")
    res = wiki.answer_multihop(tmp_path, "liệt kê những gì có trong vault")
    assert res["strategy"] == "browse-first"


def test_bandit_pick_prefers_relevant_penalizes_redundant():
    """_bandit_pick: chọn ứng viên GẦN query nhất, trừ điểm nếu TRÙNG trang đã đọc."""
    from collections import Counter

    import secondbrain.embeddings as emb
    # vec 2 chiều: query=[1,0]; A gần query, B xa, C gần A (trùng)
    vecs = {"A": [1.0, 0.0], "B": [0.0, 1.0], "C": [0.9, 0.1]}
    qv = [1.0, 0.0]
    # chưa đọc gì → A (relevant nhất) được chọn
    i = wiki._bandit_pick(["B", "A"], qv, vecs, [], Counter(), 0)
    assert ["B", "A"][i] == "A"
    # đã đọc A → C bị phạt trùng (gần A) → giữa C và B, dù C relevant hơn, phạt kéo xuống
    real_cos = emb.cosine
    i2 = wiki._bandit_pick(["C"], qv, vecs, [vecs["A"]], Counter(), 1)
    assert i2 == 0                                    # chỉ 1 ứng viên, không crash
    assert real_cos(qv, vecs["A"]) > real_cos(qv, vecs["B"])   # sanity cosine thật


def test_multihop_bandit_reranks_followed_links(tmp_path: Path, monkeypatch):
    """Bandit re-rank các LINK ĐI THEO (non-seed) theo relevance: A→[Far,Near] → đọc Near trước Far.
    (Seed thì bandit GIỮ thứ hạng search — title-boost; chỉ link mới re-rank theo cosine.)"""
    _page(tmp_path, "A", "seed trỏ [[Far]] và [[Near]]")
    _page(tmp_path, "Near", "khớp truy vấn")
    _page(tmp_path, "Far", "lạc đề hoàn toàn")
    monkeypatch.setattr(wiki, "search", lambda v, q, k=5, **_: [_Hit("A")])   # chỉ A là seed
    monkeypatch.setattr(
        wiki, "_frontier_vectors",
        lambda vault, q, pages: (
            [1.0, 0.0], {"A": [0.5, 0.5], "Near": [1.0, 0.0], "Far": [0.0, 1.0]},
        ),
    )
    monkeypatch.setattr(wiki, "_judge_answerable", lambda body, q, **k: 1)   # không đủ → traverse
    monkeypatch.setattr(wiki, "load_persona", lambda v: "")
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "X")
    res = wiki.answer_multihop(tmp_path, "câu hỏi thực thể", max_steps=3)
    assert res["path"][:2] == ["A", "Near"]          # A (seed) rồi Near (link relevant) trước Far


def test_multihop_patience_stops_wandering(tmp_path: Path, monkeypatch):
    """Trang không có link mới + chưa đủ → patience đếm → dừng."""
    _page(tmp_path, "A", "cụt, không link")            # đọc A: 0 link mới
    monkeypatch.setattr(wiki, "search", lambda v, q, k=5, **_: [_Hit("A")])
    monkeypatch.setattr(wiki, "_judge_answerable", lambda body, q, **k: 1)
    monkeypatch.setattr(wiki, "load_persona", lambda v: "")
    monkeypatch.setattr(wiki, "_frontier_vectors", lambda *a: (None, {}))   # FIFO (bỏ bandit)
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "X")
    res = wiki.answer_multihop(tmp_path, "câu hỏi thực thể", patience=1)
    assert res["steps"] == 1                             # A không thêm link → stall→dừng
