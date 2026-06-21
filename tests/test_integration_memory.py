"""Integration test 'khổng lồ' — vòng đời bộ nhớ v4.0 trên kịch bản thực tế nhiều thao tác.

Mục tiêu: chứng minh các tính năng Memory Evolution PHỐI HỢP đúng (không chỉ đúng đơn lẻ):
ingest đa-nguồn → tích luỹ (merge) → re-ingest cùng nguồn (overwrite, không nhân đôi) →
mâu thuẫn (flag) → đè claim cũ (supersede, giữ lịch sử) → propagation → sức khoẻ wiki.

Vector embedding được thay bằng hàm xác định (đếm từ khoá) → tái lập được, 0 phụ thuộc model.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from secondbrain import wiki

_VOCAB = [
    "graph", "rag", "memory", "agent", "wiki", "vector", "hermes", "node", "search", "knowledge",
]


def _fake_vectors(vault, pages):
    """Vector = đếm từ khoá trong (title+body). Trang cùng chủ đề → cosine cao (xác định)."""
    out = []
    for p in pages:
        text = (p.title + " " + p.body).lower()
        v = [float(text.count(w)) for w in _VOCAB]
        out.append(v if any(v) else [1.0] + [0.0] * (len(_VOCAB) - 1))
    return out


@pytest.fixture(autouse=True)
def _deterministic_vectors(monkeypatch):
    monkeypatch.setattr(wiki, "_page_vectors", _fake_vectors)


def _read(vault: Path, title: str) -> str:
    return (vault / "_Wiki" / f"{title}.md").read_text(encoding="utf-8")


def test_full_memory_lifecycle(tmp_path: Path):
    V = tmp_path
    src_a = "[[2026_srcA|Source A]]"
    src_b = "[[2026_srcB|Source B]]"

    # 1) ADD: nguồn A phân rã thành 3 trang liên kết.
    pages_a = [
        ("GraphRAG", "GraphRAG kết hợp [[Knowledge Graph]] với vector search. Ra mắt 2024."),
        ("Knowledge Graph", "Knowledge graph gồm node và edge."),
        ("Vector Search", "Vector search dùng embedding."),
    ]
    w1 = wiki._write_pages_evolving(V, pages_a, src_a)
    assert {x["title"] for x in w1} == {"GraphRAG", "Knowledge Graph", "Vector Search"}
    assert all(x["action"] == "created" for x in w1)

    # 2) Nguồn B (KHÁC) chạm khái niệm đã có 'GraphRAG' → MERGE, tích luỹ KHÔNG mất cũ.
    w2 = wiki._write_pages_evolving(V, [("GraphRAG", "GraphRAG dùng cho QA doanh nghiệp.")], src_b)
    assert w2[0]["action"] == "merged"
    gr = _read(V, "GraphRAG")
    assert "Ra mắt 2024" in gr and "QA doanh nghiệp" in gr      # fact cũ + mới cùng tồn tại
    assert "source_count: 2" in gr                             # hợp nhất 2 nguồn

    # 3) Re-ingest CHÍNH nguồn A (đã sửa) cho trang của nó → GHI ĐÈ, không nhân đôi.
    w3 = wiki._write_pages_evolving(V, [("Vector Search", "Vector search + BM25 hybrid.")], src_a)
    assert w3[0]["action"] == "updated"
    vs = _read(V, "Vector Search")
    assert "hybrid" in vs and vs.count("## Cập nhật") == 0      # overwrite, KHÔNG append

    # 4) MÂU THUẪN: nguồn mới nói GraphRAG ra mắt 2026 (trái 2024) → gắn cờ, KHÔNG tự quyết.
    c = wiki.merge_page(V, "GraphRAG", "GraphRAG ra mắt 2026.", contradicts="Ra mắt 2024.")
    assert c["action"] == "conflict"
    assert "GraphRAG" in wiki.lint(V).contradictions
    assert "[!warning] Mâu thuẫn" in _read(V, "GraphRAG")

    # 5) SUPERSEDE: claim cũ SAI → đè bằng đúng, claim cũ vào lịch sử (không xoá).
    s = wiki.supersede_claim(V, "Knowledge Graph", "node và edge", "node, edge và thuộc tính")
    assert s["action"] == "superseded" and s["found_old"] is True
    kg = _read(V, "Knowledge Graph")
    assert "node, edge và thuộc tính" in kg and "## Đã thay thế (lịch sử)" in kg

    # 6) PROPAGATION: trang nào nhắc tới trang vừa đổi → rà lại.
    assert "GraphRAG" in wiki.pages_referencing(V, "Knowledge Graph")

    # 7) Quyết định Mem0 chuẩn xác sau mọi thao tác.
    assert wiki.resolve_action(V, "GraphRAG")["action"] == "update"
    assert wiki.resolve_action(V, "Khái Niệm Hoàn Toàn Mới")["action"] == "add"

    # 8) Sức khoẻ: không có broken link, mâu thuẫn được nêu để duyệt.
    rep = wiki.lint(V)
    assert rep.total_pages == 3
    assert rep.broken_links == []
    assert rep.contradictions == ["GraphRAG"]


def test_scale_30_pages_dream_and_lint_stay_consistent(tmp_path: Path):
    V = tmp_path
    # 30 trang trên 3 cụm chủ đề → mỗi cụm nên xuất hiện weak-tie nội cụm (chưa link).
    clusters = {
        "graph": "knowledge graph node", "memory": "memory agent", "vector": "vector search",
    }
    for i in range(30):
        topic = list(clusters)[i % 3]
        wiki.write_page(V, f"{topic.title()} Page {i}", clusters[topic], page_type="concept")

    rep = wiki.dream(V, threshold=0.5, limit=50)
    # Weak-tie chỉ trong cùng cụm (cosine cao), không nối chéo cụm khác chủ đề.
    for a, b, _ in rep.weak_ties:
        assert a.split(" Page")[0] == b.split(" Page")[0]
    assert len(rep.weak_ties) > 0

    lr = wiki.lint(V)
    assert lr.total_pages == 30
    assert lr.broken_links == []                               # không tự sinh link gãy


def test_reingest_idempotent_no_duplicate_pages(tmp_path: Path):
    V = tmp_path
    src = "[[s1|Src1]]"
    pages = [("Topic", "Nội dung gốc về agent memory.")]
    wiki._write_pages_evolving(V, pages, src)
    wiki._write_pages_evolving(V, pages, src)                  # ingest lại y hệt
    files = list((V / "_Wiki").glob("Topic*.md"))
    assert len(files) == 1                                     # KHÔNG tạo 'Topic 2.md'
    assert _read(V, "Topic").count("## Cập nhật") == 0         # cùng nguồn → overwrite
