"""Tests for 2-phase ingest (chunk → extract facts → compile)."""
from __future__ import annotations

from pathlib import Path

from secondbrain import facts, wiki


def test_chunk_text_respects_max_and_overlap():
    body = ("Paragraph one.\n\n" * 50) + ("Paragraph two end.\n\n" * 50)
    chunks = facts.chunk_text(body, max_chars=200, overlap=40, max_chunks=10)
    assert 2 <= len(chunks) <= 10
    assert all(len(c) <= 240 for c in chunks)  # slight slack for boundary


def test_parse_facts_json_fence_and_fallback():
    raw = '```json\n[{"entity":"iMF","fact":"FID 1.72 on ImageNet.","category":"metric"}]\n```'
    got = facts._parse_facts_json(raw)
    assert got and got[0]["entity"] == "iMF" and "1.72" in got[0]["fact"]
    lines = facts._parse_facts_json("- MeanFlow learns average velocity fields over time.")
    assert lines and "MeanFlow" in lines[0]["fact"]


def test_ingest_two_phase_extract_then_compile(tmp_path: Path, monkeypatch):
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    # Body dài → auto two_phase (≥2500).
    long = (
        "# Paper\n\nImproved MeanFlow reaches FID 1.72 on ImageNet 256.\n\n"
        + ("More context about flow matching and CFG conditioning. " * 80)
    )
    src = raw / "imf.md"
    src.write_text(f"---\ntags: []\n---\n{long}", encoding="utf-8")
    import secondbrain.llm as llm

    def fake(prompt, **kwargs):
        if "Trích MỌI fact" in prompt or "JSON array" in prompt:
            return (
                '[{"entity":"iMF","fact":"iMF đạt FID 1.72 trên ImageNet 256.",'
                '"category":"metric"}]'
            )
        if "Sinh 1 câu hỏi kiểm tra" in prompt:
            return "iMF đạt FID bao nhiêu?"
        if "Chấm điểm" in prompt:
            return "5" if "1.72" in prompt else "2"
        if "Fact nào bị thiếu" in prompt:
            return "- iMF đạt FID 1.72 trên ImageNet 256."
        if "FACTS (ràng buộc" in prompt or "BẮT BUỘC giữ" in prompt:
            return (
                "=== PAGE: Improved MeanFlow (iMF) ===\n"
                "iMF đạt FID 1.72 trên ImageNet 256 với 1-NFE.\n"
            )
        return "=== PAGE: Improved MeanFlow (iMF) ===\niMF one-step generation.\n"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.ingest(tmp_path, src, verify=True, two_phase=True)
    assert res["two_phase"] is True
    assert res["n_facts"] >= 1
    assert res["action"] != "failed"
    body = Path(res["page"]).read_text(encoding="utf-8")
    assert "1.72" in body
    # Fact list bền
    saved = facts.load_source_facts(tmp_path, wiki._ledger_key(tmp_path, src))
    assert saved and "1.72" in saved[0]["fact"]


def test_coverage_flags_missing_number_and_formula():
    fx = [
        {"fact": "iMF đạt FID 1.72 trên ImageNet 256.", "category": "metric"},
        {"fact": "Mô hình học trường vận tốc trung bình $V_\theta$.", "category": "method"},
        {"fact": "Kiến trúc dùng transformer chuẩn.", "category": "claim"},
    ]
    pages = "iMF là mô hình dùng transformer chuẩn. Học trường vận tốc $V_\theta$."  # THIẾU 1.72
    covered, missing = facts.coverage(fx, pages)
    assert covered == 2 and len(missing) == 1
    assert "1.72" in missing[0]["fact"]                    # đúng fact metric bị rụng


def test_coverage_all_present_when_numbers_and_words_in_pages():
    fx = [{"fact": "FID 1.72 đạt được với 256 bước.", "category": "metric"}]
    covered, missing = facts.coverage(fx, "Kết quả: FID 1.72 sau 256 bước lấy mẫu.")
    assert covered == 1 and missing == []


def test_extract_facts_anchors_topic_and_skips_examples(monkeypatch):
    # Root-fix off-topic: prompt neo CHỦ ĐỀ + dặn BỎ QUA ví dụ minh hoạ (vd Mexican War trong CoVe).
    seen = {}

    def fake(prompt, **k):
        seen["p"] = prompt
        return "[]"

    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", fake)
    facts.extract_facts("Nội dung tài liệu. " * 80, source_title="Chain-of-Verification")
    assert "Chain-of-Verification" in seen["p"]              # neo chủ đề
    assert "BỎ QUA" in seen["p"] and "minh hoạ" in seen["p"]  # lọc ví dụ off-topic


