"""Cập nhật bộ nhớ kiểu Mem0/A-MEM: add/update/noop, merge zero-loss, supersede, evolve."""

from __future__ import annotations

import datetime
import re
from collections.abc import Callable
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note, save_note
from .base import (
    _NAV_TYPES,
    DEEPLINK_RE,
    MAX_PAGE_CHARS,
    _is_active,
    deeplink,
    deeplink_target,
    iter_wiki_pages,
    locked_write,
    log_event,
    read_snapshot,
    sibling_vaults,
    wiki_dir,
)
from .pages import (
    LinkSanitizeCtx,
    _strip_leading_frontmatter,
    build_link_sanitize_ctx,
    rebuild_index,
    resolve_link_target,
    safe_title,
    sanitize_wikilinks,
    strip_ingest_artifacts,
    write_page,
)
from .retrieval import _link_graph
from .text import _MATH_RE, _NUM_RE, _content_words, _norm_text, consolidate_related


def _normalize_sources(vault: str | Path, sources: list[str] | None) -> tuple[list[str], bool]:
    """`sources=` từ agent (đường dẫn `00_Inbox/x.md`, `[[slug|nhãn]]`, slug) → dạng CHUẨN = SLUG
    TRƠN (lint/provenance/relink chỉ đọc 1 kiểu). KHÔNG bọc `[[...]]`: Obsidian coi wikilink trong
    frontmatter là link thật → đồ thị wiki lẫn nút `00_Inbox` (quy ước 2026-09-20: wiki chỉ link
    wiki). Trả (sources, có_nguồn_thô) — có nguồn thô ⇒ trang tổng hợp từ nguồn, không phải chat."""
    from .ledger import _resolve_source_cite, cite_slug

    wd = wiki_dir(vault).resolve()
    out: list[str] = []
    from_raw = False
    for s in sources or []:
        s = str(s)
        p = _resolve_source_cite(vault, s)
        if p is not None and wd not in p.resolve().parents:
            from_raw = True
            s = p.stem
        elif "[[" in s:
            s = cite_slug(s)      # nguồn TREO (vd '[[2026-07-26]]' Daily đã mất): bỏ cú pháp link
        out.append(s)
    return list(dict.fromkeys(out)), from_raw


_MIN_REPLACE_RATIO = 0.4   # body ghi đè ngắn hơn 40% bản cũ → nghi agent gửi thiếu → từ chối


def _shouty_title(title: str) -> bool:
    """Tiêu đề là NGUYÊN TIÊU ĐỀ PAPER viết HOA (vd 'AWQ: ACTIVATION-AWARE WEIGHT QUANTIZATION FOR
    ON-DEVICE LLM…')? _SCHEMA §2: tên trang = TÊN KHÁI NIỆM ngôn ngữ tự nhiên → alias/search khớp
    được, không phải dòng tiêu đề paper. Chỉ bắt ca rõ ràng: dài + gần như toàn chữ HOA."""
    letters = [c for c in title if c.isalpha()]
    return len(title) > 25 and len(letters) > 10 and \
        sum(c.isupper() for c in letters) / len(letters) > 0.8


_MAX_NEW_DUP_SENTENCES = 2    # ≥3 câu MỚI đã có nguyên văn ở trang khác = chép, không phải tổng hợp


def content_guard(
    vault: str | Path, target: str, body: str, *, prior_body: str = ""
) -> dict | None:
    """Chặn 2 kiểu hỏng có thật ở đường ghi (0 LLM). Trả dict lỗi, hoặc None nếu ổn.

    1) TRANG QUÁ LỚN: ca 2026-10-03, Gemini dồn nguyên bản đặc tả ERCF (36k ký tự thân) vào MỘT
       trang. Không trang hợp lệ nào trong vault vượt 21k; trang lớn hơn một ngân sách truy hồi
       (12k) đã không bao giờ được đọc trọn trong một lượt.
    2) TRÙNG LẶP GIỮA TRANG: câu mới mà đã nằm NGUYÊN VĂN ở trang khác. Đo vault thật: một khối 39
       câu bị dán vào 5 trang; trang "Master Plan" của Gemini lặp lại 4 trang nó vừa tách.

    Chỉ tính câu MỚI so với `prior_body` (bản cũ của chính trang): trang cũ đã lỡ trùng vẫn sửa
    được — guard khoá luôn đường sửa thì agent hết cách chữa (cùng lý do với `_shouty_title`).
    """
    from .text import prose_sentences, sentence_owners

    if len(body) > MAX_PAGE_CHARS:
        return {"error": (
            f"TRANG QUÁ LỚN ({len(body):,} ký tự > {MAX_PAGE_CHARS:,}). TÁCH thành nhiều trang "
            "khái niệm — mỗi ý ở ĐÚNG MỘT trang, trang khác [[link]] tới; trang tổng quan chỉ giữ "
            "ý chung + mục lục link. Nội dung người dùng dán → capture_text trước để có nguồn thô, "
            "rồi wiki_save từng trang với sources=[nguồn] để đo độ phủ (không sợ bỏ sót)."),
            "reason": "oversized", "chars": len(body)}
    new = prose_sentences(body) - prose_sentences(prior_body)
    if len(new) <= _MAX_NEW_DUP_SENTENCES:
        return None
    # Chỉ trang CÒN HIỆU LỰC: bản đã archive/superseded nằm ngoài truy hồi — tính chúng thì không
    # thể viết lại nội dung sau khi dọn trang hỏng (đúng ca: archive trang dump ERCF rồi tách lại).
    owners = sentence_owners({p.title: p.body for p in iter_wiki_pages(vault)
                              if p.title != target and _is_active(p)})
    dup = sorted(s for s in new if s in owners)
    if len(dup) <= _MAX_NEW_DUP_SENTENCES:
        return None
    per_page: dict[str, int] = {}
    for s in dup:
        for t in owners[s]:
            per_page[t] = per_page.get(t, 0) + 1
    where = ", ".join(f"[[{t}]] ({n} câu)" for t, n in
                      sorted(per_page.items(), key=lambda x: -x[1])[:5])
    return {"error": (
        f"TRÙNG LẶP: {len(dup)} câu đã có NGUYÊN VĂN ở trang khác — {where}. Mỗi ý chỉ ở MỘT "
        "trang: bỏ các câu đó khỏi bài này và [[link]] tới trang đang giữ chúng (nếu trang kia "
        f"mới là chỗ đặt sai thì sửa trang kia). Ví dụ: «{dup[0][:160]}»"),
        "reason": "duplicate", "duplicate_sentences": dup[:20], "duplicate_pages": per_page}


def drop_owned_elsewhere(vault: str | Path, target: str, text: str) -> str:
    """Bỏ các DÒNG mà mọi câu (≥8 từ) trong đó đã nằm NGUYÊN VĂN ở trang khác đang hiệu lực.

    Dùng cho đường TỰ ĐỘNG chèn khối thô vào trang (`enrich_from_raw`, write-back Reactive CEGAR).
    Đo vault 2026-10-03: cả 4 khối trùng lớn (39/37/35/13 câu, 16 cặp trang) đều do 2 đường này
    dán CÙNG một khối của nguồn vào MỌI trang trích nguồn đó — vd đoạn paper OnlineWiCER nằm cả ở
    'KV Cache' lẫn 'Reranker'. `merge_page` chỉ khử trùng với chính trang đích nên không chặn được.
    """
    from .text import prose_sentences, sentence_owners

    owners = sentence_owners({p.title: p.body for p in iter_wiki_pages(vault)
                              if _is_active(p) and p.title != target})
    keep = []
    for ln in text.split("\n"):
        ss = prose_sentences(ln)
        if ss and all(s in owners for s in ss):
            continue
        keep.append(ln)
    return "\n".join(keep)


