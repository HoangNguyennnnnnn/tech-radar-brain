"""Test vault repair (repair.py) + patch_frontmatter + index dùng summary — 0 LLM thật."""

from __future__ import annotations

import json
import re
from pathlib import Path

import frontmatter
from secondbrain import repair, vault_io, wiki


def _page(vault: Path, name: str, fm: str, body: str = "Nội dung trang.\n") -> Path:
    p = vault / "_Wiki" / f"{name}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"---\n{fm}\n---\n\n{body}", encoding="utf-8")
    return p


def test_patch_frontmatter_keeps_order_style_and_body(tmp_path: Path):
    p = _page(tmp_path, "A", "type: concept\ntags: [domain/ai]\naliases:\n  - X\n  - Y",
              body="# A\n\nThân giữ nguyên: [[B]] $x^2$\n")
    vault_io.patch_frontmatter(p, {"summary": 'Câu "có ngoặc": ổn', "aliases": ["Z"]})
    text = p.read_text(encoding="utf-8")
    assert text.startswith("---\ntype: concept\ntags: [domain/ai]\n")   # type vẫn dòng đầu
    assert "  - X" not in text                                          # khối list cũ thay trọn
    assert text.endswith("# A\n\nThân giữ nguyên: [[B]] $x^2$\n")      # body y nguyên
    meta = frontmatter.loads(text).metadata
    assert meta["summary"] == 'Câu "có ngoặc": ổn' and meta["aliases"] == ["Z"]


def test_patch_frontmatter_replaces_flush_left_block_list(tmp_path: Path):
    # Hồi quy vault thật 2026-09-19: list '- x' SÁT LỀ (kiểu save_note) bị bỏ sót → YAML vỡ.
    p = _page(tmp_path, "R", "aliases:\n- A\n- B\nsource_count: 2")
    vault_io.patch_frontmatter(p, {"aliases": ["A"]})
    meta = frontmatter.load(p).metadata
    assert meta["aliases"] == ["A"] and meta["source_count"] == 2


def test_plan_is_dry_run_and_finds_gaps(tmp_path: Path):
    _page(tmp_path, "Thiếu", "type: concept\nsources: ['[[a]]', '[[b]]']")
    _page(tmp_path, "Đủ", "type: concept\nsummary: có rồi\nsources: ['[[a]]']\nsource_count: 1")
    _page(tmp_path, "Nav", "type: moc")
    # Note radar do pipeline viết lại mỗi đêm ('Điểm chính' = tóm tắt) → không đòi summary/alias.
    _page(tmp_path, "Radar — X", "type: note\ntags: [type/radar]\nstatus: draft")
    (tmp_path / "_Wiki" / ".embcache.json").write_text("{}", encoding="utf-8")
    before = {p: p.read_bytes() for p in (tmp_path / "_Wiki").rglob("*") if p.is_file()}

    rp = repair.plan(tmp_path)                                   # summaries=False → 0 LLM
    assert [p.name for p in rp.stray] == [".embcache.json"]
    assert {p.stem: n for p, n in rp.source_count.items()} == {"Thiếu": 2}
    assert rp.missing_summary == 1                               # moc + note radar không cần
    assert rp.missing_aliases == 2                               # 'Thiếu' + 'Đủ', không radar
    assert {p: p.read_bytes() for p in before} == before         # plan KHÔNG ghi


def test_apply_writes_frontmatter_and_index_uses_summary(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Mem0", "type: concept\nsources: ['[[mem0]]']\nupdated: 2026-01-01",
          body="Type: Framework\n\nMem0 là bộ nhớ dài hạn.\n")
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p, **k: '```json\n{"1": "Bộ nhớ dài hạn '
                        'cho agent: ADD/UPDATE/NOOP."}\n```')
    rp = repair.plan(tmp_path, summaries=True)
    assert repair.apply(tmp_path, rp) == 1

    meta = vault_io.load_note(tmp_path / "_Wiki" / "Mem0.md").meta
    assert meta["summary"].startswith("Bộ nhớ dài hạn") and meta["source_count"] == 1
    assert str(meta["updated"]) == "2026-01-01"                 # backfill KHÔNG đổi recency
    index = wiki.index_path(tmp_path).read_text(encoding="utf-8")
    assert "- [[Mem0]] — Bộ nhớ dài hạn cho agent" in index    # summary thay dòng 'Type: …'


