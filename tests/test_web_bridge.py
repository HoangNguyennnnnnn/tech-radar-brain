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


def test_inbox_list_returns_recent_raw_sources_newest_first(tmp_path: Path):
    import os
    import time

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    old = inbox / "2026-01-01_old.md"
    old.write_text("---\nsource: http://x\n---\n# Nguồn cũ\n\nnội dung", encoding="utf-8")
    new = inbox / "2026-07-24_new.md"
    new.write_text("---\n---\n# Nguồn mới\n\nnội dung", encoding="utf-8")
    # ép mtime để 'new' mới hơn 'old' bất kể thứ tự ghi
    now = time.time()
    os.utime(old, (now - 100, now - 100))
    os.utime(new, (now, now))

    r = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})
    items = r["items"]
    assert [it["title"] for it in items] == ["Nguồn mới", "Nguồn cũ"]   # mới nhất trước
    assert items[0]["path"].endswith("2026-07-24_new.md")               # path THẬT để /ingest dùng
    assert items[0]["name"] == "2026-07-24_new.md"
    assert all(it["ingested"] is False for it in items)                 # chưa có ledger → chưa nạp


def test_inbox_list_marks_ingested_from_ledger(tmp_path: Path):
    import json as _json

    from secondbrain import wiki

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    done = inbox / "2026-07-24_done.md"
    done.write_text("# Đã nạp\n\nx", encoding="utf-8")
    todo = inbox / "2026-07-24_todo.md"
    todo.write_text("# Chưa nạp\n\ny", encoding="utf-8")
    # ledger ghi path 'done' (như ingest thật) → inbox_list đánh dấu ingested=True cho đúng file
    ledger = wiki._ingest_ledger(tmp_path)
    ledger.parent.mkdir(parents=True, exist_ok=True)
    ledger.write_text(_json.dumps({str(done): "hash123"}), encoding="utf-8")

    r = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})
    by_name = {it["name"]: it for it in r["items"]}
    assert by_name["2026-07-24_done.md"]["ingested"] is True
    assert by_name["2026-07-24_todo.md"]["ingested"] is False
    # total = TỔNG (khớp status.inboxCount) ; pending = số CHƯA nạp → nudge Home dùng con số này
    assert r["total"] == 2 and r["pending"] == 1


def test_inbox_list_marks_ingested_from_frontmatter(tmp_path: Path):
    # Frontmatter wiki_status = nguồn sự thật (MCP/Obsidian) — không cần ledger.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    done = inbox / "done.md"
    done.write_text(
        "---\nwiki_status: ingested\ningested_at: 2026-07-24\n---\n# Done\n\nx",
        encoding="utf-8",
    )
    todo = inbox / "todo.md"
    todo.write_text("# Todo\n\ny", encoding="utf-8")
    r = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})
    by_name = {it["name"]: it for it in r["items"]}
    assert by_name["done.md"]["ingested"] is True
    assert by_name["todo.md"]["ingested"] is False
    assert r["pending"] == 1


def test_ledger_key_normalizes_abs_rel_and_repo_prefix(tmp_path: Path):
    # Key canonical = vault-relative posix — hết lệch abs/rel/CWD (bug web cwd=web/).
    from secondbrain import wiki

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    f = inbox / "x.md"
    f.write_text("# X\n\nbody", encoding="utf-8")
    assert wiki._ledger_key(tmp_path, f) == "00_Inbox/x.md"
    assert wiki._ledger_key(tmp_path, str(f)) == "00_Inbox/x.md"
    # Repo-relative kiểu cũ: "<vault_name>/00_Inbox/x.md"
    assert wiki._ledger_key(tmp_path, f"{tmp_path.name}/00_Inbox/x.md") == "00_Inbox/x.md"
    assert wiki._ledger_key(tmp_path, r"00_Inbox\x.md") == "00_Inbox/x.md"


