"""Test auto-grow concept pages (mock LLM + autolink — không cần mạng/model)."""

from __future__ import annotations

import json
from pathlib import Path

import frontmatter
from secondbrain import concepts


def _radar_topic(radar_wiki: Path, title: str, body: str) -> None:
    post = frontmatter.Post(body, tags=["type/radar"])
    (radar_wiki / f"{title}.md").write_text(frontmatter.dumps(post), encoding="utf-8")


def _setup(tmp_path: Path) -> tuple[Path, Path]:
    radar, personal = tmp_path / "radar-vault", tmp_path / "vault"
    (radar / "_Wiki").mkdir(parents=True)
    (personal / "_Wiki").mkdir(parents=True)
    return radar, personal


def test_grow_concepts_creates_personal_full_and_radar_stub(tmp_path: Path, monkeypatch):
    radar, personal = _setup(tmp_path)
    _radar_topic(radar / "_Wiki", "Radar — Tác nhân AI tự trị", "AI Agent đang bùng nổ.")

    fake = json.dumps([{"title": "AI Agent", "aliases": ["Tác nhân AI"],
                        "body": "**AI Agent** là hệ thống tự hành.\n- Điểm 1\n- Điểm 2"}])
    monkeypatch.setattr("secondbrain.llm.complete", lambda *a, **k: fake)
    monkeypatch.setattr("secondbrain.wikilink.run", lambda *a, **k: {"links": 0})

    rep = concepts.grow_concepts(radar, personal, cap=5, dry_run=False)

    assert "AI Agent" in rep["created"]
    # Vault cá nhân: trang concept ĐẦY ĐỦ, draft, có alias.
    post = frontmatter.load(personal / "_Wiki" / "AI Agent.md")
    assert post.get("type") == "concept" and post.get("status") == "draft"
    assert "Tác nhân AI" in (post.get("aliases") or [])
    assert "hệ thống tự hành" in post.content
    # Kho radar: STUB trỏ obsidian:// về bộ não cá nhân.
    stub = (radar / "_Wiki" / "AI Agent.md").read_text(encoding="utf-8")
    assert "obsidian://open" in stub and "vault=vault" in stub


def test_grow_concepts_dry_run_creates_nothing(tmp_path: Path):
    radar, personal = _setup(tmp_path)
    _radar_topic(radar / "_Wiki", "Radar — X", "Nội dung.")
    rep = concepts.grow_concepts(radar, personal, dry_run=True)
    assert rep["dry_run"] and rep["created"] == []
    assert not (personal / "_Wiki" / "AI Agent.md").exists()


def test_grow_concepts_skips_existing(tmp_path: Path, monkeypatch):
    radar, personal = _setup(tmp_path)
    _radar_topic(radar / "_Wiki", "Radar — RAG", "RAG là kỹ thuật truy hồi.")
    (personal / "_Wiki" / "RAG.md").write_text(
        frontmatter.dumps(frontmatter.Post("# RAG\n\nĐã có sẵn.", type="concept")),
        encoding="utf-8",
    )
    monkeypatch.setattr("secondbrain.llm.complete",
                        lambda *a, **k: json.dumps([{"title": "RAG", "aliases": [], "body": "x"}]))
    monkeypatch.setattr("secondbrain.wikilink.run", lambda *a, **k: {})
    rep = concepts.grow_concepts(radar, personal, dry_run=False)
    assert "RAG" not in rep["created"]        # đã có trang → không tạo lại