def _norm_title(s: str) -> str:
    """So khớp tiêu đề paper bỏ qua dấu câu/hoa-thường: 'L2CS-Net: Fine-Grained …' ≡ 'L2CS-Net -
    Fine-Grained …' (tên file không được chứa ':' nên agent hay thay bằng ' - ')."""
    return re.sub(r"[\W_]+", " ", str(s).casefold()).strip()


def _raw_titles(vault: str | Path, sources: list[str]) -> list[str]:
    """Heading đầu của các note THÔ trong `sources` — với capture arXiv là tiêu đề paper."""
    from .ledger import _resolve_source_cite

    wd = wiki_dir(vault).resolve()
    out = []
    for s in sources:
        p = _resolve_source_cite(vault, s)
        if p is None or wd in p.resolve().parents:
            continue
        try:
            head = next((ln for ln in load_note(p).body.splitlines() if ln.startswith("# ")), "")
        except (OSError, ValueError):
            continue
        if t := head[2:].strip():
            out.append(t)
    return out


def provenance_guard(
    vault: str | Path, target: str, title: str, body: str, *, sources: list[str],
    aliases: list[str] | None, has_raw_source: bool, exempt: bool, is_new: bool,
    prior_body: str = "",
) -> dict | None:
    """3 kiểu hỏng provenance có thật, 0 LLM. Trả dict lỗi hoặc None.

    1) SỐ ĐO KHÔNG NGUỒN: ≥5 số đo MỚI mà trang không có nguồn thô → không ai kiểm được. Trang
       FGI-Net tiếng Việt (Gemini 2026-10-01, `sources: []`) có bảng benchmark bịa: FLOPs 0.98G
       thay 0.38G, phương pháp không có trong paper. Số của chính dự án → khai trong callout
       'Kết quả nội bộ'.
    2) TÊN TRANG = NGUYÊN TIÊU ĐỀ PAPER (không viết HOA nên lọt `_shouty_title`): 'L2CS-Net -
       Fine-Grained Gaze Estimation in Unconstrained Environments', 'Gaze Estimation using
       Transformer'… Chỉ chặn khi TẠO MỚI.
    3) TRANG THỨ HAI CHO CÙNG MỘT PAPER: trang mới tự nhận là trang của paper (tiêu đề paper nằm
       trong tên/alias/H1) trong khi đã có trang mang đúng tên paper đó.
    """
    from .maintenance import MIN_UNSOURCED_NUMBERS, measurement_numbers

    if not has_raw_source and not exempt:
        old = set(measurement_numbers(prior_body))
        new_nums = [n for n in measurement_numbers(body) if n not in old]
        if len(new_nums) >= MIN_UNSOURCED_NUMBERS:
            return {"error": (
                f"SỐ ĐO KHÔNG NGUỒN: {len(new_nums)} số đo mới ({' · '.join(new_nums[:6])}…) mà "
                "trang không có nguồn thô → không kiểm được, dễ thành số bịa. Gắn sources=[note "
                "thô / URL paper] (URL được tự capture); nội dung người dùng dán → capture_text "
                "trước. "
                "Số từ thí nghiệm của chính dự án → đặt trong callout '> [!note] Kết quả nội bộ'."),
                "reason": "unsourced_numbers", "numbers": new_nums[:20]}
    raw = {_norm_title(t): t for t in _raw_titles(vault, sources)}
    raw.pop("", None)
    if is_new and (paper := raw.get(_norm_title(title))) and len(_norm_title(title).split()) >= 4:
        return {"error": (
            f"Tên trang {title!r} là NGUYÊN TIÊU ĐỀ PAPER. Đặt tên = TÊN KHÁI NIỆM / phương pháp "
            "(vd 'L2CS-Net', 'GazeTR'), tiêu đề paper đầy đủ để trong `aliases` + thân. Lý do: tên "
            "trang là khoá khớp link/alias/tìm kiếm; tiêu đề paper dài làm link gãy khi đổi tên."),
            "reason": "paper_title", "paper_title": paper}
    if raw:
        h1 = next((ln[2:] for ln in body.splitlines() if ln.startswith("# ")), "")
        claims = " | ".join(_norm_title(x) for x in [title, h1, *(aliases or [])])
        live = {}
        for p in iter_wiki_pages(vault):
            if _is_active(p) and p.title != target:
                for n in [p.title, *(str(a) for a in (p.meta.get("aliases") or []))]:
                    live.setdefault(_norm_title(n), p.title)
        for key, paper in raw.items():
            if key in live and key in claims:
                return {"error": (
                    f"Trang [[{live[key]}]] đã là trang của paper «{paper}». Đừng tạo trang thứ "
                    f"hai cho cùng paper: cập nhật [[{live[key]}]], hoặc tách KHÁI NIỆM CON với "
                    "tên riêng (không lấy tiêu đề paper làm tên/alias/H1)."),
                    "reason": "same_paper", "existing": live[key]}
    if is_new and not exempt:
        from .text import STUB_WORDS, concept_core, prose_word_count

        # 4) TRANG VỎ: tạo từ nguồn thô mà gần như không có văn xuôi (di sản kiểu này: 'Online
        #    WiCER' chỉ còn mục lục link, 'Redis' rỗng) → nguồn bị bỏ sót gần hết. Chỉ chặn vỏ
        #    RỖNG (<10 từ); trang mỏng 10–40 từ (bảng số liệu, mục ngắn tách từ tài liệu) để lint.
        if has_raw_source and (n := prose_word_count(body)) < STUB_WORDS:
            return {"error": (
                f"TRANG VỎ: chỉ {n} từ văn xuôi (< {STUB_WORDS}) dù có nguồn thô. Viết nội dung "
                "nguồn nói về khái niệm này (định nghĩa, cơ chế, số liệu), hoặc bổ sung vào trang "
                "có sẵn bằng wiki_update thay vì tạo trang chỉ có tiêu đề + mục lục link."),
                "reason": "stub", "prose_words": n}
        # 5) CÙNG KHÁI NIỆM: tên lõi trùng (bỏ hậu tố ngoặc) VÀ chung nguồn với trang đang có —
        #    đúng 3 ca đã phải gộp tay: MRL ×3, AutoGPT (GitHub Stats…), Probabilistic Models (…).
        core, mine = concept_core(title), set(_normalize_sources(vault, sources)[0])
        for p in iter_wiki_pages(vault):
            if (_is_active(p) and p.title != target and concept_core(p.title) == core
                    and mine & {str(s) for s in (p.meta.get("sources") or [])}):
                return {"error": (
                    f"[[{p.title}]] đã là trang của khái niệm này (cùng tên lõi, cùng nguồn). Cập "
                    f"nhật [[{p.title}]] (wiki_update) thay vì tạo trang thứ hai."),
                    "reason": "same_concept", "existing": p.title}
    return None


