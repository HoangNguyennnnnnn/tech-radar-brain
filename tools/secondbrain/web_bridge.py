"""Cầu nối JSON cho Web Control Panel (`web/`).

Đọc MỘT object JSON `{cmd, ...}` từ stdin → gọi engine ở mức HÀM (như `mcp_server.py` bọc cho
MCP) → in MỘT object JSON ra stdout. Node (Next.js API route) spawn tiến trình này qua
`uv run --extra ai --directory <repo> python -m secondbrain.web_bridge` → khỏi phải parse bảng
Rich của CLI, khỏi giữ tiến trình dài hạn.

Các lệnh cần engine (LLM/embedding) đi qua đây; việc chỉ-đọc-file (list/đọc trang, radar, status)
Node tự làm bằng fs cho nhanh. Model cho `ask` lấy từ env `SB_LLM_MODEL` (Node truyền gemini vào,
vì `.env` để `antigravity` chỉ chạy trong IDE) — `load_dotenv(override=False)` nên env này thắng.
"""

from __future__ import annotations

import json
import os
import sys
import traceback
from pathlib import Path
from typing import Any

# Note thô người dùng TỰ tạo/sửa trên web → CHỈ 2 thư mục này (an toàn, không đụng _Wiki/00_Inbox).
_RAW_DIRS = {"Daily", "Notes"}
_TEMPLATE_FILE = {
    "basic": "Ghi chú nhanh (Basic)",
    "daily": "Ghi chú hàng ngày (Daily)",
    "idea": "Ý tưởng (Idea)",
    "task": "Việc cần làm (Task)",
    "meeting": "Họp (Meeting)",
    "study": "Học tập (Study)",
    "research": "Nghiên cứu (Research)",
}
# Nhãn mặc định khi note KHÔNG có tiêu đề → dùng đặt tên file (Notes/YYYY-MM-DD <nhãn>).
_KIND_SLUG = {
    "basic": "Ghi chú", "idea": "Ý tưởng", "task": "Việc",
    "meeting": "Họp", "study": "Học", "research": "Nghiên cứu", "plan": "Kế hoạch",
}



def _env_on(name: str) -> bool:
    """Cờ env bật/tắt: rỗng/0/false/off/no = TẮT (đồng bộ `wiki.retrieval._env_on`)."""
    return os.environ.get(name, "").strip().lower() not in ("", "0", "false", "off", "no")

def _sub_template(text: str, title: str) -> str:
    """Thay placeholder Obsidian {{date}}/{{time}}/{{title}} khi tạo note từ mẫu."""
    import datetime as _dt

    now = _dt.datetime.now()
    return (
        text.replace("{{date}}", now.date().isoformat())
        .replace("{{time}}", now.strftime("%H:%M"))
        .replace("{{title}}", title or "")
    )