def test_is_source_ingested_handles_cwd_relative_vault_prefix(tmp_path: Path, monkeypatch):
    # Glob từ Path('vault/00_Inbox') trả path kiểu vault/00_Inbox/x.md — không được ghép đôi.
    from secondbrain import wiki

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    f = inbox / "done.md"
    f.write_text(
        "---\nwiki_status: ingested\n---\n# Done\n\nx",
        encoding="utf-8",
    )
    # Giả lập cwd = parent của vault, path relative có tiền tố tên vault.
    monkeypatch.chdir(tmp_path.parent)
    rel = Path(tmp_path.name) / "00_Inbox" / "done.md"
    assert rel.exists()
    assert wiki.is_source_ingested(tmp_path, rel) is True
    missing = Path(tmp_path.name) / "00_Inbox" / "missing.md"
    assert wiki.is_source_ingested(tmp_path, missing) is False


def test_mark_source_ingested_stamps_note_and_ledger(tmp_path: Path):
    from secondbrain import wiki
    from secondbrain.vault_io import load_note

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    f = inbox / "src.md"
    f.write_text("---\ntags: []\n---\n# Src\n\nhello", encoding="utf-8")
    h = wiki._src_hash(load_note(f))
    wiki.mark_source_ingested(tmp_path, f, h)
    note = load_note(f)
    assert note.meta.get("wiki_status") == "ingested"
    assert note.meta.get("ingested_hash") == h
    assert note.body.strip().startswith("# Src")          # body không đổi
    assert wiki.is_source_ingested(tmp_path, f, content_hash=h)
    ledger = wiki._load_ledger(tmp_path, rewrite=False)
    assert ledger.get("00_Inbox/src.md") == h


def test_load_ledger_migrates_mixed_path_keys(tmp_path: Path):
    import json as _json

    from secondbrain import wiki

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    f = inbox / "a.md"
    f.write_text("# A\n\nx", encoding="utf-8")
    ledger = wiki._ingest_ledger(tmp_path)
    ledger.parent.mkdir(parents=True, exist_ok=True)
    # Giả lập ledger bẩn: abs + repo-relative cùng 1 file
    ledger.write_text(
        _json.dumps({
            str(f): "h1",
            f"{tmp_path.name}/00_Inbox/a.md": "h1",
        }),
        encoding="utf-8",
    )
    loaded = wiki._load_ledger(tmp_path)
    assert loaded == {"00_Inbox/a.md": "h1"}
    # rewrite → file trên đĩa cũng sạch
    on_disk = _json.loads(ledger.read_text(encoding="utf-8"))
    assert on_disk == {"00_Inbox/a.md": "h1"}


def test_inbox_list_total_counts_all_but_items_capped(tmp_path: Path):
    # total đếm HẾT dù items bị cắt limit → hết lệch 'ngoài báo 64, ấn vào 40'.
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    for i in range(50):
        (inbox / f"n{i:03d}.md").write_text(f"# N{i}\n\nx", encoding="utf-8")
    r = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path), "limit": 10})
    assert r["total"] == 50 and r["pending"] == 50   # đếm toàn bộ
    assert len(r["items"]) == 10                      # nhưng chỉ HIỂN THỊ 10


def test_inbox_list_empty_when_no_inbox(tmp_path: Path):
    r = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})
    assert r["items"] == [] and r["total"] == 0 and r["pending"] == 0


def test_radar_notes_digests_inbox_into_topic_pages(tmp_path: Path, monkeypatch):
    """Nút 'Cập nhật radar' bước 2: bridge gọi radar.synthesize_notes → shape kết quả cho UI."""
    from secondbrain import radar

    called = {}

    def fake_synth(vault, *, limit=40, **_):
        called["vault"] = str(vault)
        called["limit"] = limit
        return {"notes": 3, "updated": 5, "archived": 1, "linked": 12,
                "titles": ["Radar — A", "Radar — B", "Radar — C"], "mode": "cluster"}

    monkeypatch.setattr(radar, "synthesize_notes", fake_synth)
    r = web_bridge.handle({"cmd": "radar_notes", "vault": str(tmp_path), "limit": 40})
    assert called["limit"] == 40 and called["vault"] == str(tmp_path)
    assert r["notes"] == 3 and r["updated"] == 5 and r["archived"] == 1
    assert r["titles"] == ["Radar — A", "Radar — B", "Radar — C"]


