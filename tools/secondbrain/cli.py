"""CLI `sb` — cửa vào Second Brain (pivot LLM-Wiki, Phase 21).

Surface gọn sau pivot:
  init / validate         — vault scaffold + schema check
  capture url|file|upgrade — nạp nguồn raw vào 00_Inbox/ (immutable sources)
  wiki ingest|query|ask|index|lint — lớp wiki LLM tự bảo trì (_Wiki/)
  radar …  /  eval …      — tin công nghệ (radar-vault) / đo chất lượng truy hồi
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.markup import escape
from rich.table import Table

from . import vault_io
from .config import get_settings

app = typer.Typer(no_args_is_help=True, add_completion=False, help="Second Brain CLI (sb)")
capture_app = typer.Typer(no_args_is_help=True, help="Passive capture → 00_Inbox (raw)")
wiki_app = typer.Typer(no_args_is_help=True, help="LLM-Wiki: ingest/query/lint (_Wiki/)")
radar_app = typer.Typer(no_args_is_help=True, help="Tech-Radar: crawl tin → Brief cơ hội")
eval_app = typer.Typer(no_args_is_help=True, help="Eval: recall · RAGAS · multihop · bench")
app.add_typer(capture_app, name="capture")
app.add_typer(wiki_app, name="wiki")
app.add_typer(radar_app, name="radar")
app.add_typer(eval_app, name="eval")
console = Console()


def _wl(title: str) -> str:
    """`[[title]]` an toàn cho Rich markup — không escape thì '[qmd]' bị nuốt như thẻ style."""
    return escape(f"[[{title}]]")


def _radar_vault() -> Path:
    """Vault cho lệnh `sb radar …`. `.env` thường để SB_VAULT_PATH=vault (vault cá nhân) → lệnh
    radar lặng lẽ chạy nhầm vault (0 ứng viên, bảng rỗng). Quy tắc: SB_VAULT_PATH đã trỏ
    radar-vault → dùng; không thì radar-vault anh em nếu có; không có (repo 1 vault, test) → giữ."""
    v = Path(get_settings().vault_path)
    if v.resolve().name == "radar-vault":
        return v
    sib = v.resolve().parent / "radar-vault"
    return sib if sib.is_dir() else v


def _save_report(text: str, out: str | Path) -> None:
    """Ghi báo cáo markdown (tự tạo thư mục) + in xác nhận."""
    p = Path(out)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    console.print(f"[green]✓ Báo cáo → {out}[/]")


_GOLDEN = typer.Option("docs/eval/golden_qa.jsonl", "--golden", help="Golden set JSONL")


def _golden(path: str) -> list[dict]:
    """Golden set; rỗng/thiếu → in hướng dẫn và trả []."""
    from . import eval as ev

    gold = ev.load_golden(path)
    if not gold:
        console.print(f"[yellow]Golden trống/thiếu ({path}). `sb eval golden` để sinh nháp.[/]")
    return gold


@eval_app.command("raw")
def eval_raw_cmd(
    n: int = typer.Option(40, "--n", help="Số câu probe sinh từ nguồn"),
    out: str = typer.Option("docs/eval/raw-probe-report.md", "--out", help="File báo cáo"),
) -> None:
    """Recall khi hỏi bằng CHỮ CỦA NGUỒN (0 LLM) — chống thiên vị self-test của golden tự sinh."""
    from . import eval as ev

    with console.status("Sinh probe từ note thô + đo trên bản sao vault..."):
        text = ev.raw_probe_report(get_settings().vault_path, n=n)
    console.print(text)
    _save_report(text, out)


@eval_app.command("qa")
def eval_qa_cmd(
    golden: str = _GOLDEN,
    out: str = typer.Option("docs/eval/report.md", "--out", help="File báo cáo"),
) -> None:
    """Recall@k k∈{1,3,5,8} của đường truy hồi PRODUCTION (`query_context`) — 0 LLM."""
    from . import eval as ev

    if not (gold := _golden(golden)):
        return
    with console.status("Đo recall@k trên bản sao vault..."):
        text = ev.retrieval_report(get_settings().vault_path, gold)
    console.print(text)
    _save_report(text, out)


@eval_app.command("multihop")
def eval_multihop_cmd(
    golden: str = _GOLDEN,
    out: str = typer.Option("docs/eval/multihop-report.md", "--out", help="File báo cáo"),
) -> None:
    """A/B bandit vs FIFO cho multi-hop (recall@budget + độ trùng, 0 LLM — arXiv 2510.18633)."""
    from . import eval as ev

    if not (gold := _golden(golden)):
        return
    with console.status("A/B bandit vs FIFO (traverse thuần)..."):
        text = ev.report_multihop(get_settings().vault_path, gold)
    console.print(text)
    _save_report(text, out)


@eval_app.command("ragas")
def eval_ragas_cmd(
    golden: str = _GOLDEN,
    k: int = typer.Option(5, "--k", help="Số context đưa LLM"),
    n: int = typer.Option(0, "--n", help="Giới hạn số câu (0 = tất cả)"),
    judge_model: str = typer.Option("", "--judge-model", help="Model judge (rỗng = SB_LLM_CHEAP)"),
    out: str = typer.Option("docs/eval/ragas-report.md", "--out", help="File báo cáo"),
) -> None:
    """RAGAS native: chấm CÂU TRẢ LỜI (faithfulness · answer relevancy · context precision/recall).

    Cần LLM (~5 call/câu). Chạy trên bản sao vault → vault thật không bị ghi. Chi tiết từng câu →
    <out>.jsonl.
    """
    from . import ragas_eval as rg

    if not (gold := _golden(golden)):
        return
    with console.status("RAGAS: chuẩn bị bản sao vault...") as st:
        res = rg.evaluate(get_settings().vault_path, gold, k=k, limit=n,
                          judge_model=judge_model or None, progress=st.update)
    text = rg.report(res)
    console.print(text)
    _save_report(text, out)
    rows = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in res["rows"])
    Path(out).with_suffix(".jsonl").write_text(rows, encoding="utf-8")


@eval_app.command("longctx")
def eval_longctx_cmd(
    golden: str = _GOLDEN,
    k: int = typer.Option(5, "--k", help="Số trang wiki đưa LLM (nhánh wiki)"),
    n: int = typer.Option(0, "--n", help="Giới hạn số câu (0 = tất cả)"),
    budget: int = typer.Option(120_000, "--budget", help="Ký tự nguồn thô tối đa mỗi câu"),
    judge_model: str = typer.Option("", "--judge-model", help="Model judge (rỗng = SB_LLM_CHEAP)"),
    out: str = typer.Option("docs/eval/longctx-report.md", "--out", help="File báo cáo"),
) -> None:
    """Đối chứng NGỮ CẢNH DÀI: wiki đã biên dịch vs đọc thẳng nguồn thô của trang gold.

    Cần LLM (~3 call/nhánh/câu). Chỉ câu có `answer` tham chiếu + trang gold có nguồn thô; note
    nhạy cảm bị loại. Chạy trên bản sao vault. Chi tiết → <out>.jsonl.
    """
    from . import ragas_eval as rg

    if not (gold := _golden(golden)):
        return
    with console.status("Đối chứng ngữ cảnh dài: chuẩn bị bản sao vault...") as st:
        res = rg.compare_long_context(get_settings().vault_path, gold, k=k, limit=n,
                                      budget=budget, judge_model=judge_model or None,
                                      progress=st.update)
    text = rg.report_long_context(res)
    console.print(text)
    _save_report(text, out)
    rows = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in res["rows"])
    Path(out).with_suffix(".jsonl").write_text(rows, encoding="utf-8")


@eval_app.command("bench")
def eval_bench_cmd(
    n: int = typer.Option(200, "--n", help="Số câu hỏi mỗi bộ"),
    k: int = typer.Option(5, "--k", help="Cutoff recall@k"),
    out: str = typer.Option("docs/eval/bench-public.md", "--out", help="File báo cáo"),
    sets: str = typer.Option("", "--sets", help="Bộ chạy: hotpot,xquad-vi,jsquad-ja (rỗng=tất cả)"),
    rerank: bool = typer.Option(False, "--rerank", help="Thêm arm hybrid+rerank (cross-encoder)"),
) -> None:
    """Benchmark CÔNG KHAI (HotpotQA + XQuAD-vi + JSQuAD-ja) — ablation retrieval, 0 LLM."""
    import os as _os

    from . import eval as ev

    if rerank:
        _os.environ["SB_BENCH_RERANK"] = "1"
    with console.status(f"Benchmark công khai ({n} câu/bộ, tải + embed lô đầu hơi lâu)..."):
        text = ev.report_bench(n=n, k=k, out=out, sets=sets)
    console.print(text)
    console.print(f"[green]✓ Báo cáo → {out}[/]")


@eval_app.command("golden")
def eval_golden_cmd(
    n: int = typer.Option(20, "--n", help="Số câu sinh"),
    out: str = typer.Option("docs/eval/golden_qa.jsonl", "--out", help="File golden JSONL"),
    from_raw: bool = typer.Option(
        False, "--from-raw", help="Hỏi từ NGUỒN THÔ (không thiên vị chữ wiki) thay vì từ trang"),
    seed: int = typer.Option(0, "--seed", help="Hạt ngẫu nhiên (0 = ngẫu nhiên)"),
) -> None:
    """Sinh NHÁP golden set từ vault (LLM đề xuất câu hỏi + gold_notes). Người CHỐT rồi mới eval."""
    from . import eval as ev

    vault = get_settings().vault_path
    with console.status("LLM đang đề xuất câu hỏi từ vault..."):
        items = ev.generate_golden(vault, n=n, from_raw=from_raw, seed=seed or None)
    p = Path(out)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    console.print(f"[green]✓ Thêm {len(items)} câu (status draft) → {out}. Duyệt/sửa rồi eval.[/]")


# LLM-Wiki tối giản: 1 chỗ thả nguồn raw + bộ não wiki + templates tùy chọn.
PARA_DIRS = ["00_Inbox", "_Wiki", "_Templates"]


# ── Phase 0/1 ────────────────────────────────────────────────────────────────
@app.command()
def init(create: bool = typer.Option(False, "--create", help="Tạo các thư mục còn thiếu")) -> None:
    """Kiểm tra (và tùy chọn tạo) cấu trúc vault PARA + _Atomic + _Wiki."""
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
            console.print(f"[red]✗[/] {note.path.relative_to(vault)}")
            for i in issues:
                console.print(f"    - {i}")
    if bad == 0:
        console.print(f"[green]✓ {total} note hợp lệ.[/]")
    else:
        console.print(f"[red]{bad}/{total} note lỗi schema.[/]")
        raise typer.Exit(code=1)


# ── Capture (raw sources) ─────────────────────────────────────────────────────
@capture_app.command("url")
def capture_url(
    url: str = typer.Argument(..., help="URL trang web cần capture"),
    no_save: bool = typer.Option(False, "--no-save", help="Chỉ xem, không lưu"),
) -> None:
    """Fetch web page → strip HTML → note trong 00_Inbox/."""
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


@capture_app.command("upgrade")
def capture_upgrade(
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
    limit: int = typer.Option(0, "--limit", help="Chỉ N note đầu (0 = hết)"),
    refresh: bool = typer.Option(
        False, "--refresh", help="Cả note paper ĐÃ toàn văn: capture lại nếu bản mới giữ được "
        "nhiều dòng BẢNG hơn (note cũ bị dẹt bảng thành chuỗi số)"),
) -> None:
    """Note thô CHỈ có tóm tắt → thử lấy lại TOÀN VĂN (arXiv / PDF publisher / bản mở), nâng cấp
    TẠI CHỖ (giữ tên file). Sau đó: `sb wiki recompile <note> --integrate --re-extract`."""
    from .capture import upgrade_abstract_only

    vault = get_settings().vault_path
    with console.status("Tìm toàn văn cho note chỉ có tóm tắt…"):
        rows = upgrade_abstract_only(vault, apply=apply, limit=limit, refresh=refresh)
    for r in rows:
        if r["action"] in ("upgraded", "would_upgrade"):
            a, b = r["chars"]
            console.print(f"[green]✓[/] {r['path']} · {a:,} → {b:,} ký tự")
        elif r["action"] == "unchanged":
            console.print(f"[dim]= {r['path']} · bản mới không thêm bảng nào[/]")
        elif r["action"] == "still_abstract":
            console.print(f"[yellow]·[/] {r['path']} · vẫn chỉ có tóm tắt (trả phí?)")
        else:
            console.print(f"[red]✗[/] {r['path']} · {r.get('reason', '')}")
    ok = sum(r["action"] in ("upgraded", "would_upgrade") for r in rows)
    console.print(f"{ok}/{len(rows)} note lấy được toàn văn" + ("" if apply else
                  " [dim](DRY-RUN — thêm --apply để ghi)[/]"))


@capture_app.command("file")
def capture_file(
    path: str = typer.Argument(..., help="File .docx / .xlsx / .pptx / .pdf"),
    no_save: bool = typer.Option(False, "--no-save", help="Chỉ xem, không lưu"),
) -> None:
    """Office/PDF file (.docx/.xlsx/.pptx/.pdf) → trích text → note trong 00_Inbox/."""
    from .capture import capture_from_file

    vault = get_settings().vault_path
    try:
        result = capture_from_file(path, vault, save=not no_save)
    except Exception as e:
        console.print(f"[red]Lỗi: {e}[/]")
        raise typer.Exit(1) from e
    if result.saved_path:
        console.print(f"[green]✓ Đã lưu: {result.saved_path}[/]")
    else:
        console.print(f"[bold]{result.title}[/]\n\n{result.content[:600]}...")


# ── Radar (tech news → opportunity brief) ─────────────────────────────────────
@radar_app.command("crawl")
def radar_crawl(
    max_items: int = typer.Option(50, "--max", help="Số item tối đa mỗi feed (0 = không giới hạn)"),
    feeds_file: str = typer.Option("", "--feeds", help="File feed (1 URL/dòng); rỗng = mặc định"),
    no_dedup: bool = typer.Option(False, "--no-dedup", help="Bỏ ledger, nạp lại cả tin cũ"),
    enrich: bool = typer.Option(False, "--enrich", help="Tin thiếu nội dung → fetch bài báo"),
    days: int = typer.Option(7, "--days", help="Chỉ giữ tin đăng trong N ngày (0 = không lọc)"),
    all_topics: bool = typer.Option(
        False, "--all-topics", help="Lấy mọi chủ đề (mặc định CHỈ AI/IT)"
    ),
    concurrency: int = typer.Option(
        5, "--concurrency", help="Số feed tải song song (1 = tuần tự)"
    ),
    report: str = typer.Option("", "--report", help="Ghi bảng sức khoẻ từng nguồn ra file .md"),
    no_rank: bool = typer.Option(
        False, "--no-rank", help="Cách cũ: lấy tin mới nhất mỗi feed, không chấm điểm"),
    offtech: int = typer.Option(
        5, "--offtech",
        help="Số tin kinh doanh/chính sách LỚN NHẤT được nhận mỗi lượt (0 = bỏ hết)"),
    no_tune: bool = typer.Option(
        False, "--no-tune",
        help="Không tự chỉnh: giữ trần gốc, không ghi sổ nguồn, không dò nguồn mới"),
) -> None:
    """Hút tin AI/IT → 00_Inbox (tin MỚI, sát ngày, chỉ AI/IT, 0 LLM, chống lặp).

    Chọn theo ĐIỂM chất lượng (nguồn gốc · loại tin · tín hiệu cộng đồng · số nguồn cùng đưa),
    không theo thứ tự feed. Mỗi lượt ghi sổ từng nguồn → lượt sau tự nới/siết trần, tự thêm nguồn
    hay cho tin tốt, tự bỏ nguồn tự thêm không còn tin tốt (`sb radar sources` để xem)."""
    from . import radar
    from .radar import sources

    vault = _radar_vault()
    feeds = radar.load_feeds(feeds_file or None)
    tune = not no_tune and not no_rank
    base: dict[str, int] = {}
    caps: dict[str, int] = {}
    if tune:
        extra = [u for u in sources.extra_feeds(vault) if u not in feeds]
        feeds = feeds + extra
        base = {**radar.base_caps(feeds), **dict.fromkeys(extra, sources.EXTRA_FEED_CAP)}
        caps = {**dict.fromkeys(extra, sources.EXTRA_FEED_CAP), **sources.tuned_caps(vault, base)}
    with console.status(f"Đang quét {len(feeds)} feed..."):
        rep = radar.crawl(
            vault, feeds=feeds, max_items=max_items, dedup=not no_dedup,
            enrich=enrich, days=days or None, topic_filter=not all_topics,
            concurrency=concurrency, rank=not no_rank, offtech_max=offtech, caps=caps or None,
        )
    console.print(
        f"[green]✓ {rep.new_items} tin mới[/] · bỏ qua {rep.skipped} (đã thấy) · "
        f"{rep.stale} cũ (>{days}d) · {rep.off_topic} lệch chủ đề · "
        f"{rep.offtech} ngoài kỹ thuật · {rep.failed_feeds}/{rep.feeds} feed lỗi"
    )
    for url, r in rep.per_feed.items():
        if r["status"] != "ok":
            console.print(f"  [yellow]⚠ {r['status']}[/]: {url}")
        elif r.get("via"):
            console.print(f"  [cyan]↪ dùng máy chủ dự phòng {r['via']}[/]: {url}")
    evolved = None
    if tune:
        try:                                   # sổ nguồn + tự thêm/bỏ nguồn: lỗi không chặn crawl
            sources.log_run(vault, rep.per_feed)
            evolved = sources.evolve_feeds(vault, radar.load_feeds(feeds_file or None))
            for u in evolved["added"]:
                console.print(f"  [green]+ nguồn mới tự thêm[/]: {u}")
            for u in evolved["dropped"]:
                console.print(f"  [yellow]− bỏ nguồn tự thêm (hết tin tốt)[/]: {u}")
        except Exception as e:  # noqa: BLE001
            console.print(f"  [yellow]tự chỉnh nguồn bỏ qua ({e})[/]")
    if report:
        text = radar.feed_table(rep)
        if tune:
            text += sources.render_tuning(vault, feeds, base, caps, evolved=evolved)
        Path(report).write_text(text, encoding="utf-8")
    for t in rep.titles[:15]:
        console.print(f"  • {t}")


@radar_app.command("sources")
def radar_sources_cmd() -> None:
    """Xem bot đang tự chỉnh nguồn thế nào (0 LLM, 0 mạng): trần từng nguồn, nguồn chết nhiều
    ngày, nguồn tự thêm, trang hay cho tin tốt mà chưa theo dõi."""
    from . import radar
    from .radar import sources

    vault = _radar_vault()
    feeds = radar.load_feeds(None)
    extra = [u for u in sources.extra_feeds(vault) if u not in feeds]
    base = {**radar.base_caps(feeds), **dict.fromkeys(extra, sources.EXTRA_FEED_CAP)}
    caps = sources.tuned_caps(vault, base)
    cands = sources.candidate_sites(vault, feeds + extra)
    console.print(sources.render_tuning(
        vault, feeds + extra, base, caps, evolved={"candidates": cands}), markup=False)


@radar_app.command("enrich")
def radar_enrich(
    min_len: int = typer.Option(400, "--min", help="Tin ngắn hơn N ký tự → fetch lại bài gốc"),
    limit: int = typer.Option(0, "--limit", help="Chỉ xử lý N tin gần nhất (0 = tất cả)"),
    force: bool = typer.Option(False, "--force", help="Fetch lại MỌI tin (làm sạch nav/menu cũ)"),
    sleep: float = typer.Option(0.5, "--sleep", help="Nghỉ ngẫu nhiên 0..N giây giữa các fetch"),
) -> None:
    """Bù nội dung: tin nào quá ngắn → fetch lại trang gốc lấy nội dung đầy đủ → ghi 00_Inbox."""
    from . import radar

    vault = _radar_vault()
    with console.status("Đang bù nội dung tin ngắn..."):
        res = radar.enrich_inbox(
            vault, min_len=min_len, limit=limit or None, force=force, sleep_sec=sleep,
        )
    console.print(
        f"[green]✓ bù {res['enriched']}[/] / {res['checked']} tin ngắn · {res['failed']} lỗi fetch"
    )


@radar_app.command("notes")
def radar_notes(
    limit: int = typer.Option(
        120, "--limit", help="Tối đa số tin CHƯA tổng hợp lấy từ hàng đợi lượt này (0 = hết)"),
    max_age: int = typer.Option(
        14, "--max-age", help="Chỉ tin nạp trong N ngày (0 = mọi tuổi — tổng hợp bù tồn kho cũ)"),
    no_analyze: bool = typer.Option(False, "--no-analyze", help="Bỏ LLM, chỉ note thô từng tin"),
) -> None:
    """Gom tin CHƯA tổng hợp (hàng đợi: không gom lại tin cũ, xen kẽ nguồn) → topic note."""
    from . import radar

    vault = _radar_vault()
    with console.status("Đang tổng hợp note..."):
        res = radar.synthesize_notes(
            vault, limit=limit, analyze=not no_analyze, max_age_days=max_age)
    q = res.get("queue") or {}
    qline = (f"hàng đợi: lấy {q.get('selected', 0)} tin (arXiv {q.get('selected_arxiv', 0)} · "
             f"GitHub {q.get('selected_github', 0)} · tin {q.get('selected_news', 0)}) · "
             f"còn chờ {q.get('pending_after', 0)} · quá hạn {q.get('expired', 0)}")
    if "error" in res:
        console.print(f"[yellow]{res['error']}[/]\n[dim]{qline}[/]")
        raise typer.Exit(1)
    tag = {"llm": "AI tổng hợp", "raw": "note thô (chưa có key/quota)",
           "idle": "hàng đợi trống — không gọi LLM"}[res["mode"]]
    extra = (
        f" · {res['updated']} cập nhật · {res['archived']} archived · {res['linked']} link"
        f" · {res.get('wikilinks', 0)} wikilink từ-khoá"
        f" · {res.get('assigned', 0)} tin vào chủ đề · {res.get('unassigned', 0)} LLM bỏ sót"
        if res["mode"] == "llm" else ""
    )
    console.print(f"[green]✓ {res['notes']} topic note[/] ({tag}){extra}")
    console.print(f"[dim]{qline}[/]")
    for t in res["titles"][:15]:
        console.print(f"  • {t}")


@radar_app.command("health")
def radar_health_cmd(
    window: int = typer.Option(14, "--window", help="Cửa sổ ngày nạp tin để đo độ phủ"),
    out: str = typer.Option(
        "", "--out", help="Ghi báo cáo markdown ra file (vd docs/radar-health.md)"),
) -> None:
    """Đo 5 bất biến radar (0 LLM): phủ tin theo nguồn · không gom lặp · không trùng chủ đề ·
    nhãn ⚠️ có vấn đề thật. In bảng; `--out` ghi file (nightly ghi đè mỗi đêm)."""
    from . import radar

    vault = _radar_vault()
    h = radar.radar_health(vault, window_days=window)
    md = radar.render_health(h)
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(md, encoding="utf-8")
    console.print(md, markup=False)


@radar_app.command("rekind")
def radar_rekind(
    limit: int = typer.Option(30, "--limit", help="Tối đa N trang/lượt (ngân sách LLM)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thay đổi (mặc định DRY-RUN)"),
) -> None:
    """Trang ⚠️ Vấn đề CŨ (thiếu mục '## Vấn đề') → LLM phán: chỉ là công cụ → hạ nhãn; có vấn đề
    thật → chèn mục Vấn đề. Hội tụ dần theo ngân sách; chạy lại không hỏi trang đã xử lý."""
    from . import radar

    vault = _radar_vault()
    with console.status("LLM phán lại nhãn ⚠️…"):
        rows = radar.rekind_legacy(vault, limit=limit, apply=apply)
    for r in rows:
        if "error" in r:
            console.print(f"[yellow]bỏ qua[/] {r['page']} · {r['error']}")
        else:
            console.print(f"{r['kind']:>9} · {r['problems']} vấn đề · {r['page']}")
    n = sum(1 for r in rows if r.get("kind") == "thông tin")
    console.print(f"{len(rows)} trang xét · {n} hạ nhãn" + ("" if apply else
                  " [dim](DRY-RUN — thêm --apply để ghi)[/]"))


@radar_app.command("conjecture")
def radar_conjecture(
    n: int = typer.Option(8, "--n", help="Số giả thuyết mỗi lượt"),
    focus: str = typer.Option("", "--focus", help="Chỉ xét vấn đề chứa MỌI từ này"),
    rounds: int = typer.Option(2, "--rounds", help="Số vòng đấu cặp Swiss (mỗi trận chấm 2 lượt)"),
    apply: bool = typer.Option(
        False, "--apply", help="LLM viết thẻ + đấu cặp + ghi trang (mặc định DRY-RUN, 0 LLM)"),
    mode: str = typer.Option(
        "pairs", "--mode",
        help="pairs = vấn đề × năng lực chưa nối · transfer = dịch kết quả đã có ở lĩnh vực khác · "
        "typed = dịch kết quả, ghép theo loại lỗi chung (lớp quan hệ)"),
    plan: bool = typer.Option(
        False, "--plan", help="Bộ ý NÊN THỬ trong ngân sách (kiểu ACORN), ghi lại bảng"),
    weeks: float = typer.Option(4.0, "--weeks", help="Ngân sách (tuần) cho --plan"),
    mark: str = typer.Option("", "--mark", help="Giả thuyết cần đổi trạng thái (tên/đoạn tên)"),
    status: str = typer.Option("", "--status", help="đề-xuất | đang-thử | xác-nhận | bác-bỏ"),
    save: str = typer.Option(
        "", "--save", help="File JSON thẻ viết sẵn ({cards, matches} hoặc list thẻ) → kiểm, chấm, "
        "ghi trang + bảng (0 LLM)"),
) -> None:
    """Giả thuyết ý tưởng: VẤN ĐỀ (⚠️ + _meta/problem-seeds.md) × NĂNG LỰC vault chưa nối (hoặc
    dịch kết quả từ lĩnh vực khác) → thẻ kiểm chứng được → điểm + Elo → 'Bảng giả thuyết'.
    --plan / --mark: chọn bộ ý nên thử theo xác suất qua bài thử, phủ vấn đề, thời gian."""
    from . import conjecture

    vault = _radar_vault()
    if save:
        import json

        data = json.loads(Path(save).read_text(encoding="utf-8"))
        cards = data if isinstance(data, list) else data.get("cards") or []
        matches = [] if isinstance(data, list) else data.get("matches") or []
        res = conjecture.save_cards(vault, cards, matches=matches)
        for s in res["saved"]:
            console.print(f"[green]✓[/] {_wl(s['page'])} · sàng lọc {s['triage']}")
        for r in res["rejected"]:
            errs = escape("; ".join(r["errors"]))
            console.print(f"[red]✗ bỏ thẻ[/] {escape(str(r['id']))}: {errs}")
        for i, r in enumerate(res["ranking"], 1):
            console.print(f"{i:>2}. {_wl(r['page'])} · Elo {r['elo']} · sàng lọc {r['triage']}")
        console.print(f"vault: {vault} → {_wl(conjecture.BOARD_TITLE)}")
        return
    if mark or plan:
        if mark and not status:
            console.print("[red]--mark cần --status (đề-xuất | đang-thử | xác-nhận | bác-bỏ)[/]")
            raise typer.Exit(1)
        res = conjecture.plan_and_write(
            vault, weeks=weeks, updates=[{"page": mark, "status": status}] if mark else None)
        for u in res["updated"]:
            console.print(f"[green]✓[/] {_wl(u['page'])} → {u['status']}")
        for e in res["errors"]:
            console.print(f"[red]✗[/] {escape(str(e['page']))}: {escape(e['error'])}")
        table = Table("#", "Nên thử", "Khả năng qua", "Tuần", "Lợi ích biên")
        for i, r in enumerate(res["try_next"], 1):
            table.add_row(str(i), escape(r["page"].replace(conjecture.PAGE_PREFIX, "")),
                          f"{r['p_pass']:.0%}", f"{r['weeks']:g}", f"{r['gain']:.2f}")
        console.print(table)
        for r in res["in_progress"]:
            console.print(f"đang thử: {escape(r['page'])}")
        if res["explore"]:
            console.print(f"suất ngẫu nhiên: {escape(res['explore']['page'])}")
        cal = res["calibration"]
        console.print(f"Khả năng ≥1 ý qua: {res['p_any_pass']:.0%} · dùng {res['used_weeks']:g}/"
                      f"{res['budget_weeks']:g} tuần · hiệu chỉnh từ {cal['n']} kết quả thật"
                      + (f" → {_wl(res['board'])}" if res["board"] else ""))
        return
    with console.status("Ghép vấn đề × năng lực…" if mode == "pairs" else "Dịch kết quả A → B…"):
        cands = conjecture.generate(vault, mode=mode, n=n, focus=focus)
    if mode == "typed":
        table = Table("id", "Vấn đề (B)", "Kết quả đã có (A)", "Cái hỏng chung · chỉ số", "Sơ bộ")
        for c in cands:
            table.add_row(c.id, escape(c.target_pain[:60]), escape(c.source_result[:70]),
                          escape(", ".join(c.bridge)), f"{c.pre:.2f}")
    elif mode == "transfer":
        table = Table("id", "Vấn đề (B)", "Kết quả đã có (A)", "Lĩnh vực A", "Sơ bộ")
        for c in cands:
            table.add_row(c.id, escape(c.target_pain[:60]), escape(c.source_result[:70]),
                          escape(c.capability.title[:40]), f"{c.pre:.2f}")
    else:
        table = Table("id", "Vấn đề", "Năng lực", "Cầu nối", "Sơ bộ")
        for c in cands:
            table.add_row(c.id, escape(c.problem.title[:60]), escape(c.capability.title[:60]),
                          escape(", ".join(c.bridge)), f"{c.pre:.2f}")
    console.print(table)
    if not apply:
        console.print(f"{len(cands)} ứng viên [dim](vault {escape(str(vault))} · DRY-RUN — "
                      "thêm --apply để LLM viết thẻ)[/]")
        return
    with console.status("LLM viết thẻ + đấu cặp…"):
        out = conjecture.run_llm(vault, cands, rounds=rounds)
    for i, r in enumerate(out["ranking"], 1):
        console.print(f"{i:>2}. {_wl(r['page'])} · Elo {r['elo']} · sàng lọc {r['triage']}")
    for r in out["rejected"]:
        console.print(f"[yellow]bỏ thẻ[/] {r['id']}: {'; '.join(r['errors'])}")
    nxt = out.get("plan", {}).get("try_next") or []
    if nxt:
        console.print("Nên thử tiếp: " + " · ".join(escape(r["page"]) for r in nxt))
    console.print(f"→ {_wl(conjecture.BOARD_TITLE)}")


@radar_app.command("relations")
def radar_relations(
    sample: int = typer.Option(0, "--sample", help="In N quan hệ ngẫu nhiên để soát tay"),
    out: str = typer.Option("", "--out", help="Ghi mọi quan hệ ra file JSON"),
    seed: int = typer.Option(0, "--seed", help="Hạt ngẫu nhiên cho --sample"),
) -> None:
    """Lớp quan hệ có kiểu (0 LLM): Vấn đề —gặp→ Loại lỗi, —đo-bằng→ Chỉ số; Phương pháp
    —khắc-phục→ Loại lỗi, —cải-thiện→ Chỉ số, —trên→ Benchmark. Mỗi quan hệ kèm câu nguồn và cờ
    kiểm số với note thô. Dùng cho `radar conjecture --mode typed`."""
    import json
    import random

    from . import relations as R

    vault = _radar_vault()
    with console.status("Trích quan hệ…"):
        facts = R.extract(vault)
    st = R.stats(facts)
    table = Table("Quan hệ", "Số lượng")
    for k, v in sorted(st["by_relation"].items(), key=lambda kv: -kv[1]):
        table.add_row(k, str(v))
    console.print(table)
    top_f = sorted(st["failure_types"].items(), key=lambda kv: -kv[1])
    console.print("Loại lỗi: " + " · ".join(f"{escape(k)} {v}" for k, v in top_f))
    top_m = sorted(st["metrics"].items(), key=lambda kv: -kv[1])
    console.print("Chỉ số: " + " · ".join(f"{escape(k)} {v}" for k, v in top_m))
    if st["numbers_checked"]:
        console.print(f"Số liệu kiểm với note thô: {st['numbers_verified']}/{st['numbers_checked']}"
                      f" quan hệ khớp ({st['numbers_verified'] / st['numbers_checked']:.0%})")
    if sample:
        rng = random.Random(seed or None)
        for f in rng.sample(facts, min(sample, len(facts))):
            mark = {True: "✓", False: "✗", None: "·"}[f.verified]
            label = escape(f"[{f.relation} → {f.obj}]")  # escape cả ngoặc, kẻo Rich coi là thẻ
            console.print(f"{mark} {label} {escape(f.subject[:50])} | {escape(f.sentence[:140])}")
    if out:
        Path(out).write_text(json.dumps(R.to_rows(facts), ensure_ascii=False, indent=1),
                             encoding="utf-8")
        console.print(f"[green]✓[/] {len(facts)} quan hệ → {escape(out)}")


@radar_app.command("today")
def radar_today(
    day: str = typer.Option("", "--date", help="Trọn ngày YYYY-MM-DD (mặc định: từ 00:00 hôm nay)"),
    hours: float = typer.Option(0, "--hours", help="N giờ gần nhất (thay cho --date); 168 = tuần"),
    tz: str = typer.Option("Asia/Tokyo", "--tz", help="Múi giờ của khung ngày"),
    news_only: bool = typer.Option(
        False, "--news-only", help="Chỉ tin tức (bỏ arXiv + GitHub) như bản cũ"),
    all_sources: bool = typer.Option(
        True, "--all-sources/--no-all-sources", hidden=True, help="(cũ) nay mặc định bật"),
    include_undated: bool = typer.Option(
        True, "--include-undated/--dated-only",
        help="Tin thiếu giờ đăng (GitHub Trending) tính theo ngày nạp"),
    top: int = typer.Option(10, "--top", help="Số tin điền sẵn ở mục Điểm nóng"),
    out: str = typer.Option("", "--out", help="Ghi bản nháp markdown ra file"),
) -> None:
    """Tin trong khung giờ theo GIỜ ĐĂNG, XẾP THEO ĐIỂM (0 LLM) → bản nháp mẫu Report_TechNews.

    Khác 'Bảng tin nổi cộm' (chủ đề nhiều ngày): đây là đúng các tin đăng trong khung giờ, đã gộp
    tin trùng nhiều feed, điểm cao trước, chia theo loại (paper · repo · bản phát hành · bảo mật ·
    kỹ thuật). 'Điểm nóng' điền sẵn; cột 'vì sao quan trọng' để người/agent viết."""
    from . import radar

    vault = _radar_vault()
    try:
        res = radar.today_report(vault, date=day, hours=hours, tz=tz,
                                 all_sources=all_sources and not news_only,
                                 include_undated=include_undated, top=top)
    except ValueError as e:
        console.print(f"[red]Tham số sai: {e}[/]")
        raise typer.Exit(1) from e
    if out:
        _save_report(res["markdown"], out)
    else:
        console.print(res["markdown"], markup=False)
    if not res["items"]:
        console.print("[yellow]0 tin trong khung giờ — nightly chưa chạy? thử `git pull` hoặc "
                      "`sb radar crawl --days 1`[/]")


@radar_app.command("focus")
def radar_focus(
    days: int = typer.Option(1, "--days", help="Cửa sổ ngày tin thô, tính tới --date"),
    k: int = typer.Option(5, "--k", help="Số tin đọc trước"),
    day: str = typer.Option("", "--date", help="Ngày mốc YYYY-MM-DD (mặc định hôm nay)"),
    review: int = typer.Option(0, "--review", help="LLM đọc kỹ N ứng viên trước khi chọn (0 LLM)"),
    write: bool = typer.Option(False, "--write", help="Ghi đè trang 'Tiêu điểm radar'"),
    backtest: bool = typer.Option(
        False, "--backtest", help="So 3 cách chọn trên các tin bạn từng tự capture"),
    mark: str = typer.Option("", "--mark", help="Ghi phản hồi cho note thô (slug) rồi thoát"),
    useful: bool = typer.Option(True, "--useful/--not-useful", help="Phản hồi đi kèm --mark"),
    target: str = typer.Option("", "--target", help="Mục tiêu liên quan cho --mark (tuỳ chọn)"),
) -> None:
    """Tiêu điểm theo mục tiêu (kiểu ACORN): tin nào đáng đọc trước vì có thể đổi quyết định về
    giả thuyết / hạt giống / mối quan tâm bạn tự viết. Mặc định 0 LLM."""
    import datetime as _dt

    from . import focus as F

    vault = _radar_vault()
    if mark:
        out = F.record_feedback(vault, mark, useful, target)
        console.print(out.get("error") or f"đã ghi phản hồi · tổng {out['n_feedback']} nhãn")
        return
    if backtest:
        with console.status("Backtest trên các tin bạn từng tự capture…"):
            res = F.backtest(vault, k=k)
        if "error" in res:
            console.print(f"[yellow]{res['error']}[/]")
            raise typer.Exit(1)
        table = Table("Cách chọn", "Trúng / điểm thử", "Số mục tiêu phủ (TB)", "Tỉ lệ trùng")
        for name, s in res["summary"].items():
            table.add_row(name, f"{s['hits']} / {s['of']}", str(s["mean_targets"]),
                          str(s["dup_rate"]))
        console.print(table)
        for r in res["points"]:
            console.print(f"{r['day']} {'chèn' if r['injected'] else 'radar'} · "
                          f"{escape(r['positive'])} · focus {r['focus']} · max {r['max_score']}")
        return
    today = _dt.date.fromisoformat(day) if day else None
    with console.status("Chấm tin theo mục tiêu…"):
        res = F.focus(vault, days=days, k=k, today=today, review=review)
    if "error" in res:
        console.print(f"[yellow]{res['error']}[/]")
        raise typer.Exit(1)
    if res["calibration"].get("backend") == "tfidf":
        console.print("[yellow]Không có model embedding — điểm TF-IDF chỉ để thử.[/]")
    table = Table("#", "Tin", "Mục tiêu", "Liên quan")
    for p in res["picks"]:
        table.add_row(str(p["rank"]), escape(p["title"][:70]), escape(p["target"][:50]),
                      f"{p['q']:.2f}")
    console.print(table)
    if res.get("explore"):
        console.print(f"Ngoài mục tiêu: {escape(res['explore']['title'][:90])}")
    console.print(f"{res['n_items']} tin · {len(res['quiet'])} mục tiêu yên ắng · hiệu chỉnh từ "
                  f"{res['calibration']['n_pos']} nhãn")
    if write:
        F.write_page(vault, res)
        console.print(f"→ {_wl(F.PAGE_TITLE)}")


@radar_app.command("autolink")
def radar_autolink(
    apply: bool = typer.Option(False, "--apply", help="Ghi link vào file (mặc định DRY-RUN diff)"),
) -> None:
    """Nối [[wikilink]] TỪ KHOÁ giữa trang radar (kiểu Wikipedia): alias 0-LLM + cascade T0/T1.

    Alias luôn được bổ sung cho trang thiếu (metadata, an toàn); link chỉ ghi khi --apply.
    """
    from . import radar, wikilink

    vault = _radar_vault()
    filled = radar.backfill_aliases(vault)
    # vault bot: gray bỏ (không spam review) + CỔNG ngữ nghĩa bắt buộc (alias đa nghĩa)
    res = wikilink.run(vault, apply=apply, review=False, gate=radar._LINK_GATE)
    console.print(
        f"[green]✓ {filled} trang bổ sung alias[/] · {res['links']} link"
        f"{' (đã ghi)' if apply else ' (DRY-RUN — thêm --apply để ghi)'}"
        f" / {res['files_changed']} trang · {res['gray']} gray (bỏ qua)"
    )
    if not apply and res["diff"]:
        console.print(res["diff"][:3000])


@radar_app.command("terms")
def radar_terms(
    days: int = typer.Option(14, "--days", help="Cửa sổ N ngày gần đây"),
    top: int = typer.Option(25, "--top", help="Số thuật ngữ hàng đầu"),
) -> None:
    """Word-cloud bản chữ (0 LLM): thuật ngữ/cụm từ nổi bật trong tiêu đề tin gần đây."""
    from . import radar

    vault = _radar_vault()
    terms = radar.term_trends(vault, days=days, top=top)
    if not terms:
        console.print("[yellow]Chưa đủ tin để phân tích.[/]")
        return
    tbl = Table("Thuật ngữ", "Số lần")
    for t, c in terms:
        tbl.add_row(t, str(c))
    console.print(tbl)


@radar_app.command("dedupe")
def radar_dedupe(
    threshold: float = typer.Option(0.85, "--threshold", help="Ngưỡng cosine coi là trùng nghĩa"),
    judge: bool = typer.Option(
        False, "--judge", help="LLM phán từng cặp ứng viên (CÙNG/KHÁC) — cosine dễ nhầm"),
    sources: bool = typer.Option(
        False, "--sources",
        help="Theo NGUỒN CHUNG: Jaccard ≥0.8 & chung ≥3 tin → gộp thẳng (0 LLM); "
             "0.5–0.8 → LLM phán"),
    apply: bool = typer.Option(
        False, "--apply", help="Với --judge/--sources: GỘP thật các cặp CÙNG"),
    limit: int = typer.Option(
        0, "--limit",
        help="--judge: chỉ N cặp đầu · --sources: tối đa N lần LLM (0 = chỉ gộp chắc chắn)"),
) -> None:
    """Tìm chủ đề radar TRÙNG NGHĨA (cosine, 0 LLM) → đề xuất gộp để duyệt (DRY-RUN, không ghi).

    `--judge`: LLM xác nhận từng cặp; `--judge --apply`: gộp zero-loss các cặp CÙNG (log từng cặp).
    `--sources`: ứng viên theo tập nguồn chung (dấu vết gom lặp) — nightly chạy với --apply.
    """
    from . import radar

    vault = _radar_vault()
    if sources:
        with console.status("Gộp chủ đề chung nguồn…"):
            rows = radar.dedupe_by_sources(vault, apply=apply, limit=limit)
        for r in rows:
            mark = "[green]CÙNG[/]" if r["same"] else "[dim]KHÁC[/]"
            done = " ✓ gộp" if r.get("merged") else ""
            console.print(f"J={r['jaccard']:.2f} ({r['shared']}) {r['tier']:>8} {mark}{done} · "
                          f"{r['keep']} ← {r['drop']} · {r['why']}")
        n_auto = sum(1 for r in rows if r["tier"] == "auto" and r["same"])
        n_judge = sum(1 for r in rows if r["tier"] == "judge" and r["same"])
        n_def = sum(1 for r in rows if r["tier"] == "deferred")
        console.print(f"{n_auto} cặp gộp thẳng · {n_judge} cặp LLM xác nhận · {n_def} cặp hoãn" +
                      ("" if apply else " [dim](DRY-RUN — thêm --apply để gộp)[/]"))
        return
    if judge:
        with console.status("LLM phán từng cặp ứng viên…"):
            rows = radar.judged_dedupe(vault, threshold=threshold, apply=apply, limit=limit)
        for r in rows:
            mark = "[green]CÙNG[/]" if r["same"] else "[dim]KHÁC[/]"
            done = " ✓ gộp" if r.get("merged") else ""
            console.print(f"{r['score']:.3f} {mark}{done} · {r['keep']} ← {r['drop']} · {r['why']}")
        n = sum(r["same"] for r in rows)
        console.print(f"{n}/{len(rows)} cặp CÙNG" + ("" if apply else
                      " [dim](DRY-RUN — thêm --apply để gộp)[/]"))
        return
    dupes = radar.topic_dupes(vault, threshold=threshold)
    if not dupes:
        console.print(f"[green]Không thấy chủ đề trùng (ngưỡng {threshold:.2f}).[/]")
        return
    tbl = Table("Cosine", "GIỮ (nhiều nguồn hơn)", "GỘP vào")
    for d in dupes:
        tbl.add_row(str(d["score"]), d["keep"], d["drop"])
    console.print(tbl)
    console.print(
        f"[dim]{len(dupes)} cặp nghi trùng. Gộp: `sb radar merge \"<GIỮ>\" \"<GỘP>\"` "
        "(zero-loss, 0 LLM) — duyệt cặp trước, bỏ cặp liên-quan-nhưng-khác.[/]"
    )


@radar_app.command("merge")
def radar_merge(
    keep: str = typer.Argument(..., help="Chủ đề GIỮ (có/không tiền tố 'Radar — ')"),
    drop: str = typer.Argument(..., help="Chủ đề GỘP VÀO keep rồi xoá"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thay đổi (mặc định DRY-RUN)"),
) -> None:
    """GỘP 2 chủ đề radar trùng nghĩa (zero-loss, 0 LLM): union Điểm chính+nguồn+chi tiết,
    redirect [[link]] khắp _Wiki, xoá bản trùng, reindex. DRY-RUN mặc định (nửa APPLY của dedupe).
    """
    from . import radar

    vault = _radar_vault()
    res = radar.merge_topics(vault, keep, drop, apply=apply)
    if "error" in res:
        console.print(f"[red]✗ {res['error']}[/]")
        raise typer.Exit(code=1)
    verb = "ĐÃ gộp" if apply else "SẼ gộp (DRY-RUN, thêm --apply để ghi)"
    console.print(
        f"[green]{verb}:[/] {_wl(res['keep'])} ← {_wl(res['drop'])} · "
        f"+{res['points_added']} điểm · +{res['sources_added']} nguồn · "
        f"{res['links_redirected']} link redirect · xoá {res['files_deleted']} file."
    )
    if res.get("dangling_after"):          # bất biến vỡ → link treo còn sót, cảnh báo ĐỎ
        console.print(
            f"[red]⚠ {res['dangling_after']} link {_wl(res['drop'])} CÒN SÓT (vault gãy) → "
            "`sb wiki lint` rồi `sb wiki fix-links --apply`.[/]"
        )


@radar_app.command("concepts")
def radar_concepts(
    cap: int = typer.Option(10, "--cap", help="Số concept tối đa mỗi lần"),
    apply: bool = typer.Option(False, "--apply", help="Ghi trang (mặc định DRY-RUN preview)"),
    autolink: bool = typer.Option(
        False, "--autolink",
        help="Quét-nối toàn vault sau khi tạo (CHẬM nhiều phút — nightly dùng; tương tác bỏ qua)"),
) -> None:
    """TỰ XÂY trang khái niệm: concept tái xuất trong radar mà CHƯA có trang → capture bài Wikipedia
    → LLM viết CHỈ từ bài (có nguồn) → trang ở vault CÁ NHÂN + stub trỏ ở radar → autolink."""
    from . import concepts

    base = get_settings().vault_path.resolve().parent    # repo root (vault & radar-vault sibling)
    radar_v, personal_v = base / "radar-vault", base / "vault"
    rep = concepts.grow_concepts(radar_v, personal_v, cap=cap, dry_run=not apply,
                                 autolink=autolink)
    if rep.get("error"):
        console.print(f"[red]{rep['error']}[/]")
        return
    if not apply:
        console.print(
            f"[yellow]DRY-RUN[/]: {rep['topics']} chủ đề radar · {rep['existing']} trang đã có. "
            f"Thêm [b]--apply[/] để LLM tự xây ≤{rep['cap']} concept CHƯA có."
        )
        return
    created = rep.get("created", [])
    console.print(
        f"[green]Đã xây {len(created)} trang concept[/] (cá nhân + stub radar): "
        + (", ".join(created[:15]) or "(không có concept mới)")
    )


@radar_app.command("reground")
def radar_reground(
    cap: int = typer.Option(5, "--cap", help="Số trang tối đa mỗi lần (mỗi trang 1 lượt LLM)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi (mặc định DRY-RUN liệt kê)"),
) -> None:
    """Trang khái niệm TỰ SINH mà KHÔNG nguồn → capture Wikipedia + viết lại CHỈ từ bài đó."""
    from . import concepts

    personal_v = get_settings().vault_path.resolve().parent / "vault"
    rep = concepts.reground_concepts(personal_v, cap=cap, apply=apply)
    console.print(f"Không nguồn: {len(rep['pending'])} trang — {', '.join(rep['pending'][:15])}")
    if apply:
        console.print(f"[green]Đã gắn nguồn + viết lại {len(rep['regrounded'])}[/]: "
                      f"{', '.join(rep['regrounded'])} · bỏ qua: {', '.join(rep['skipped'])}")


@radar_app.command("feeds")
def radar_feeds() -> None:
    """In danh sách feed RSS mặc định."""
    from . import radar

    for u in radar.DEFAULT_FEEDS:
        console.print(f"  • {u}")


# ── Wiki (LLM-maintained layer) ───────────────────────────────────────────────
@wiki_app.command("ingest")
def wiki_ingest(
    source: str = typer.Argument("", help="Note raw cần tích hợp (bỏ trống nếu dùng --folder)"),
    title: str = typer.Option("", "--title", help="Tên trang wiki đích"),
    folder: str = typer.Option("", "--folder", help="Batch: ingest mọi note raw trong thư mục"),
    force: bool = typer.Option(False, "--force", help="Ingest lại cả nguồn không đổi (bỏ ledger)"),
    verify: bool = typer.Option(
        True, "--verify/--no-verify",
        help="WiCER (mặc định ON): probe→pin fact mất→recompile. --no-verify để tắt.",
    ),
    two_phase: bool | None = typer.Option(
        None, "--two-phase/--one-shot",
        help="2-phase extract-facts→compile (mặc định ON). --one-shot = biên dịch 1 lần từ raw.",
    ),
) -> None:
    """Nguồn raw → (2-phase facts→wiki) + WiCER → trang wiki + index + log."""
    from . import wiki

    vault = get_settings().vault_path
    if folder:
        with console.status(f"Batch ingest {folder}..."):
            res = wiki.ingest_folder(
                vault, folder, force=force, verify=verify, two_phase=two_phase,
            )
        console.print(f"[green]✓ {res['ingested']} mới, {res['skipped']} bỏ qua "
                      f"(chưa đổi)/{res['total']} note[/]")
        return
    if not source:
        console.print("[red]Cần <source> hoặc --folder.[/]")
        raise typer.Exit(1)
    with console.status("Đang tổng hợp vào wiki..."):
        res = wiki.ingest(
            vault, source, page_title=title or None, force=force,
            verify=verify, two_phase=two_phase,
        )
    if res.get("action") == "skipped":
        console.print("[dim]Bỏ qua: nguồn chưa đổi từ lần ingest trước (--force để ép).[/]")
        return
    if res.get("action") == "failed":
        console.print(f"[red]Ingest lỗi: {res.get('error')}[/]")
        raise typer.Exit(1)
    pages = res.get("pages", [])
    v = res.get("verify")
    vmsg = f" · verify {v['iters']} vòng, pin {len(v['pinned'])} fact" if v else ""
    console.print(f"[green]✓ {len(pages)} trang từ nguồn '{res['source']}'[/]{vmsg}")
    for w in pages:
        console.print(f"   - {_wl(w['title'])} ({w['action']})")


@wiki_app.command("sync")
def wiki_sync(
    verify: bool = typer.Option(
        True, "--verify/--no-verify",
        help="WiCER khi compile/ingest (mặc định ON).",
    ),
    no_ingest: bool = typer.Option(
        False, "--no-ingest",
        help="Chỉ clean + recompile cache; không ingest nguồn thiếu cache.",
    ),
) -> None:
    """Đồng nhất vault: dọn artifact → recompile → ingest thiếu. **KHÔNG sửa 00_Inbox.**"""
    from . import wiki

    vault = get_settings().vault_path
    console.print("[dim]sync: chỉ ĐỌC 00_Inbox, ghi _Wiki/ — nguồn raw giữ nguyên[/]")
    res = wiki.sync_vault(vault, verify=verify, ingest_missing=not no_ingest)
    c = res["clean"]
    b = res["recompile"]
    console.print(
        f"[green]✓ Dọn {c['cleaned']} trang · recompile {b['ok']}/{b['total']} "
        f"(skip cache {b.get('skipped', 0)}) · ingest thiếu {len(res['ingested'])}[/]"
    )
    if res["facts_dump_remaining"]:
        console.print(
            f"[yellow]Còn {res['facts_dump_remaining']} trang ## Facts — chạy lại sync[/]"
        )


@wiki_app.command("recompile")
def wiki_recompile(
    source: str = typer.Argument("", help="Nguồn raw (bỏ trống nếu --all)"),
    all_sources: bool = typer.Option(False, "--all", help="Re-compile mọi nguồn có fact cache"),
    verify: bool = typer.Option(
        True, "--verify/--no-verify",
        help="WiCER khi compile (mặc định ON).",
    ),
    re_extract: bool = typer.Option(
        False, "--re-extract",
        help="Extract facts lại từ raw (tốn token hơn). Mặc định dùng cache.",
    ),
    integrate: bool = typer.Option(
        False, "--integrate",
        help="VÁ AN TOÀN: trang đã có được SỬA TẠI CHỖ (đưa ý mới vào đúng mục, qua cổng "
             "0-LLM; cổng chặn → nối thêm); nguồn phủ ≥85% bỏ qua",
    ),
    min_facts: int = typer.Option(0, "--min-facts", help="Với --all: chỉ nguồn có ≥ N fact"),
) -> None:
    """Phase-2 lại từ fact cache → wiki narrative tiếng Việt (không dump ## Facts).

    Mặc định GHI ĐÈ thân trang của nguồn. Trang đã sửa/bổ sung sau lần nạp → dùng `--integrate`.
    """
    from . import wiki

    vault = get_settings().vault_path

    def _cov(res: dict) -> str:
        if "coverage_after" in res:
            from .wiki.ingestion import _gap_detail

            return (f" · phủ fact {res['coverage_before']:.0%} → {res['coverage_after']:.0%}"
                    + _gap_detail(res))
        if res.get("action") == "skipped" and "coverage_before" in res:
            return f" · đã phủ {res['coverage_before']:.0%}, bỏ qua"
        return ""

    if all_sources:
        def _prog(i: int, total: int, rel: str, res: dict) -> None:
            mark = "✓" if res.get("action") != "failed" else "✗"
            console.print(f"[{i}/{total}] {mark} {rel} · {res.get('n_facts', 0)} facts"
                          f"{_cov(res)}")

        with console.status("Re-compile toàn vault từ fact cache…"):
            res = wiki.recompile_all(vault, verify=verify, on_progress=_prog, integrate=integrate,
                                     min_facts=min_facts)
        console.print(
            f"[green]✓ {res['ok']} ok, {res['fail']} fail, {res['skipped']} bỏ qua "
            f"/ {res['total']} nguồn[/]"
        )
        return
    if not source:
        console.print("[red]Cần <source> hoặc --all.[/]")
        raise typer.Exit(1)
    with console.status("Re-compile từ fact cache…"):
        res = wiki.recompile(
            vault, source, verify=verify, from_cache=not re_extract, re_extract=re_extract,
            integrate=integrate,
        )
    if res.get("action") == "failed":
        console.print(f"[red]Lỗi: {res.get('error')}[/]")
        raise typer.Exit(1)
    v = res.get("verify")
    vmsg = f" · verify {v['iters']}v pin {len(v['pinned'])}" if v else ""
    console.print(
        f"[green]✓ {len(res.get('pages', []))} trang · {res.get('n_facts', 0)} facts[/]{vmsg}"
        f"{_cov(res)}"
    )


@wiki_app.command("query")
def wiki_query(
    question: str = typer.Argument(..., help="Câu hỏi"),
    k: int = typer.Option(8, "--k", help="Số trang lấy về (rộng để bắt nhiều ngữ cảnh)"),
) -> None:
    """Index-first + hybrid search → trang wiki liên quan (LLM tự tổng hợp câu trả lời)."""
    from . import wiki

    vault = get_settings().vault_path
    res = wiki.query_context(vault, question, k=k)
    if not res["found"]:
        console.print("[yellow]Wiki chưa có trang liên quan. Ingest thêm nguồn trước.[/]")
        return
    if res.get("index_matches"):
        console.print(f"[dim]Index khớp: {', '.join(res['index_matches'])}[/]")
    tbl = Table("Trang", "Snippet")
    for p in res["pages"]:
        tbl.add_row(p["title"], p["snippet"][:70])
    console.print(tbl)


@wiki_app.command("ask")
def wiki_ask(
    question: str = typer.Argument(..., help="Câu hỏi"),
    k: int = typer.Option(8, "--k", help="Số trang đưa vào tổng hợp (rộng để trả lời đầy đủ)"),
    mode: str = typer.Option(
        "auto", "--mode",
        help="Mẫu báo cáo: auto|qa|news|deepdive|daily|compare|decision (auto=đoán từ câu hỏi)",
    ),
    save: str = typer.Option("", "--save", help="Lưu câu trả lời thành trang wiki tên này"),
    multihop: bool = typer.Option(
        True, "--multihop/--no-multihop",
        help="Compositional retrieval (mặc định ON): đi theo [[link]]. --no-multihop để tắt.",
    ),
    raw_fallback: bool = typer.Option(
        True, "--raw-fallback/--no-raw-fallback",
        help="Reactive CEGAR: wiki thiếu → quét RAW + pin/recompile (mặc định bật)",
    ),
    refine: bool = typer.Option(
        True, "--refine/--no-refine",
        help="Sau raw-fallback: pin fact + merge vào wiki (tắt nếu chỉ muốn trả lời)",
    ),
) -> None:
    """Khép vòng query: wiki → (thiếu) Hybrid Wiki-RAG raw → pin (Reactive CEGAR).

    Mẫu: auto|qa|news|deepdive|daily|compare|decision. `--multihop`: đi theo [[link]].
    """
    from . import wiki

    vault = get_settings().vault_path
    if multihop:
        res = wiki.answer_multihop(
            vault, question, mode=mode,
            raw_fallback=raw_fallback, refine=refine,
        )
    else:
        res = wiki.answer(
            vault, question, k=k, mode=mode,
            raw_fallback=raw_fallback, refine=refine,
        )
    if not res["found"]:
        console.print("[yellow]Wiki/raw chưa có nguồn liên quan. Ingest thêm trước.[/]")
        return
    if multihop:
        console.print(
            f"[dim]multihop: {res.get('strategy')} · {res.get('steps')} bước · "
            f"path: {' → '.join(res.get('path', [])) or '—'}[/]"
        )
    if res.get("raw_fallback"):
        raw_n = len(res.get("raw_pages") or [])
        score = res.get("wiki_score")
        console.print(f"[cyan]Reactive CEGAR:[/] wiki_score={score} → đào {raw_n} RAW")
        if res.get("refine", {}).get("pinned"):
            console.print(
                f"[dim]refine: pin {len(res['refine']['pinned'])} fact → "
                f"{', '.join(res['refine'].get('updated') or []) or '—'}[/]"
            )
    console.print(f"[dim]mẫu: {res.get('mode', mode)}[/]")
    if res.get("answer"):
        console.print(res["answer"])
        if save:
            # guard=False: câu trả lời GHÉP từ chính các trang wiki → trùng câu là bản chất.
            r = wiki.save_page(vault, save, res["answer"], guard=False)
            console.print(f"[green]✓ Đã lưu → {r['page']}[/]")
    else:
        console.print(f"[yellow]Không gọi được LLM ({res.get('error', '')}). Trang liên quan:[/]")
        for p in res["pages"]:
            console.print(f"  - {p['title']}: {p.get('snippet', '')[:60]}")


@wiki_app.command("save")
def wiki_save(
    title: str = typer.Argument(..., help="Tên trang wiki"),
    body_file: str = typer.Option("", "--file", help="File body markdown (mặc định stdin)"),
) -> None:
    """Query → file back: lưu phân tích/câu trả lời thành trang wiki mới (compounding)."""
    from . import wiki

    body = Path(body_file).read_text(encoding="utf-8") if body_file else sys.stdin.read()
    vault = get_settings().vault_path
    res = wiki.save_page(vault, title, body)
    console.print(f"[green]✓ {res['action']}: {res['page']}[/]")


@wiki_app.command("warm")
def wiki_warm() -> None:
    """Dựng sẵn cache (vector trang wiki, chỉ mục note thô, BM25 nguồn) để MCP trả lời nhanh.

    Chạy sau `git pull` (hook `.githooks/post-merge` tự gọi). Lần đầu trên vault lớn mất vài phút
    (embed toàn bộ trang bằng CPU); các lần sau chỉ embed trang mới/đổi."""
    import time

    from . import wiki
    from .wiki import rawindex

    vault = get_settings().vault_path
    t0 = time.time()
    try:
        rawindex.refresh(vault).close()
    except Exception as e:  # noqa: BLE001
        console.print(f"[yellow]raw index: {e}[/]")
    t1 = time.time()
    wiki.query_context(vault, "warm up cache", k=3)
    t2 = time.time()
    console.print(
        f"[green]✓ Cache sẵn sàng[/] {vault} — raw index {t1 - t0:.1f}s · search {t2 - t1:.1f}s")


@wiki_app.command("dedupe")
def wiki_dedupe(
    threshold: float = typer.Option(0.92, "--threshold", help="Ngưỡng cosine coi là trùng nghĩa"),
    judge: bool = typer.Option(
        False, "--judge", help="LLM phán từng cặp ứng viên CÙNG/KHÁC (cosine dễ nhầm)"),
    apply: bool = typer.Option(False, "--apply", help="Với --judge: GỘP thật các cặp CÙNG"),
    limit: int = typer.Option(0, "--limit", help="Với --judge: chỉ N cặp đầu"),
) -> None:
    """Tìm trang wiki TRÙNG NGHĨA (cosine, 0 LLM) → đề xuất gộp để duyệt (DRY-RUN, không ghi).

    `--judge [--apply]`: LLM xác nhận từng cặp → gộp zero-loss (sửa tại chỗ + redirect link).
    """
    from . import wiki

    vault = get_settings().vault_path
    if judge:
        with console.status("LLM phán từng cặp ứng viên…"):
            rows = wiki.judged_page_dedupe(vault, threshold=threshold, apply=apply, limit=limit)
        for r in rows:
            mark = "[green]CÙNG[/]" if r["same"] else "[dim]KHÁC[/]"
            done = " ✓ gộp" if r.get("merged") else ""
            console.print(f"{r['score']:.3f} {mark}{done} · {r['keep']} ← {r['drop']} · {r['why']}")
        n = sum(r["same"] for r in rows)
        console.print(f"{n}/{len(rows)} cặp CÙNG" + ("" if apply else
                      " [dim](DRY-RUN — thêm --apply để gộp)[/]"))
        return
    dupes = wiki.find_duplicates(vault, threshold=threshold)
    if not dupes:
        console.print(f"[green]Không thấy trang trùng nghĩa (ngưỡng {threshold:.2f}).[/]")
        return
    tbl = Table("Cosine", "GIỮ (nhiều link/dài hơn)", "GỘP vào")
    for d in dupes:
        tbl.add_row(str(d["score"]), d["keep"], d["drop"])
    console.print(tbl)
    console.print(
        f"[dim]{len(dupes)} cặp nghi trùng — bản trùng chiếm chỗ top-k khi search. "
        "Duyệt rồi gộp: [b]sb wiki merge \"<GIỮ>\" \"<GỘP>\" --apply[/].[/]"
    )


@wiki_app.command("fold-updates")
def wiki_fold_updates(
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
    limit: int = typer.Option(0, "--limit", help="Chỉ N trang đầu (0 = hết)"),
    title: list[str] = typer.Option(None, "--title", help="Chỉ trang này (lặp được)"),
) -> None:
    """OKF: gộp mục '## Cập nhật [ngày]' vào ĐÚNG mục chủ đề của trang (sửa tại chỗ, có cổng).

    LLM viết lại; cổng 0-LLM chặn nếu rơi số liệu / link / >25% nội dung → trang giữ nguyên."""
    from . import wiki

    vault = get_settings().vault_path
    with console.status("Gộp mục 'Cập nhật' vào thân trang…"):
        rows = wiki.fold_update_sections(vault, apply=apply, limit=limit, titles=title or None)
    for r in rows:
        if r["action"] in ("folded", "would_fold"):
            a, b = r["chars"]
            console.print(f"[green]✓[/] {r['title']} · {a} → {b} ký tự")
        elif r["action"] == "rejected":
            console.print(f"[yellow]✗[/] {r['title']} · chặn: {r['reason']}")
    ok = sum(r["action"] in ("folded", "would_fold") for r in rows)
    console.print(f"{ok}/{len(rows)} trang gộp được" + ("" if apply else
                  " [dim](DRY-RUN — thêm --apply để ghi)[/]"))


@wiki_app.command("repair")
def wiki_repair(
    summaries: bool = typer.Option(
        False, "--summaries", help="Sinh `summary` thiếu cho concept/entity bằng LLM (task=cheap)"
    ),
    aliases: bool = typer.Option(
        False, "--aliases",
        help="LLM đề xuất tên khác (bản dịch/viết tắt) cho concept/entity chưa rà alias; lọc chặt, "
             "không có → [] (đã rà)"),
    limit: int = typer.Option(0, "--limit", help="Tối đa số trang gửi LLM mỗi loại (0 = tất cả)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
) -> None:
    """Chuẩn hoá _Wiki theo _SCHEMA (0 LLM, idempotent — job đêm chạy --apply): file lạ,
    source_count, aliases từ thân, gỡ khối Type/Summary/Aliases di sản, đồng bộ stub radar +
    danh mục khái niệm; (opt-in --summaries) LLM sinh summary. Không đổi `updated`.
    DRY-RUN mặc định.
    """
    from . import repair

    vault = get_settings().vault_path
    llm_steps = [s for s, on in (("summary", summaries), ("aliases", aliases)) if on]
    msg = "Đang lập kế hoạch sửa" + (f" (LLM: {', '.join(llm_steps)})..." if llm_steps else "...")
    with console.status(msg):
        rp = repair.plan(vault, summaries=summaries, aliases=aliases, limit=limit)
    console.print(
        f"File lạ ở _Wiki/: {len(rp.stray)} · thiếu source_count: {len(rp.source_count)} · "
        f"aliases gộp thêm: {len(rp.aliases)} · thân cần dọn: {len(rp.body)} · "
        f"stub radar đồng bộ: {rp.stubs} · danh mục khái niệm: {'dựng lại' if rp.hub else 'ổn'} · "
        f"thiếu summary: {rp.missing_summary} (bỏ {rp.skipped_sensitive} trang nhạy cảm) · "
        f"chưa rà alias: {rp.missing_aliases}"
    )
    for path, a in list(rp.aliases.items())[:5]:
        console.print(f"  [cyan]{escape(path.stem)}[/] ← aliases {escape(', '.join(a))}")
    for path, s in list(rp.summary.items())[:5]:
        console.print(f"  [cyan]{path.stem}[/] — {s}")
    if rp.summary:
        console.print(f"  … sinh được {len(rp.summary)} summary · lô lỗi: {rp.failed_batches}")
    if not apply:
        console.print("[dim]DRY-RUN — thêm [b]--apply[/] để ghi.[/]")
        return
    n = repair.apply(vault, rp)
    console.print(f"[green]✓ Sửa {n} trang · gỡ {len(rp.stray)} file lạ · reindex.[/]")


@wiki_app.command("rename")
def wiki_rename(
    old: str = typer.Argument(..., help="Tên trang hiện tại"),
    new: str = typer.Argument(..., help="Tên mới"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
) -> None:
    """ĐỔI TÊN trang + redirect mọi [[link]] (mọi cách viết tên cũ). Tên cũ KHÔNG thành alias."""
    from . import wiki

    r = wiki.rename_page(get_settings().vault_path, old, new, apply=apply)
    if "error" in r:
        console.print(f"[red]✗ {r['error']}[/]")
        raise typer.Exit(1)
    verb = "✓ Đổi tên" if apply else "[yellow]DRY-RUN[/]:"
    console.print(f"{verb} {_wl(r['old'])} → {_wl(r['new'])} ({r['refs']} link redirect)."
                  + ("" if apply else " Thêm [b]--apply[/] để ghi."))


@wiki_app.command("merge")
def wiki_merge(
    keep: str = typer.Argument(..., help="Trang GIỮ (đích)"),
    drop: str = typer.Argument(..., help="Trang GỘP vào keep rồi xoá"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
) -> None:
    """GỘP 2 trang wiki trùng nghĩa (zero-loss + redirect [[link]], 0 LLM) — nửa APPLY của dedupe.

    Union novel-only drop→keep (không mất fact, không phình), redirect mọi [[drop]]→[[keep]] khắp
    _Wiki, xoá drop, reindex. DUYỆT cặp trước (bỏ cặp liên-quan-nhưng-khác-scope). DRY-RUN mặc định.
    """
    from . import wiki

    vault = get_settings().vault_path
    r = wiki.merge_pages(vault, keep, drop, apply=apply)
    if r.get("error"):
        console.print(f"[red]{r['error']}[/]")
        return
    if not apply:
        console.print(
            f"[yellow]DRY-RUN[/]: gộp {_wl(r['drop'])} → {_wl(r['keep'])} "
            f"({r['refs']} link sẽ redirect). Thêm [b]--apply[/] để ghi."
        )
        return
    console.print(
        f"[green]✓ Gộp {_wl(r['drop'])} → {_wl(r['keep'])}[/]: redirect {r['redirected']} link."
    )


@wiki_app.command("index")
def wiki_index() -> None:
    """Sinh lại _Wiki/index.md từ frontmatter mọi trang."""
    from . import wiki

    vault = get_settings().vault_path
    wiki.rebuild_index(vault)
    console.print(f"[green]✓ Đã cập nhật {wiki.index_path(vault)}[/]")


@wiki_app.command("archive")
def wiki_archive(
    title: str = typer.Argument(..., help="Tên trang cần archive"),
) -> None:
    """Chuyển trang vào _Wiki/archive/ + status=archived → loại khỏi retrieval (KHÔNG xoá)."""
    from . import wiki

    vault = get_settings().vault_path
    res = wiki.archive_page(vault, title)
    if "error" in res:
        console.print(f"[red]{res['error']}[/]")
    else:
        console.print(f"[green]✓ Archived → {res['path']}[/] (loại khỏi tra cứu, giữ lịch sử)")


@wiki_app.command("deep")
def wiki_deep(
    question: str = typer.Argument(..., help="Câu hỏi kiểu gom/đếm trên nhiều note thô"),
    terms: str = typer.Option("", "--terms", help="Từ khoá BẮT BUỘC, cách nhau dấu phẩy"),
    since: str = typer.Option("", "--since", help="Từ ngày YYYY-MM-DD hoặc '90d'"),
    until: str = typer.Option("", "--until", help="Đến ngày YYYY-MM-DD"),
    max_calls: int = typer.Option(8, "--max-calls", help="Trần số lần gọi model đọc lô"),
    no_llm: bool = typer.Option(False, "--no-llm", help="Chỉ lọc + đếm bằng code (0 LLM)"),
) -> None:
    """ĐỌC SÂU kiểu RLM-lite: code lọc note thô theo từ khoá + ngày → model rẻ đọc theo lô
    (một tầng, có trần) → code gộp + đếm theo tháng/thực thể, kèm độ phủ + kiểm chéo."""
    from . import deep

    vault = get_settings().vault_path
    with console.status("Lọc note thô + đọc theo lô…"):
        res = deep.deep_query(
            vault, question, terms=[t for t in terms.split(",") if t.strip()] or None,
            since=deep.parse_day(since), until=deep.parse_day(until), max_calls=max_calls,
            use_llm=not no_llm)
    console.print(escape(deep.summarize(res)))
    if res.get("answer"):
        console.print("\n" + escape(res["answer"]))


@wiki_app.command("lint")
def wiki_lint(
    stale_days: int = typer.Option(120, "--stale-days", help="Ngưỡng coi là stale"),
) -> None:
    """Kiểm tra sức khoẻ wiki: orphan / broken link / stale / thiếu frontmatter."""
    from . import wiki

    vault = get_settings().vault_path
    rep = wiki.lint(vault, stale_days=stale_days)
    console.print(rep.to_text())
    detail = f"orphan={len(rep.orphans)} broken={len(rep.broken_links)} stale={len(rep.stale)}"
    wiki.log_event(vault, "lint", f"{rep.total_pages} trang", detail)


@wiki_app.command("fix-links")
def wiki_fix_links(
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định dry-run)"),
) -> None:
    """Sửa link GÃY (0 LLM): tên biến thể của trang có thật → NỐI LẠI đúng trang; dangling thật +
    self-link → chữ thường."""
    from . import wiki

    vault = get_settings().vault_path
    r = wiki.unlink_broken_links(vault, apply=apply)
    tag = "[green]ĐÃ SỬA[/]" if apply else "[yellow]DRY-RUN[/]"
    console.print(f"{tag}: nối lại {len(r['redirected'])} · gỡ {r['unlinked']} link gãy/self "
                  f"/ {r['pages']} trang")
    for src, dst in list(r["redirected"].items())[:20]:
        console.print(f"  ↪ {_wl(src)} → {_wl(dst)}")
    for t in [t for t in r["targets"] if t not in r["redirected"]][:20]:
        console.print(f"  · {_wl(t)}")
    if not apply and (r["unlinked"] or r["redirected"]):
        console.print("[dim]→ thêm --apply để ghi[/]")


@wiki_app.command("gate")
def wiki_gate(
    quiet: bool = typer.Option(False, "--quiet", help="Chỉ in khi có lỗi (dùng cho git hook)"),
) -> None:
    """CỔNG pre-commit (0 LLM): CHẶN commit nếu _Wiki có YAML hỏng / [[link]] gãy / case-collision.

    Fail-OPEN: lỗi hạ tầng (thiếu dep, vault lạ…) → cảnh báo + CHO QUA (exit 0), KHÔNG brick git.
    Fail-CLOSED: vi phạm cấu trúc thật → exit 1 → git chặn commit. Khẩn: git commit --no-verify.
    Quét cả 2 vault (vault + radar-vault) nếu là repo song-vault.
    """
    from . import wiki

    try:
        base = get_settings().vault_path.resolve().parent  # repo root (vault & radar-vault sibling)
        vaults = [d for d in (base / "vault", base / "radar-vault") if (d / "_Wiki").exists()]
        if not vaults:
            vaults = [get_settings().vault_path]
        res = wiki.lint_gate(vaults)
    except Exception as e:  # noqa: BLE001 — fail-open: đừng để hook brick git vì lỗi hạ tầng
        console.print(f"[yellow]⚠ gate bỏ qua (lỗi hạ tầng): {e}[/]")
        raise typer.Exit(0) from None

    broken, collisions, invalid = res["broken"], res["collisions"], res.get("invalid", [])
    if not broken and not collisions and not invalid:
        if not quiet:
            console.print(
                f"[green]✓ gate sạch[/]: {res['pages']} trang · 0 link gãy · 0 case-collision."
            )
        raise typer.Exit(0)

    console.print("[red]✗ pre-commit gate CHẶN[/] — sửa cấu trúc trước khi commit:")
    if invalid:
        console.print(f"[red]  {len(invalid)} trang YAML hỏng (làm sập search/lint):[/]")
        for e in invalid[:20]:
            console.print(f"    · {escape(e)}")
    if broken:
        console.print(f"[red]  {len(broken)} link gãy:[/]")
        for e in broken[:20]:
            console.print(f"    · {escape(e)}")
        if len(broken) > 20:
            console.print(f"    … +{len(broken) - 20} nữa")
        console.print("  [dim]→ sửa nhanh: uv run sb wiki fix-links --apply[/]")
    if collisions:
        console.print(f"[red]  {len(collisions)} case-collision:[/]")
        for e in collisions[:20]:
            console.print(f"    · {escape(e)}")
        console.print("  [dim]→ đổi tên 1 trang cho khác hẳn, hoặc git rm --cached bản thừa[/]")
    console.print("  [dim]Bỏ qua (khẩn cấp): git commit --no-verify[/]")
    raise typer.Exit(1)


@wiki_app.command("consolidate")
def wiki_consolidate(
    title: str = typer.Argument("", help="1 trang cụ thể (bỏ trống = mọi trang bị lặp)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
    cap: int = typer.Option(0, "--cap", help="Giới hạn số trang gộp (0 = không giới hạn)"),
    min_blocks: int = typer.Option(
        2, "--min-blocks", help="Ngưỡng số block '## Cập nhật' coi là lặp"
    ),
    verify: bool | None = typer.Option(
        None, "--verify/--no-verify",
        help="WiCER vs RAW (mặc định: bật khi resolve được raw)",
    ),
) -> None:
    """Gộp/làm giàu trang từ RAW (+ tách nếu phình). DRY-RUN mặc định.

    Luôn nhồi note RAW từ sources=. WiCER mặc định ON khi có raw; `--no-verify` để tắt.
    """
    from . import wiki

    vault = get_settings().vault_path
    if title:
        if not apply:
            pf = wiki.wiki_dir(vault) / f"{wiki.safe_title(title)}.md"
            n = pf.read_text(encoding="utf-8").count("## Cập nhật") if pf.exists() else 0
            console.print(
                f"[yellow]DRY-RUN[/]: {_wl(title)} có {n} block 'Cập nhật'. [b]--apply[/] để gộp."
            )
            return
        with console.status(f"LLM gộp/làm giàu {_wl(title)}..."):
            r = wiki.consolidate_page(vault, title, verify=verify)
        if r.get("error"):
            console.print(f"[red]{r['error']}[/]")
        else:
            extra = f" · tách {r['split']} trang con" if r.get("split") else ""
            raw_n = r.get("raw_sources", 0)
            extra += f" · raw {raw_n}"
            if r.get("verify_enabled"):
                extra += " · WiCER"
            v = r.get("verify")
            if v and not v.get("skipped"):
                extra += f" · {v['iters']} vòng, pin {len(v['pinned'])}"
            console.print(
                f"[green]✓ Gộp {_wl(r['title'])}: {r['old_len']}→{r['new_len']} ký tự{extra}.[/]"
            )
        return
    res = wiki.consolidate(
        vault, apply=apply, cap=cap, min_blocks=min_blocks, verify=verify
    )
    if not apply:
        console.print(f"[yellow]DRY-RUN[/]: {res['count']} trang bị lặp (≥{min_blocks} block):")
        for t, n, ln in res["bloated"][:30]:
            console.print(f"  · {_wl(t)} — {n} block · {ln} ký tự")
        if res["count"]:
            console.print(
                "[dim]→ --apply để ghi; WiCER tự bật khi có raw (--no-verify để tắt)[/]"
            )
        return
    console.print(f"[green]✓ Đã gộp {res['count']} trang" + (
        f", {len(res['failed'])} lỗi." if res.get("failed") else "."))
    for r in res["consolidated"][:30]:
        extra = f" · tách {r.get('split', 0)}" if r.get("split") else ""
        extra += f" · raw {r.get('raw_sources', 0)}"
        console.print(f"  · {_wl(r['title'])} {r['old_len']}→{r['new_len']}{extra}")
    for r in (res.get("failed") or [])[:10]:
        console.print(f"  [red]· {_wl(r.get('title','?'))} {r.get('error')}[/]")


@wiki_app.command("refresh")
def wiki_refresh(
    title: str = typer.Argument("", help="1 trang (bỏ trống = trang mỏng vs raw)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi thật (mặc định DRY-RUN)"),
    cap: int = typer.Option(20, "--cap", help="Giới hạn số trang (0 = không giới hạn)"),
    max_ratio: float = typer.Option(
        0.15, "--max-ratio", help="wiki/raw ≤ ngưỡng → coi là mỏng (thiếu fact)"
    ),
    min_raw: int = typer.Option(3000, "--min-raw", help="Bỏ qua nếu raw ngắn hơn"),
    verify: bool | None = typer.Option(
        None, "--verify/--no-verify",
        help="WiCER (mặc định: bật khi có raw)",
    ),
) -> None:
    """Làm giàu lại wiki từ note RAW (chữa nén quá đà / thiếu fact). WiCER mặc định ON."""
    from . import wiki

    vault = get_settings().vault_path
    titles = [title] if title.strip() else None
    res = wiki.refresh_from_raw(
        vault, apply=apply, cap=cap, max_ratio=max_ratio, min_raw=min_raw,
        titles=titles, verify=verify,
    )
    if not apply:
        console.print(
            f"[yellow]DRY-RUN[/]: {res['count']} trang sẽ làm giàu từ RAW "
            f"(ratio≤{max_ratio}, raw≥{min_raw}):"
        )
        for row in (res.get("thin") or [])[:40]:
            t, w, rlen, ratio = row[0], row[1], row[2], row[3]
            console.print(f"  · {_wl(t)} wiki={w} raw={rlen} ratio={ratio}")
        if res["count"]:
            console.print("[dim]→ thêm --apply để ghi (tốn token; --cap N giới hạn)[/]")
        return
    console.print(f"[green]✓ Đã refresh {res['count']} trang" + (
        f", {len(res['failed'])} lỗi." if res.get("failed") else "."))
    for r in (res.get("refreshed") or [])[:40]:
        delta = r["new_len"] - r["old_len"]
        sign = "+" if delta >= 0 else ""
        console.print(
            f"  · {_wl(r['title'])} {r['old_len']}→{r['new_len']} ({sign}{delta})"
            f" raw={r.get('raw_sources', 0)}"
        )
    for r in (res.get("failed") or [])[:10]:
        console.print(f"  [red]· {_wl(r.get('title','?'))} {r.get('error')}[/]")


@wiki_app.command("enrich")
def wiki_enrich(
    title: str = typer.Argument("", help="1 trang (bỏ trống = trang mỏng vs raw)"),
    cap: int = typer.Option(30, "--cap", help="Giới hạn số trang khi chạy hàng loạt"),
    max_ratio: float = typer.Option(0.2, "--max-ratio", help="Ngưỡng wiki/raw coi là mỏng"),
) -> None:
    """0-LLM: bổ sung công thức/số liệu/bảng từ RAW còn thiếu (zero-loss, không cần quota)."""
    from . import wiki

    vault = get_settings().vault_path
    if title.strip():
        r = wiki.enrich_from_raw(vault, title)
        if r.get("error"):
            console.print(f"[red]{r['error']}[/]")
        elif r.get("added", 0) == 0:
            reason = r.get("reason", "không thêm")
            console.print(f"[yellow]noop {_wl(r.get('title', title))}: {reason}[/]")
        else:
            console.print(
                f"[green]✓ Enrich {_wl(r['title'])}: {r['old_len']}→{r['new_len']} "
                f"(+{r['added']}) raw={r.get('raw_sources')}[/]"
            )
        return
    res = wiki.enrich_thin_pages(vault, max_ratio=max_ratio, cap=cap)
    console.print(f"[green]✓ Enrich {res['count']} trang (bỏ qua {len(res['skipped'])}).[/]")
    for r in res["enriched"][:40]:
        console.print(f"  · {_wl(r['title'])} +{r['added']} ({r['old_len']}→{r['new_len']})")


@wiki_app.command("errorbook")
def wiki_errorbook(
    fix: bool = typer.Option(False, "--fix", help="Layer-1 tự sửa (rebuild index) + đóng lỗi hết"),
    verify_facts: int = typer.Option(
        0, "--verify-facts", help="Layer-2 (LLM): kiểm N trang claim-vô-căn-cứ vs nguồn (0=tắt)"
    ),
    out: str = typer.Option("", "--out", help="Ghi báo cáo markdown ra file"),
    evolve: bool = typer.Option(
        False, "--evolve", help="Designer (LLM): đề xuất luật mới từ ca khó + kiểm bằng độ phủ"),
    apply: bool = typer.Option(
        False, "--apply", help="Ghi luật đạt (kèm --evolve: chạy+ghi; không: ghi DRY-RUN cũ)"),
    samples: int = typer.Option(3, "--samples", help="Số bộ fact dùng kiểm luật (--evolve)"),
    max_new: int = typer.Option(3, "--max-new", help="Tối đa số luật đề xuất (--evolve)"),
    disable_rule: str = typer.Option("", "--disable-rule", help="Tắt (rollback) luật học theo id"),
) -> None:
    """Error Book (LLM-Wiki SOTA): giữ sổ lỗi bền + luật INJECT vào ingest → LLM ngừng lặp lỗi.

    Vòng discover→constrain→inject→verify→close. Lõi 0 LLM. Luật lỗi mở tự nhét vào compile
    prompt mỗi lần `sb wiki ingest`. `--fix`: Layer-1 an toàn (rebuild index, không xoá dangling).
    `--verify-facts N`: Layer-2 LLM đối chiếu N trang với nguồn (tốn token).
    `--evolve` (MemSkill, NeurIPS 2026): LLM đề xuất luật từ ca khó, chỉ GIỮ luật làm tăng độ phủ
    fact khi biên dịch lại bộ fact đã lưu; DRY-RUN trừ khi có `--apply`.
    """
    from . import errorbook

    vault = get_settings().vault_path
    if disable_rule:
        ok = errorbook.disable_rule(vault, disable_rule)
        console.print("[green]✓ Đã tắt luật.[/]" if ok
                      else f"[red]Không thấy luật {disable_rule}[/]")
    if evolve:
        with console.status("Designer: phân tích ca khó + kiểm luật bằng độ phủ fact..."):
            ev = errorbook.evolve_rules(vault, max_new=max_new, samples=samples, apply=apply)
        if "error" in ev and not ev.get("candidates"):
            console.print(f"[yellow]{ev['error']}[/]")
        else:
            console.print(f"[cyan]Designer:[/] {ev['cases']} ca khó · {ev['validation_sets']} bộ "
                          f"fact kiểm · độ phủ gốc {ev['baseline']:.3f}")
            for c in ev["candidates"]:
                mark = "[green]ĐẠT[/]" if c["accepted"] else "[red]loại[/]"
                console.print(f"  {mark} Δ{c['delta']:+.3f} (tệ nhất {c['worst']:+.3f}) · "
                              f"{escape(c['rule'])}")
            console.print("[green]✓ Đã ghi kho luật.[/]" if ev["applied"]
                          else "[yellow]DRY-RUN — `sb wiki errorbook --apply` để ghi ĐÚNG các luật "
                          "đã kiểm này vào kho (không chạy lại).[/]")
    elif apply:
        n_on = errorbook.apply_pending(vault)
        console.print(f"[green]✓ Ghi kết quả DRY-RUN gần nhất vào kho: bật {n_on} luật.[/]")
    stat = errorbook.discover(vault)
    if verify_facts > 0:
        with console.status(f"Layer-2: LLM kiểm {verify_facts} trang..."):
            vres = errorbook.verify_facts_llm(vault, limit=verify_facts)
        console.print(
            f"[green]✓ Layer-2: kiểm {vres['checked']} trang, gắn cờ {vres['flagged']} "
            "claim vô căn cứ.[/]"
        )
    if fix:
        res = errorbook.autofix(vault)
        console.print(f"[green]✓ Layer-1: reindex + đóng {res['closed']} lỗi.[/]")
    book = errorbook.load_book(vault)               # đếm lại sau mọi thao tác (fix/verify)
    open_n = sum(1 for e in book if e.status == "open")
    console.print(
        f"[cyan]Error Book:[/] {open_n} lỗi mở / {len(book)} tổng "
        f"(+{stat['new']} mới) · {len(errorbook.open_constraints(vault))} luật đang inject."
    )
    text = errorbook.report(vault)
    console.print(text)
    if out:
        _save_report(text, out)


@wiki_app.command("link")
def wiki_link(
    note: str = typer.Argument("", help="Tên trang (rỗng = cả _Wiki)"),
    apply: bool = typer.Option(False, "--apply", help="Ghi link + link-review (dry-run mặc định)"),
) -> None:
    """Cascade auto-wikilink: T0 từ-điển alias (đa ngữ) → T1 margin. Nhập nhằng → link-review.md."""
    from . import wikilink

    vault = get_settings().vault_path
    with console.status("Cascade link (T0 Aho-Corasick + T1 margin)..."):
        res = wikilink.run(vault, note or None, apply=apply)
    console.print(
        f"[green]{res['links']}[/] link / {res['files_changed']} trang · "
        f"[yellow]{res['gray']}[/] nhập nhằng → link-review.md"
    )
    if res["diff"] and not apply:
        console.print(res["diff"][:4000])
        console.print("\n[yellow]DRY-RUN. Chạy lại với --apply để ghi.[/]")


@wiki_app.command("alias-index")
def wiki_alias_index() -> None:
    """Xây từ-điển alias (title + aliases đa ngữ) cho cascade T0 — báo số alias/collision."""
    from . import wikilink

    vault = get_settings().vault_path
    idx = wikilink.build_alias_index(vault)
    collide = {k: v for k, v in idx.alias_pages.items() if len(v) > 1}
    console.print(f"[green]{len(idx.alias_pages)}[/] alias · {len(collide)} nhập nhằng (≥2 trang)")
    for k, v in list(collide.items())[:15]:
        console.print(f"  [yellow]{k}[/] → {', '.join(v)}")


@wiki_app.command("dream")
def wiki_dream(
    threshold: float = typer.Option(0.55, "--threshold", help="Ngưỡng cosine coi là liên kết yếu"),
    limit: int = typer.Option(15, "--limit", help="Số cặp weak-tie tối đa"),
    out: str = typer.Option("", "--out", help="Ghi báo cáo ra file (cho nightly CI)"),
    write_insights: int = typer.Option(
        0, "--write-insights", help="Sinh N trang Insight draft từ weak-tie hàng đầu"
    ),
) -> None:
    """Nightly Dreaming: weak-tie discovery + nguồn bị quên + coverage thấp (0 LLM)."""
    from . import wiki

    vault = get_settings().vault_path
    with console.status("Đang trầm tư (đối chiếu chéo các trang)..."):
        rep = wiki.dream(vault, threshold=threshold, limit=limit)
    text = rep.to_text()
    console.print(text)
    for a, b, _ in rep.weak_ties[:write_insights]:
        res = wiki.generate_insight(vault, a, b)
        if "error" not in res:
            console.print(f"[green]✓ Insight draft: {res['title']}[/]")
    if out:
        p = Path(out)
        p.parent.mkdir(parents=True, exist_ok=True)
        today = __import__("datetime").date.today().isoformat()
        p.write_text(f"# Nightly Dreaming — {today}\n\n```\n{text}\n```\n", encoding="utf-8")
        console.print(f"[green]✓ Báo cáo: {out}[/]")


@wiki_app.command("persona")
def wiki_persona(
    show: bool = typer.Option(False, "--show", help="Chỉ in hồ sơ hiện có, không build lại"),
    if_draft: bool = typer.Option(
        False, "--if-draft", help="Chỉ build khi _Persona.md còn draft (đừng đè bản đã chốt tay)"
    ),
) -> None:
    """Tổng hợp HỒ SƠ CHỦ NHÂN từ vault → _Persona.md để AI 'trở thành' bạn (cần LLM)."""
    from . import wiki

    vault = get_settings().vault_path
    if show:
        console.print(wiki.load_persona(vault) or "[yellow]Chưa có _Persona.md.[/]")
        return
    with console.status("Đang tổng hợp hồ sơ chủ nhân từ vault (LLM)..."):
        res = wiki.build_persona(vault, only_if_draft=if_draft)
    if res["action"] == "skipped":
        console.print(f"[dim]Bỏ qua: {res['reason']} — bản đã chốt tay, không đè.[/]")
        return
    console.print(
        f"[green]✓ {res['action']} _Persona.md[/] "
        f"(từ {res['pages_seen']} trang + {res['inbox_seen']} note thô)"
    )


@wiki_app.command("measure")
def wiki_measure(
    report: bool = typer.Option(False, "--report", help="Ghi docs/measurement-report.md"),
) -> None:
    """Đo hiệu quả: tỷ lệ tái sử dụng + retrieval recall/latency + sức khoẻ (0 LLM)."""
    from pathlib import Path

    from . import wiki

    vault = get_settings().vault_path
    console.print(wiki.measure(vault).to_text())
    if report:
        out = Path("docs/measurement-report.md")
        out.parent.mkdir(exist_ok=True)
        out.write_text(wiki.measure_report(vault), encoding="utf-8")
        console.print(f"[green]✓ Báo cáo → {out}[/]")


def main() -> None:
    # Windows console mặc định cp1252 → Rich crash khi in ✓/emoji. Ép UTF-8.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    try:
        app()
    except TimeoutError as e:
        # Khoá ghi vault (client MCP khác / nightly đang ghi) — đây là tình huống DỰ KIẾN,
        # in câu tiếng Việt cho người dùng non-tech thay vì traceback.
        console.print(f"[yellow]⏳ {e}[/]")
        raise typer.Exit(code=75) from None      # 75 = EX_TEMPFAIL: thử lại được


if __name__ == "__main__":
    main()
