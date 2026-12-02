"""Test Error Book (errorbook.py) — evolvability: sổ lỗi bền + constraint injection (0 LLM)."""

from __future__ import annotations

from pathlib import Path

from secondbrain import errorbook as eb
from secondbrain import wiki


def _page(vault: Path, name: str, body: str, **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-06-19", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


def test_discover_finds_dangling_and_incomplete(tmp_path: Path):
    _page(tmp_path, "P1", "xem [[Không Tồn Tại Đâu]] nhé")   # dangling + thiếu aliases/summary
    stat = eb.discover(tmp_path)
    assert stat["new"] >= 2 and stat["open"] >= 2
    cats = {e.category for e in eb.load_book(tmp_path)}
    assert "dangling_link" in cats and "incomplete_page" in cats


def test_open_constraints_injectable(tmp_path: Path):
    _page(tmp_path, "P1", "xem [[Không Tồn Tại Đâu]] nhé")
    eb.discover(tmp_path)
    cons = eb.open_constraints(tmp_path)
    assert cons and all(isinstance(c, str) and c for c in cons)   # không luật rỗng
    assert any("link" in c.lower() for c in cons)                 # có luật dangling


def test_compile_prompt_injects_constraints():
    """Luật Error Book PHẢI xuất hiện trong compile prompt (constraint injection)."""
    from secondbrain.vault_io import Note

    note = Note(path=Path("x.md"), meta={}, body="nội dung nguồn")
    p = wiki._compile_prompt(note, [], [], ["LUẬT_KIỂM_TRA_XYZ"])
    assert "LUẬT_KIỂM_TRA_XYZ" in p and "TRÁNH LỖI" in p
    p0 = wiki._compile_prompt(note, [], [], None)                 # không luật → không block
    assert "TRÁNH LỖI" not in p0


def test_verify_close_closes_fixed(tmp_path: Path):
    _page(tmp_path, "P1", "xem [[Không Tồn Tại Đâu]] nhé")
    eb.discover(tmp_path)
    assert eb.verify_close(tmp_path) == 0                         # lỗi vẫn còn → không đóng
    _page(tmp_path, "P1", "nội dung sạch", aliases="[a, b]", summary="tóm tắt")  # sửa
    assert eb.verify_close(tmp_path) >= 1
    dangling = [e for e in eb.load_book(tmp_path) if e.category == "dangling_link"]
    assert dangling and all(e.status == "closed" for e in dangling)


def test_discover_reopens_and_counts_occurrences(tmp_path: Path):
    _page(tmp_path, "P1", "xem [[Trang Ảo Nào Đó]]")
    eb.discover(tmp_path)
    eb.discover(tmp_path)                                          # cùng lỗi lần 2
    dangling = [e for e in eb.load_book(tmp_path) if e.category == "dangling_link"]
    assert dangling and dangling[0].occurrences >= 2


def test_verify_facts_llm_flags_unsupported(tmp_path: Path, monkeypatch):
    """Layer-2: trang có nguồn → LLM báo claim vô căn cứ → thêm unsupported_fact vào sổ."""
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "src1.md").write_text("---\ntags: []\n---\n# src1\n\nsự thật A\n", encoding="utf-8")
    _page(tmp_path, "P1", "sự thật A và claim bịa B", sources="[src1]")
    import secondbrain.llm as llm  # noqa: PLC0415
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "- claim bịa B không có trong nguồn")
    res = eb.verify_facts_llm(tmp_path, limit=5)
    assert res["checked"] == 1 and res["flagged"] >= 1
    assert any(e.category == "unsupported_fact" for e in eb.load_book(tmp_path))


def test_verify_facts_llm_ok_no_flag(tmp_path: Path, monkeypatch):
    """LLM trả 'OK' → không gắn cờ."""
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "s.md").write_text("---\ntags: []\n---\n# s\n\nnội dung\n", encoding="utf-8")
    _page(tmp_path, "P1", "nội dung", sources="[s]")
    import secondbrain.llm as llm  # noqa: PLC0415
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "OK")
    res = eb.verify_facts_llm(tmp_path, limit=5)
    assert res["checked"] == 1 and res["flagged"] == 0


def test_book_roundtrip_stable_id(tmp_path: Path):
    e = eb.ErrorEntry(id=eb._eid("dangling_link", "P", "d"), category="dangling_link",
                      page="P", detail="d")
    eb.save_book(tmp_path, [e])
    (loaded,) = eb.load_book(tmp_path)
    assert loaded.id == e.id and loaded.category == "dangling_link"


