"""Hồ sơ chủ nhân: tổng hợp từ vault (`build_persona`) và nạp vào prompt (`load_persona`)."""

from __future__ import annotations

import datetime
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import load_note
from .base import all_notes_outside_wiki, log_event, meta_dir
from .pages import _strip_leading_frontmatter, page_digest
from .privacy import is_sensitive_note
from .text import _first_prose


def load_persona(vault: str | Path) -> str:
    """Hồ sơ chủ nhân (`_Wiki/_meta/_Persona.md`) — tiêm vào context → 'AI của [Tên]'.

    Markdown thuần, 0 infra. Rỗng nếu chưa có.
    """
    p = meta_dir(vault) / "_Persona.md"
    if not p.exists():
        return ""
    return load_note(p).body.strip()


_PERSONA_PROMPT = """Bạn đang xây "HỒ SƠ CHỦ NHÂN" để một AI trợ lý nói/nghĩ/quyết định ĐÚNG CHẤT \
người này — biến nó thành "bộ não thứ hai" CỦA HỌ, không phải một trợ lý xa lạ. Dựa trên BẰNG \
CHỨNG: (a) hồ sơ hiện có, (b) các trang wiki CHÍNH HỌ biên soạn (lộ mối quan tâm & chuyên môn), \
(c) ghi chú thô họ thu thập (lộ dự án & cách nghĩ). Viết hồ sơ TIẾNG VIỆT, markdown, theo đúng các \
mục dưới. CHỈ dựa trên bằng chứng; mục nào là suy đoán thì ghi '(suy luận)'. Giữ điều người dùng \
đã tự khẳng định. KHÔNG bịa tên/sự kiện/số liệu.

# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
<mảng họ quan tâm/giỏi — suy từ chủ đề trang wiki họ soạn nhiều nhất>

## Giá trị & ưu tiên
<điều họ coi trọng khi chọn giải pháp (vd chi phí, đơn giản, kiểm chứng bằng số liệu)>

## Lối tư duy & cách ra quyết định
<cách họ tiếp cận vấn đề — suy từ ghi chú/quyết định>

## Phong cách trả lời mong muốn
<ngôn ngữ, độ dài, mức kỹ thuật — GIỮ nguyên nếu họ đã ghi rõ>

## Dự án & mục tiêu hiện tại
<đang làm gì — suy từ note gần đây>

--- HỒ SƠ HIỆN CÓ ---
{existing}

--- TRANG WIKI HỌ ĐÃ SOẠN (mối quan tâm / chuyên môn) ---
{pages}

--- GHI CHÚ THÔ GẦN ĐÂY (dự án / cách nghĩ) ---
{inbox}
"""


def build_persona(
    vault: str | Path, *, page_limit: int = 150, inbox_limit: int = 40, only_if_draft: bool = False,
) -> dict:
    """Tổng hợp HỒ SƠ CHỦ NHÂN từ CHÍNH vault → `_meta/_Persona.md` (để AI 'trở thành' người dùng).

    Gom bằng chứng: trang wiki họ biên soạn (mối quan tâm/chuyên môn) + note thô gần đây (dự án/cách
    nghĩ) + hồ sơ hiện có → LLM suy hồ sơ grounded (đánh dấu '(suy luận)'). status=draft để duyệt;
    load_persona tiêm nó vào MỌI câu trả lời. Cần LLM. Trả {action, path, pages_seen, inbox_seen}.

    ``only_if_draft``: chỉ build lại khi _Persona.md còn ``status: draft`` (chưa chốt) — để bản tự
    cập nhật ở nightly KHÔNG đè bản người dùng đã sửa & khoá (đặt status khác 'draft' để đóng băng).
    """
    from .. import llm

    pf = meta_dir(vault) / "_Persona.md"
    if only_if_draft and pf.exists():
        status = str(load_note(pf).meta.get("status", "draft")).lower()
        if status not in ("", "draft"):     # người dùng đã chốt tay → tôn trọng, không đè
            return {"action": "skipped", "path": str(pf), "reason": f"status={status}"}
    existing = _w.load_persona(vault) or "(chưa có)"
    pages = page_digest(vault, limit=page_limit, exclude_sensitive=True)
    pages_txt = "\n".join(
        f"- {p['title']} ({p['type']}): {p['summary']}" for p in pages
    ) or "(trống)"
    raws = sorted(
        (n for n in all_notes_outside_wiki(vault) if not is_sensitive_note(n)),
        key=lambda n: n.path.stat().st_mtime,
        reverse=True,
    )[:inbox_limit]
    inbox_txt = "\n".join(
        f"- {n.title}: {_first_prose(n.body)[:120]}" for n in raws
    ) or "(trống)"
    body = _strip_leading_frontmatter(
        llm.complete(
            _PERSONA_PROMPT.format(existing=existing, pages=pages_txt, inbox=inbox_txt),
            task="compile",
        ).strip()
    )
    today = datetime.date.today().isoformat()
    out = (
        f"---\ntype: persona\nupdated: {today}\nstatus: draft\n---\n{body}\n\n---\n"
        f"*Tự sinh từ vault {today} — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*\n"
    )
    pf.parent.mkdir(parents=True, exist_ok=True)
    existed = pf.exists()
    pf.write_text(out, encoding="utf-8")
    log_event(
        vault, "persona", "_Persona.md",
        f"→ {'cập nhật' if existed else 'tạo'} từ {len(pages)} trang + {len(raws)} note",
    )
    return {
        "action": "updated" if existed else "created", "path": str(pf),
        "pages_seen": len(pages), "inbox_seen": len(raws),
    }