@locked_write
@read_snapshot          # các guard + resolve_action dùng CHUNG 1 lần đọc trang; ghi → tự đọc lại
def save_page(
    vault: str | Path, title: str, body: str, *,
    sources: list[str] | None = None, aliases: list[str] | None = None,
    page_type: str | None = None, summary: str | None = None, replace: bool = False,
    guard: bool = True,
) -> dict:
    """Query → file back: lưu câu trả lời/phân tích thành trang wiki mới (compounding).

    ``aliases``: tên đồng nghĩa/viết tắt (vd 'AI') → link [[AI]] tự quy về trang này (alias-aware).
    ``page_type``: mặc định `concept` khi `sources` trỏ note THÔ (agent ingest qua wiki_save —
    trước đây mọi trang bị gán `note` → lint coi là write-back chat, bỏ qua kiểm summary và
    provenance), ngược lại `note`. ``summary``: 1 dòng catalog (index.md + profile auto-link).
    ``replace``: trang ĐÃ có → GHI ĐÈ thân bằng bản đã tích hợp (MCP wiki_save — đúng như mô tả
    tool; trước đây vẫn append nên agent không sửa được trang sai), giữ meta + gộp sources.
    Mặc định append (CLI `wiki save` / `ask --save`).
    ``guard``: chạy `content_guard` (trang quá lớn / chép trùng trang khác). CHỈ tắt cho
    `ask --save` — câu trả lời ghép từ chính các trang wiki nên trùng câu là bản chất của nó.
    """
    from ..vault_io import patch_frontmatter

    sources, from_raw = _normalize_sources(vault, sources)
    decision = resolve_action(vault, title, body=body)
    target = decision["target"]
    # Chặn tên HOA CHỈ khi TẠO MỚI: trang đã tồn tại (kể cả tên HOA từ trước) vẫn phải update/sửa
    # được — guard mà khoá luôn đường sửa thì agent hết cách chữa trang xấu.
    if decision["action"] == "add" and _shouty_title(title):
        return {"error": (
            f"Tên trang {title!r} là nguyên tiêu đề paper viết HOA. Đặt tên = TÊN KHÁI NIỆM "
            "(vd 'AWQ (Activation-aware Weight Quantization)'), tiêu đề đầy đủ để trong thân + "
            "`aliases`. Lý do: tên trang là khoá khớp link/alias/tìm kiếm.")}
    if guard and decision["action"] != "noop" and aliases:
        # Alias = "trang này CHÍNH LÀ X". Khai alias bằng TÊN một trang đang hiệu lực khác là tự
        # thừa nhận 2 trang cùng một khái niệm. Ca 2026-10-03: Gemini tạo 'FGI-Net (…)' với alias
        # đúng bằng tên trang 'Lightweight Gaze Estimation…' viết 2 ngày trước → một paper, hai
        # trang, và hai trang còn mâu thuẫn số liệu (FLOPs 0.38G vs 0.98G).
        live = {safe_title(p.title): p.title for p in iter_wiki_pages(vault)
                if _is_active(p) and p.title != target}
        if clash := [live[safe_title(a)] for a in aliases if safe_title(str(a)) in live]:
            return {"error": (
                f"Alias {clash!r} là TÊN của trang đã có → đó là CÙNG một khái niệm. Đừng tạo "
                f"trang thứ hai: wiki_save/wiki_update vào [[{clash[0]}]], hoặc nếu tên trang đó "
                "sai thì báo người dùng chạy `sb wiki rename`/`sb wiki merge`."),
                "reason": "alias_clash", "title": target, "decision": decision["action"]}
    if guard and decision["action"] != "noop":
        prior, prior_meta = "", {}
        if decision["action"] == "update":
            old_note = load_note(wiki_dir(vault) / f"{target}.md")
            prior, prior_meta = old_note.body, old_note.meta
        old_srcs = [str(s) for s in (prior_meta.get("sources") or [])]
        bad = provenance_guard(
            vault, target, title, body, sources=sources, aliases=aliases,
            has_raw_source=from_raw or _normalize_sources(vault, old_srcs)[1],
            exempt=any(str(t).startswith("project/") for t in (prior_meta.get("tags") or []))
            or (page_type or str(prior_meta.get("type") or "")) in _NAV_TYPES,
            is_new=decision["action"] == "add", prior_body=prior)
        if bad is not None:
            return {**bad, "title": target, "decision": decision["action"]}
        if (bad := content_guard(vault, target, body, prior_body=prior)) is not None:
            return {**bad, "title": target, "decision": decision["action"]}
    if decision["action"] == "noop":
        res = {"page": str(wiki_dir(vault) / f"{target}.md"), "action": "noop", "title": target}
        log_event(vault, "save", title, f"→ NOOP [[{target}]]")
    elif decision["action"] == "update" and replace:
        old = load_note(wiki_dir(vault) / f"{target}.md")
        if len(body.strip()) < _MIN_REPLACE_RATIO * len(old.body.strip()):
            return {"error": (
                f"Body mới chỉ {len(body.strip())} ký tự so với {len(old.body.strip())} của "
                f"[[{target}]] — nghi gửi THIẾU. Gửi body ĐÃ TÍCH HỢP đầy đủ, hoặc wiki_update (bổ "
                "sung) / wiki_supersede (sửa 1 claim)."), "title": target, "decision": "update"}
        res = write_page(
            vault, target, body, aliases=aliases,
            sources=_normalize_sources(vault, [*(old.meta.get("sources") or []), *sources])[0],
            page_type=page_type or str(old.meta.get("type") or "concept"),
            status=str(old.meta.get("status") or "draft"))
        log_event(vault, "save", title, f"→ REPLACE [[{target}]]")
    elif decision["action"] == "update":
        res = merge_page(vault, target, body, sources=sources, integrate=True)   # OKF: sửa tại chỗ
        log_event(vault, "save", title, f"→ UPDATE [[{target}]] ({res['action']})")
    else:
        res = write_page(vault, title, body, sources=sources, aliases=aliases,
                         page_type=page_type or ("concept" if from_raw else "note"))
        log_event(vault, "save", title, f"→ [[{res['title']}]] ({res['action']})")
    if summary and summary.strip() and res["action"] != "noop":
        patch_frontmatter(res["page"], {"summary": " ".join(summary.split())[:200]})
        rebuild_index(vault)
    # Đóng dấu nguồn thô ĐÃ nạp (hash) — MCP `wiki_save` vốn làm, đường thư viện/CLI thì không nên
    # provenance lệch: note nguồn hiện "chưa nạp" và lint KHÔNG phát hiện được nguồn đổi về sau.
    if res["action"] != "noop":
        from .ledger import mark_sources_from_cites

        res["marked_sources"] = mark_sources_from_cites(vault, sources)
    res["decision"] = decision["action"]
    return res


def resolve_action(vault: str | Path, title: str, *, body: str = "") -> dict:
    """Quyết định ADD / UPDATE / NOOP cho 1 concept (Mem0-style), 0 LLM.

    - Trùng tên (sau safe_title): NOOP nếu nội dung mới đã nằm trong trang cũ, ngược lại UPDATE.
    - Khớp mờ trang đã có (alias / viết tắt 'AI'↔'Artificial Intelligence' / ký hiệu '&'↔'and' /
      difflib ≥ 0.9): UPDATE vào trang đó → tránh tách đôi 1 khái niệm thành trang trùng.
    - Còn lại: ADD. Trả {"action", "target"} với target = trang đích khi UPDATE.
    """
    pages = list(iter_wiki_pages(vault))
    by_title = {p.title: p for p in pages}
    title_s = safe_title(title)
    if title_s in by_title:
        if body and _norm_text(body) in _norm_text(by_title[title_s].body):
            return {"action": "noop", "target": title_s}
        return {"action": "update", "target": title_s}
    target = resolve_link_target(vault, title, pages=pages)
    if target:
        return {"action": "update", "target": target}
    return {"action": "add", "target": title_s}


