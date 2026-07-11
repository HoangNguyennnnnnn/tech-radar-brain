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