def test_summary_skips_private_pages_and_survives_llm_errors(tmp_path: Path, monkeypatch):
    _page(tmp_path, "Bí mật", "type: concept\nclassification: confidential")
    _page(tmp_path, "Công khai", "type: concept")
    import secondbrain.llm as llm

    seen: list[str] = []

    def boom(prompt, **_k):
        seen.append(prompt)
        raise RuntimeError("quota")

    monkeypatch.setattr(llm, "complete", boom)
    rp = repair.plan(tmp_path, summaries=True)
    assert rp.skipped_sensitive == 1 and rp.failed_batches == 1 and not rp.summary
    assert seen and "Bí mật" not in seen[0]                     # trang nhạy cảm KHÔNG gửi cloud


def test_summaries_keyed_by_number_survive_odd_titles(tmp_path: Path, monkeypatch):
    # Khoá bằng tiêu đề từng làm mất 2 trang thật (LLM chép sai tiêu đề có ký tự đặc biệt).
    _page(tmp_path, "B — “C” (d) & e", "type: concept")
    _page(tmp_path, "Thường", "type: concept")
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p, **k: '{"[1]": "Tóm tắt một.", "2": "Hai."}')
    got = {p.stem: s for p, s in repair.plan(tmp_path, summaries=True).summary.items()}
    assert got == {"B — “C” (d) & e": "Tóm tắt một.", "Thường": "Hai."}


def test_body_aliases_are_grounded_unambiguous_and_similar(tmp_path: Path, monkeypatch):
    # Ingest cũ để 'Aliases:' trong THÂN; chỉ đưa lên frontmatter tên KHÁC của CHÍNH trang.
    _page(tmp_path, "Query Rewriting (RAG)", "type: concept\naliases: [Query Rewriting]")
    _page(tmp_path, "Advanced RAG", "type: concept",
          body="- **Aliases:** Adv RAG, Query Rewriting, [[Modular RAG]], [Frag, Chung\n")
    _page(tmp_path, "Naive RAG", "type: concept", body="- Aliases: `RAG ngây thơ`, Chung\n")
    import secondbrain.embeddings as emb

    far = {"RAG ngây thơ"}             # giả: bản dịch 'xa' tiêu đề → bị ngưỡng loại
    monkeypatch.setattr(emb, "similarity_vectors",
                        lambda ts: [[0.0, 1.0] if t in far else [1.0, 0.0] for t in ts])
    got = {p.stem: a for p, a in repair.plan(tmp_path).aliases.items()}
    # 'Query Rewriting' thuộc trang khác · '[[..]]'/'[Frag' mảnh vỡ · 'Chung' rơi vào 2 trang
    assert got == {"Advanced RAG": ["Adv RAG"]}


def test_strip_legacy_meta_removes_whole_legacy_blocks_only():
    # Ingest tháng 7 để khối 'Type/Summary/Aliases' trong THÂN (cả dạng '- **Type:** …').
    body = ("# X\n\nType: Tool\nSummary: X là công cụ.\nAliases: X1, X2\n\n"
            "- **Type:** Dataset\n- **Summary:** Bộ dữ liệu.\n\n"
            "Type: thuật toán | Summary: Thuật toán PageRank.\n\n"
            "type: note\nsummary: Khối chữ thường sót lại khi gộp trang.\n\n"
            "## Thông tin\n- **Type:** Model\n- **Developer:** Y\n\n```yaml\nType: str\n```\n")
    assert repair.strip_legacy_meta(body) == (
        "# X\n\nX là công cụ.\n\nBộ dữ liệu.\n\nThuật toán PageRank.\n\n"
        "Khối chữ thường sót lại khi gộp trang.\n\n"
        "## Thông tin\n- **Type:** Model\n- **Developer:** Y\n\n```yaml\nType: str\n```\n")
    assert repair.strip_legacy_meta("# Y\n\nNội dung thường.\n") == "# Y\n\nNội dung thường.\n"