def _novel_blocks(existing_body: str, addition: str, *, contain: float = 0.82) -> str:
    """Giữ CHỈ đoạn MỚI trong ``addition`` so với ``existing_body`` (0-LLM, chống lặp block).

    Đoạn bị coi TRÙNG (bỏ) khi ≥``contain`` từ-có-nghĩa của nó ĐÃ nằm trong trang cũ, HOẶC gần
    y hệt (norm-text là con của trang cũ). Thiên về GIỮ (zero-loss): đoạn mang SỐ benchmark mới
    hoặc CÔNG THỨC $…$ mới → luôn giữ (chống mất định lượng — đúng nỗi lo mất eval/công thức).
    Rỗng trả về ⇒ caller (merge_page) coi như noop, không dán '## Cập nhật' thừa.
    """
    ex_words = _content_words(existing_body)
    ex_nums = set(_NUM_RE.findall(existing_body))
    ex_math = set(_MATH_RE.findall(existing_body))
    ex_norm = _norm_text(existing_body)
    kept: list[str] = []
    for block in re.split(r"\n\s*\n", addition):
        b = block.strip()
        if not b:
            continue
        words = _content_words(b)
        if not words:                                  # thuần ký hiệu/heading → giữ (rẻ, vô hại)
            kept.append(b)
            continue
        if (set(_NUM_RE.findall(b)) - ex_nums) or (set(_MATH_RE.findall(b)) - ex_math):
            kept.append(b)                             # có số/công thức MỚI → giữ chắc (zero-loss)
            continue
        # Xét TỪNG CÂU, không cả đoạn: đoạn 9 câu cũ + 1 câu mới vẫn đạt ≥82% từ trùng nên
        # trước đây bị bỏ nguyên đoạn → mất đúng câu mới. Đoạn chỉ bỏ khi MỌI câu đều đã có.
        def _covered(s: str) -> bool:
            w = _content_words(s)
            return not w or len(w & ex_words) / len(w) >= contain or _norm_text(s) in ex_norm

        if all(_covered(s) for s in re.split(r"(?<=[.!?;])\s+|\n", b)):
            continue                                   # trùng nghĩa (mọi câu ≥82% từ) → bỏ
        kept.append(b)
    # Chỉ còn heading/đường kẻ '---' (không câu nào mới) → noop, khỏi sinh '## Cập nhật' rác.
    if all(ln.lstrip().startswith("#") or re.fullmatch(r"[-*_\s]*", ln)
           for k in kept for ln in k.splitlines()):
        return ""
    return "\n\n".join(kept)


# ── SỬA TẠI CHỖ (OKF): cập nhật tri thức = viết lại trang, không nối "## Cập nhật [ngày]" ────────
# Open Knowledge Format (Google Cloud, v0.2): agent "liên tục viết lại" tài liệu; lịch sử nằm ở
# log.md (`**Update**`), không dồn thành mục đuôi trang. Nối thêm làm trang thành nhật ký (54 trang
# vault mang mục 'Cập nhật' 2026-12-02) — nhưng viết đè bằng LLM là bước GÂY HẠI NHẤT của bộ nhớ
# ("Useful Memories Become Faulty", NeurIPS 2026) → mọi bản viết lại qua `rewrite_guard` 0-LLM.
_UPDATE_HDR_RE = re.compile(r"^#{2,3}\s*Cập nhật\s*\[\d{4}-\d{2}-\d{2}\]", re.M)
_LINK_TARGET_RE = re.compile(r"\[\[([^\]|#]+)")
_MIN_PROSE_KEEP = 0.75     # ≥75% từ nội dung của bản cũ phải còn (diễn đạt lại thì vẫn giữ từ khoá)


def rewrite_guard(old_body: str, new_body: str, *, new_info: str = "",
                  allow_drop: str = "", min_len: float | None = None) -> str | None:
    """Cổng 0-LLM cho bản VIẾT LẠI tại chỗ: trả lý do chặn, hoặc None nếu an toàn.

    Chặn: còn mục 'Cập nhật [ngày]'; co ngắn bất thường; số đo của bản cũ biến mất (trừ số nằm trong
    `allow_drop` — claim bị khai là sai/lỗi thời); số đo mới không có ở cũ ∪ `new_info` (bịa); mất
    [[link]] cũ; rơi >25% từ nội dung của bản cũ (mất phần đã sửa/bổ sung)."""
    from .maintenance import numbers_missing_from

    if _UPDATE_HDR_RE.search(new_body):
        return "bản viết lại vẫn còn mục 'Cập nhật [ngày]' — phải đưa ý vào đúng mục của trang"
    floor = min_len if min_len is not None else (0.6 if allow_drop else 0.85)
    if len(new_body.strip()) < floor * len(old_body.strip()):
        return (f"co ngắn bất thường ({len(new_body.strip())} < {floor:.0%} của "
                f"{len(old_body.strip())} ký tự)")
    if dropped := numbers_missing_from(old_body, f"{new_body}\n{allow_drop}"):
        return f"làm rơi số liệu cũ {dropped[:6]} (claim sai thì khai ở contradicts/supersede)"
    if invented := numbers_missing_from(new_body, f"{old_body}\n{new_info}"):
        return f"số liệu không có ở bản cũ lẫn thông tin mới {invented[:6]}"
    old_links = {m.strip() for m in _LINK_TARGET_RE.findall(old_body)}
    if lost := sorted(old_links - {m.strip() for m in _LINK_TARGET_RE.findall(new_body)}):
        return f"mất link cũ {lost[:6]}"
    old_w = _content_words(old_body)
    if old_w and len(old_w & _content_words(f"{new_body}\n{allow_drop}")) / len(old_w) \
            < _MIN_PROSE_KEEP:
        return "rơi quá nhiều nội dung của bản cũ (giữ <75% từ khoá)"
    return None


_INTEGRATE_PROMPT = (
    "Bạn SỬA TRỰC TIẾP một trang wiki (chuẩn Open Knowledge Format: tài liệu được viết lại tại "
    "chỗ, lịch sử nằm ở log). Đưa THÔNG TIN MỚI vào ĐÚNG mục của trang — sửa câu cũ, thêm câu/hàng "
    "bảng vào mục phù hợp, tạo mục `##` mới chỉ khi chưa có mục nào hợp.\n"
    "- GIỮ mọi fact, số liệu, công thức, bảng và [[link]] của bản cũ{keep_note}.\n"
    "- KHÔNG thêm mục 'Cập nhật', 'Bổ sung', ngày tháng sửa đổi; KHÔNG frontmatter; KHÔNG bịa.\n"
    "- Trang đang có mục 'Cập nhật [ngày]' (kiểu nhật ký cũ) → GỘP nội dung các mục đó vào đúng "
    "mục chủ đề rồi BỎ heading 'Cập nhật'.\n"
    "- Tiếng Việt, giữ thuật ngữ Anh và trích nguồn `[Nhãn](URL)` sẵn có.\n"
    "{contra}"
    "\n# TRANG HIỆN TẠI: {title}\n{old}\n\n# THÔNG TIN MỚI\n{new}\n\n"
    "TRẢ VỀ TOÀN BỘ thân trang sau khi sửa (markdown), không giải thích."
)


def rewrite_in_place(
    title: str, old_body: str, new_info: str, *, contradicts: str = "",
    guard_old: str | None = None, min_len: float | None = None,
) -> tuple[str | None, str]:
    """LLM viết lại `old_body` tích hợp `new_info` → (thân mới, "") hoặc (None, lý do chặn).
    `guard_old`: bản đối chiếu của cổng (mặc định `old_body`; gộp mục 'Cập nhật' = cả trang)."""
    from .. import llm

    contra = (f"- Claim cũ sau đã SAI/lỗi thời, THAY bằng thông tin mới và bỏ claim cũ: "
              f"«{contradicts.strip()}»\n" if contradicts else "")
    try:
        out = llm.complete(_INTEGRATE_PROMPT.format(
            title=title, old=old_body, new=new_info, contra=contra,
            keep_note=" (trừ claim được nêu là sai bên dưới)" if contradicts else ""),
            task="compile", temperature=0.0)
    except Exception as e:  # noqa: BLE001 — LLM lỗi/quota → caller giữ trang nguyên vẹn
        return None, f"LLM lỗi: {type(e).__name__}"
    body = strip_ingest_artifacts(_strip_leading_frontmatter(out or "")).strip()
    if body.startswith("```"):
        body = re.sub(r"^```\w*\n|\n```$", "", body).strip()
    if body.startswith("# "):                          # bỏ H1 lặp tên trang
        body = re.sub(r"^#(?!#).*\n+", "", body, count=1)
    if not body:
        return None, "LLM trả rỗng"
    if h1 := re.match(r"\s*(#(?!#)[^\n]*)\n", old_body):  # bản cũ có H1 → giữ nguyên H1 đó
        body = f"{h1.group(1).strip()}\n\n{body}"
    reason = rewrite_guard(guard_old if guard_old is not None else old_body, body,
                           new_info=new_info, allow_drop=contradicts, min_len=min_len)
    return (None, reason) if reason else (body, "")