# ── Phase 2 ĐỆ QUY (RLM, NeurIPS 2026) ───────────────────────────────────────────────────
def test_parse_plan_assigns_each_fact_once_and_sweeps_leftovers_to_anchor():
    raw = ('```json\n[{"title": "Anchor", "role": "anchor", "facts": [1, 2]},'
           '{"title": "Con A", "role": "sub", "facts": [2, 3, 99, "x"]},'
           '{"title": "anchor", "facts": [4]}, {"title": "Rỗng", "facts": []}]\n```')
    plan = facts.parse_plan(raw, 5)
    assert [p["title"] for p in plan] == ["Anchor", "Con A"]      # trùng tên + trang rỗng bị bỏ
    assert plan[0]["facts"] == [1, 2, 4, 5] and plan[1]["facts"] == [3]
    assert facts.parse_plan("không phải json", 5) == []
    # Nhóm _BỎ_QUA (trích dẫn/ví dụ): không thành trang và KHÔNG bị dồn vào Anchor.
    skip = facts.parse_plan('[{"title": "Anchor", "facts": [1]},'
                            f' {{"title": "{facts.SKIP_TITLE}", "facts": [2, 3]}}]', 4)
    assert skip == [{"title": "Anchor", "role": "sub", "facts": [1, 4]}]


def _many_facts(n: int) -> list[dict]:
    return [{"entity": f"E{i}", "fact": f"Fact số {i} đạt {i}.5% trên bench", "category": "metric"}
            for i in range(1, n + 1)]


def test_synthesize_from_facts_recursive_gives_each_page_only_its_facts(monkeypatch):
    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    calls: list[str] = []

    def fake(prompt: str, **_kw) -> str:
        calls.append(prompt)
        if "Bạn lập DÀN TRANG" in prompt:
            return ('[{"title": "Chủ đề chính", "role": "anchor", "facts": [1, 2]},'
                    ' {"title": "Khái niệm con", "role": "sub", "facts": [3]}]')
        title = prompt.split("«", 1)[1].split("»", 1)[0]
        return f"Thân trang {title}."

    monkeypatch.setattr(llm, "complete", fake)
    fs = _many_facts(facts.RECURSIVE_MIN_FACTS)
    pages = ingestion._synthesize_from_facts(fs, ["Trang cũ"], ["pin quan trọng"], "fb")
    assert [t for t, _ in pages] == ["Chủ đề chính", "Khái niệm con"]
    assert len(calls) == 3                                     # 1 dàn trang + 2 lời gọi con
    sub = next(c for c in calls if "«Khái niệm con»" in c)
    assert "Fact số 3 " in sub and "Fact số 1 " not in sub     # lời gọi con chỉ thấy fact của nó
    anchor = next(c for c in calls if "«Chủ đề chính»" in c)
    assert "pin quan trọng" in anchor and "Fact số 40 " in anchor   # pin + fact sót → Anchor
    assert "[[Khái niệm con]]" in anchor                        # nối được trang cùng đợt


def test_synthesize_from_facts_falls_back_to_single_call(monkeypatch):
    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    calls: list[str] = []

    def fake(prompt: str, **_kw) -> str:
        calls.append(prompt)
        if "Bạn lập DÀN TRANG" in prompt:
            return "xin lỗi, không lập được"
        return "=== PAGE: Một trang ===\nThân."

    monkeypatch.setattr(llm, "complete", fake)
    pages = ingestion._synthesize_from_facts(_many_facts(45), [], [], "fb")
    assert [t for t, _ in pages] == ["Một trang"] and len(calls) == 2
    calls.clear()
    ingestion._synthesize_from_facts(_many_facts(5), [], [], "fb")   # ít fact: 1 lời gọi như cũ
    assert len(calls) == 1 and "Bạn lập DÀN TRANG" not in calls[0]


def test_recursive_subcalls_run_in_parallel(monkeypatch):
    # Tuần tự chậm 4–18× (A/B 2026-12-02) → lời gọi con chạy song song. Barrier(2): nếu hai lời gọi
    # con KHÔNG cùng lúc thì barrier hết giờ → BrokenBarrierError → test fail.
    import threading

    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    gate = threading.Barrier(2, timeout=5)

    def fake(prompt: str, **_kw) -> str:
        if "Bạn lập DÀN TRANG" in prompt:
            return '[{"title": "A", "facts": [1]}, {"title": "B", "facts": [2]}]'
        gate.wait()
        return "Thân."

    monkeypatch.setattr(llm, "complete", fake)
    pages = ingestion._synthesize_from_facts(_many_facts(facts.RECURSIVE_MIN_FACTS), [], [], "fb")
    assert [t for t, _ in pages] == ["A", "B"]