def test_apply_merges_body_aliases_then_strips_block(tmp_path: Path, monkeypatch):
    p = _page(tmp_path, "Louvain",
              "type: concept\naliases: [Louvain method]\nupdated: 2026-01-01",
              body="# Louvain\n\nType: Algorithm\nAliases: Louvain Algorithm\n\n"
                   "Phát hiện cộng đồng.\n")
    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "similarity_vectors", lambda ts: [[1.0, 0.0] for _ in ts])
    assert repair.apply(tmp_path, repair.plan(tmp_path)) == 1
    note = vault_io.load_note(p)
    assert note.meta["aliases"] == ["Louvain method", "Louvain Algorithm"]   # GỘP, không đè
    assert note.body == "# Louvain\n\nPhát hiện cộng đồng."
    assert str(note.meta["updated"]) == "2026-01-01"
    assert repair.plan(tmp_path).body == {}                                   # idempotent


def test_stub_sync_follows_merged_page_and_builds_hub(tmp_path: Path):
    # Stub radar trỏ 'Kiến trúc Transformer' — trang đó đã GỘP vào 'Transformer (deep learning)'.
    personal, radar = tmp_path / "vault", tmp_path / "radar"
    _page(personal, "Transformer (deep learning)",
          'type: concept\naliases: ["Kiến trúc Transformer", "CV", "Mô hình Transformer"]\n'
          "summary: Họ kiến trúc attention.")
    link = f"[Kiến trúc Transformer]({wiki.deeplink('vault', 'Kiến trúc Transformer')})"
    stub = _page(radar, "Kiến trúc Transformer",
                 "type: concept\ntags: [type/concept, concept-stub]",
                 body=f"# Kiến trúc Transformer\n\nĐịnh nghĩa.\n\n> 📖 Trang đầy đủ: {link}\n")

    rp = repair.plan(radar)
    assert rp.stubs == 1 and rp.hub
    repair.apply(radar, rp)
    note = vault_io.load_note(stub)
    assert note.meta["summary"] == "Họ kiến trúc attention."
    assert note.meta["aliases"] == ["Mô hình Transformer"]        # 'CV' ngắn + tên chính nó: bỏ
    assert "[Transformer (deep learning)](obsidian://open?vault=vault&file=_Wiki/Transformer%20" \
           "%28deep%20learning%29.md)" in note.body
    assert wiki.lint_gate([personal, radar])["broken"] == []
    hub = (radar / "_Wiki" / "Bản đồ — Khái niệm nền.md").read_text(encoding="utf-8")
    assert "- [[Kiến trúc Transformer]] — Họ kiến trúc attention." in hub
    again = repair.plan(radar)                                     # lần 2: không còn gì để sửa
    assert (again.stubs, again.hub, again.body, again.edits) == (0, False, {}, {})


def test_repair_unlinks_raw_cites_but_keeps_radar_source_lists(tmp_path: Path):
    # Vault thật: 29 link thân + 536 mục `sources` trỏ 00_Inbox → Obsidian vẽ nút Inbox trong đồ
    # thị wiki. Repair dọn trang tri thức; note radar GIỮ danh sách [[tin]] (provenance bản tin).
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "2026-09-19_arxiv_GPTQ.md").write_text(
        "---\nsource: https://arxiv.org/abs/2210.17323\n---\n# GPTQ\n", encoding="utf-8")
    (inbox / "tin_01.md").write_text("---\nsource: https://vnexpress.net/x\n---\n# Tin\n",
                                     encoding="utf-8")
    k = _page(tmp_path, "GPTQ", "type: concept\nsummary: x.\naliases: []\n"
              "sources: ['[[2026-09-19_arxiv_GPTQ|2026-09-19 arxiv GPTQ]]']\nsource_count: 1",
              body="# GPTQ\n\nLượng tử 3-4 bit [[2026-09-19_arxiv_GPTQ|GPTQ §2]].\n")
    r = _page(tmp_path, "Radar — Tin", "type: note\ntags: [type/radar]\nsource_count: 1",
              body="# Radar — Tin\n\n## Nguồn\n- [[tin_01]]\n")
    repair.apply(tmp_path, repair.plan(tmp_path))
    kb = vault_io.read_body(k)
    assert "[GPTQ §2](https://arxiv.org/abs/2210.17323)" in kb and "[[2026-09-19" not in kb
    assert vault_io.load_note(k).meta["sources"] == ["2026-09-19_arxiv_GPTQ"]   # slug trơn
    assert "- [[tin_01]]" in vault_io.read_body(r)                  # radar: KHÔNG đụng
    assert repair.plan(tmp_path).body == {}                         # idempotent