@locked_write
@read_snapshot
def integrate_page(
    vault: str | Path, title: str, new_info: str, *, sources: list[str] | None = None,
    contradicts: str | None = None, link_ctx: LinkSanitizeCtx | None = None,
) -> dict:
    """CẬP NHẬT = SỬA TẠI CHỖ: LLM viết lại trang đưa `new_info` vào đúng mục, qua `rewrite_guard`.

    Trả action `integrated` (đã ghi), `noop` (không có gì mới), hoặc `rejected` (+ `reason`, trang
    KHÔNG đổi — caller quyết: `merge_page(integrate=True)` khi đó lùi về nối thêm để không mất tin).
    Claim cũ bị thay (`contradicts`) ghi vào log.md, không để mục lịch sử trong trang (OKF §9)."""
    title = safe_title(title)
    page_file = wiki_dir(vault) / f"{title}.md"
    if not page_file.exists():
        return write_page(vault, title, new_info, sources=sources, page_type="concept",
                          link_ctx=link_ctx)
    existing = load_note(page_file)
    ctx = link_ctx or build_link_sanitize_ctx(vault, extra_titles=[title])
    addition = sanitize_wikilinks(
        strip_ingest_artifacts(_strip_leading_frontmatter(new_info)).strip(),
        page_title=title, allowed=ctx.allowed | {title}, alias_map=ctx.alias_map)
    if not contradicts and not _novel_blocks(existing.body, addition).strip():
        return {"page": str(page_file), "action": "noop", "title": title}
    body, reason = rewrite_in_place(title, existing.body, addition, contradicts=contradicts or "")
    if body is not None and len(body) > MAX_PAGE_CHARS:
        body, reason = None, f"oversized: {len(body):,} > {MAX_PAGE_CHARS:,} ký tự"
    if body is None:
        return {"page": str(page_file), "action": "rejected", "title": title, "reason": reason}
    body = sanitize_wikilinks(body, page_title=title, allowed=ctx.allowed | {title},
                              alias_map=ctx.alias_map)
    merged = list(dict.fromkeys((existing.meta.get("sources") or []) + (sources or [])))
    meta = dict(existing.meta)
    meta.update(sources=merged, source_count=len(merged),
                updated=datetime.date.today().isoformat())
    save_note(Note(path=page_file, meta=meta, body=body))
    rebuild_index(vault)
    detail = "**Update** — viết lại tại chỗ"
    if contradicts:
        detail += f"; claim cũ bị thay: «{contradicts.strip()[:300]}»"
    log_event(vault, "update", title, detail)
    return {"page": str(page_file), "action": "integrated", "title": title}


def pages_with_update_sections(vault: str | Path) -> list[str]:
    """Trang còn mục '## Cập nhật [ngày]' (di sản nhật ký) — ứng viên `fold_update_sections`."""
    out = []
    for f in sorted(wiki_dir(vault).glob("*.md")):
        try:
            if _UPDATE_HDR_RE.search(f.read_text(encoding="utf-8")):
                out.append(f.stem)
        except OSError:
            continue
    return out


def _split_update_sections(body: str) -> tuple[str, str]:
    """Tách thân → (phần chính, nội dung gộp của mọi mục 'Cập nhật [ngày]')."""
    parts = re.split(r"(?m)^(?=#{2,3}\s)", body)
    main, upd = [], []
    for part in parts:
        (upd if _UPDATE_HDR_RE.match(part) else main).append(part)
    extra = "\n\n".join(re.sub(r"^#{2,3}[^\n]*\n", "", u, count=1).strip() for u in upd)
    return "".join(main).strip(), extra.strip()


@locked_write
def fold_update_sections(
    vault: str | Path, *, apply: bool = False, limit: int = 0,
    titles: list[str] | None = None,
) -> list[dict]:
    """Di trú OKF: gộp mục '## Cập nhật [ngày]' vào đúng mục chủ đề của trang (LLM + cổng 0-LLM).

    Cổng đối chiếu với TOÀN BỘ thân hiện tại (gồm các mục Cập nhật) → không fact/số/link nào rơi.
    DRY-RUN mặc định (chỉ báo sẽ gộp được hay bị chặn); `apply=True` mới ghi + log `**Update**`."""
    todo = titles or pages_with_update_sections(vault)
    if limit:
        todo = todo[:limit]
    out = []
    for t in todo:
        pf = wiki_dir(vault) / f"{safe_title(t)}.md"
        if not pf.exists():
            continue
        note = load_note(pf)
        main, extra = _split_update_sections(note.body)
        if not extra:
            out.append({"title": t, "action": "noop"})
            continue
        # Mục 'Cập nhật' thường LẶP thân trang (gốc của bệnh) → gộp xong ngắn đi là đúng: nới trần
        # độ dài 0.85→0.6; mất fact vẫn bị chặn bởi cổng số liệu / link / ≥75% từ khoá.
        body, reason = rewrite_in_place(t, main, extra, guard_old=note.body, min_len=0.6)
        if body is None:
            out.append({"title": t, "action": "rejected", "reason": reason})
            continue
        ctx = build_link_sanitize_ctx(vault, extra_titles=[t])  # LLM hay bịa [[link]] → gỡ treo
        body = sanitize_wikilinks(body, page_title=t, allowed=ctx.allowed | {t},
                                  alias_map=ctx.alias_map)
        row = {"title": t, "action": "folded" if apply else "would_fold",
               "chars": (len(note.body), len(body))}
        if apply:
            meta = dict(note.meta)
            meta["updated"] = datetime.date.today().isoformat()
            save_note(Note(path=pf, meta=meta, body=body))
            log_event(vault, "update", t, "**Update** — gộp mục 'Cập nhật [ngày]' vào thân (OKF)")
        out.append(row)
    if apply and any(r["action"] == "folded" for r in out):
        rebuild_index(vault)
    return out


def _spill_to_child(
    vault: str | Path, title: str, addition: str, *, sources: list[str] | None,
    link_ctx: LinkSanitizeCtx | None, rejected: str = "",
) -> dict:
    """Trang `title` đã đầy → ghi `addition` vào trang con '<title> — <heading>' + nối 2 chiều."""
    m = re.search(r"(?m)^#{2,3}\s+(.+?)\s*$", addition)
    head = m.group(1).strip() if m and not _UPDATE_HDR_RE.match(m.group(0)) else "chi tiết"
    child = safe_title(f"{title} — {head}")[:120]
    if m and head != "chi tiết":                       # heading đã thành tên trang → bỏ khỏi thân
        addition = (addition[:m.start()] + addition[m.end():]).strip()
    addition = f"Phần mở rộng của [[{title}]].\n\n{addition}"
    res = merge_page(vault, child, addition, sources=sources, link_ctx=None, integrate=True)
    _append_related_link(vault, title, child)
    log_event(vault, "update", title, f"→ trang đầy (>{MAX_PAGE_CHARS:,}) · tách ý mới sang "
              f"[[{child}]]" + (f" · sửa tại chỗ bị chặn: {rejected}" if rejected else ""))
    return {**res, "action": "spilled", "parent": title, "title": child,
            **({"integrate_rejected": rejected} if rejected else {})}


