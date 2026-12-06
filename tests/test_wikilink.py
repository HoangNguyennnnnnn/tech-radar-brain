"""Test cascade auto-wikilink (wikilink.py) — T0 dictionary + T1 margin."""

from __future__ import annotations

from pathlib import Path

from secondbrain import wikilink


def _page(vault: Path, name: str, body: str = "x", **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-07-01", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


def test_t0_single_candidate_auto_links(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="Đồ thị RAG")
    idx = wikilink.build_alias_index(tmp_path)
    assert "[[GraphRAG]]" in wikilink.link_pass("Tôi đang học GraphRAG hôm nay.", idx).new_text


def test_no_link_inside_inline_code(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="x")
    idx = wikilink.build_alias_index(tmp_path)
    assert "[[" not in wikilink.link_pass("Chạy `GraphRAG` trong shell.", idx).new_text


def test_no_link_inside_heading(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="x")
    idx = wikilink.build_alias_index(tmp_path)
    res = wikilink.link_pass("# Về GraphRAG\n\nNội dung GraphRAG ở đây.", idx)
    assert "[[" not in res.new_text.splitlines()[0]        # heading không nối
    assert "[[GraphRAG]]" in res.new_text                   # body vẫn nối


def test_boundary_no_substring_match(tmp_path: Path):
    # "RAG" KHÔNG được nối khi nằm TRONG từ khác (biên là chữ cái) — chỉ khi đứng riêng.
    _page(tmp_path, "RAG", summary="retrieval")
    idx = wikilink.build_alias_index(tmp_path)
    assert "[[RAG]]" not in wikilink.link_pass("Ổ đĩa storage rất tốt.", idx).new_text
    assert "[[RAG]]" in wikilink.link_pass("Kỹ thuật RAG rất tốt.", idx).new_text


def test_acronym_alias_needs_uppercase_mention(tmp_path: Path):
    _page(tmp_path, "Tối ưu hoá tổ hợp", summary="bộ giải SAT", aliases="[SAT]")
    idx = wikilink.build_alias_index(tmp_path)
    assert "[[" not in wikilink.link_pass("📅 Sat, 05 Dec 2026 17:22:31 +0000", idx).new_text
    assert "[[Tối ưu hoá tổ hợp|SAT]]" in wikilink.link_pass("Bộ giải SAT mới.", idx).new_text


def test_cjk_longest_match(tmp_path: Path):
    _page(tmp_path, "検索拡張生成", summary="RAG tiếng Nhật")
    _page(tmp_path, "検索", summary="search")
    idx = wikilink.build_alias_index(tmp_path)
    res = wikilink.link_pass("技術は検索拡張生成です。", idx)
    assert "[[検索拡張生成]]" in res.new_text        # match DÀI thắng
    assert "[[検索]]" not in res.new_text             # substring không nối riêng


def test_idempotent(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="x")
    idx = wikilink.build_alias_index(tmp_path)
    once = wikilink.link_pass("Học GraphRAG kỹ.", idx).new_text
    twice = wikilink.link_pass(once, idx).new_text
    assert once == twice                              # link sẵn có bị mask → không nối chồng


def test_first_occurrence_only(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="x")
    idx = wikilink.build_alias_index(tmp_path)
    out = wikilink.link_pass("GraphRAG rồi lại GraphRAG nữa.", idx).new_text
    assert out.count("[[GraphRAG]]") == 1             # chỉ nối lần XUẤT HIỆN ĐẦU


def test_alias_multilingual_resolves(tmp_path: Path):
    # Link qua ALIAS tiếng Việt → resolve về trang tiếng Anh.
    _page(tmp_path, "Knowledge Graph", aliases="[Đồ thị tri thức]", summary="KG")
    idx = wikilink.build_alias_index(tmp_path)
    out = wikilink.link_pass("Ta dùng Đồ thị tri thức ở đây.", idx).new_text
    assert "[[Knowledge Graph|Đồ thị tri thức]]" in out


def test_ambiguous_goes_to_gray(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Memory Concept", aliases="[Memory]", summary="khái niệm")
    _page(tmp_path, "Memory Project", aliases="[Memory]", summary="dự án")
    idx = wikilink.build_alias_index(tmp_path)
    import secondbrain.embeddings as emb
    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    monkeypatch.setattr(emb, "cosine", lambda a, b: 0.70)   # ≥ floor, margin 0 < delta → gray
    res = wikilink.link_pass("Triển khai Memory cho team.", idx)
    assert res.ambiguous and "[[" not in res.new_text       # nhập nhằng → chờ duyệt, KHÔNG nối


def test_run_dryrun_then_apply(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="x")
    _page(tmp_path, "Ghi chú", "Đọc về GraphRAG hôm nay.")
    dry = wikilink.run(tmp_path, "Ghi chú", apply=False)
    assert dry["links"] == 1 and "GraphRAG" in dry["diff"]
    body_before = (tmp_path / "_Wiki" / "Ghi chú.md").read_text(encoding="utf-8")
    assert "[[GraphRAG]]" not in body_before                # DRY-RUN không ghi
    wikilink.run(tmp_path, "Ghi chú", apply=True)
    assert "[[GraphRAG]]" in (tmp_path / "_Wiki" / "Ghi chú.md").read_text(encoding="utf-8")


def test_gate_blocks_low_context_score(tmp_path: Path, monkeypatch):
    """gate: alias khớp chuỗi NHƯNG ngữ cảnh lệch (cosine thấp) → KHÔNG link (chống link bừa
    kiểu 'tiện ích' trong bài toán Markov → trang Công cụ lập trình)."""
    _page(tmp_path, "GraphRAG", summary="Đồ thị RAG")
    idx = wikilink.build_alias_index(tmp_path)
    monkeypatch.setattr(wikilink, "_ctx_score", lambda ctx, tgt, prof: 0.15)
    res = wikilink.link_pass("Tôi đang học GraphRAG hôm nay.", idx, gate=0.45)
    assert "[[" not in res.new_text and not res.linked


def test_gate_allows_high_context_score(tmp_path: Path, monkeypatch):
    _page(tmp_path, "GraphRAG", summary="Đồ thị RAG")
    idx = wikilink.build_alias_index(tmp_path)
    monkeypatch.setattr(wikilink, "_ctx_score", lambda ctx, tgt, prof: 0.80)
    res = wikilink.link_pass("Tôi đang học GraphRAG hôm nay.", idx, gate=0.45)
    assert "[[GraphRAG]]" in res.new_text


def test_gate_offline_means_no_link(tmp_path: Path, monkeypatch):
    """Không chấm được điểm (offline/mất model) → precision-first: KHÔNG link, không đoán mò."""
    _page(tmp_path, "GraphRAG", summary="Đồ thị RAG")
    idx = wikilink.build_alias_index(tmp_path)
    monkeypatch.setattr(wikilink, "_ctx_score", lambda ctx, tgt, prof: None)
    res = wikilink.link_pass("Tôi đang học GraphRAG hôm nay.", idx, gate=0.45)
    assert "[[" not in res.new_text


def test_no_gate_keeps_t0_behaviour(tmp_path: Path, monkeypatch):
    """gate=None (mặc định, vault cá nhân) → T0 vẫn auto-link như cũ, không gọi chấm điểm."""
    _page(tmp_path, "GraphRAG", summary="Đồ thị RAG")
    idx = wikilink.build_alias_index(tmp_path)

    def boom(*a):
        raise AssertionError("không được gọi _ctx_score khi gate=None")

    monkeypatch.setattr(wikilink, "_ctx_score", boom)
    res = wikilink.link_pass("Tôi đang học GraphRAG hôm nay.", idx)
    assert "[[GraphRAG]]" in res.new_text