def test_personal_vault_hub_lists_auto_concepts_so_none_is_orphan(tmp_path: Path):
    # Vault thật 2026-09-19: 'Gaussian Splatting' (do `sb radar concepts` viết) chỉ được tin radar
    # trỏ qua deep-link → mồ côi trong vault cá nhân. MOC tự sinh nối mọi trang auto-concept.
    _page(tmp_path, "Gaussian Splatting", "type: concept\ntags: [type/concept, auto-concept]\n"
          "status: draft\nsummary: Tái tạo 3D bằng Gaussian.\nupdated: '2026-07-23'")
    _page(tmp_path, "Cũ", "type: concept\ntags: [auto-concept]\nstatus: archived\n"
          "updated: '2026-01-01'")
    assert wiki.lint(tmp_path).orphans == ["Gaussian Splatting"]

    rp = repair.plan(tmp_path)
    assert rp.hub
    repair.apply(tmp_path, rp)
    hub = vault_io.load_note(tmp_path / "_Wiki" / "Bản đồ — Khái niệm tự xây từ radar.md")
    assert hub.meta["type"] == "moc" and "[[Cũ]]" not in hub.body   # archived: không liệt kê
    assert "- [[Gaussian Splatting]] — Tái tạo 3D bằng Gaussian." in hub.body
    assert wiki.lint(tmp_path).orphans == []
    assert not repair.plan(tmp_path).hub                           # idempotent


def test_blocklisted_alias_is_not_reharvested(tmp_path: Path, monkeypatch):
    # Alias chung chung đã gỡ (link sai hàng loạt) còn nằm trong dòng 'Aliases:' của thân →
    # repair KHÔNG được đưa lại lên frontmatter.
    _page(tmp_path, "Experimental Results", "type: concept",
          body="Aliases: Empirical Results, Kết quả thực nghiệm\n")
    data = tmp_path / "_Wiki" / "_meta" / "_data"
    data.mkdir(parents=True)
    (data / "blocklist.txt").write_text("Empirical Results\n", encoding="utf-8")
    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "similarity_vectors", lambda ts: [[1.0, 0.0] for _ in ts])
    got = {p.stem: a for p, a in repair.plan(tmp_path).aliases.items()}
    assert got == {"Experimental Results": ["Kết quả thực nghiệm"]}


def test_links_only_in_dropped_legacy_lines_move_to_related(tmp_path: Path):
    # Cascade từng nối [[Egonex]] VÀO dòng 'Aliases:' — gỡ dòng mà không giữ link → Egonex mồ côi.
    _page(tmp_path, "Egonex", "type: entity")
    _page(tmp_path, "Advanced RAG", "type: concept")
    # 'UA' là alias của chính trang → link về nó KHÔNG được chuyển xuống (self-link = link gãy)
    p = _page(tmp_path, "Understand-Anything", "type: concept\naliases: [UA]",
              body="# U\n\nType: Tool\nAliases: [[Egonex]]-AI/Understand-Anything, [[UA]]\n\n"
                   "Công cụ, xem [[Advanced RAG]].\n\n## Liên quan\n- [[Advanced RAG]]\n")
    repair.apply(tmp_path, repair.plan(tmp_path))
    assert vault_io.load_note(p).body == ("# U\n\nCông cụ, xem [[Advanced RAG]].\n\n"
                                          "## Liên quan\n- [[Egonex]]\n- [[Advanced RAG]]")
    assert "Egonex" not in wiki.lint(tmp_path).orphans


