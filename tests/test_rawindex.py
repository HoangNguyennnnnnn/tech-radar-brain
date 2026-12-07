"""Chỉ mục bền note thô: tăng dần, đúng khi file đổi/mất, tự dựng lại khi hỏng."""

from __future__ import annotations

import os
import time
from pathlib import Path

from secondbrain.wiki import rawindex


def _raw(vault: Path, name: str, body: str, source: str = "", age: float = 3600) -> Path:
    inbox = vault / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    p = inbox / f"{name}.md"
    fm = f"---\nsource: {source}\n---\n" if source else ""
    p.write_text(f"{fm}# {name}\n\n{body}\n", encoding="utf-8")
    t = time.time() - age                       # đủ cũ để không bị coi là 'vừa sửa' (racy)
    os.utime(p, (t, t))
    return p


def _count_parses(monkeypatch) -> list[str]:
    calls: list[str] = []
    real = rawindex.load_note

    def spy(path):
        calls.append(Path(path).name)
        return real(path)
    monkeypatch.setattr(rawindex, "load_note", spy)
    return calls


def test_entries_are_incremental_and_track_changes(tmp_path: Path, monkeypatch):
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "a", "Nội dung a.", "https://x.org/a")
    b = _raw(tmp_path, "b", "Nội dung b.")
    (tmp_path / "_Wiki" / "Trang.md").write_text("# Trang\n", encoding="utf-8")   # không phải raw
    calls = _count_parses(monkeypatch)

    es = {e.title: e for e in rawindex.raw_entries(tmp_path)}
    assert set(es) == {"a", "b"} and es["a"].source == "https://x.org/a"
    assert sorted(calls) == ["a.md", "b.md"]

    calls.clear()
    rawindex.raw_entries(tmp_path)
    assert calls == []                                        # không đổi → không parse lại

    _raw(tmp_path, "b", "Nội dung b đã sửa dài hơn.", age=1800)
    _raw(tmp_path, "c", "Note mới.")
    (tmp_path / "00_Inbox" / "a.md").unlink()
    calls.clear()
    es = {e.title for e in rawindex.raw_entries(tmp_path)}
    assert es == {"b", "c"} and sorted(calls) == ["b.md", "c.md"]
    assert b.exists()


def test_privacy_flag_is_stored(tmp_path: Path):
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "thuong", "Ghi chú bình thường.")
    _raw(tmp_path, "bimat", "api_key: sk-live-9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c")
    flags = {e.title: e.sensitive for e in rawindex.raw_entries(tmp_path)}
    assert flags == {"thuong": False, "bimat": True}


def test_just_written_file_is_reindexed_next_time(tmp_path: Path, monkeypatch):
    # File vừa ghi (mtime trong 2 s): lưu mtime giả → lần sau parse lại, không tin là 'sạch'.
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "moi", "v1", age=0)
    rawindex.raw_entries(tmp_path)
    calls = _count_parses(monkeypatch)
    rawindex.raw_entries(tmp_path)
    assert calls == ["moi.md"]


def test_corrupt_index_is_rebuilt(tmp_path: Path):
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "a", "x")
    rawindex.db_path(tmp_path).write_bytes(b"day khong phai sqlite" * 50)
    assert [e.title for e in rawindex.raw_entries(tmp_path)] == ["a"]


def test_term_hits_count_matched_terms(tmp_path: Path):
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "kv", "KV cache compression for long context windows.")
    _raw(tmp_path, "gaze", "Gaze estimation with transformers.")
    hits = {p.stem: c for p, c in rawindex.raw_term_hits(
        tmp_path, {"cache", "compression", "gaze"}).items()}
    assert hits == {"kv": 2, "gaze": 1}
    assert rawindex.raw_term_hits(tmp_path, set()) == {}


def test_search_raw_ranks_like_full_scan(tmp_path: Path):
    from secondbrain.wiki.retrieval import search_raw

    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "n1", "attention cache memory")
    _raw(tmp_path, "n2", "attention only")
    _raw(tmp_path, "n3", "nothing relevant here")
    out = search_raw(tmp_path, "attention cache memory", k=5)
    assert [h["title"] for h in out] == ["n1", "n2"]
    # BM25-lite: n1 khớp đủ mọi từ → 1.0; n2 chỉ khớp 'attention' (có ở 2 note → IDF thấp hơn
    # 'cache'/'memory') nên điểm < 1/3 của cách đếm từ cũ.
    assert out[0]["score"] == 1.0 and 0 < out[1]["score"] < 0.333


def test_term_hits_match_substrings_like_old_scan(tmp_path: Path):
    # Hồi quy khi thử FTS5 token: 'hermes' phải khớp tiêu đề dính liền 'NousResearchHermes-3…'
    # (vòng quét cũ dùng `t in lower(title + body)`).
    (tmp_path / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(tmp_path, "NousResearchHermes-3-Llama", "Model card.")
    _raw(tmp_path, "kvcache", "Bàn về KVCache nén.")
    hits = {p.stem: c for p, c in rawindex.raw_term_hits(tmp_path, {"hermes", "cache"}).items()}
    assert hits == {"NousResearchHermes-3-Llama": 1, "kvcache": 1}