def test_ask_forwards_model_and_lang(tmp_path: Path, monkeypatch):
    """User chọn model + đổi ngôn ngữ ở web → bridge chuyển tiếp đúng vào wiki.answer."""
    from secondbrain import wiki

    captured: dict = {}

    def fake_answer(vault, q, **kw):
        captured.update(kw)
        return {"answer": "hi", "pages": [], "found": True, "mode": "qa"}

    monkeypatch.setattr(wiki, "answer", fake_answer)
    web_bridge.handle({"cmd": "ask", "vault": str(tmp_path), "question": "x",
                       "multihop": False,
                       "model": "anthropic/claude-haiku-4-5", "lang": "en"})
    assert captured["model"] == "anthropic/claude-haiku-4-5"
    assert captured["lang"] == "en"


def test_ask_multihop_forwards_model_and_lang(tmp_path: Path, monkeypatch):
    from secondbrain import wiki

    captured: dict = {}

    def fake_mh(vault, q, **kw):
        captured.update(kw)
        return {"answer": "hi", "pages": [], "found": True}

    monkeypatch.setattr(wiki, "answer_multihop", fake_mh)
    web_bridge.handle({"cmd": "ask", "vault": str(tmp_path), "question": "x",
                       "multihop": True, "model": "gemini/gemini-2.5-pro", "lang": "ja"})
    assert captured["model"] == "gemini/gemini-2.5-pro"
    assert captured["lang"] == "ja"


def test_radar_pause_toggle_writes_marker(tmp_path: Path):
    """Nút 'Tạm dừng radar' (tiết kiệm token): marker _meta/.radar_paused bật/tắt + đọc."""
    from secondbrain import wiki

    assert web_bridge.handle({"cmd": "radar_pause", "vault": str(tmp_path)})["paused"] is False
    on = web_bridge.handle({"cmd": "radar_pause", "vault": str(tmp_path), "set": True})
    assert on["paused"] is True
    assert (wiki.meta_dir(tmp_path) / ".radar_paused").exists()   # nightly.ps1 đọc marker này
    off = web_bridge.handle({"cmd": "radar_pause", "vault": str(tmp_path), "set": False})
    assert off["paused"] is False
    assert not (wiki.meta_dir(tmp_path) / ".radar_paused").exists()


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
        {"cmd": "ask", "vault": str(tmp_path), "question": "x",
         "multihop": False, "rerank": True},
    )
    assert seen["which"] == "single" and seen["rerank"] is True    # single-shot vẫn forward rerank
    assert r2.get("steps") is None                                 # single-shot không có steps


def test_ask_defaults_multihop_and_rerank_from_env(tmp_path: Path, monkeypatch):
    from secondbrain import wiki
    seen: dict = {}

    def fake_multi(v, q, **k):
        seen.clear()
        seen.update(k)
        return {"answer": "m", "pages": [], "found": True, "steps": 1, "strategy": "x"}

    monkeypatch.setattr(wiki, "answer_multihop", fake_multi)
    monkeypatch.setenv("SB_RERANKER", "1")
    web_bridge.handle({"cmd": "ask", "vault": str(tmp_path), "question": "q"})
    assert seen.get("rerank") is True


def test_ingest_defaults_verify_and_two_phase(tmp_path: Path, monkeypatch):
    from secondbrain import wiki
    seen: dict = {}

    def fake_ingest(vault, source, **k):
        seen.update(k)
        return {"title": "T", "path": "_Wiki/T.md"}

    monkeypatch.setattr(wiki, "ingest", fake_ingest)
    web_bridge.handle({"cmd": "ingest", "vault": str(tmp_path), "source": "00_Inbox/x.md"})
    assert seen.get("verify") is True
    assert seen.get("two_phase") is None  # None → wiki.ingest default 2-phase ON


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
