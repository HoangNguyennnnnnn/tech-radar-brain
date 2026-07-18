"""Control Panel web cục bộ — mặt tiền DỄ DÙNG cho người non-tech.

`sb app` → mở trình duyệt localhost, 3 nút lớn: Thêm nguồn / Hỏi / Xem. Bọc engine sẵn có
(capture, wiki.ingest/answer, measure, errorbook, backup) qua HTTP — giống mcp_server.py bọc
cho MCP. 0 dep nặng mới: stdlib http.server + 1 trang HTML inline. Bind 127.0.0.1 (không phơi mạng).
"""

from __future__ import annotations

import base64
import json
import os
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

_MAX_UPLOAD = 20 * 1024 * 1024        # 20MB/file
_OK_EXT = {".md", ".txt", ".pdf", ".docx", ".xlsx", ".pptx"}

_JOBS: dict[str, dict] = {}           # job_id → {status, detail}
_LOCK = threading.Lock()


def _set_job(job_id: str, status: str, detail: str = "") -> None:
    with _LOCK:
        _JOBS[job_id] = {"status": status, "detail": detail}


def _ingest_job(vault: Path, source_path: str, job_id: str) -> None:
    """Chạy NỀN: raw note → wiki (LLM). Thiếu LLM → job 'error' nhưng note raw vẫn còn."""
    from . import wiki

    try:
        res = wiki.ingest(vault, source_path)
        act = res.get("action")
        if act in ("failed", None):
            _set_job(job_id, "error", res.get("error", "ingest lỗi (thiếu LLM?)"))
        else:
            titles = ", ".join(w["title"] for w in res.get("pages", []))
            _set_job(job_id, "done", f"đã tạo/cập nhật: {titles or res.get('title', '')}")
    except Exception as e:  # noqa: BLE001 — không sập server; note raw đã lưu
        _set_job(job_id, "error", str(e))


# ── engine wrappers (mỗi hàm trả (dict, http_code)) ───────────────────────────

def _do_add(vault: Path, payload: dict) -> tuple[dict, int]:
    """Thêm nguồn: link (capture web) hoặc file (base64). Rồi ingest NỀN → job_id."""
    from . import capture

    url = (payload.get("url") or "").strip()
    fname = (payload.get("filename") or "").strip()
    try:
        if url:
            res = capture.capture_from_url(url, vault, save=True)
            saved = res.saved_path
            title = res.title
        elif fname and payload.get("data_b64"):
            ext = Path(fname).suffix.lower()
            if ext not in _OK_EXT:
                return {"error": f"loại file không hỗ trợ: {ext}"}, 400
            raw = base64.b64decode(payload["data_b64"])
            if len(raw) > _MAX_UPLOAD:
                return {"error": "file quá lớn (>20MB)"}, 400
            tmp = vault / "00_Inbox" / "_uploads"
            tmp.mkdir(parents=True, exist_ok=True)
            fp = tmp / fname
            fp.write_bytes(raw)
            if ext in (".md", ".txt"):
                dest = vault / "00_Inbox" / fname
                dest.write_bytes(raw)
                saved, title = dest, Path(fname).stem
            else:
                res = capture.capture_from_file(fp, vault, save=True)
                saved, title = res.saved_path, res.title
        else:
            return {"error": "cần 'url' hoặc file"}, 400
    except Exception as e:  # noqa: BLE001
        return {"error": f"không thêm được: {e}"}, 500

    job_id = uuid.uuid4().hex[:8]
    _set_job(job_id, "running", "đang tiêu hoá vào bộ não…")
    if saved:
        threading.Thread(
            target=_ingest_job, args=(vault, str(saved), job_id), daemon=True
        ).start()
    else:
        _set_job(job_id, "done", "đã lưu (không cần ingest)")
    return {"added": title, "job_id": job_id}, 200


def _do_ask(vault: Path, payload: dict) -> tuple[dict, int]:
    from . import wiki

    q = (payload.get("question") or "").strip()
    if not q:
        return {"error": "câu hỏi trống"}, 400
    fn = wiki.answer_multihop if payload.get("multihop") else wiki.answer
    try:
        res = fn(vault, q)
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}, 500
    return {
        "answer": res.get("answer"),
        "found": res.get("found", False),
        "pages": [p.get("title") for p in res.get("pages", [])],
        "mode": res.get("mode"),
    }, 200


