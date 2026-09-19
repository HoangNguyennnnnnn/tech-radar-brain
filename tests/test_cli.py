"""Test lớp CLI (cli.py) — phần trình bày không phụ thuộc vault."""

from __future__ import annotations

from rich.console import Console
from secondbrain import cli


def test_wikilink_titles_survive_rich_markup():
    # '[qmd]' trông như thẻ style Rich → in thô ra '[]'. _wl phải escape để giữ nguyên [[qmd]].
    con = Console(width=80, record=True)
    con.print(f"[yellow]gộp[/] {cli._wl('qmd')} ← {cli._wl('A [b] c')}")
    assert con.export_text().strip() == "gộp [[qmd]] ← [[A [b] c]]"
