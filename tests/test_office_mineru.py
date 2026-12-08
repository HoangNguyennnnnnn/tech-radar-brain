"""PDF qua MinerU (SB_PDF_ENGINE) — giả lập CLI, không cần cài MinerU/GPU."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from secondbrain import office


def _fake_run(md_text: str, rc: int = 0, seen: list | None = None):
    def run(args, capture_output, text, timeout):  # noqa: ARG001
        if seen is not None:
            seen.append(list(args))
        out = Path(args[args.index("-o") + 1])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md_text, encoding="utf-8")
        return subprocess.CompletedProcess(args, rc, "", "boom" if rc else "")
    return run


def test_mineru_cli_args_local_all_pages(monkeypatch, tmp_path):
    seen: list = []
    monkeypatch.setattr(subprocess, "run", _fake_run("# ok", seen=seen))
    monkeypatch.setenv("SB_MINERU_TIER", "basic")
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    assert office._pdf_mineru(pdf) == "# ok"
    args = seen[0]
    assert args[1:3] == ["parse", str(pdf)]
    assert args[args.index("--pages") + 1] == "all"
    assert args[args.index("--tier") + 1] == "basic"
    assert "--remote" not in args


def test_engine_default_is_pypdf(monkeypatch):
    monkeypatch.delenv("SB_PDF_ENGINE", raising=False)
    assert office._pdf_engine() == "pypdf"


def test_engine_auto_uses_mineru_when_on_path(monkeypatch):
    monkeypatch.setenv("SB_PDF_ENGINE", "auto")
    monkeypatch.setattr("shutil.which", lambda c: "/usr/bin/mineru")
    assert office._pdf_engine() == "mineru"
    monkeypatch.setattr("shutil.which", lambda c: None)
    assert office._pdf_engine() == "pypdf"


def test_mineru_keeps_tables_formulas_and_drops_image_links(monkeypatch, tmp_path):
    md = "# Title\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n$$E=mc^2$$\n\n![](images/x.jpg)\nend\n"
    monkeypatch.setenv("SB_PDF_ENGINE", "mineru")
    monkeypatch.setattr(subprocess, "run", _fake_run(md))
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    text = office.extract_text(pdf)
    assert "| 1 | 2 |" in text and "$$E=mc^2$$" in text
    assert "images/x.jpg" not in text and text.endswith("end")


def test_mineru_failure_falls_back_to_pypdf(monkeypatch, tmp_path):
    monkeypatch.setenv("SB_PDF_ENGINE", "mineru")
    monkeypatch.setattr(subprocess, "run", _fake_run("x", rc=1))
    monkeypatch.setattr(office, "_pdf_mineru", office._pdf_mineru)
    called = {}

    class FakePage:
        def extract_text(self):
            called["pypdf"] = True
            return "plain text"

    class FakeReader:
        def __init__(self, _p):
            self.pages = [FakePage()]

    import sys
    import types
    monkeypatch.setitem(sys.modules, "pypdf", types.SimpleNamespace(PdfReader=FakeReader))
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    assert office.extract_text(pdf) == "## Trang 1\n\nplain text"
    assert called.get("pypdf")


def test_mineru_missing_binary_raises_valueerror(monkeypatch, tmp_path):
    monkeypatch.setenv("SB_MINERU_CMD", "definitely-not-a-real-mineru-binary")
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    with pytest.raises(ValueError):
        office._pdf_mineru(pdf)


def test_mineru_starts_server_once_then_retries(monkeypatch, tmp_path):
    calls: list = []
    state = {"up": False}

    def run(args, capture_output, text, timeout):  # noqa: ARG001
        calls.append(list(args))
        if args[1:3] == ["server", "start"]:
            state["up"] = True
            return subprocess.CompletedProcess(args, 0, "Server started", "")
        if not state["up"]:
            msg = "Error: Local mineru server is not running. Run 'mineru server start'."
            return subprocess.CompletedProcess(args, 1, "", msg)
        out = Path(args[args.index("-o") + 1])
        out.write_text("# parsed", encoding="utf-8")
        return subprocess.CompletedProcess(args, 0, "", "")

    monkeypatch.setattr(subprocess, "run", run)
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    assert office._pdf_mineru(pdf) == "# parsed"
    assert [c[1] for c in calls] == ["parse", "server", "parse"]


def test_mineru_without_output_file_is_error(monkeypatch, tmp_path):
    def run(args, capture_output, text, timeout):  # noqa: ARG001
        return subprocess.CompletedProcess(args, 0, "still parsing, next: ...", "")

    monkeypatch.setattr(subprocess, "run", run)
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    with pytest.raises(ValueError):
        office._pdf_mineru(pdf)