@locked_write
@read_snapshot
def merge_page(
    vault: str | Path,
    title: str,
    new_body: str,
    *,
    sources: list[str] | None = None,
    contradicts: str | None = None,
    link_ctx: LinkSanitizeCtx | None = None,
    integrate: bool = False,
) -> dict:
    """UPDATE an toàn (A-MEM): KHÔNG ghi đè — append section có ngày + hợp nhất sources.

    ``integrate=True``: thử SỬA TẠI CHỖ trước (`integrate_page`, có cổng); cổng chặn / LLM lỗi →
    lùi về nối thêm như dưới (kèm `integrate_rejected` = lý do) để không bao giờ mất tin mới.

    Giữ nguyên fact cũ (chống mất mát), thêm tri thức mới phía dưới. Tích hợp 'thông minh'
    (viết lại gọn) là việc của agent qua wiki_save; merge_page là primitive an toàn mặc định.

    `contradicts`: nếu thông tin mới TRÁI với claim cũ → chèn callout '⚠️ Mâu thuẫn' (Obsidian)
    trích claim cũ + mới để lint bắt được + người duyệt (không tự ý quyết bên nào đúng).
    """
    title = safe_title(title)
    page_file = wiki_dir(vault) / f"{title}.md"
    if not page_file.exists():
        return write_page(
            vault, title, new_body, sources=sources, page_type="concept", link_ctx=link_ctx,
        )
    rejected = ""
    if integrate:
        res = integrate_page(vault, title, new_body, sources=sources, contradicts=contradicts,
                             link_ctx=link_ctx)
        if res["action"] != "rejected":
            return res
        rejected = res["reason"]
    existing = load_note(page_file)
    today = datetime.date.today().isoformat()
    ctx = link_ctx or build_link_sanitize_ctx(vault, extra_titles=[title])
    addition = sanitize_wikilinks(
        strip_ingest_artifacts(_strip_leading_frontmatter(new_body)).strip(),
        page_title=title,
        allowed=ctx.allowed | {title},
        alias_map=ctx.alias_map,
    )
    if addition.startswith("#"):                      # bỏ H1 lặp tiêu đề (CHỈ H1, giữ ##…)
        addition = re.sub(r"^#(?!#).*\n+", "", addition, count=1)
    merged_sources = list(dict.fromkeys((existing.meta.get("sources") or []) + (sources or [])))
    meta = dict(existing.meta)
    meta.update(sources=merged_sources, source_count=len(merged_sources), updated=today)
    if contradicts:
        section = (
            f"\n\n> [!warning] Mâu thuẫn (cần người duyệt) [{today}]\n"
            f"> **Claim cũ:** {contradicts.strip()}\n"
            f"> **Claim mới:** {addition}\n"
        )
        action = "conflict"
    else:
        # '## Liên quan' của phần thêm đi RIÊNG, không qua lọc trùng: bullet '- [[C]]' không có từ
        # nội dung nên bị coi là 'đã có' → gộp trang từng làm mất cạnh đồ thị mới.
        related = ""
        if m := re.search(r"(?ms)^## Liên quan[ \t]*\n(.*?)(?=^#{1,2} |\Z)", addition):
            addition = (addition[:m.start()] + addition[m.end():]).strip()
            related = "\n".join(ln for ln in m.group(1).splitlines()
                                if ln.strip() and ln.strip() not in existing.body)
        # 0-LLM chống lặp: chỉ giữ đoạn THẬT SỰ mới so với trang cũ. Không còn gì mới → noop
        # (đây là gốc của bệnh 6 block '## Cập nhật' lặp lại cùng 1 khái niệm).
        addition = _novel_blocks(existing.body, addition)
        if not addition.strip() and not related:
            return {"page": str(page_file), "action": "noop", "title": title}
        if addition.strip() and len(existing.body) + len(addition) > MAX_PAGE_CHARS:
            # Trang sẽ vượt trần → KHÔNG phình thêm: ý mới thành TRANG CON (tên theo heading đầu
            # của phần thêm), 2 chiều [[link]] (OKF: chủ đề lớn = tài liệu điều hướng + tài liệu
            # con; trang >12k đã không được đọc trọn trong một lượt truy hồi).
            return _spill_to_child(vault, title, addition, sources=sources, link_ctx=ctx,
                                   rejected=rejected)
        section = (f"\n\n## Cập nhật [{today}]\n\n{addition}\n" if addition.strip() else "") + (
            f"\n\n## Liên quan\n{related}\n" if related else "")
        action = "merged"
    # Quét lại toàn thân: gỡ self-link / dangling cũ còn sót từ lần ghi trước.
    body = sanitize_wikilinks(
        consolidate_related(existing.body.rstrip() + section),   # '## Liên quan' thêm → nhập mục cũ
        page_title=title,
        allowed=ctx.allowed | {title},
        alias_map=ctx.alias_map,
    )
    save_note(Note(path=page_file, meta=meta, body=body))
    rebuild_index(vault)
    log_event(vault, "update", title, f"→ {action} ({len(merged_sources)} nguồn)"
              + (f" · sửa tại chỗ bị chặn: {rejected}" if rejected else ""))
    out = {"page": str(page_file), "action": action, "title": title}
    if rejected:
        out["integrate_rejected"] = rejected
    return out


@locked_write
def supersede_claim(
    vault: str | Path, title: str, old_claim: str, new_claim: str,
    *, sources: list[str] | None = None,
) -> dict:
    """Thông tin mới ĐÈ thông tin cũ — AN TOÀN: thay claim cũ bằng mới trong thân chính, ĐỒNG THỜI
    lưu claim cũ vào mục '## Đã thay thế (lịch sử)' (gạch ngang + ngày). Không mất provenance.

    Dùng khi claim cũ SAI/lỗi thời (khác merge_page = bổ sung). 0 LLM (thao tác chuỗi).
    """
    title = safe_title(title)
    page_file = wiki_dir(vault) / f"{title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]"}
    note = load_note(page_file)
    today = datetime.date.today().isoformat()
    old, new = old_claim.strip(), new_claim.strip()
    found = bool(old) and old in note.body
    body = note.body.replace(old, new, 1) if found else note.body
    if not found:                                     # không thấy claim cũ → thêm mới vào cuối
        body = body.rstrip() + f"\n\n{new}\n"
    # Mục lịch sử là 1 bullet 1 dòng: claim nhiều dòng (heading/bảng) gộp bằng ' ⏎ ' — để nguyên
    # thì '## …' trong claim thành heading mới, '| … |' vỡ bảng.
    def _one_line(s: str) -> str:
        return " ⏎ ".join(ln.strip() for ln in s.splitlines() if ln.strip())

    hist_entry = f"- [{today}] ~~{_one_line(old)}~~ → {_one_line(new)}"
    # Heading PHẢI đứng đầu dòng — trang có thể nhắc chuỗi này trong bảng/inline code.
    m = re.search(r"^## Đã thay thế \(lịch sử\)[ \t]*$", body, re.M)
    if m:
        body = f"{body[:m.end()]}\n{hist_entry}{body[m.end():]}"
    else:
        body = body.rstrip() + f"\n\n## Đã thay thế (lịch sử)\n{hist_entry}\n"
    meta = dict(note.meta)
    meta["sources"] = list(dict.fromkeys((meta.get("sources") or []) + (sources or [])))
    meta["source_count"] = len(meta["sources"])
    meta["updated"] = today
    save_note(Note(path=page_file, meta=meta, body=body))
    rebuild_index(vault)
    log_event(vault, "supersede", title, "→ claim cũ chuyển vào lịch sử")
    return {
        "page": str(page_file), "action": "superseded", "title": title, "found_old": bool(found),
    }


