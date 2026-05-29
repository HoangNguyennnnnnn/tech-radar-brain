"""CLI `sb` — cửa vào mọi thao tác Second Brain.

Phase 0/1 (done): `init`, `validate`.
Phase 2 (done)  : `tag`, `link`, `digest`.
Phase 3 (stub)  : `extract`, `graph build|communities`, `ask`  — xem CLAUDE.md.
Phase 4 (stub)  : `measure`.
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
persona_app = typer.Typer(no_args_is_help=True, help="Persona synthesis (Phase 13)")
benchmark_app = typer.Typer(no_args_is_help=True, help="Evaluation benchmark (Phase 15)")
capture_app = typer.Typer(no_args_is_help=True, help="Passive capture (Phase 17)")
app.add_typer(graph_app, name="graph")
app.add_typer(persona_app, name="persona")
app.add_typer(benchmark_app, name="benchmark")
app.add_typer(capture_app, name="capture")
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


# ── Phase 2 (MVP) ─────────────────────────────────────────────────────────────
@app.command()
def tag(
    note_path: str = typer.Argument(None, help="Đường dẫn note (bỏ trống nếu dùng --inbox)"),
    inbox: bool = typer.Option(False, "--inbox", help="Gợi ý tag cho mọi note trong 00_Inbox"),
    apply: bool = typer.Option(False, "--apply", help="Ghi tag gợi ý vào frontmatter ngay"),
) -> None:
    """Gợi ý 3–5 tag cho note dựa trên tag-set hiện có của vault (LLM)."""
    from .tagging import apply_tags, collect_tags, suggest_tags

    vault = get_settings().vault_path
    existing_tags = collect_tags(vault)

    notes_to_tag = []
    if inbox:
        inbox_dir = vault / "00_Inbox"
        notes_to_tag = list(vault_io.iter_notes(inbox_dir)) if inbox_dir.is_dir() else []
        if not notes_to_tag:
            console.print("[yellow]00_Inbox/ trống hoặc không tồn tại.[/]")
            return
    elif note_path:
        p = Path(note_path)
        if not p.exists():
            console.print(f"[red]Không tìm thấy: {note_path}[/]")
            raise typer.Exit(1)
        notes_to_tag = [vault_io.load_note(p)]
    else:
        console.print("[yellow]Cần truyền đường dẫn note hoặc dùng --inbox.[/]")
        raise typer.Exit(1)

    for n in notes_to_tag:
        console.rule(f"[bold]{n.title}[/]")
        try:
            suggestions = suggest_tags(n, existing_tags)
        except Exception as e:
            console.print(f"[red]Lỗi LLM: {_llm_hint(e)}[/]")
            continue

        if not suggestions:
            console.print("[dim]LLM không trả về gợi ý.[/]")
            continue

        tbl = Table("Tag gợi ý", "Lý do", show_header=True)
        for s in suggestions:
            tbl.add_row(f"[cyan]{s.tag}[/]", s.reason)
        console.print(tbl)

        if apply:
            apply_tags(n, [s.tag for s in suggestions])
            console.print(f"[green]✓ Đã cập nhật frontmatter: {n.path.name}[/]")


@app.command()
def link(note_path: str = typer.Argument(..., help="Đường dẫn note cần gợi ý liên kết")) -> None:
    """Gợi ý note liên quan qua embedding cosine, phân loại link mạnh/yếu."""
    from .linking import find_related

    p = Path(note_path)
    if not p.exists():
        console.print(f"[red]Không tìm thấy: {note_path}[/]")
        raise typer.Exit(1)

    note = vault_io.load_note(p)
    vault = get_settings().vault_path

    with console.status("Đang embed vault..."):
        try:
            results = find_related(note, vault)
        except Exception as e:
            console.print(f"[red]Lỗi embedding: {e}[/]")
            raise typer.Exit(1) from e

    if not results:
        console.print("[dim]Không tìm thấy note liên quan (ngưỡng cosine chưa đạt).[/]")
        return

    tbl = Table("Strength", "Note", "Cosine", show_header=True)
    for r in results:
        colour = "green" if r.strength == "strong" else "yellow"
        tbl.add_row(
            f"[{colour}]{r.strength}[/]",
            r.note.title,
            f"{r.similarity:.4f}",
        )
    console.print(tbl)


@app.command()
def digest(week: str = typer.Option(None, "--week", help="ISO week, vd 2026-W22")) -> None:
    """Tóm tắt 00_Inbox/ → tạo note Weekly Digest trong 03_Resources/."""
    from .digest import current_week, generate_digest, load_inbox_notes, save_digest

    vault = get_settings().vault_path
    w = week or current_week()
    notes = load_inbox_notes(vault)

    if not notes:
        console.print("[yellow]00_Inbox/ trống — không có gì để digest.[/]")
        return

    console.print(f"Đang tóm tắt [bold]{len(notes)}[/] note trong Inbox ({w})...")
    try:
        body = generate_digest(notes, w)
    except Exception as e:
        console.print(f"[red]Lỗi LLM: {_llm_hint(e)}[/]")
        raise typer.Exit(1) from e

    out = save_digest(body, w, vault)
    console.print(f"[green]✓ Đã lưu: {out.relative_to(vault)}[/]")
    console.print("\n" + body[:600] + ("..." if len(body) > 600 else ""))


# ── Phase 3 (PKG / GraphRAG) ──────────────────────────────────────────────────
@app.command()
def extract(
    note_path: str = typer.Argument(None, help="Đường dẫn note (bỏ trống nếu dùng --all)"),
    all_: bool = typer.Option(False, "--all", help="Trích cho toàn vault"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Chỉ in triples, không ghi Neo4j"),
) -> None:
    """Preview semantic triples của note (LLM). Dùng --dry-run để kiểm tra trước graph build."""
    from .extract import ALLOWED_NODE_TYPES, ALLOWED_REL_TYPES, preview_triples

    vault = get_settings().vault_path
    notes = _resolve_notes(note_path, all_, vault)
    if notes is None:
        return

    for n in notes:
        console.rule(f"[bold]{n.title}[/]")
        try:
            triples = preview_triples(n)
        except Exception as e:
            console.print(f"[red]Lỗi LLM: {_llm_hint(e)}[/]")
            continue
        if not triples:
            console.print("[dim]Không trích được triple nào.[/]")
            continue
        tbl = Table("Subj", "Subj Type", "Relation", "Obj", "Obj Type", show_header=True)
        for t in triples:
            valid = t.subject_type in ALLOWED_NODE_TYPES and t.relation in ALLOWED_REL_TYPES
            colour = "green" if valid else "red"
            tbl.add_row(t.subject, t.subject_type, f"[{colour}]{t.relation}[/]",
                        t.object_, t.object_type)
        console.print(tbl)
        if not dry_run:
            console.print("[dim](Dùng --dry-run để chỉ xem; `sb graph build` để ghi Neo4j.)[/]")


@graph_app.command("build")
def graph_build(
    note_path: str = typer.Argument(None, help="Đường dẫn note (bỏ trống nếu dùng --all)"),
    all_: bool = typer.Option(False, "--all", help="Build graph cho toàn vault"),
) -> None:
    """Extract triples từ note(s) → upsert vào Neo4j (idempotent)."""
    from rich.progress import track

    from .extract import extract_triples
    from .graph import (
        ensure_constraints,
        get_session,
        prune_orphan_notes,
        upsert_note,
        upsert_triple,
    )

    vault = get_settings().vault_path
    notes = _resolve_notes(note_path, all_, vault)
    if notes is None:
        return

    try:
        with get_session() as session:
            ensure_constraints(session)
            total_triples = 0
            for n in track(notes, description="Building graph..."):
                upsert_note(session, n)
                try:
                    triples = extract_triples(n)
                except Exception as e:
                    console.print(f"[yellow]⚠ {n.title}: {_llm_hint(e)}[/]")
                    continue
                for t in triples:
                    upsert_triple(session, t, n.title)
                total_triples += len(triples)
            # Chỉ prune khi build toàn vault — tránh xoá nhầm khi build 1 note.
            pruned = prune_orphan_notes(session, {n.title for n in notes}) if all_ else 0
        msg = f"[green]✓ {len(notes)} note, {total_triples} triples → Neo4j[/]"
        if pruned:
            msg += f" [dim](prune {pruned} note rác)[/]"
        console.print(msg)
    except Exception as e:
        console.print(f"[red]Neo4j error: {e}[/]")
        console.print("[dim]Kiểm tra `docker compose up -d neo4j` và .env (SB_NEO4J_*).[/]")
        raise typer.Exit(1) from e


@graph_app.command("links")
def graph_links(
    all_: bool = typer.Option(True, "--all/--inbox", help="Toàn vault (mặc định) hay chỉ 00_Inbox"),
) -> None:
    """Phase 20: Dựng graph wikilink kiểu Obsidian (0 LLM, tức thì).

    Tạo cạnh (:Note)-[:LINKS_TO]->(:Note) từ [[wikilink]] trong note.
    Không gọi LLM — rẻ, chạy thường xuyên được.
    """
    from rich.progress import track

    from .graph import ensure_constraints, get_session, upsert_links, upsert_note

    vault = get_settings().vault_path
    notes = _resolve_notes(None, all_, vault)
    if notes is None:
        return

    try:
        with get_session() as session:
            ensure_constraints(session)
            total_links = 0
            for n in track(notes, description="Building wikilink graph..."):
                upsert_note(session, n)
                total_links += upsert_links(session, n)
        console.print(f"[green]✓ {len(notes)} note, {total_links} wikilink → Neo4j (0 LLM)[/]")
    except Exception as e:
        console.print(f"[red]Neo4j error: {e}[/]")
        console.print("[dim]Kiểm tra `docker compose up -d neo4j` và .env (SB_NEO4J_*).[/]")
        raise typer.Exit(1) from e


@graph_app.command("canvas")
def graph_canvas(
    community_id: int = typer.Option(
        None, "--community", help="ID community cụ thể (bỏ trống = tất cả)"
    ),
) -> None:
    """Phase 9B: Tạo Obsidian Canvas cho community(-ies) từ Neo4j → vault/_Meta/Maps/."""
    from .canvas import generate_all_canvases, generate_single_canvas
    from .graph import get_session

    vault = get_settings().vault_path
    try:
        with get_session() as session:
            if community_id is not None:
                out = generate_single_canvas(session, community_id, vault)
                if out:
                    console.print(f"[green]✓ Canvas: {out.relative_to(vault)}[/]")
                else:
                    console.print(f"[red]Community {community_id} không tồn tại.[/]")
            else:
                paths = generate_all_canvases(session, vault)
                if paths:
                    console.print(f"[green]✓ {len(paths)} canvas đã tạo:[/]")
                    for p in paths:
                        console.print(f"  {p.relative_to(vault)}")
                else:
                    console.print(
                        "[yellow]Không có community. Chạy `sb graph communities` trước.[/]"
                    )
    except Exception as e:
        console.print(f"[red]Neo4j error: {e}[/]")
        raise typer.Exit(1) from e


@graph_app.command("communities")
def graph_communities() -> None:
    """Chạy Leiden (GDS) + LLM sinh summary mỗi community → lưu vào Neo4j."""
    from .community import (
        build_gds_projection,
        check_gds,
        drop_gds_projection,
        fetch_communities,
        generate_summary,
        run_leiden,
        save_community_summaries,
    )
    from .graph import get_session

    try:
        with get_session() as session:
            if not check_gds(session):
                console.print("[red]Neo4j GDS plugin chưa cài. Kiểm tra docker-compose.yml.[/]")
                raise typer.Exit(1)

            with console.status("Tạo GDS graph projection..."):
                info = build_gds_projection(session)
            console.print(
                f"Graph: {info['nodeCount']} nodes, {info['relationshipCount']} relationships"
            )
            if info["nodeCount"] == 0:
                console.print("[yellow]Graph trống. Chạy `sb graph build --all` trước.[/]")
                drop_gds_projection(session)
                return

            with console.status("Chạy Leiden algorithm..."):
                n_communities = run_leiden(session)
            console.print(f"Leiden phát hiện {n_communities} communities")

            communities = fetch_communities(session)
            console.print(f"Communities có > 1 node: {len(communities)}")

            for c in communities:
                with console.status(f"LLM sinh summary Community_{c.id}..."):
                    try:
                        c.summary = generate_summary(c)
                    except Exception as e:
                        c.summary = f"(lỗi LLM: {_llm_hint(e)})"

            save_community_summaries(session, communities)
            drop_gds_projection(session)

        console.print(f"[green]✓ {len(communities)} community summaries đã lưu.[/]")
        for c in communities[:3]:
            console.print(f"\n[bold]Community_{c.id}[/] ({', '.join(c.member_names[:4])}...)")
            console.print(c.summary)
    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Lỗi: {e}[/]")
        raise typer.Exit(1) from e


@app.command()
def ask(question: str = typer.Argument(..., help="Câu hỏi ngôn ngữ tự nhiên")) -> None:
    """Hỏi-đáp GraphRAG (local entity search + global community summaries)."""
    from .graph import get_session
    from .query import ask as _ask

    try:
        with get_session() as session:
            with console.status("Đang truy vấn Knowledge Graph..."):
                result = _ask(question, session)
    except Exception as e:
        console.print(f"[red]Neo4j error: {e}[/]")
        console.print("[dim]Kiểm tra `docker compose up -d neo4j` và SB_NEO4J_* trong .env.[/]")
        raise typer.Exit(1) from e

    console.print("\n" + result.answer)
    if result.source_notes:
        console.print(f"\n[dim]Nguồn: {', '.join(result.source_notes)}[/]")


# ── Phase 4 ───────────────────────────────────────────────────────────────────
@app.command()
def measure(
    semantic: bool = typer.Option(
        False, "--semantic",
        help="Bật eval ngữ nghĩa (LLM-as-judge tag quality + blind QA). Tốn LLM call.",
    ),
) -> None:
    """Tính chỉ số đánh giá → docs/measurement-report.md.

    Mặc định chỉ chạy nhóm cấu trúc (proxy, rẻ, không cần LLM).
    Dùng --semantic để chạy thêm LLM-as-judge cho chất lượng tag + GraphRAG.
    """
    from .measure import main as _measure_main

    _measure_main(semantic=semantic)


# ── Phase 5 — Spaced repetition / Contradictions / Insight ───────────────────
@app.command()
def review(
    apply: bool = typer.Option(
        False, "--apply", help="Cập nhật last_reviewed=today cho note được liệt kê"
    ),
) -> None:
    """Liệt kê note đến hạn ôn tập (theo confidence + last_reviewed)."""
    from .review import list_due_in_vault, mark_reviewed

    vault = get_settings().vault_path
    due = list_due_in_vault(vault)
    if not due:
        console.print("[green]✓ Không có note nào đến hạn ôn tập.[/]")
        return

    tbl = Table("Note", "Confidence", "Last reviewed", "Quá hạn", "Chu kỳ", show_header=True)
    for d in due:
        conf = str(d.note.meta.get("confidence") or "medium")
        last = d.last_reviewed.isoformat() if d.last_reviewed else "(chưa)"
        tbl.add_row(d.note.title, conf, last, f"{d.days_overdue} ngày", f"{d.interval_days}d")
    console.print(tbl)
    console.print(f"[bold]{len(due)}[/] note đến hạn.")

    if apply:
        for d in due:
            mark_reviewed(d.note)
        console.print(f"[green]✓ Đã cập nhật last_reviewed cho {len(due)} note.[/]")


@app.command()
def contradictions(
    detect: bool = typer.Option(
        False, "--detect", help="Dùng LLM dò mâu thuẫn mới giữa các note liên quan"
    ),
) -> None:
    """Liệt kê (hoặc dò) các mâu thuẫn trong Knowledge Graph."""
    from .graph import get_session
    from .insight import detect_contradictions, list_existing_contradictions

    vault = get_settings().vault_path
    try:
        with get_session() as session:
            if detect:
                with console.status("LLM đang dò mâu thuẫn..."):
                    new_pairs = detect_contradictions(vault, session)
                console.print(f"[green]✓ Dò xong, phát hiện {len(new_pairs)} cặp mâu thuẫn mới.[/]")
            existing = list_existing_contradictions(session)
    except Exception as e:
        console.print(f"[red]Neo4j error: {e}[/]")
        raise typer.Exit(1) from e

    if not existing:
        console.print("[dim]Chưa có cạnh CONTRADICTS nào trong graph.[/]")
        return
    tbl = Table("Source", "→", "Target", "Lý do", show_header=True)
    for p in existing:
        tbl.add_row(p.src, "[red]CONTRADICTS[/]", p.tgt, p.rationale[:80])
    console.print(tbl)


@app.command()
def insight(
    days: int = typer.Option(14, "--days", help="Khoảng nhìn lại (ngày) cho 'note gần đây'"),
    save: bool = typer.Option(False, "--save", help="Lưu narrative thành note trong _Meta/"),
) -> None:
    """Sinh insight tuần: chủ đề gần đây + cộng đồng + note quá hạn ôn."""
    from .graph import get_session
    from .insight import generate_insight, save_insight

    vault = get_settings().vault_path
    session_cm = None
    try:
        try:
            session_cm = get_session()
            session = session_cm.__enter__()
        except Exception:
            session = None  # không có Neo4j → vẫn chạy được nhưng không có community

        with console.status("LLM đang sinh insight..."):
            try:
                body = generate_insight(vault, session, days=days)
            except Exception as e:
                console.print(f"[red]Lỗi LLM: {_llm_hint(e)}[/]")
                raise typer.Exit(1) from e
    finally:
        if session_cm is not None:
            try:
                session_cm.__exit__(None, None, None)
            except Exception:
                pass

    console.print("\n" + body)
    if save:
        from .digest import current_week
        out = save_insight(body, current_week(), vault)
        console.print(f"\n[green]✓ Đã lưu: {out.relative_to(vault)}[/]")


@app.command()
def filter(
    folder: str = typer.Option(None, "--folder", help="Folder cụ thể (bỏ trống = toàn vault)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi noise_summary vào frontmatter"),
    report: bool = typer.Option(False, "--report", help="In FilterReport chi tiết"),
) -> None:
    """Phase 12: Phân loại và lọc noise trong vault trước khi index Neo4j.

    Mặc định dry-run (không ghi). Dùng --apply để cập nhật frontmatter.
    """
    from .noise_filter import filter_report_to_text, filter_vault

    vault = get_settings().vault_path
    dry_run = not apply

    with console.status("Đang phân loại chunks (LLM)..."):
        try:
            rpt = filter_vault(vault, folder=folder, dry_run=dry_run)
        except Exception as e:
            console.print(f"[red]Lỗi: {e}[/]")
            raise typer.Exit(1) from e

    console.print(filter_report_to_text(rpt))
    if dry_run and rpt.total > 0:
        console.print("[dim](dry-run: không ghi file. Dùng --apply để lưu noise_summary.)[/]")
    elif apply and rpt.noise_summaries:
        console.print(f"[green]✓ Đã ghi noise_summary cho {len(rpt.noise_summaries)} note.[/]")

    if report and rpt.noise_summaries:
        console.rule("[bold]Chi tiết noise summaries[/]")
        for title, summary in rpt.noise_summaries.items():
            console.print(f"\n[bold]{title}[/]\n{summary}")


@app.command()
def decay(
    apply: bool = typer.Option(False, "--apply", help="Ghi memory_strength vào frontmatter"),
) -> None:
    """Phase 16A: Tính memory decay (Ebbinghaus) cho mọi note → đề xuất archive/prune.

    Mặc định dry-run (chỉ báo cáo). Dùng --apply để ghi memory_strength + memory_layer.
    KHÔNG tự move/xoá note — chỉ liệt kê candidates.
    """
    from .decay import decay_report_to_text, run_decay

    vault = get_settings().vault_path
    dry_run = not apply

    rpt = run_decay(vault, dry_run=dry_run)
    if rpt.total == 0:
        console.print("[yellow]Vault trống — không có note nào để decay.[/]")
        return

    console.print(decay_report_to_text(rpt))
    if dry_run:
        console.print("[dim](dry-run: không ghi file. Dùng --apply để lưu memory_strength.)[/]")
    else:
        console.print(f"[green]✓ Đã cập nhật memory_strength cho {rpt.decayed} note.[/]")


@app.command()
def auto_relink(
    dry_run: bool = typer.Option(False, "--dry-run", help="Chỉ xem, không ghi"),
) -> None:
    """Phase 7: Dọn dẹp Inbox — auto-tag + auto-link + auto-move to _Atomic.

    Dùng khi Antigravity agent chạy đêm để tự động sắp xếp orphan notes.
    """
    from .linking import find_related
    from .tagging import apply_tags, collect_tags, suggest_tags

    vault = get_settings().vault_path
    inbox = vault / "00_Inbox"

    if not inbox.is_dir():
        console.print("[yellow]00_Inbox/ không tồn tại.[/]")
        return

    notes = list(vault_io.iter_notes(inbox))
    if not notes:
        console.print("[yellow]00_Inbox/ trống.[/]")
        return

    existing_tags = collect_tags(vault)
    linked = 0
    tagged = 0
    moved = 0

    console.print(f"[bold]Dọn dẹp {len(notes)} note trong Inbox...[/]")

    for note in notes:
        # 1. Auto-tag
        try:
            suggestions = suggest_tags(note, existing_tags)
            if suggestions:
                if not dry_run:
                    apply_tags(note, [s.tag for s in suggestions])
                tagged += 1
        except Exception:
            pass

        # 2. Auto-link
        try:
            related = find_related(note, vault)
            if related and not dry_run:
                # Link top 3 related notes (simple: just add to related field)
                for r in related[:3]:
                    if "related" not in note.meta or note.meta["related"] is None:
                        note.meta["related"] = []
                    if f"[[{r.note.title}]]" not in str(note.meta["related"]):
                        note.meta["related"].append(f"[[{r.note.title}]]")
                linked += 1
        except Exception:
            pass

        # 3. Auto-move single-concept notes to _Atomic
        is_single_concept = (
            len(note.body.strip()) < 500 and
            "type/concept" in note.tags and
            note.meta.get("status") == "draft"
        )
        if is_single_concept and not dry_run:
            atomic_dir = vault / "_Atomic"
            atomic_dir.mkdir(exist_ok=True)
            new_path = atomic_dir / note.path.name
            note.meta["status"] = "evergreen"
            vault_io.save_note(note, new_path)
            vault_io.delete_note(note.path)
            moved += 1

    console.print(
        f"\n[green]✓ Dọn dẹp xong:[/] {tagged} tagged, {linked} linked, {moved} moved"
    )
    if dry_run:
        console.print("[dim](--dry-run mode, không ghi gì cả)[/]")


# ── Phase 13 — Persona synthesis ─────────────────────────────────────────────

@persona_app.command("build")
def persona_build(
    save: bool = typer.Option(False, "--save", help="Lưu vào _Meta/Persona_Profile.md"),
    owner: str = typer.Option("the user", "--owner", help="Tên chủ vault"),
) -> None:
    """Quét vault → trích persona signals → tổng hợp PersonaProfile (LLM)."""
    from .persona import build_persona

    vault = get_settings().vault_path
    with console.status("LLM đang trích persona signals..."):
        try:
            profile = build_persona(vault, save=save, owner_name=owner)
        except Exception as e:
            console.print(f"[red]Lỗi: {_llm_hint(e)}[/]")
            raise typer.Exit(1) from e

    console.print(profile.to_markdown())
    if save:
        console.print(
            f"[green]✓ Đã lưu _Meta/Persona_Profile.md ({profile.source_note_count} note)[/]"
        )


@persona_app.command("show")
def persona_show() -> None:
    """Đọc PersonaProfile hiện tại từ _Meta/Persona_Profile.md."""
    from .persona import load_persona

    vault = get_settings().vault_path
    profile = load_persona(vault)
    if not profile:
        console.print("[yellow]Chưa có Persona Profile. Chạy `sb persona build --save`.[/]")
        return
    console.print(profile.to_markdown())


@persona_app.command("system-prompt")
def persona_system_prompt() -> None:
    """In system prompt sẽ được inject vào query."""
    from .persona import load_persona

    vault = get_settings().vault_path
    profile = load_persona(vault)
    if not profile:
        console.print("[yellow]Chưa có Persona Profile. Chạy `sb persona build --save`.[/]")
        return
    console.print(profile.to_system_prompt())


# ── Phase 15 — Benchmark ──────────────────────────────────────────────────────

@benchmark_app.command("generate")
def benchmark_generate(
    n: int = typer.Option(2, "--n", help="Số Q&A mỗi note"),
) -> None:
    """Sinh Q&A pairs từ vault (lưu docs/benchmark_qa.jsonl)."""
    from .benchmark import generate_qa_pairs, save_qa_pairs

    vault = get_settings().vault_path
    with console.status("LLM đang sinh Q&A pairs..."):
        try:
            pairs = generate_qa_pairs(vault, n_per_note=n)
        except Exception as e:
            console.print(f"[red]Lỗi: {_llm_hint(e)}[/]")
            raise typer.Exit(1) from e

    out = save_qa_pairs(pairs)
    console.print(f"[green]✓ {len(pairs)} Q&A pairs → {out}[/]")


@benchmark_app.command("run")
def benchmark_run(
    no_persona: bool = typer.Option(False, "--no-persona"),
    no_filter: bool = typer.Option(False, "--no-filter"),
) -> None:
    """Chạy benchmark evaluation (cần Neo4j online)."""
    from .benchmark import load_qa_pairs, run_benchmark, save_report
    from .graph import get_session

    vault = get_settings().vault_path
    qa_pairs = load_qa_pairs()
    if not qa_pairs:
        console.print("[yellow]Chưa có Q&A. Chạy `sb benchmark generate` trước.[/]")
        return

    try:
        with get_session() as session:
            with console.status("Đang chạy evaluation..."):
                report = run_benchmark(
                    qa_pairs,
                    session,
                    vault,
                    use_persona=not no_persona,
                    use_noise_filter=not no_filter,
                )
    except Exception as e:
        console.print(f"[red]Neo4j / LLM error: {e}[/]")
        raise typer.Exit(1) from e

    from .benchmark import format_report
    console.print(format_report(report))
    out = save_report(report, vault)
    console.print(f"[green]✓ Report: {out}[/]")


@benchmark_app.command("report")
def benchmark_report() -> None:
    """In docs/benchmark-report.md."""
    report_path = Path("docs") / "benchmark-report.md"
    if not report_path.exists():
        console.print("[yellow]Chưa có report. Chạy `sb benchmark run`.[/]")
        return
    console.print(report_path.read_text(encoding="utf-8"))


# ── Phase 17 — Passive capture ────────────────────────────────────────────────

@capture_app.command("url")
def capture_url(
    url: str = typer.Argument(..., help="URL trang web cần capture"),
    no_save: bool = typer.Option(False, "--no-save", help="Chỉ xem, không lưu vào vault"),
) -> None:
    """Fetch web page → strip HTML → (noise gate) → note trong 00_Inbox/."""
    from .capture import capture_from_url

    vault = get_settings().vault_path
    with console.status(f"Đang fetch {url}..."):
        try:
            result = capture_from_url(url, vault, save=not no_save)
        except Exception as e:
            console.print(f"[red]Lỗi fetch: {e}[/]")
            raise typer.Exit(1) from e

    if result.saved_path:
        console.print(f"[green]✓ Đã lưu: {result.saved_path}[/]")
    else:
        console.print(f"[bold]{result.title}[/]\n\n{result.content[:600]}...")


@capture_app.command("commit")
def capture_commit(
    message: str = typer.Argument(..., help="Commit message"),
    repo: str = typer.Option("", "--repo", help="Tên repo"),
) -> None:
    """Git commit message → Decision note trong 00_Inbox/."""
    from .capture import capture_from_commit

    vault = get_settings().vault_path
    result = capture_from_commit(message, vault, repo=repo)
    console.print(f"[green]✓ Đã lưu: {result.saved_path}[/]")


@capture_app.command("rss")
def capture_rss(
    feeds: list[str] = typer.Argument(..., help="Danh sách feed URL (cách nhau bởi space)"),
    max_items: int = typer.Option(10, "--max", help="Số item tối đa mỗi feed"),
) -> None:
    """Fetch RSS/Atom feeds → note mỗi item trong 00_Inbox/."""
    from .capture import capture_from_rss

    vault = get_settings().vault_path
    with console.status("Đang fetch feeds..."):
        try:
            results = capture_from_rss(feeds, vault, max_items=max_items)
        except Exception as e:
            console.print(f"[red]Lỗi: {e}[/]")
            raise typer.Exit(1) from e

    console.print(f"[green]✓ {len(results)} item đã capture từ {len(feeds)} feed.[/]")
    for r in results[:10]:
        console.print(f"  • {r.title}")


@capture_app.command("meeting")
def capture_meeting(
    transcript_file: str = typer.Argument(..., help="File transcript (.txt/.md)"),
    title: str = typer.Option("", "--title", help="Tiêu đề meeting"),
) -> None:
    """Meeting transcript file → causal extract → Meeting note trong 00_Inbox/."""
    from .capture import capture_from_transcript

    p = Path(transcript_file)
    if not p.exists():
        console.print(f"[red]Không tìm thấy: {transcript_file}[/]")
        raise typer.Exit(1)

    text = p.read_text(encoding="utf-8")
    vault = get_settings().vault_path
    with console.status("Đang trích causal chains..."):
        result = capture_from_transcript(text, vault, title=title)
    console.print(f"[green]✓ Đã lưu: {result.saved_path}[/]")


def _resolve_notes(
    note_path: str | None, all_: bool, vault: Path
) -> list[vault_io.Note] | None:
    """Trả về danh sách Note cần xử lý, hoặc None nếu thiếu tham số."""
    if note_path:
        p = Path(note_path)
        if not p.exists():
            console.print(f"[red]Không tìm thấy: {note_path}[/]")
            return None
        return [vault_io.load_note(p)]
    if all_:
        notes = list(vault_io.iter_notes(vault))
        if not notes:
            console.print("[yellow]Vault không có note nào.[/]")
        return notes
    console.print("[yellow]Cần truyền đường dẫn note hoặc dùng --all.[/]")
    return None


def _llm_hint(e: Exception) -> str:
    """Thông báo gợi ý thân thiện khi LLM lỗi xác thực."""
    msg = str(e).lower()
    if any(k in msg for k in ("api key", "authentication", "401", "invalid key")):
        return "API key chưa đúng. Kiểm tra SB_LLM_MODEL và key tương ứng trong .env."
    return str(e)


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