def _do_status(vault: Path) -> tuple[dict, int]:
    from . import errorbook, wiki

    m = wiki.measure(vault)
    try:
        eb = errorbook.discover(vault)
        open_errs = eb.get("open", 0)
    except Exception:  # noqa: BLE001
        open_errs = 0
    healthy = m.broken_links == 0 and open_errs < 20
    return {
        "pages": m.pages,
        "reuse_rate": round((m.reuse_rate or 0) * 100),
        "broken_links": m.broken_links,
        "open_errors": open_errs,
        "healthy": healthy,
        "backup": _last_backup(vault),
    }, 200


def _do_pages(vault: Path) -> tuple[dict, int]:
    from . import wiki

    pages = [
        {"title": p.title, "summary": str(p.meta.get("summary", ""))[:120]}
        for p in wiki.iter_wiki_pages(vault) if wiki._is_active(p)
    ]
    pages.sort(key=lambda x: x["title"].lower())
    return {"pages": pages[:500]}, 200


def _do_page(vault: Path, title: str) -> tuple[dict, int]:
    from . import wiki

    fp = wiki.wiki_dir(vault) / f"{title}.md"
    if not fp.exists():
        return {"error": "không thấy trang"}, 404
    from .vault_io import load_note

    body = load_note(fp).body
    try:
        from markdown_it import MarkdownIt

        html = MarkdownIt().render(body)
    except Exception:  # noqa: BLE001
        html = "<pre>" + body.replace("<", "&lt;") + "</pre>"
    return {"title": title, "html": html}, 200


def _do_backup(vault: Path) -> tuple[dict, int]:
    import subprocess

    script = Path(__file__).resolve().parent.parent.parent / "scripts" / "backup.ps1"
    if not script.exists():
        return {"error": "không thấy scripts/backup.ps1"}, 500
    try:
        out = subprocess.run(
            ["powershell", "-File", str(script)],
            capture_output=True, text=True, timeout=120, cwd=str(script.parent.parent),
        )
        return {"ok": out.returncode == 0, "log": (out.stdout or out.stderr)[-500:]}, 200
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}, 500


def _last_backup(vault: Path) -> str:
    """Lần commit git gần nhất (đại diện sao lưu) — 'chưa rõ' nếu không có git."""
    import subprocess

    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cr"],
            capture_output=True, text=True, timeout=10,
            cwd=str(Path(__file__).resolve().parent.parent.parent),
        )
        return (out.stdout or "").strip() or "chưa rõ"
    except Exception:  # noqa: BLE001
        return "chưa rõ"


# ── HTTP handler ──────────────────────────────────────────────────────────────

class _Handler(BaseHTTPRequestHandler):
    vault: Path = Path(".")

    def log_message(self, *a):        # tắt log stderr ồn ào
        pass

    def _send(self, obj, code: int = 200) -> None:
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self) -> None:
        body = _PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length", 0))
        if not n:
            return {}
        try:
            return json.loads(self.rfile.read(n).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return {}

    def do_GET(self) -> None:      # noqa: N802
        u = urlparse(self.path)
        if u.path in ("/", "/index.html"):
            return self._html()
        if u.path == "/status":
            return self._send(*_do_status(self.vault))
        if u.path == "/pages":
            return self._send(*_do_pages(self.vault))
        if u.path == "/page":
            t = (parse_qs(u.query).get("title") or [""])[0]
            return self._send(*_do_page(self.vault, t))
        if u.path.startswith("/job/"):
            with _LOCK:
                j = _JOBS.get(u.path.rsplit("/", 1)[-1], {"status": "unknown"})
            return self._send(j)
        return self._send({"error": "not found"}, 404)

    def do_POST(self) -> None:     # noqa: N802
        u = urlparse(self.path)
        p = self._body()
        if u.path == "/add":
            return self._send(*_do_add(self.vault, p))
        if u.path == "/ask":
            return self._send(*_do_ask(self.vault, p))
        if u.path == "/backup":
            return self._send(*_do_backup(self.vault))
        return self._send({"error": "not found"}, 404)


def _panel_alive(port: int) -> bool:
    """Control Panel ĐÃ chạy sẵn ở port này? Probe GET / (HTML tĩnh, tức thời — KHÔNG dùng
    /status vì nó chạy measure, máy lạnh có thể quá timeout) + marker phân biệt app khác."""
    import urllib.request

    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2) as r:
            return r.status == 200 and "Bộ Não" in r.read(4096).decode("utf-8", "ignore")
    except OSError:
        return False