_LINK_RE = re.compile(r"\[\[([^\]|#]+)([^\]]*)\]\]")    # group1 đích, group2 '#heading'/'|nhãn'


def _redirect_links(vault: str | Path, old_t: str, new_t: str, *, apply: bool) -> int:
    """Đổi mọi [[old…]] → [[new…]] khắp _Wiki (giữ #heading/|nhãn), trả số link. Khớp MỌI cách
    viết tên cũ: '[[A: B]]' (file là 'A- B' do safe_title), khác hoa/thường.
    `apply=False`: chỉ đếm.

    Link trong BẢNG markdown viết `[[Tên\\|nhãn]]` (pipe phải escape) → group1 dính dấu `\\` ở cuối;
    trước đây so thẳng nên KHÔNG khớp → rename/merge bỏ sót, link gãy (ca đổi tên trang L2CS-Net
    2026-10-03: '0 link redirect' trong khi bảng các trang khác vẫn trỏ tên cũ). Quét cả `archive/`:
    gate vẫn kiểm link của trang đã lưu trữ."""
    def is_old(m: re.Match[str]) -> bool:
        return safe_title(m.group(1).rstrip("\\")).casefold() == old_t.casefold()

    def repl(m: re.Match[str]) -> str:
        if not is_old(m):
            return m.group(0)
        esc = "\\" if m.group(1).endswith("\\") else ""
        return f"[[{new_t}{esc}{m.group(2)}]]"

    meta = wiki_dir(vault) / "_meta"
    total = 0
    for f in wiki_dir(vault).rglob("*.md"):
        if meta in f.parents:
            continue
        text = f.read_text("utf-8")
        if (n := sum(1 for m in _LINK_RE.finditer(text) if is_old(m))) and apply:
            f.write_text(_LINK_RE.sub(repl, text), encoding="utf-8")
        total += n
    return total


def _redirect_deeplinks(vault: str | Path, old_t: str, new_t: str, *, apply: bool) -> int:
    """Link CHÉO VAULT (stub radar `[nhãn](obsidian://…vault=<vault này>&file=_Wiki/<old>.md)`)
    → trỏ `new`; nhãn trùng tên cũ đổi theo. Vault anh em không thấy [[link]] redirect nên phải
    sửa riêng, không thì stub mở ra trang trống. `apply=False`: chỉ đếm."""
    name = Path(vault).resolve().name

    def is_old(m: re.Match[str]) -> bool:
        v, rel = deeplink_target(m)
        return v == name and Path(rel).stem.casefold() == old_t.casefold()

    def new_link(m: re.Match[str]) -> str:
        label = new_t if m.group(1).casefold() == old_t.casefold() else m.group(1)
        return f"[{label}]({deeplink(name, new_t)})"

    total = 0
    for root in sibling_vaults(vault):
        for f in wiki_dir(root).glob("*.md"):
            text = f.read_text("utf-8")
            if (n := sum(1 for m in DEEPLINK_RE.finditer(text) if is_old(m))) and apply:
                f.write_text(DEEPLINK_RE.sub(
                    lambda m: new_link(m) if is_old(m) else m.group(0), text), encoding="utf-8")
            total += n
    return total


def rename_page(vault: str | Path, old: str, new: str, *, apply: bool = False) -> dict:
    """ĐỔI TÊN trang (giữ nội dung + meta) và redirect mọi [[link]] tới nó. DRY-RUN mặc định.

    Tên cũ KHÔNG thành alias: đổi tên thường vì tên cũ SAI nghĩa (vd trang 'HyDE (RAG)' thật ra
    viết về HM-RAG) — giữ alias sẽ tiếp tục kéo link sai về đây.
    """
    old_t, new_t = safe_title(old), safe_title(new)
    src, dst = wiki_dir(vault) / f"{old_t}.md", wiki_dir(vault) / f"{new_t}.md"
    if not src.exists():
        return {"error": f"không thấy trang: {old_t}"}
    if dst.exists():
        return {"error": f"đã có trang: {new_t}"}
    report = {"old": old_t, "new": new_t, "apply": apply,
              "refs": _redirect_links(vault, old_t, new_t, apply=False),
              "deeplinks": _redirect_deeplinks(vault, old_t, new_t, apply=False)}
    if not apply:
        return report
    note = load_note(src)
    body = re.sub(rf"^# {re.escape(old_t)}\s*$", f"# {new_t}", note.body, count=1, flags=re.M)
    save_note(Note(path=dst, meta=note.meta, body=body))
    src.unlink()
    report["redirected"] = _redirect_links(vault, old_t, new_t, apply=True)
    _redirect_deeplinks(vault, old_t, new_t, apply=True)
    rebuild_index(vault)
    log_event(vault, "rename", old_t, f"→ [[{new_t}]], redirect {report['redirected']} link")
    return report


def merge_pages(vault: str | Path, keep: str, drop: str, *, apply: bool = False) -> dict:
    """GỘP trang ``drop`` vào ``keep`` (zero-loss + redirect [[link]], 0 LLM). DRY-RUN mặc định.

    Nửa APPLY của ``find_duplicates``: (1) ``merge_page`` union novel-only drop→keep (KHÔNG mất
    fact, KHÔNG phình vì bỏ đoạn trùng); (2) xoá file drop; (3) redirect ``[[drop]]``/``[[drop|
    nhãn]]`` → keep khắp _Wiki; (4) sanitize keep (gỡ self-link do redirect) + reindex. Thứ tự
    ghi-keep→xoá-drop→redirect: self-link trong body hút vào KHÔNG gãy. Kiểm chứng: lint broken==0.
    """
    keep_t, drop_t = safe_title(keep), safe_title(drop)
    wdir = wiki_dir(vault)
    keep_fp, drop_fp = wdir / f"{keep_t}.md", wdir / f"{drop_t}.md"
    if keep_t == drop_t:
        return {"error": "keep và drop trùng nhau"}
    if not keep_fp.exists():
        return {"error": f"không thấy trang giữ: {keep_t}"}
    if not drop_fp.exists():
        return {"error": f"không thấy trang gộp: {drop_t}"}
    report = {"keep": keep_t, "drop": drop_t, "apply": apply,
              "refs": _redirect_links(vault, drop_t, keep_t, apply=False),
              "deeplinks": _redirect_deeplinks(vault, drop_t, keep_t, apply=False)}
    if not apply:
        return report
    drop_note = load_note(drop_fp)
    merge_page(vault, keep_t, drop_note.body, sources=list(drop_note.meta.get("sources") or []),
               integrate=True)                         # OKF: hút drop VÀO đúng mục của keep
    drop_fp.unlink()                                   # xoá TRƯỚC redirect (self-link hút OK)
    redirected = _redirect_links(vault, drop_t, keep_t, apply=True)
    _redirect_deeplinks(vault, drop_t, keep_t, apply=True)
    kn = load_note(keep_fp)                             # gỡ self-link [[keep]] do redirect body
    # Tên cũ + alias của drop thành alias của keep → mọi cách gọi cũ vẫn resolve.
    old = [str(a) for a in (kn.meta.get("aliases") or [])]
    carried = [drop_t, *[str(a) for a in (drop_note.meta.get("aliases") or [])]]
    kn.meta["aliases"] = list(dict.fromkeys(a for a in old + carried if a and a != keep_t))
    ctx = build_link_sanitize_ctx(vault)
    save_note(Note(path=keep_fp, meta=kn.meta, body=sanitize_wikilinks(
        kn.body, page_title=keep_t, allowed=ctx.allowed | {keep_t}, alias_map=ctx.alias_map)))
    rebuild_index(vault)
    log_event(vault, "merge", drop_t, f"→ gộp vào [[{keep_t}]], redirect {redirected} link")
    report["redirected"] = redirected
    return report


