"""Test auto-grow concept pages (mock LLM + autolink — không cần mạng/model)."""

from __future__ import annotations

import json
from pathlib import Path

import frontmatter
from secondbrain import concepts, wiki


def _radar_topic(radar_wiki: Path, title: str, body: str) -> None:
    post = frontmatter.Post(body, tags=["type/radar"])
    (radar_wiki / f"{title}.md").write_text(frontmatter.dumps(post), encoding="utf-8")


def _setup(tmp_path: Path) -> tuple[Path, Path]:
    radar, personal = tmp_path / "radar-vault", tmp_path / "vault"
    (radar / "_Wiki").mkdir(parents=True)
    (personal / "_Wiki").mkdir(parents=True)
    return radar, personal


ARTICLE = "An intelligent agent (AI agent) is an entity that perceives its environment. " * 30


def _fake_capture(calls: list[str], *, missing: bool = False):
    """capture_from_url giả: ghi note thô vào 00_Inbox (không mạng); missing → 404."""
    from secondbrain.capture import CaptureResult

    def fake(url: str, vault: Path, save: bool = True) -> CaptureResult:
        calls.append(url)
        if missing:
            raise RuntimeError("404")
        inbox = Path(vault) / "00_Inbox"
        inbox.mkdir(exist_ok=True)
        fp = inbox / "2026-10-03_Intelligent_agent_-_Wikipedia.md"
        fp.write_text(f"---\nsource: {url}\n---\n# Intelligent agent\n\n{ARTICLE}\n",
                      encoding="utf-8")
        return CaptureResult("Intelligent agent", "", url, str(fp))
    return fake


def _fake_llm(prompts: list[str]):
    def fake(prompt: str, **k) -> str:
        prompts.append(prompt)
        if "NGUỒN (" in prompt:                    # bước 2: viết từ nguồn
            return "**AI Agent** là hệ thống tự hành.\n- Điểm 1\n- Điểm 2"
        if "JSON object" in prompt:                # reground: tên khái niệm → bài Wikipedia
            return json.dumps({"AI Agent": "Intelligent agent"})
        return json.dumps([{"title": "AI Agent", "aliases": ["Tác nhân AI"],
                            "wikipedia": "Intelligent agent"}])
    return fake


def test_grow_concepts_creates_personal_full_and_radar_stub(tmp_path: Path, monkeypatch):
    radar, personal = _setup(tmp_path)
    _radar_topic(radar / "_Wiki", "Radar — Tác nhân AI tự trị", "AI Agent đang bùng nổ.")

    calls: list[str] = []
    prompts: list[str] = []
    monkeypatch.setattr("secondbrain.capture.capture_from_url", _fake_capture(calls))
    monkeypatch.setattr("secondbrain.llm.complete", _fake_llm(prompts))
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
    # Cả 2 có `summary` (câu đầu định nghĩa) → lint không báo thiếu meta;
    # stub không bị báo provenance yếu.
    for v in (personal, radar):
        post = frontmatter.load(v / "_Wiki" / "AI Agent.md")
        assert post.get("summary") == "AI Agent là hệ thống tự hành."
    lint = wiki.lint(radar)
    assert "AI Agent" not in lint.missing_meta and "AI Agent" not in lint.weak_support
    # Trang đầy đủ CÓ NGUỒN: bài Wikipedia đã capture, LLM viết từ chính bài đó.
    assert calls == ["https://en.wikipedia.org/wiki/Intelligent_agent"]
    assert frontmatter.load(personal / "_Wiki" / "AI Agent.md").get("sources") == [
        "2026-10-03_Intelligent_agent_-_Wikipedia"]
    assert "perceives its environment" in prompts[-1]
    assert "AI Agent" not in wiki.lint(personal).weak_support
    # Hub khái niệm: stub có inbound link ngay cả khi tin radar chỉ nhắc trong heading/link.
    hub = (radar / "_Wiki" / f"{concepts.HUB_TITLE}.md").read_text(encoding="utf-8")
    assert "- [[AI Agent]] — AI Agent là hệ thống tự hành." in hub
    assert "AI Agent" not in lint.orphans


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
    calls: list[str] = []
    monkeypatch.setattr("secondbrain.capture.capture_from_url", _fake_capture(calls))
    monkeypatch.setattr("secondbrain.llm.complete", lambda *a, **k: json.dumps(
        [{"title": "RAG", "aliases": [], "wikipedia": "Retrieval-augmented generation"}]))
    monkeypatch.setattr("secondbrain.wikilink.run", lambda *a, **k: {})
    rep = concepts.grow_concepts(radar, personal, dry_run=False)
    assert "RAG" not in rep["created"] and calls == []   # đã có trang → không tạo, không tải