# ── Kho luật tiến hoá (MemSkill, NeurIPS 2026) ───────────────────────────────────────────
def test_select_constraints_equals_open_when_no_learned_rules(tmp_path: Path):
    _page(tmp_path, "A", "trỏ [[Ma]]")
    eb.discover(tmp_path)
    assert eb.select_constraints(tmp_path, "nguồn bất kỳ") == eb.open_constraints(tmp_path)


def test_select_constraints_picks_top_k_learned_by_context(tmp_path: Path, monkeypatch):
    import secondbrain.embeddings as emb

    rules = [{"id": f"r{i}", "description": d, "rule": f"Luật {d}", "status": s}
             for i, (d, s) in enumerate([("bảng số", "active"), ("công thức", "active"),
                                         ("danh sách", "active"), ("tên riêng", "active"),
                                         ("bảng số 2", "rejected"), ("hình", "active")])]
    eb.save_rules(tmp_path, rules)
    vec = {"bảng số": [1, 0], "công thức": [0.9, 0.1], "danh sách": [0, 1], "tên riêng": [0.2, 1],
           "hình": [0.1, 1]}
    monkeypatch.setattr(emb, "embed", lambda ts: [[1, 0]] + [vec[t] for t in ts[1:]])
    got = eb.select_constraints(tmp_path, "paper nhiều bảng số", k=2)
    assert got == ["Luật bảng số", "Luật công thức"]        # rejected bị bỏ, xếp theo ngữ cảnh


def test_hard_cases_interleave_dropped_facts_and_open_errors(tmp_path: Path):
    from secondbrain.wiki.base import add_fact_pins

    add_fact_pins(tmp_path, "src-a", ["fact A1", "fact A2"])
    add_fact_pins(tmp_path, "src-b", ["fact B1"])
    eb.save_book(tmp_path, [eb.ErrorEntry(id="x", category="unsupported_fact", page="P",
                                           detail="claim bịa")])
    cases = eb.hard_cases(tmp_path, limit=3)
    assert len(cases) == 3 and "fact A1" in cases[0] and "fact B1" in cases[1]
    assert "claim bịa" in cases[2]                          # mỗi nhóm một ca trước khi lặp lại


def _save_facts(vault: Path, key: str, n: int) -> None:
    from secondbrain import facts

    facts.save_source_facts(vault, key, [
        {"entity": "E", "fact": f"Kết quả thứ {i} đạt {i}.5 điểm", "category": "metric"}
        for i in range(1, n + 1)])


def test_evolve_rules_keeps_only_rules_that_raise_coverage(tmp_path: Path, monkeypatch):
    import secondbrain.llm as llm
    from secondbrain.wiki.base import add_fact_pins

    add_fact_pins(tmp_path, "src", ["fact bị rơi: bảng có 12 dòng số liệu"])
    for k in ("s1", "s2"):
        _save_facts(tmp_path, k, 20)

    def fake(prompt: str, **_kw) -> str:
        if "Bạn thiết kế LUẬT" in prompt:
            return ('[{"description": "nguồn có bảng", "rule": "GIỮ MỌI dòng số"},'
                    ' {"description": "chung", "rule": "Viết ngắn gọn"}]')
        keep = 20 if "GIỮ MỌI dòng số" in prompt else 10    # luật tốt → phủ đủ, còn lại một nửa
        return "=== PAGE: T ===\n" + "\n".join(
            f"Kết quả thứ {i} đạt {i}.5 điểm" for i in range(1, keep + 1))

    monkeypatch.setattr(llm, "complete", fake)
    dry = eb.evolve_rules(tmp_path, samples=2, seed=1)
    assert [c["accepted"] for c in dry["candidates"]] == [True, False]
    assert dry["baseline"] == 0.5 and not eb.load_rules(tmp_path)     # DRY-RUN: chưa ghi gì
    monkeypatch.setattr(llm, "complete", lambda *a, **k: (_ for _ in ()).throw(AssertionError))
    assert eb.apply_pending(tmp_path) == 1          # ghi ĐÚNG kết quả đã kiểm, 0 lời gọi LLM
    assert not eb.pending_path(tmp_path).exists()
    rules = eb.load_rules(tmp_path)
    assert [r["status"] for r in rules] == ["active", "rejected"]
    assert eb.select_constraints(tmp_path, "x")[-1] == "GIỮ MỌI dòng số"
    assert eb.disable_rule(tmp_path, rules[0]["id"])                    # rollback
    assert "GIỮ MỌI dòng số" not in eb.select_constraints(tmp_path, "x")