def test_llm_aliases_are_filtered_and_empty_means_reviewed(tmp_path: Path, monkeypatch):
    # `repair --aliases`: LLM đề xuất → lọc chặt; không còn tên nào → [] (đã rà, lint thôi báo);
    # trang LLM không trả lời → KHÔNG ghi (lần sau hỏi lại).
    fm = "type: concept\nsummary: có."
    _page(tmp_path, "Retrieval-Augmented Generation", fm, body="RAG kết hợp truy hồi và sinh.\n")
    _page(tmp_path, "NVIDIA", fm.replace("concept", "entity"), body="Hãng GPU.\n")
    _page(tmp_path, "Đồ thị", fm, body="Đồ thị tri thức.\n")
    _page(tmp_path, "Knowledge Graph", fm + "\naliases: [KG]")
    _page(tmp_path, "Chưa trả lời", fm)
    import secondbrain.embeddings as emb
    import secondbrain.llm as llm

    monkeypatch.setattr(emb, "similarity_vectors", lambda ts: [[1.0, 0.0] for _ in ts])
    answers = {"Retrieval-Augmented Generation": ["RAG", "LLM", "Tạo sinh tăng cường truy hồi"],
               "NVIDIA": [], "Đồ thị": ["Knowledge Graph"]}      # 'Chưa trả lời': LLM bỏ sót

    def fake(prompt, **_k):
        blocks = re.findall(r"^## \[(\d+)\] (.+)$", prompt, re.M)
        return json.dumps({i: answers[t] for i, t in blocks if t in answers}, ensure_ascii=False)

    monkeypatch.setattr(llm, "complete", fake)
    rp = repair.plan(tmp_path, aliases=True)
    got = {p.stem: a for p, a in rp.aliases.items()}
    # 'LLM' ngắn mà không có trong trang · 'Knowledge Graph' là tên trang khác
    assert got == {"Retrieval-Augmented Generation": ["RAG", "Tạo sinh tăng cường truy hồi"],
                   "NVIDIA": [], "Đồ thị": []}
    repair.apply(tmp_path, rp)
    assert wiki.lint(tmp_path).missing_meta == ["Chưa trả lời"]
    assert repair.plan(tmp_path).missing_aliases == 1


def test_alias_that_is_another_pages_title_is_dropped(tmp_path: Path):
    # 2026-09-19: alias 'Cache-Augmented Generation' nằm ở trang khác trong khi đã có trang
    # 'Cache-Augmented Generation (CAG)'; chủ đề radar mang alias 'AI Agent' = tên trang khái niệm.
    cag = _page(tmp_path, "Cache-Augmented Generation (CAG)", "type: concept\nsummary: CAG.")
    _page(tmp_path, "AI Agent", "type: concept\nsummary: tác nhân.\naliases: []")
    p = _page(tmp_path, "Full-context KV cache inference",
              'type: concept\nsummary: x.\naliases: ["Cache-Augmented Generation", "Full-context"]')
    t = _page(tmp_path, "Radar — Hệ sinh thái AI Agent",
              'type: radar\naliases: ["AI Agent", "MCP"]')
    # [[Cache-Augmented Generation]] vốn resolve nhờ alias ở trang SAI → phải còn resolve (sang CAG)
    _page(tmp_path, "Ghi chú", "type: concept\nsummary: y.",
          body="Xem [[Cache-Augmented Generation]].")
    rp = repair.plan(tmp_path)
    assert rp.aliases[p] == ["Full-context"] and rp.aliases[t] == ["MCP"]
    assert rp.aliases[cag] == ["Cache-Augmented Generation"]      # alias CHUYỂN sang trang chủ tên
    repair.apply(tmp_path, rp)
    assert repair.plan(tmp_path).aliases == {}                              # idempotent
    assert wiki.lint_gate([tmp_path])["broken"] == []                       # không gãy link


def test_normalizes_path_sources_and_nav_page_types(tmp_path: Path):
    # sources dạng đường dẫn/wikilink (wiki_save cũ) → SLUG TRƠN; 'Bản đồ — …' là moc (_SCHEMA).
    raw = tmp_path / "00_Inbox" / "2026-06-20_nguon.md"
    raw.parent.mkdir(parents=True)
    raw.write_text("---\ncreated: x\n---\n# nguồn\n", encoding="utf-8")
    p = _page(tmp_path, "Agentic RAG",
              "type: note\nsummary: x.\nsources: [00_Inbox/2026-06-20_nguon.md]")
    m = _page(tmp_path, "Bản đồ — RAG", "type: note\nsummary: bản đồ.")
    repair.apply(tmp_path, repair.plan(tmp_path))
    assert vault_io.load_note(p).meta["sources"] == ["2026-06-20_nguon"]
    assert vault_io.load_note(m).meta["type"] == "moc"
    again = repair.plan(tmp_path)
    assert (again.sources, again.page_type) == ({}, {})                   # idempotent