class _Server(ThreadingHTTPServer):
    # Windows: SO_REUSEADDR cho phép bind ĐÈ cổng đang dùng (khác Unix) → lần chạy 2
    # chiếm ngầm cổng và treo thay vì báo lỗi. Tắt trên Windows để bind fail rõ ràng;
    # Unix giữ True (tránh kẹt TIME_WAIT khi restart).
    allow_reuse_address = os.name != "nt"


def serve(vault: str | Path, *, port: int = 8765, open_browser: bool = True) -> None:
    """Khởi động Control Panel tại http://127.0.0.1:<port> (chỉ localhost).

    Người non-tech hay bấm shortcut lần 2 khi app đang chạy → không văng traceback:
    đã chạy sẵn thì chỉ mở lại trình duyệt; app KHÁC chiếm cổng thì nhắc đổi --port.
    """
    _Handler.vault = Path(vault)
    url = f"http://127.0.0.1:{port}"

    def _reopen() -> None:
        print(f"🧠 Bộ Não ĐÃ chạy sẵn: {url} — mở lại trình duyệt.")
        if open_browser:
            import webbrowser

            webbrowser.open(url)

    if _panel_alive(port):          # bấm shortcut lần 2 — probe TRƯỚC khi bind
        _reopen()
        return
    try:
        httpd = _Server(("127.0.0.1", port), _Handler)
    except OSError:
        if _panel_alive(port):      # race: panel vừa lên giữa probe và bind
            _reopen()
            return
        raise SystemExit(
            f"⚠ Cổng {port} đang bị chương trình khác dùng — thử: sb app --port {port + 1}"
        ) from None
    if open_browser:
        import webbrowser

        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    print(f"🧠 Bộ Não đang chạy: {url}  (Ctrl+C để dừng)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.shutdown()


# ── Trang HTML (inline, không CDN, theme-aware) ───────────────────────────────

_PAGE = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>🧠 Bộ Não Thứ Hai</title><style>
:root{--bg:#faf9f7;--fg:#1a1a1a;--mut:#666;--card:#fff;--line:#e5e2dd;--acc:#c0392b;--ok:#1e7d4f}
@media(prefers-color-scheme:dark){:root{--bg:#17181a;--fg:#e8e6e3;--mut:#9a9a9a;--card:#212226;--line:#33353a;--acc:#e05a4a;--ok:#3fbb7d}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);
font:16px/1.55 system-ui,Segoe UI,Roboto,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:24px;margin:.2em 0}.sub{color:var(--mut);margin:0 0 18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:14px 0}
.card h2{font-size:17px;margin:0 0 10px}
input,textarea,button{font:inherit;border-radius:10px}
input[type=text],textarea{width:100%;padding:10px 12px;border:1px solid var(--line);
background:var(--bg);color:var(--fg)}textarea{min-height:70px;resize:vertical}
button{cursor:pointer;border:0;background:var(--acc);color:#fff;padding:10px 16px;font-weight:600}
button.ghost{background:transparent;color:var(--fg);border:1px solid var(--line)}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:8px}
.drop{border:2px dashed var(--line);border-radius:10px;padding:14px;text-align:center;color:var(--mut);margin-top:8px}
.drop.over{border-color:var(--acc);color:var(--fg)}
.msg{margin-top:10px;font-size:14px;color:var(--mut)}
.ans{white-space:pre-wrap;margin-top:10px}.src{color:var(--mut);font-size:14px;margin-top:8px}
.bar{display:flex;gap:14px;flex-wrap:wrap;color:var(--mut);font-size:14px;align-items:center}
.dot{width:9px;height:9px;border-radius:50%;background:var(--ok);display:inline-block}
.dot.bad{background:var(--acc)}small{color:var(--mut)}
</style></head><body><div class="wrap">
<h1>🧠 Bộ Não Thứ Hai</h1><p class="sub">Thả nguồn → AI tự viết wiki → bạn hỏi. Không cần lệnh.</p>

<div class="card"><h2>➕ Thêm nguồn</h2>
<input type="text" id="url" placeholder="Dán link bài báo / trang web rồi bấm Thêm…">
<div class="row"><button onclick="addUrl()">Thêm link</button>
<span class="msg" id="addmsg"></span></div>
<div class="drop" id="drop">…hoặc <b>kéo-thả file</b> vào đây (pdf, word, excel, ppt, txt, md)</div>
</div>

<div class="card"><h2>💬 Hỏi bộ não</h2>
<textarea id="q" placeholder="Hỏi bất cứ điều gì bộ não đã học…"></textarea>
<div class="row"><button onclick="ask()">Hỏi</button>
<label><input type="checkbox" id="mh"> câu khó (đa-hop)</label>
<span class="msg" id="askmsg"></span></div>
<div class="ans" id="ans"></div><div class="src" id="src"></div>
</div>

<div class="card"><h2>📚 Xem bộ não</h2>
<div class="row"><button class="ghost" onclick="loadPages()">Danh sách trang</button>
<button class="ghost" onclick="backup()">💾 Sao lưu</button>
<span class="msg" id="bkmsg"></span></div>
<div id="pages" class="msg"></div><div id="page" class="ans"></div>
</div>

<div class="bar" id="status"><span>đang tải…</span></div>
</div><script>
const $=id=>document.getElementById(id);
async function jget(u){return (await fetch(u)).json()}
async function jpost(u,b){return (await fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})})).json()}
function poll(id){jget('/job/'+id).then(j=>{$('addmsg').textContent=j.detail||j.status;
if(j.status==='running')setTimeout(()=>poll(id),1500);else refresh()})}
async function addUrl(){const u=$('url').value.trim();if(!u)return;$('addmsg').textContent='đang thêm…';
const r=await jpost('/add',{url:u});if(r.error){$('addmsg').textContent='⚠ '+r.error;return}
$('url').value='';poll(r.job_id)}
async function ask(){const q=$('q').value.trim();if(!q)return;$('askmsg').textContent='đang nghĩ…';
$('ans').textContent='';$('src').textContent='';
const r=await jpost('/ask',{question:q,multihop:$('mh').checked});$('askmsg').textContent='';
if(r.error){$('ans').textContent='⚠ '+r.error;return}
if(r.answer){$('ans').textContent=r.answer}else if(r.found){$('ans').textContent='(Chưa cấu hình AI để trả lời. Trang liên quan bên dưới.)'}else{$('ans').textContent='Bộ não chưa có gì về câu này.'}
if(r.pages&&r.pages.length)$('src').textContent='📎 Nguồn: '+r.pages.join(' · ')}
async function loadPages(){const r=await jget('/pages');$('pages').innerHTML=r.pages.map(p=>
'<a href="#" onclick="viewPage(\\''+p.title.replace(/'/g,"\\\\'")+'\\');return false">'+p.title+'</a>').join(' · ')}
async function viewPage(t){const r=await jget('/page?title='+encodeURIComponent(t));$('page').innerHTML=r.html||r.error}
async function backup(){$('bkmsg').textContent='đang sao lưu…';const r=await jpost('/backup');
$('bkmsg').textContent=r.ok?'✓ đã sao lưu':('⚠ '+(r.error||'lỗi'))}
async function refresh(){const s=await jget('/status');const dot=s.healthy?'<span class=dot></span>':'<span class="dot bad"></span>';
$('status').innerHTML=dot+' <b>'+s.pages+'</b> trang · tái dùng '+s.reuse_rate+'% · '+
(s.open_errors?('⚠ '+s.open_errors+' lỗi'):'khoẻ')+' · sao lưu: '+s.backup}
const d=$('drop');['dragover','dragenter'].forEach(e=>d.addEventListener(e,ev=>{ev.preventDefault();d.classList.add('over')}));
['dragleave','drop'].forEach(e=>d.addEventListener(e,ev=>{ev.preventDefault();d.classList.remove('over')}));
d.addEventListener('drop',ev=>{const f=ev.dataTransfer.files[0];if(!f)return;const rd=new FileReader();
rd.onload=async()=>{$('addmsg').textContent='đang thêm '+f.name+'…';
const b64=rd.result.split(',')[1];const r=await jpost('/add',{filename:f.name,data_b64:b64});
if(r.error){$('addmsg').textContent='⚠ '+r.error;return}poll(r.job_id)};rd.readAsDataURL(f)});
refresh();
</script></body></html>"""
