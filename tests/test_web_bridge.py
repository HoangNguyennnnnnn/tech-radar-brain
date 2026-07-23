"""Test cầu nối web: tạo/sửa note thô từ mẫu (Daily/Notes) + GUARD chống ghi ra ngoài."""

from __future__ import annotations

import datetime
from pathlib import Path

from secondbrain import web_bridge


def test_new_note_creates_daily_and_is_idempotent(tmp_path: Path):
    r = web_bridge.handle({"cmd": "new_note", "vault": str(tmp_path), "template": "daily"})
    assert r["rel"].startswith("Daily/") and r["created"]
    assert (tmp_path / r["rel"]).exists()
    r2 = web_bridge.handle({"cmd": "new_note", "vault": str(tmp_path), "template": "daily"})
    assert r2["created"] is False                       # gọi lại KHÔNG tạo/đè (idempotent)


def test_new_note_uses_template_and_substitutes_date(tmp_path: Path):
    tdir = tmp_path / "_Templates"
    tdir.mkdir()
    tmpl = tdir / "Ghi chú hàng ngày (Daily).md"
    tmpl.write_text("# {{date}}\n\n## Tập trung", encoding="utf-8")
    r = web_bridge.handle({"cmd": "new_note", "vault": str(tmp_path), "template": "daily"})
    today = datetime.date.today().isoformat()
    assert today in r["body"] and "{{date}}" not in r["body"]   # placeholder đã thay


def test_new_note_basic_does_not_overwrite(tmp_path: Path):
    a = web_bridge.handle({"cmd": "new_note", "vault": str(tmp_path), "template": "basic"})
    b = web_bridge.handle({"cmd": "new_note", "vault": str(tmp_path), "template": "basic"})
    assert a["rel"] != b["rel"] and " (2)" in b["rel"]   # note thứ 2 KHÔNG đè note thứ 1
    assert (tmp_path / a["rel"]).exists() and (tmp_path / b["rel"]).exists()


def test_save_raw_writes_in_notes_dir(tmp_path: Path):
    r = web_bridge.handle(
        {"cmd": "save_raw", "vault": str(tmp_path), "rel": "Notes/a.md", "body": "hello"},
    )
    assert r.get("ok")
    assert (tmp_path / "Notes" / "a.md").read_text(encoding="utf-8") == "hello"


def test_append_note_collects_into_stable_day_note(tmp_path: Path):
    a = web_bridge.handle(
        {"cmd": "append_note", "vault": str(tmp_path), "template": "research", "block": "## A\nx"},
    )
    b = web_bridge.handle(
        {"cmd": "append_note", "vault": str(tmp_path), "template": "research", "block": "## B\ny"},
    )
    assert a["rel"] == b["rel"] and a["rel"].startswith("Notes/")   # GOM cùng 1 note theo ngày
    txt = (tmp_path / a["rel"]).read_text(encoding="utf-8")
    assert "## A" in txt and "## B" in txt                          # cả 2 phát hiện còn nguyên


def test_ask_routes_multihop_and_forwards_rerank(tmp_path: Path, monkeypatch):
    # Toggle 🔎 Đa bước → answer_multihop (kèm steps/strategy ra response); 🎯 Chính xác cao →
    # rerank được chuyển xuống engine. Không multihop → answer thường. Cả hai forward rerank.
    from secondbrain import wiki
    seen: dict = {}

    def fake_single(v, q, **k):
        seen.clear()
        seen["which"] = "single"
        seen.update(k)
        return {"answer": "s", "pages": [], "found": True}

    def fake_multi(v, q, **k):
        seen.clear()
        seen["which"] = "multi"
        seen.update(k)
        return {"answer": "m", "pages": [], "found": True, "steps": 3,
                "strategy": "search-first"}

    monkeypatch.setattr(wiki, "answer", fake_single)
    monkeypatch.setattr(wiki, "answer_multihop", fake_multi)

    r = web_bridge.handle(
        {"cmd": "ask", "vault": str(tmp_path), "question": "x",
         "multihop": True, "rerank": True},
    )
    assert seen["which"] == "multi" and seen["rerank"] is True     # đa bước + forward rerank
    assert r["steps"] == 3 and r["strategy"] == "search-first"     # meta traverse lộ ra UI

    r2 = web_bridge.handle(
        {"cmd": "ask", "vault": str(tmp_path), "question": "x", "rerank": True},
    )
    assert seen["which"] == "single" and seen["rerank"] is True    # single-shot vẫn forward rerank
    assert r2.get("steps") is None                                 # single-shot không có steps


def test_save_raw_blocks_traversal_and_non_raw_dirs(tmp_path: Path):
    # ra NGOÀI vault → chặn
    bad = web_bridge.handle(
        {"cmd": "save_raw", "vault": str(tmp_path), "rel": "../evil.md", "body": "x"},
    )
    assert "error" in bad and not (tmp_path.parent / "evil.md").exists()
    # _Wiki (do LLM sở hữu) cũng KHÔNG cho ghi qua đường này — chỉ Daily/Notes
    bad2 = web_bridge.handle(
        {"cmd": "save_raw", "vault": str(tmp_path), "rel": "_Wiki/x.md", "body": "y"},
    )
    assert "error" in bad2 and not (tmp_path / "_Wiki" / "x.md").exists()