_SAME_PAGE_PROMPT = (
    "Hai trang wiki dưới đây có phải CÙNG MỘT khái niệm (gộp làm một trang thì không mất phạm vi, "
    "không trộn hai thứ khác nhau) không? Chỉ 'CÙNG' khi là cùng một đối tượng/khái niệm với tên "
    "gọi khác. Khái niệm cha–con, hai phương pháp cùng họ, trang tổng quan vs trang chi tiết, "
    "chồng lấn một phần → 'KHÁC'.\n\n# A: {a}\n{a_body}\n\n# B: {b}\n{b_body}\n\n"
    "Trả đúng 1 dòng: CÙNG hoặc KHÁC, rồi ' — ' + lý do ≤15 từ."
)


def judged_page_dedupe(
    vault: str | Path, *, threshold: float = 0.88, apply: bool = False, limit: int = 0,
) -> list[dict]:
    """`find_duplicates` (cosine = ỨNG VIÊN) → LLM phán CÙNG/KHÁC → (apply) `merge_pages` cặp CÙNG.

    Cosine nhầm 'cùng vùng chủ đề' thành 'cùng khái niệm' → không bao giờ gộp mù. Gộp đi qua
    `merge_page(integrate=True)` (sửa tại chỗ, có cổng) + redirect link + alias → tên cũ vẫn
    resolve. Chuỗi A←B, B~C ⇒ A←C. LLM lỗi → coi KHÁC (an toàn)."""
    from .. import llm
    from .retrieval import find_duplicates

    pairs = find_duplicates(vault, threshold=threshold)
    if limit:
        pairs = pairs[:limit]
    moved: dict[str, str] = {}

    def _final(t: str) -> str:
        while t in moved:
            t = moved[t]
        return t

    out = []
    for p in pairs:
        keep, drop = _final(p["keep"]), _final(p["drop"])
        kf, df = wiki_dir(vault) / f"{keep}.md", wiki_dir(vault) / f"{drop}.md"
        if keep == drop or not kf.exists() or not df.exists():
            continue
        try:
            ans = llm.complete(_SAME_PAGE_PROMPT.format(
                a=keep, a_body=load_note(kf).body[:2500],
                b=drop, b_body=load_note(df).body[:2500]), task="cheap", temperature=0.0)
            why = (ans or "").strip().splitlines()[0][:160] if (ans or "").strip() else ""
        except Exception as e:  # noqa: BLE001
            why = f"LLM lỗi: {type(e).__name__}"
        same = why.upper().startswith("CÙNG")
        row = {"score": p["score"], "keep": keep, "drop": drop, "same": same, "why": why}
        if same and apply:
            rep = merge_pages(vault, keep, drop, apply=True)
            row["merged"] = "error" not in rep
            if row["merged"]:
                moved[drop] = keep
                log_event(vault, "merge", drop, f"dedupe-judge cos {p['score']} · {why}")
        out.append(row)
    return out


def _append_related_link(vault: str | Path, page_title: str, link_target: str) -> bool:
    """Thêm [[link_target]] vào mục '## Liên quan' của trang (Obsidian: hiện ở graph + backlink)."""
    pf = wiki_dir(vault) / f"{page_title}.md"
    if not pf.exists():
        return False
    note = load_note(pf)
    if f"[[{link_target}]]" in note.body:
        return False
    lines = note.body.rstrip().split("\n")
    bullet = f"- [[{link_target}]]"
    for i, ln in enumerate(lines):
        if ln.strip() == "## Liên quan":
            lines.insert(i + 1, bullet)
            break
    else:
        lines += ["", "## Liên quan", bullet]
    meta = dict(note.meta)
    meta["updated"] = datetime.date.today().isoformat()
    save_note(Note(path=pf, meta=meta, body="\n".join(lines)))
    return True


def _cosine_rows(vecs: list[list[float]]) -> Callable[[int], list[float]]:
    """Trả hàm `row(i)` = cosine của vector i với TẤT CẢ vector, CHUẨN HOÁ MỘT LẦN.

    Vì sao: luật mutual k-NN cần hạng của X trong láng giềng từng ứng viên. Đo thật trên
    radar-vault (1.361 trang): vòng `embeddings.cosine` thuần Python 50 GIÂY mỗi `wiki_save` (MCP
    timeout), chuẩn hoá lại ma trận mỗi ứng viên vẫn 9,6s → chuẩn hoá 1 lần còn ~0,1s.
    """
    try:
        import numpy as np

        m = np.asarray(vecs, dtype=np.float32)
        m /= np.linalg.norm(m, axis=1, keepdims=True) + 1e-12
        return lambda i: (m @ m[i]).tolist()
    except Exception:  # noqa: BLE001 — thiếu numpy → chậm nhưng vẫn đúng
        from .. import embeddings

        return lambda i: [embeddings.cosine(vecs[i], v) for v in vecs]


def evolve_neighbors(
    vault: str | Path, title: str, *, k: int = 3, threshold: float = 0.62, mutual_k: int = 10,
) -> list[str]:
    """A-MEM 'link-then-evolve': sau khi viết trang X, tự nối 2 chiều tới top-k trang giống nhất
    CHƯA nối. Graph tự dày lên mỗi lần ingest, 0 LLM (tái dùng vector cache). Trả tên trang đã nối.

    PRECISION (2026-09-20): cosine một chiều ≥0.55 từng nối SAI — trang AWQ (lượng tử hoá TRỌNG SỐ)
    bị nối sang 3 trang nén NGỮ CẢNH vì cùng chữ 'compression' (đo thật: 0.559–0.598, hạng 11–35).
    Nay (a) ngưỡng 0.62 — link đúng đo được 0.62–0.69, (b) GẦN NHAU HAI CHIỀU: X phải nằm trong
    top-`mutual_k` láng giềng của Y (mutual k-NN) → chặn trang HUB rộng bị hút mọi trang con.
    """
    title = safe_title(title)
    pages = [p for p in iter_wiki_pages(vault) if str(p.meta.get("type")) not in _NAV_TYPES]
    idx = {p.title: i for i, p in enumerate(pages)}
    if title not in idx or len(pages) < 2:
        return []
    try:
        vecs = _w._page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / no model
        return []
    xi = idx[title]
    links = _link_graph(pages)
    free = [j for j, p in enumerate(pages)
            if j != xi and p.title not in links[title] and title not in links[p.title]]
    rows = _cosine_rows(vecs)
    sims = rows(xi)
    cands = sorted(((pages[j].title, sims[j]) for j in free if sims[j] >= threshold),
                   key=lambda x: x[1], reverse=True)

    def _mutual(tj: str) -> bool:
        """X có nằm trong top-`mutual_k` láng giềng của Y? (chặn hub hút trang con lệch chủ đề)"""
        row = rows(idx[tj])
        return sum(1 for s in row if s > row[xi]) < mutual_k + 1   # +1: chính Y (sim=1) trong hàng

    linked = []
    for tj, _ in [c for c in cands if _mutual(c[0])][:k]:
        _append_related_link(vault, tj, title)        # láng giềng ← [[X]]
        _append_related_link(vault, title, tj)        # X → [[láng giềng]]
        linked.append(tj)
    if linked:
        rebuild_index(vault)
        log_event(vault, "evolve", title, f"→ nối {', '.join(linked)}")
    return linked