def _src_with_page(tmp_path: Path, page_body: str) -> None:
    inbox, wd = tmp_path / "00_Inbox", tmp_path / "_Wiki"
    inbox.mkdir()
    wd.mkdir()
    (inbox / "paper.md").write_text("---\ncreated: x\n---\nNguồn gốc.\n", encoding="utf-8")
    (wd / "Trang cũ.md").write_text(
        f"---\ntype: concept\nsources: [paper]\nsummary: s\n---\n{page_body}\n", encoding="utf-8")
    facts.save_source_facts(tmp_path, "00_Inbox/paper.md", [
        {"entity": "E", "fact": f"Chỉ số thứ {i} đạt {i}.25 điểm", "category": "metric"}
        for i in range(1, 11)])


def test_recompile_append_keeps_hand_edits_and_adds_missing_facts(tmp_path: Path, monkeypatch):
    # Vá trang cũ rơi fact KHÔNG được ghi đè phần đã sửa/bổ sung sau lần nạp (viết đè tại chỗ là
    # bước hại nhất — NeurIPS 2026). --append: chỉ nối khối mới + đo độ phủ trước/sau.
    import secondbrain.llm as llm

    _src_with_page(tmp_path, "Nội dung sửa tay quan trọng.\n\nChỉ số thứ 1 đạt 1.25 điểm.")
    monkeypatch.setattr(llm, "complete", lambda p, **k: "=== PAGE: Trang cũ ===\n" + "\n\n".join(
        f"Chỉ số thứ {i} đạt {i}.25 điểm trong thí nghiệm." for i in range(1, 11)))
    res = wiki.recompile(tmp_path, "00_Inbox/paper.md", verify=False, integrate=True)
    body = (tmp_path / "_Wiki" / "Trang cũ.md").read_text(encoding="utf-8")
    assert "Nội dung sửa tay quan trọng." in body and "Chỉ số thứ 9 đạt 9.25" in body
    assert res["coverage_before"] == 0.1 and res["coverage_after"] == 1.0


def test_recompile_reextract_anchors_source_hash_cache_does_not(tmp_path: Path, monkeypatch):
    # `capture upgrade` ghi đè nguồn (abstract → toàn văn) → recompile --re-extract phải neo hash
    # mới, nếu không lint báo "NGUỒN ĐÃ ĐỔI" ngay sau khi vừa biên dịch lại. Cache cũ: KHÔNG neo.
    import secondbrain.llm as llm
    from secondbrain.wiki.ledger import _load_ledger

    _src_with_page(tmp_path, "Chỉ số thứ 1 đạt 1.25 điểm.")
    monkeypatch.setattr(llm, "complete", lambda p, **k: "=== PAGE: Trang cũ ===\n" + "\n\n".join(
        f"Chỉ số thứ {i} đạt {i}.25 điểm trong thí nghiệm." for i in range(1, 11)))
    wiki.recompile(tmp_path, "00_Inbox/paper.md", verify=False, integrate=True)
    assert not any(_load_ledger(tmp_path, rewrite=False).values())
    cached = facts.load_source_facts(tmp_path, "00_Inbox/paper.md")
    monkeypatch.setattr(facts, "extract_facts", lambda *a, **k: cached)
    wiki.recompile(tmp_path, "00_Inbox/paper.md", verify=False, re_extract=True)
    note = (tmp_path / "00_Inbox" / "paper.md").read_text(encoding="utf-8")
    stamped = [h for h in _load_ledger(tmp_path, rewrite=False).values() if h]
    assert stamped and f"ingested_hash: {stamped[0]}" in note


def test_recompile_append_skips_well_covered_source(tmp_path: Path, monkeypatch):
    import secondbrain.llm as llm

    _src_with_page(tmp_path, "\n".join(f"Chỉ số thứ {i} đạt {i}.25 điểm." for i in range(1, 11)))
    monkeypatch.setattr(llm, "complete", lambda *a, **k: (_ for _ in ()).throw(AssertionError))
    res = wiki.recompile(tmp_path, "00_Inbox/paper.md", verify=False, integrate=True)
    assert res["action"] == "skipped" and res["coverage_before"] == 1.0


