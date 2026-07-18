"""Test Control Panel web (webapp.py) — endpoint bọc engine, tmp vault + mock LLM."""

from __future__ import annotations

import time
from pathlib import Path

from secondbrain import webapp, wiki


def _page(vault: Path, name: str, body: str = "x", **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-07-01", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


def test_status_reports_page_count(tmp_path: Path):
    _page(tmp_path, "GraphRAG", summary="đồ thị")
    body, code = webapp._do_status(tmp_path)
    assert code == 200 and body["pages"] == 1 and "backup" in body


def test_pages_lists_active(tmp_path: Path):
    _page(tmp_path, "A", summary="s1")
    _page(tmp_path, "B", summary="s2")
    body, code = webapp._do_pages(tmp_path)
    titles = {p["title"] for p in body["pages"]}
    assert code == 200 and {"A", "B"} <= titles


def test_page_renders_markdown(tmp_path: Path):
    _page(tmp_path, "A", body="## Tiêu đề\n\nnội dung")
    body, code = webapp._do_page(tmp_path, "A")
    assert code == 200 and "<h2>" in body["html"]
    _, code404 = webapp._do_page(tmp_path, "KhôngCó")
    assert code404 == 404


def test_ask_returns_answer_and_sources(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Mem0", body="Mem0 là bộ nhớ agent.", summary="memory")
    monkeypatch.setattr(wiki, "answer", lambda v, q, **k: {
        "answer": "TRẢ LỜI", "found": True, "mode": "qa",
        "pages": [{"title": "Mem0", "snippet": "x"}],
    })
    body, code = webapp._do_ask(tmp_path, {"question": "Mem0 là gì?"})
    assert code == 200 and body["answer"] == "TRẢ LỜI" and body["pages"] == ["Mem0"]


def test_ask_empty_question_400(tmp_path: Path):
    body, code = webapp._do_ask(tmp_path, {"question": "  "})
    assert code == 400


def test_add_url_captures_and_spawns_job(tmp_path: Path, monkeypatch):
    (tmp_path / "00_Inbox").mkdir(parents=True)
    saved = tmp_path / "00_Inbox" / "note.md"
    saved.write_text("---\ntags: []\n---\n# note\n\nx\n", encoding="utf-8")

    from secondbrain import capture
    monkeypatch.setattr(
        capture, "capture_from_url",
        lambda url, vault, save=True: capture.CaptureResult(
            title="Bài viết", content="x", source=url, saved_path=saved),
    )
    monkeypatch.setattr(wiki, "ingest", lambda v, s: {"action": "created", "pages": [
        {"title": "Bài viết"}]})
    body, code = webapp._do_add(tmp_path, {"url": "https://example.com"})
    assert code == 200 and body["added"] == "Bài viết" and "job_id" in body
    for _ in range(40):                       # đợi job nền xong
        if webapp._JOBS[body["job_id"]]["status"] != "running":
            break
        time.sleep(0.05)
    assert webapp._JOBS[body["job_id"]]["status"] == "done"


def test_add_rejects_unknown_file_type(tmp_path: Path):
    import base64
    body, code = webapp._do_add(tmp_path, {
        "filename": "virus.exe", "data_b64": base64.b64encode(b"x").decode()})
    assert code == 400 and "không hỗ trợ" in body["error"]


def test_add_requires_url_or_file(tmp_path: Path):
    body, code = webapp._do_add(tmp_path, {})
    assert code == 400


def test_panel_alive_detects_running_panel(tmp_path: Path):
    """Bấm shortcut lần 2: probe /status nhận ra panel ĐANG chạy (cổng ephemeral)."""
    import threading
    from http.server import ThreadingHTTPServer

    webapp._Handler.vault = tmp_path
    (tmp_path / "_Wiki").mkdir(parents=True, exist_ok=True)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), webapp._Handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    try:
        assert webapp._panel_alive(port) is True
    finally:
        httpd.shutdown()


def test_panel_alive_false_on_free_port(tmp_path: Path):
    """Cổng trống (không ai listen) → False, không văng exception."""
    import socket

    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    free_port = s.getsockname()[1]
    s.close()                                 # nhả ra → chắc chắn không ai listen
    assert webapp._panel_alive(free_port) is False


def test_panel_alive_false_on_foreign_app(tmp_path: Path):
    """App KHÁC trả 200 trên / nhưng thiếu marker 'Bộ Não' → False (không nhận vơ)."""
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class _Foreign(BaseHTTPRequestHandler):
        def do_GET(self):
            body = b"<html>some other local app</html>"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), _Foreign)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        assert webapp._panel_alive(port) is False
    finally:
        httpd.shutdown()
