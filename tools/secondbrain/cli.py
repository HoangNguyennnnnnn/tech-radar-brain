"""CLI `sb` — cửa vào mọi thao tác Second Brain.

Phase 0/1 (đã chạy được): `init`, `validate`.
Phase 2 (MVP)            : `tag`, `link`, `digest`   — stub, xem CLAUDE.md.
Phase 3 (PKG/GraphRAG)   : `extract`, `graph build|communities`, `ask` — stub.
Phase 4                  : `measure` — stub.
"""

from __future__ import annotations

import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from . import vault_io
from .config import get_settings

app = typer.Typer(no_args_is_help=True, add_completion=False, help="Second Brain CLI (sb)")
graph_app = typer.Typer(no_args_is_help=True, help="PKG / Neo4j (Phase 3)")
app.add_typer(graph_app, name="graph")
console = Console()

PARA_DIRS = [
    "00_Inbox",
    "01_Projects",
    "02_Areas",
    "03_Resources",
    "04_Archives",
    "_Atomic",
    "_Templates",
    "_Meta",
]


def _todo(cmd: str, phase: int) -> None:
    console.print(
        f"[yellow]`sb {cmd}` thuộc Phase {phase} — chưa triển khai. "
        f"Xem lộ trình & task con trong CLAUDE.md.[/]"
    )
    raise typer.Exit(code=0)


# ── Phase 0/1 ────────────────────────────────────────────────────────────────
@app.command()
def init(create: bool = typer.Option(False, "--create", help="Tạo các thư mục còn thiếu")) -> None:
    """Kiểm tra (và tùy chọn tạo) cấu trúc vault PARA + _Atomic."""
    vault = get_settings().vault_path
    table = Table("Thư mục", "Trạng thái")
    missing: list[Path] = []
    for d in PARA_DIRS:
        p = vault / d
        if p.is_dir():
            table.add_row(d, "[green]OK[/]")
        else:
            missing.append(p)
            table.add_row(d, "[red]thiếu[/]")
    console.print(table)

    if missing and create:
        for p in missing:
            p.mkdir(parents=True, exist_ok=True)
            (p / ".gitkeep").touch()
        console.print(f"[green]Đã tạo {len(missing)} thư mục.[/]")
    elif missing:
        console.print("[yellow]Chạy lại với --create để tạo thư mục còn thiếu.[/]")


@app.command()
def validate() -> None:
    """Kiểm tra YAML frontmatter của mọi note trong vault."""
    vault = get_settings().vault_path
    if not vault.is_dir():
        console.print(f"[red]Không thấy vault tại {vault}. Chạy `sb init --create` trước.[/]")
        raise typer.Exit(code=1)

    total = bad = 0
    for note in vault_io.iter_notes(vault):
        total += 1
        issues = vault_io.validate_frontmatter(note)
        if issues:
            bad += 1
            rel = note.path.relative_to(vault)
            console.print(f"[red]✗[/] {rel}")
            for i in issues:
                console.print(f"    - {i}")

    if bad == 0:
        console.print(f"[green]✓ {total} note hợp lệ.[/]")
    else:
        console.print(f"[red]{bad}/{total} note lỗi schema.[/]")
        raise typer.Exit(code=1)


# ── Phase 2 (MVP) — stub ──────────────────────────────────────────────────────
@app.command()
def tag(
    note: str = typer.Argument(None, help="Đường dẫn note (bỏ trống nếu dùng --inbox)"),
    inbox: bool = typer.Option(False, "--inbox", help="Gợi ý tag cho mọi note trong 00_Inbox"),
) -> None:
    """Gợi ý 3–5 tag cho note dựa trên tag-set hiện có của vault (LLM)."""
    _todo("tag", 2)


@app.command()
def link(note: str = typer.Argument(..., help="Đường dẫn note cần gợi ý liên kết")) -> None:
    """Gợi ý note liên quan qua embedding (cosine), phân loại link mạnh/yếu."""
    _todo("link", 2)


@app.command()
def digest(week: str = typer.Option(None, "--week", help="ISO week, vd 2026-W22")) -> None:
    """Tóm tắt 00_Inbox cuối tuần → tạo note Weekly Digest."""
    _todo("digest", 2)


# ── Phase 3 (PKG/GraphRAG) — stub ─────────────────────────────────────────────
@app.command()
def extract(
    note: str = typer.Argument(None),
    all_: bool = typer.Option(False, "--all", help="Trích cho toàn vault"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Chỉ in triples, không ghi DB"),
) -> None:
    """Trích semantic triples từ note (LLMGraphTransformer)."""
    _todo("extract", 3)


@graph_app.command("build")
def graph_build() -> None:
    """Upsert triples vào Neo4j (idempotent)."""
    _todo("graph build", 3)


@graph_app.command("communities")
def graph_communities() -> None:
    """Chạy Leiden community detection + sinh summary mỗi cluster."""
    _todo("graph communities", 3)


@app.command()
def ask(question: str = typer.Argument(..., help="Câu hỏi ngôn ngữ tự nhiên")) -> None:
    """Hỏi-đáp GraphRAG (local + global search), trả lời kèm note nguồn."""
    _todo("ask", 3)


# ── Phase 4 — stub ────────────────────────────────────────────────────────────
@app.command()
def measure() -> None:
    """Tính 5 chỉ số đánh giá → docs/measurement-report.md."""
    _todo("measure", 4)


def main() -> None:
    # Console Windows mặc định là cp1252, không encode được tiếng Việt → ép UTF-8.
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            try:
                stream.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
            except (AttributeError, ValueError):
                pass
    app()


if __name__ == "__main__":
    main()