def test_reference_facts_are_not_compiled_nor_counted(monkeypatch):
    # Phase 1 hay vơ danh mục tham khảo (HippoRAG: 78/147 fact) → dàn trang đẻ trang rác và độ phủ
    # bị phóng đại. Nhận diện 0 LLM; biên dịch + độ phủ chỉ dùng fact KIẾN THỨC.
    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    refs = [{"fact": "B. Chen et al. presented AutoKG at the 2023 conference."},
            {"fact": "Nghiên cứu được tài trợ bởi NSF."},
            {"fact": "Symbolic distillation was published in the Proceedings of NAACL 2022."}]
    know = [{"fact": "HippoRAG nhanh hơn 6-13 lần so với truy hồi lặp."}]
    assert all(facts.is_reference_fact(f) for f in refs)
    assert not facts.is_reference_fact(know[0]) and facts.substantive(refs + know) == know
    seen: list[str] = []
    monkeypatch.setattr(llm, "complete", lambda p, **k: seen.append(p) or "=== PAGE: X ===\nThân.")
    ingestion._synthesize_from_facts(refs + know, [], ["A. Bosselut et al. authored COMET."], "fb")
    assert "nhanh hơn 6-13 lần" in seen[0] and "AutoKG" not in seen[0] and "COMET" not in seen[0]


def test_write_pages_retargets_links_to_page_merged_under_other_title(tmp_path: Path):
    # Anchor dự kiến 'HippoRAG' bị gộp vào trang có sẵn 'Hippocampus (HippoRAG)' (alias) → link
    # [[HippoRAG]] ở trang cùng đợt phải trỏ đích thật, không thành link gãy.
    from secondbrain.wiki import ingestion

    wd = tmp_path / "_Wiki"
    wd.mkdir()
    (wd / "Hippocampus (HippoRAG).md").write_text(
        "---\ntype: concept\naliases: [HippoRAG]\nsummary: s\n---\nThân cũ.\n", encoding="utf-8")
    ingestion._write_pages_evolving(tmp_path, [
        ("HippoRAG", "Phương pháp truy hồi lấy cảm hứng hồi hải mã."),
        ("Khái niệm con", "Là phần của [[HippoRAG]]; xem [[HippoRAG|HR]] và [[HippoRAG#Kết quả]]."),
    ], "paper", integrate=True)
    body = (wd / "Khái niệm con.md").read_text(encoding="utf-8")
    assert "[[Hippocampus (HippoRAG)|HippoRAG]]" in body
    assert "[[Hippocampus (HippoRAG)|HR]]" in body
    assert "[[Hippocampus (HippoRAG)#Kết quả|HippoRAG]]" in body
    assert wiki.lint(tmp_path).broken_links == []


def test_parse_facts_json_survives_raw_latex_backslashes():
    # LLM viết LaTeX KHÔNG nhân đôi '\' trong JSON: `\text` (= tab + 'ext' nếu để json hiểu) và
    # `\{` (sai cú pháp → cả đoạn rơi về chế độ từng-dòng ra fact rác '"fact": "…').
    raw = (r'[{"entity":"A","fact":"Mã hoá $e_q=f_{\text{enc}}(q)$ và $M=\{m_1\}$",'
           r'"category":"method"}]')
    got = facts._parse_facts_json(raw)
    assert len(got) == 1 and got[0]["entity"] == "A"
    assert r"f_{\text{enc}}" in got[0]["fact"] and r"\{m_1\}" in got[0]["fact"]
    ok = facts._parse_facts_json(r'[{"entity":"B","fact":"$\\frac{a}{b}$ đúng chuẩn"}]')
    assert ok[0]["fact"].startswith(r"$\frac{a}{b}$")              # JSON chuẩn không bị đụng


def test_extract_facts_retries_and_reports_failed_chunks(monkeypatch):
    # Đoạn lỗi từng bị nuốt thành [] im lặng (Mem0 mất 3/8 đoạn). Nay: thử lại 1 lần, vẫn lỗi →
    # ghi vào `failed` để caller báo + không neo hash.
    calls: dict[int, int] = {}

    def fake(chunk, ref, title=""):
        i = int(ref.rsplit("_", 1)[1])
        calls[i] = calls.get(i, 0) + 1
        if i == 0 and calls[i] == 1:
            return None                                   # lỗi tạm → lần 2 ổn
        if i == 1:
            return None                                   # lỗi hẳn
        return [{"entity": "", "fact": f"Fact đoạn {i}", "category": "claim", "source_ref": ref}]

    monkeypatch.setattr(facts, "extract_facts_from_chunk", fake)
    failed: list[int] = []
    out = facts.extract_facts("A. " * 6000, failed=failed)
    assert failed == [1] and calls[0] == 2 and calls[1] == 2
    assert "Fact đoạn 0" in {f["fact"] for f in out}