def test_grow_concepts_skips_concept_without_wikipedia_article(tmp_path: Path, monkeypatch):
    # Không lấy được bài → KHÔNG tạo trang (trước đây LLM viết từ "kiến thức sẵn", sources: []).
    radar, personal = _setup(tmp_path)
    _radar_topic(radar / "_Wiki", "Radar — X", "AI Agent đang bùng nổ.")
    monkeypatch.setattr("secondbrain.capture.capture_from_url", _fake_capture([], missing=True))
    monkeypatch.setattr("secondbrain.llm.complete", _fake_llm([]))
    monkeypatch.setattr("secondbrain.wikilink.run", lambda *a, **k: {})
    rep = concepts.grow_concepts(radar, personal, dry_run=False)
    assert rep["created"] == [] and not (personal / "_Wiki" / "AI Agent.md").exists()


def test_grounding_rejects_off_topic_article():
    # Ca thật: LLM map 'Enterprise AI' → bài 'Enterprise software' (không nói về AI).
    lead = "Enterprise software is computer software used to satisfy the needs of an organization."
    assert not concepts._about(["Enterprise AI", "AI doanh nghiệp"], lead)
    assert concepts._about(["Học tăng cường", "Reinforcement Learning"],
                           "Reinforcement learning (RL) is an area of machine learning.")
    # Hộp điều hướng 'Part of a series on AI' (dòng ngắn) không được tính là nói về chủ đề.
    navbox = "Part of a series on\nArtificial intelligence (AI)\nAI safety\nIntelligent agent\n"
    assert not concepts._about(["An toàn AI", "AI Safety"], navbox + lead)


def test_article_text_drops_leading_navbox():
    body = ("Part of a series on\nArtificial intelligence (AI)\nApplications\nArt Music\n"
            "Bioinformatics\nDeepfake\n"
            "Computer vision tasks include methods for acquiring, processing, analyzing, and "
            "understanding digital images.\nComputer vision is also used in fashion eCommerce.")
    text = concepts._article_text(body)
    assert text.startswith("Computer vision tasks") and "Deepfake" not in text


def test_reground_gives_unsourced_auto_concept_a_source_and_keeps_related(
        tmp_path: Path, monkeypatch):
    _, personal = _setup(tmp_path)
    wiki.write_page(personal, "RAG", "Truy hồi.", tags=["type/concept"])
    wiki.write_page(personal, "AI Agent", "Viết từ kiến thức sẵn.\n\n## Liên quan\n- [[RAG]]",
                    tags=["type/concept", "auto-concept"], aliases=["Tác nhân AI"])
    assert concepts.reground_concepts(personal)["pending"] == ["AI Agent"]   # DRY-RUN
    monkeypatch.setattr("secondbrain.capture.capture_from_url", _fake_capture([]))
    monkeypatch.setattr("secondbrain.llm.complete", _fake_llm([]))
    rep = concepts.reground_concepts(personal, apply=True)
    assert rep["regrounded"] == ["AI Agent"]
    post = frontmatter.load(personal / "_Wiki" / "AI Agent.md")
    assert post.get("sources") == ["2026-10-03_Intelligent_agent_-_Wikipedia"]
    assert "kiến thức sẵn" not in post.content and "hệ thống tự hành" in post.content
    assert "[[RAG]]" in post.content and "Tác nhân AI" in post.get("aliases")
    assert concepts.reground_concepts(personal)["pending"] == []             # idempotent