def _recent_inbox_items(vault: str, limit: int = 25) -> list[dict]:
    """Đọc N note thô MỚI NHẤT trong 00_Inbox → [{title, url}] cho UI hiện + link 'đọc chi tiết'."""
    import re as _re
    from pathlib import Path

    import frontmatter
    inbox = Path(vault) / "00_Inbox"
    files = sorted(inbox.glob("*radar*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    out: list[dict] = []
    for f in files[: max(limit, 1)]:
        try:
            post = frontmatter.load(f)
        except Exception:  # noqa: BLE001 — file hỏng → bỏ
            continue
        m = _re.search(r"(?m)^#\s+(.+)$", post.content)          # H1 = tiêu đề bài thật
        title = (m.group(1).strip() if m else f.stem)
        url = str(post.get("source") or "")
        if not url:                                              # fallback: URL đầu trong body
            um = _re.search(r"https?://\S+", post.content)
            url = um.group(0) if um else ""
        out.append({"title": title[:120], "url": url})
    return out


def _pages(res_pages: list[dict]) -> list[dict]:
    """Rút gọn page dict của engine về đúng thứ UI cần (title/snippet/coverage/status/path)."""
    out = []
    for p in res_pages or []:
        out.append({
            "title": p.get("title"),
            "snippet": (p.get("snippet") or "")[:500],
            "coverage": p.get("coverage"),
            "status": p.get("status"),
            "path": p.get("path"),
        })
    return out


def handle(req: dict) -> dict[str, Any]:
    cmd = req.get("cmd")
    vault = req.get("vault")
    if cmd == "ping":                      # health-check/warm-up cho worker thường trực
        return {"ok": True}
    from . import wiki

    if cmd == "ask":
        q = req.get("question", "")
        multihop = True if req.get("multihop") is None else bool(req.get("multihop"))
        rr = req.get("rerank")
        rerank = _env_on("SB_RERANKER") if rr is None else bool(rr)
        raw_fallback = True if req.get("raw_fallback") is None else bool(req.get("raw_fallback"))
        refine = True if req.get("refine") is None else bool(req.get("refine"))
        model = req.get("model") or ""     # user chọn model ở web (rỗng → routing mặc định)
        lang = req.get("lang") or ""       # ngôn ngữ giao diện (vi/en/ja) → LLM trả lời đúng tiếng
        if multihop:        # 🔎 Đa bước: compositional retrieval (đi theo [[link]])
            r = wiki.answer_multihop(vault, q, k=req.get("k", 5),
                                     mode=req.get("mode", "auto"),
                                     history=req.get("history", ""), rerank=rerank,
                                     model=model, lang=lang,
                                     raw_fallback=raw_fallback, refine=refine)
        else:
            r = wiki.answer(vault, q, k=req.get("k", 8),
                            mode=req.get("mode", "auto"),
                            task=req.get("task", "compile"),
                            history=req.get("history", ""), rerank=rerank,
                            model=model, lang=lang,
                            raw_fallback=raw_fallback, refine=refine)
        return {
            "answer": r.get("answer"),
            "mode": r.get("mode"),
            "found": r.get("found", False),
            "error": r.get("error"),
            "steps": r.get("steps"),
            "strategy": r.get("strategy"),
            "wiki_score": r.get("wiki_score"),
            "raw_fallback": r.get("raw_fallback"),
            "raw_pages": r.get("raw_pages"),
            "refine": r.get("refine"),
            "pages": _pages(r.get("pages", [])),
        }

    if cmd == "summarize":  # nén hồi quy lượt cũ → 1 tóm tắt bền (trí nhớ hội thoại tầng 2)
        s = wiki.summarize_dialogue(req.get("old", ""), req.get("turns", ""))
        return {"summary": s}

    if cmd == "search":
        rr = req.get("rerank")
        rerank = _env_on("SB_RERANKER") if rr is None else bool(rr)
        hits = wiki.search(vault, req.get("query", ""), k=req.get("k", 8), rerank=rerank)
        return {"results": [
            {"title": getattr(h, "title", None), "score": round(getattr(h, "score", 0.0), 3),
             "snippet": getattr(h, "snippet", "")}
            for h in hits
        ]}

    if cmd == "query":
        r = wiki.query_context(vault, req.get("question", ""), k=req.get("k", 8))
        return {"found": r.get("found", False), "pages": _pages(r.get("pages", []))}

    if cmd == "capture_url":
        # capture.* nhận vault là Path (làm `vault / _INBOX`), KHÔNG wrap str như wiki.* → phải
        # Path(vault) ở đây kẻo TypeError str/str.
        from . import capture
        res = capture.capture_from_url(req.get("url", ""), Path(vault), save=True)
        # saved_path là Path → str() cho JSON (json.dumps không serialize Path).
        return {"title": res.title, "saved_path": str(res.saved_path) if res.saved_path else None}

    if cmd == "capture_file":
        # Office/PDF (.docx/.xlsx/.pptx/.pdf) — engine trích text. .pdf cần `--extra pdf` (Node có).
        from . import capture
        res = capture.capture_from_file(req.get("path", ""), Path(vault), save=True)
        return {"title": res.title, "saved_path": str(res.saved_path) if res.saved_path else None}

    if cmd == "capture_text":
        # File văn bản (.md/.txt/.csv/.json…) — office KHÔNG trích được nên Node đọc text sẵn, ta
        # chỉ bọc thành note đúng schema qua helper capture (giữ 1 nguồn định dạng note duy nhất).
        from datetime import date

        from . import capture
        title = (req.get("title") or "Tài liệu tải lên").strip()
        filename = req.get("filename", "upload.txt")
        text = (req.get("text") or "").strip() or "_(file rỗng)_"
        body = f"> Nguồn (file): {filename}\n\n{text}"
        content = capture._build_note(
            title, body, source=f"file:{filename}", tags=["type/file-capture", "type/text"]
        )
        fname = f"{date.today().isoformat()}_{capture._slugify(title)}.md"
        saved = capture._save(content, fname, Path(vault))
        return {"title": title, "saved_path": str(saved)}

    if cmd == "ingest":
        # Mặc định WiCER ON + 2-phase (extract facts → compile); --one-shot chỉ qua two_phase=false.
        verify = True if req.get("verify") is None else bool(req.get("verify"))
        tp = req.get("two_phase")
        two_phase = None if tp is None else bool(tp)
        return wiki.ingest(
            vault, req.get("source", ""),
            page_title=req.get("title") or None,
            verify=verify, two_phase=two_phase,
        )

    if cmd == "inbox_list":
        # Liệt kê note thô trong 00_Inbox (mới nhất trước) cho panel "Nạp wiki". Trả:
        #  · items: danh sách HIỂN THỊ (cắt `limit`, có title + cờ `ingested`)
        #  · total: TỔNG số nguồn thô (khớp status.inboxCount = countMd → hết lệch 64 vs 40)
        #  · pending: số nguồn CHƯA nạp (tính trên TOÀN BỘ — so meta/ledger, không đọc body)
        import re as _re

        import frontmatter

        from .vault_io import inbox_files
        limit = int(req.get("limit") or 300)
        # 00_Inbox + Clippings (Obsidian Web Clipper) — clip từ trình duyệt hiện ngay để nạp
        files = sorted(inbox_files(vault), key=lambda p: p.stat().st_mtime, reverse=True)
        # frontmatter wiki_status HOẶC ledger key canonical (không phụ thuộc CWD)
        done_flags = [wiki.is_source_ingested(vault, f) for f in files]
        total = len(files)
        pending = sum(1 for d in done_flags if not d)
        out: list[dict] = []
        for f, done in zip(files[: max(limit, 1)], done_flags, strict=False):
            try:
                post = frontmatter.load(f)
                m = _re.search(r"(?m)^#\s+(.+)$", post.content)
                title = (m.group(1).strip() if m else f.stem)[:120]
            except Exception:  # noqa: BLE001 — file hỏng → dùng tên file
                title = f.stem[:120]
            out.append({"title": title, "name": f.name, "path": str(f), "ingested": done})
        return {"items": out, "total": total, "pending": pending}

    if cmd == "save_body":
        # SỬA/TẠO note từ web editor (user chủ động bấm 'Cập nhật wiki' — không phải LLM tự ghi).
        # Trang CÓ SẴN: giữ nguyên frontmatter, chỉ thay body + updated. CHƯA có: tạo mới qua
        # write_page (type=note, draft). Chỉ cho ghi trong _Wiki (chặn traversal), cấm 00_Inbox.
        import datetime as _dt

        import frontmatter

        from . import wiki

        title = wiki.safe_title(str(req.get("title") or "").strip())
        body = str(req.get("body") or "")
        if not title:
            return {"error": "title required"}
        wdir = wiki.wiki_dir(vault)
        fp = (wdir / f"{title}.md").resolve()
        if wdir.resolve() not in fp.parents:
            return {"error": "path ngoài _Wiki"}
        if fp.exists():
            post = frontmatter.load(fp)
            post.content = body
            post["updated"] = _dt.date.today().isoformat()
            fp.write_text(frontmatter.dumps(post), encoding="utf-8")
            wiki.rebuild_index(vault)
            action = "updated"
        else:
            res = wiki.write_page(vault, title, body, page_type="note",
                                  tags=["type/note", "web-edit"])
            action = res["action"]
        wiki.log_event(vault, "edit", title, "(web editor)")
        return {"title": title, "action": action}

    if cmd == "new_note":       # user chủ động tạo note thô từ MẪU (Daily/Notes — vùng an toàn)
        import datetime as _dt
        import re as _re

        kind = str(req.get("template") or "daily")
        title = str(req.get("title") or "").strip()
        vroot = Path(vault)
        tmpl_name = _TEMPLATE_FILE.get(kind, _TEMPLATE_FILE["daily"])
        tmpl = vroot / "_Templates" / f"{tmpl_name}.md"
        fallback = "---\ntype: note\n---\n\n# {{title}}\n"
        text = tmpl.read_text(encoding="utf-8") if tmpl.exists() else fallback
        today = _dt.date.today().isoformat()
        if kind == "daily":                      # daily = 1 note/ngày → mở lại note hôm nay
            rel, disp = f"Daily/{today}.md", today
        else:                                    # còn lại: KHÔNG đè — tên trùng thì thêm (2),(3)…
            slug = _re.sub(r'[\\/:*?"<>|]', "-", (title or _KIND_SLUG.get(kind, "Ghi chú")))
            slug = slug[:60].strip() or "note"
            base = f"{today} {slug}"
            rel = f"Notes/{base}.md"
            n = 2
            while (vroot / rel).exists():
                rel = f"Notes/{base} ({n}).md"
                n += 1
            disp = rel[len("Notes/"):-3]
        fp = (vroot / rel).resolve()
        if vroot.resolve() not in fp.parents or fp.parent.name not in _RAW_DIRS:
            return {"error": "path không hợp lệ"}
        created = not fp.exists()
        if created:
            fp.parent.mkdir(parents=True, exist_ok=True)
            fp.write_text(_sub_template(text, title or disp), encoding="utf-8")
        return {"rel": rel, "title": disp, "created": created,
                "body": fp.read_text(encoding="utf-8")}

    if cmd == "save_raw":       # lưu note thô đã sửa trên web — CHỈ trong Daily/Notes
        rel = str(req.get("rel") or "")
        body = str(req.get("body") or "")
        vroot = Path(vault)
        fp = (vroot / rel).resolve()
        if (vroot.resolve() not in fp.parents or fp.parent.name not in _RAW_DIRS
                or fp.suffix != ".md"):
            return {"error": "path không hợp lệ"}
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(body, encoding="utf-8")
        return {"ok": True, "rel": rel}

    if cmd == "append_note":    # GOM phát hiện/ý hay khi chat vào 1 note theo NGÀY
        import datetime as _dt

        kind = str(req.get("template") or "research")
        block = str(req.get("block") or "").strip()
        if not block:
            return {"error": "block rỗng"}
        vroot = Path(vault)
        today = _dt.date.today().isoformat()
        if kind == "daily":
            rel = f"Daily/{today}.md"
        else:                    # note GOM ỔN ĐỊNH theo ngày → mọi phát hiện cùng ngày dồn 1 chỗ
            rel = f"Notes/{today} {_KIND_SLUG.get(kind, 'Ghi chú')}.md"
        fp = (vroot / rel).resolve()
        if vroot.resolve() not in fp.parents or fp.parent.name not in _RAW_DIRS:
            return {"error": "path không hợp lệ"}
        fp.parent.mkdir(parents=True, exist_ok=True)
        if not fp.exists():      # chưa có → khởi tạo từ mẫu (nếu có) rồi mới nối
            tname = _TEMPLATE_FILE.get(kind)
            tmpl = vroot / "_Templates" / f"{tname}.md" if tname else None
            if tmpl and tmpl.exists():
                head = _sub_template(tmpl.read_text(encoding="utf-8"), "")
            else:
                label = _KIND_SLUG.get(kind, "")
                head = (f"---\ntype: note\ndate: {today}\ncreated: {today}\ntags: [note]\n"
                        f"status: draft\nconfidence: medium\n---\n\n# {today} {label}\n")
            fp.write_text(head, encoding="utf-8")
        with fp.open("a", encoding="utf-8") as f:
            f.write("\n\n" + block + "\n")
        return {"ok": True, "rel": rel}

    if cmd == "lint":
        rep = wiki.lint(vault)
        return {
            "total_pages": rep.total_pages,
            "orphans": len(rep.orphans),
            "broken_links": len(rep.broken_links),
            "stale": len(rep.stale),
            "missing_frontmatter": len(rep.missing_frontmatter),
            "contradictions": len(rep.contradictions),
            "weak_support": len(rep.weak_support),   # epistemic: provenance yếu (0-LLM)
            "outdated_sources": len(rep.outdated_sources),   # nguồn đổi sau khi trang biên dịch
            "unsupported_numbers": len(rep.unsupported_numbers),  # số đo không có trong nguồn
            "duplicated_passages": len(rep.duplicated_passages),  # cặp trang chép câu của nhau
            "oversized_pages": len(rep.oversized_pages),          # trang phải tách
            "vanished_pages": len(rep.vanished_pages),            # bị xoá ngoài tool → link gãy
            # + DANH SÁCH tên cụ thể (để UI hiện file nào, bấm mở) — cắt 60 tránh phình.
            "orphan_list": list(rep.orphans)[:60],
            "stale_list": list(rep.stale)[:60],
            "broken_list": list(rep.broken_links)[:60],
            "weak_support_list": list(rep.weak_support)[:60],
            "outdated_sources_list": list(rep.outdated_sources)[:60],
            "unsupported_numbers_list": list(rep.unsupported_numbers)[:60],
            "duplicated_passages_list": list(rep.duplicated_passages)[:60],
            "oversized_pages_list": list(rep.oversized_pages)[:60],
            "vanished_pages_list": list(rep.vanished_pages)[:60],
            "same_concept_pages": len(rep.same_concept_pages),    # 2 trang 1 khái niệm
            "stub_pages": len(rep.stub_pages),                    # trang < 40 từ văn xuôi
            "same_concept_pages_list": list(rep.same_concept_pages)[:60],
            "stub_pages_list": list(rep.stub_pages)[:60],
        }

    if cmd == "autolink":
        # Nối [[wikilink]] cho mọi lần nhắc tên/alias trang chưa link → DE-ORPHAN (0 LLM).
        from . import wikilink
        res = wikilink.run(vault, apply=True, review=False)
        return {"links": res.get("links", 0)}

    if cmd == "fix_links":
        # Gỡ link GÃY (trỏ trang không tồn tại) → chữ thường (0 LLM). apply mặc định True cho web.
        r = wiki.unlink_broken_links(vault, apply=bool(req.get("apply", True)))
        return {"pages": r["pages"], "unlinked": r["unlinked"], "targets": r["targets"][:30]}

    if cmd == "crawl":
        # Crawl tin + TRẢ VỀ danh sách item kèm link (user muốn 'đường dẫn tới chi tiết').
        from . import radar
        r = radar.crawl(vault, days=req.get("days", 7), enrich=req.get("enrich", False))
        return {"new_items": r.new_items, "off_topic": r.off_topic,
                "items": _recent_inbox_items(vault, r.new_items or 25)}

    if cmd == "radar_notes":
        # BƯỚC BIẾN RAW → TRANG: LLM (Gemini, task=cheap) GOM tin thô gần đây thành trang chủ đề
        # 2 lớp (tóm tắt ↔ chi tiết). Đây là mảnh còn thiếu khiến 00_Inbox phình mà ít trang wiki:
        # nút 'Crawl' chỉ hút raw, phải chạy notes mới sinh/ cập nhật trang.
        from . import radar
        r = radar.synthesize_notes(vault, limit=int(req.get("limit") or 40))
        return {"notes": r.get("notes", 0), "updated": r.get("updated", 0),
                "archived": r.get("archived", 0), "linked": r.get("linked", 0),
                "titles": (r.get("titles") or [])[:20], "error": r.get("error")}

    if cmd == "radar_pause":
        # TẠM DỪNG radar để TIẾT KIỆM TOKEN: marker file _meta/.radar_paused. Có 'set' → ghi/xoá;
        # luôn trả trạng thái hiện tại. nightly.ps1 + nút Cập nhật đọc marker này để bỏ bước LLM.
        marker = wiki.meta_dir(vault) / ".radar_paused"
        if "set" in req:
            if req.get("set"):
                marker.parent.mkdir(parents=True, exist_ok=True)
                marker.write_text("paused\n", encoding="utf-8")
            elif marker.exists():
                marker.unlink()
        return {"paused": marker.exists()}

    return {"error": f"unknown cmd: {cmd}"}


def _handle_safe(req: dict) -> dict[str, Any]:
    try:
        return handle(req)
    except Exception as e:  # noqa: BLE001 — mọi lỗi engine → JSON để Node hiện, kèm trace ngắn
        return {"error": str(e), "trace": traceback.format_exc()[-1000:]}


def serve() -> None:
    """WORKER THƯỜNG TRỰC (tăng tốc web): loop đọc từng DÒNG JSON từ stdin → in 1 DÒNG JSON.

    Vì sao: mỗi request web mà spawn Python mới thì trả giá uv-resolve + import litellm +
    load model embedding (~10-15s) MỖI LẦN — user hỏi 1 câu chờ rất lâu. Giữ 1 tiến trình
    sống (như mcp_server) → chỉ trả giá 1 lần lúc khởi động; các call sau chỉ tốn việc thật.
    Đọc BINARY readline (không iterator text — pipe Windows read-ahead làm kẹt dòng đầu).
    Mỗi request có 'id' → echo lại trong response để Node khớp promise.
    """
    stdin = sys.stdin.buffer
    stdout = sys.stdout.buffer
    while True:
        raw = stdin.readline()
        if not raw:                        # EOF → Node đóng worker
            break
        line = raw.decode("utf-8", errors="replace").strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception as e:  # noqa: BLE001 — dòng hỏng → báo lỗi, giữ loop sống
            out: dict[str, Any] = {"error": f"bad json: {e}"}
            req = {}
        else:
            out = _handle_safe(req)
        if isinstance(req, dict) and "id" in req:
            out["id"] = req["id"]
        stdout.write((json.dumps(out, ensure_ascii=False) + "\n").encode("utf-8"))
        stdout.flush()


def main() -> None:
    # Ép UTF-8 cho stdio (Windows mặc định cp1252 → tiếng Việt trong JSON gây UnicodeEncodeError
    # khi chạy tay; Node đã truyền PYTHONUTF8 nhưng reconfigure cho chắc mọi đường gọi).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001 — stream không hỗ trợ reconfigure → bỏ qua
            pass
    if "--serve" in sys.argv:              # chế độ worker thường trực (web dùng)
        serve()
        return
    # One-shot (tương thích cũ / chạy tay): đọc TOÀN BỘ stdin → 1 JSON.
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        req = json.loads(raw)
    except Exception as e:  # noqa: BLE001 — input hỏng → trả lỗi JSON, không sập
        sys.stdout.write(json.dumps({"error": f"bad json: {e}"}))
        return
    out = _handle_safe(req)
    sys.stdout.write(json.dumps(out, ensure_ascii=False))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