def test_coverage_normalizes_thousands_and_display_math():
    # Cùng số / cùng công thức, khác cách viết → không được tính là MẤT.
    fs = [{"fact": "Mỗi thao tác tốn 16 900 token so với baseline."},
          {"fact": r"Truy vấn mã hoá $e_{q}=f_{\text{enc}}(q)$ rồi so cosine."}]
    page = ("Baseline tốn 16,900 token mỗi thao tác. Truy vấn được mã hoá rồi so cosine:\n"
            + r"\[ e_q = f_{\text{enc}}(q) \]")
    assert facts.coverage(fs, page)[0] == 2
    assert facts.coverage(fs, "chẳng có gì")[0] == 0
    assert facts._metric_nums("chunk 128 256 512") == {"128", "256", "512"}   # không nối danh sách


def test_attach_source_tables_copies_uncovered_tables_once(tmp_path: Path):
    # Bảng nhiều hàng: trích bằng CHƯƠNG TRÌNH (0 LLM) sang trang bảng, không để LLM nén mất số.
    from secondbrain.wiki.consolidation import TABLES_SUFFIX, attach_source_tables

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    table = "| Method | F1 |\n|---|---|\n| Mem0 | 38.72 |\n| Zep | 49.56 |"
    covered = "| Method | J |\n|---|---|\n| Mem0 | 66.88 |\n| RAG | 61.10 |"
    (inbox / "p.md").write_text(f"---\ncreated: x\n---\nText.\n\nTable 1: Kết quả LOCOMO.\n\n"
                                f"{table}\n\nMore.\n\n{covered}\n", encoding="utf-8")
    wiki.write_page(tmp_path, "Mem0", "Mem0 đạt J 66.88 còn RAG 61.10.", sources=["p"])
    res = attach_source_tables(tmp_path, "Mem0", "p")
    page = tmp_path / "_Wiki" / f"Mem0{TABLES_SUFFIX}.md"
    body = page.read_text(encoding="utf-8")
    assert res == {"pages": [f"Mem0{TABLES_SUFFIX}"], "tables": 1}
    assert "| Zep | 49.56 |" in body and "Table 1: Kết quả LOCOMO." in body
    assert "66.88" not in body                                  # bảng đã có trên trang → bỏ
    assert "type/source-tables" in body and "aliases: []" in body   # lint khái niệm miễn
    anchor = (tmp_path / "_Wiki" / "Mem0.md").read_text(encoding="utf-8")
    assert f"[[Mem0{TABLES_SUFFIX}]]" in anchor
    attach_source_tables(tmp_path, "Mem0", "p")                 # chạy lại: không nhân đôi
    assert page.read_text(encoding="utf-8").count("| Zep | 49.56 |") == 1


def test_attach_source_tables_never_overwrites_another_papers_table_page(tmp_path: Path):
    # 2026-12-06: UniNav + SV-WAM cùng trang chính 'World-Action Models' → bảng SV-WAM đè bảng
    # UniNav. Tên theo trang chính đã thuộc nguồn KHÁC → dùng tên ngắn của paper (H1 trước ':').
    from secondbrain.wiki.consolidation import TABLES_SUFFIX, attach_source_tables

    inbox = tmp_path / "00_Inbox"
    inbox.mkdir()
    for slug, name, num in [("a", "SV-WAM: Surround", "11.25"), ("b", "UniNav: Unified", "22.75")]:
        (inbox / f"{slug}.md").write_text(
            f"---\ncreated: x\n---\n# {name}\n\nText.\n\n| M | S |\n|---|---|\n| X | {num} |\n"
            f"| Y | 3{num} |\n", encoding="utf-8")
    wiki.write_page(tmp_path, "World-Action Models", "Mô hình thế giới.", sources=["a", "b"])
    attach_source_tables(tmp_path, "World-Action Models", "a")
    res = attach_source_tables(tmp_path, "World-Action Models", "b")
    wd = tmp_path / "_Wiki"
    assert "11.25" in (wd / f"World-Action Models{TABLES_SUFFIX}.md").read_text(encoding="utf-8")
    assert res["pages"] == [f"UniNav{TABLES_SUFFIX}"]
    assert "22.75" in (wd / f"UniNav{TABLES_SUFFIX}.md").read_text(encoding="utf-8")
