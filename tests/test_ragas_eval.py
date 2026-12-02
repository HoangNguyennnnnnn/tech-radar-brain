"""Test RAGAS native (ragas_eval.py) — metric toán học + end-to-end, 0 LLM thật / 0 model thật."""

from __future__ import annotations

from pathlib import Path

import pytest
from secondbrain import ragas_eval as rg


def _script(*replies: str):
    """Judge giả trả lần lượt từng reply (đúng thứ tự metric gọi)."""
    it = iter(replies)
    return lambda _prompt: next(it)


def test_parse_json_tolerates_fences_and_prose():
    from secondbrain.llm import parse_json

    assert parse_json('Đây:\n```json\n[1, 0, 1]\n```') == [1, 0, 1]
    assert parse_json('{"questions": ["a"], "noncommittal": 0}')["questions"] == ["a"]
    assert parse_json("không có json") is None
    assert parse_json("[1, 0,") is None
    assert parse_json('{"items": [1, 2]}', list) == [1, 2]      # want=list → mảng bên trong
    assert parse_json("[1, 2]", dict) is None                   # sai loại → None


def test_verdicts_reject_wrong_length_or_garbage():
    assert rg._verdicts([1, "0", True], 3) == [1, 0, 1]
    assert rg._verdicts([1, 0], 3) is None            # sai số lượng → lỗi parse, KHÔNG phải 0
    assert rg._verdicts([1, "có"], 2) is None


def test_faithfulness_is_supported_fraction():
    ask = _script('["Mem0 là bộ nhớ dài hạn", "Mem0 do OpenAI làm"]', "[1, 0]")
    assert rg.faithfulness(ask, "q", "a", ["ctx"]) == 0.5


def test_faithfulness_parse_failure_is_none_not_zero():
    assert rg.faithfulness(_script("xin lỗi"), "q", "a", ["ctx"]) is None
    assert rg.faithfulness(_script('["s1", "s2"]', "[1]"), "q", "a", ["ctx"]) is None


def test_context_precision_rewards_useful_contexts_ranked_first():
    # hữu ích ở hạng 2 và 3 → (1/2 + 2/3) / 2
    assert rg.context_precision(_script("[0, 1, 1]"), "q", ["a", "b", "c"], "ref") == \
        pytest.approx((1 / 2 + 2 / 3) / 2)
    assert rg.context_precision(_script("[1, 1, 0]"), "q", ["a", "b", "c"], "ref") == 1.0
    assert rg.context_precision(_script("[0, 0]"), "q", ["a", "b"], "ref") == 0.0
    assert rg.context_precision(_script("[1]"), "q", [], "ref") is None


def test_context_recall_is_attributed_fraction():
    ask = _script('[{"claim": "x", "attributed": 1}, {"claim": "y", "attributed": 0},'
                  ' {"claim": "z", "attributed": 1}]')
    assert rg.context_recall(ask, "q", ["ctx"], "ref") == pytest.approx(2 / 3)


def test_answer_relevancy_cosine_and_noncommittal(monkeypatch):
    import secondbrain.embeddings as emb

    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    ask = _script('{"questions": ["q1", "q2"], "noncommittal": 0}')
    assert rg.answer_relevancy(ask, "q", "a") == pytest.approx(1.0)
    ask = _script('{"questions": ["q1"], "noncommittal": 1}')
    assert rg.answer_relevancy(ask, "q", "Không đủ thông tin") == 0.0


def test_relevancy_ceiling_is_mean_cosine_to_paraphrase(monkeypatch):
    import secondbrain.embeddings as emb

    vecs = {"a": [1.0, 0.0], "a2": [1.0, 0.0], "b": [1.0, 0.0], "b2": [0.0, 1.0]}
    monkeypatch.setattr(emb, "embed", lambda ts: [vecs[t.rsplit(" ", 1)[-1]] for t in ts])
    assert rg.relevancy_ceiling(_script('["a2", "b2"]'), ["a", "b"]) == pytest.approx(0.5)
    assert rg.relevancy_ceiling(_script('["chỉ 1"]'), ["a", "b"]) is None   # sai số lượng
    assert rg.relevancy_ceiling(_script("[]"), []) is None


def test_score_one_faithfulness_is_na_when_answer_abstains():
    # Từ chối không phải bịa → faithfulness N/A (không gọi judge), AR vẫn phạt noncommittal.
    calls: list[str] = []

    def ask(p):
        calls.append(p)
        return ('{"questions": ["q"], "noncommittal": 1}' if "câu hỏi khác nhau" in p
                else "[0]")

    s = rg.score_one(ask, "q", "Không đủ thông tin.", ["ctx"], None)
    assert s["faithfulness"] is None and s["answer_relevancy"] == 0.0
    assert not any("Tách CÂU TRẢ LỜI" in p for p in calls)


def _fake_llm(prompt: str, **_kw) -> str:
    """LLM giả định tuyến theo prompt (generator + 4 judge + trần relevancy)."""
    if "Trả lời câu hỏi CHỈ dựa trên NGỮ CẢNH" in prompt:
        return "Không đủ thông tin" if "cổ phiếu" in prompt else "Mem0 là bộ nhớ dài hạn."
    if "Tách CÂU TRẢ LỜI" in prompt:
        return '["Mem0 là bộ nhớ dài hạn"]'
    if "Với MỖI mệnh đề" in prompt:
        return "[1]"
    if "câu hỏi khác nhau" in prompt:
        return '{"questions": ["Mem0 là gì?"], "noncommittal": 0}'
    if "Với MỖI đoạn ngữ cảnh" in prompt:
        n = prompt.count("\n[")          # số context đánh số [i]
        return "[" + ", ".join(["1"] + ["0"] * max(n - 1, 0)) + "]"
    if "ĐÁP ÁN THAM CHIẾU" in prompt:
        return '[{"claim": "bộ nhớ dài hạn", "attributed": 1}]'
    if "Viết lại MỖI câu hỏi" in prompt:
        return '["Mem0 thuộc loại bộ nhớ nào?"]'
    raise AssertionError(f"prompt lạ: {prompt[:80]}")


def test_evaluate_end_to_end_never_writes_real_vault(tmp_path: Path, monkeypatch):
    vault = tmp_path / "vault"
    (vault / "00_Inbox").mkdir(parents=True)
    (vault / "_Wiki").mkdir()
    (vault / "00_Inbox" / "mem0.md").write_text(
        "---\ntags: []\n---\nMem0 là kiến trúc bộ nhớ dài hạn cho AI agent.\n", encoding="utf-8")
    (vault / "_Wiki" / "Mem0.md").write_text(
        "---\ntype: concept\nsummary: bộ nhớ dài hạn\nsources: ['[[mem0]]']\n---\n"
        "Mem0 là kiến trúc bộ nhớ dài hạn cho AI agent.\n", encoding="utf-8")
    before = {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()}

    import secondbrain.embeddings as emb
    import secondbrain.llm as llm

    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    monkeypatch.setattr(llm, "complete", _fake_llm)
    golden = [
        {"question": "Mem0 là kiến trúc bộ nhớ gì?", "gold_notes": ["Mem0"],
         "answer": "Bộ nhớ dài hạn", "type": "single-hop"},
        {"question": "Giá cổ phiếu Anthropic ngày mai?", "gold_notes": [], "type": "abstention"},
    ]
    res = rg.evaluate(vault, golden, k=3)

    after = {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()}
    assert after == before                          # vault thật KHÔNG bị ghi (log.md, refine…)
    single, abst = res["rows"]
    assert "error" not in single and "error" not in abst, res["rows"]
    assert single["faithfulness"] == single["context_recall"] == single["context_precision"] == 1.0
    assert abst["abstained"] and res["ceiling"] == pytest.approx(1.0)

    text = rg.report(res)
    assert "| answer_rate | 1.000 | 1 |" in text and "| faithfulness | 1.000 | 1 |" in text
    assert "Từ chối đúng: 1/1" in text and "= 100% trần" in text


def test_evaluate_records_llm_errors_per_row(tmp_path: Path, monkeypatch):
    vault = tmp_path / "vault"
    (vault / "_Wiki").mkdir(parents=True)
    import secondbrain.embeddings as emb
    import secondbrain.llm as llm

    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])

    def boom(*_a, **_k):
        raise RuntimeError("quota")

    monkeypatch.setattr(llm, "complete", boom)
    res = rg.evaluate(vault, [{"question": "q", "type": "single-hop"}])
    assert res["rows"][0]["error"].startswith("RuntimeError") and res["ceiling"] is None
    assert "lỗi gọi LLM: 1" in rg.report(res)


# ── Đối chứng ngữ cảnh dài (EvoMemBench, NeurIPS 2026) ───────────────────────────────────
def test_answer_correctness_is_stated_fraction_and_abstain_is_zero():
    ok = _script('[{"claim": "a", "stated": 1}, {"claim": "b", "stated": 0}]')
    assert rg.answer_correctness(ok, "q", "trả lời a", "a và b") == 0.5
    assert rg.answer_correctness(_script("rác"), "q", "trả lời", "a") is None
    assert rg.answer_correctness(_script(), "q", "Không đủ thông tin.", "a") == 0.0  # 0 call


def _longctx_vault(tmp_path: Path) -> Path:
    vault = tmp_path / "vault"
    (vault / "00_Inbox").mkdir(parents=True)
    (vault / "_Wiki").mkdir()
    (vault / "00_Inbox" / "mem0.md").write_text(
        "---\ntags: []\n---\nMem0 là kiến trúc bộ nhớ dài hạn cho AI agent. " + "x" * 300 + "\n",
        encoding="utf-8")
    (vault / "00_Inbox" / "kin.md").write_text(
        "---\ntags: [confidential]\n---\nMem0 bí mật nội bộ.\n", encoding="utf-8")
    (vault / "_Wiki" / "Mem0.md").write_text(
        "---\ntype: concept\nsummary: bộ nhớ dài hạn\nsources: [mem0, kin]\n---\n"
        "Mem0 là kiến trúc bộ nhớ dài hạn cho AI agent.\n", encoding="utf-8")
    (vault / "_Wiki" / "Tự viết.md").write_text(
        "---\ntype: note\nsummary: ghi chú\n---\nTrang tự viết không có nguồn thô.\n",
        encoding="utf-8")
    return vault


def test_raw_contexts_reads_gold_sources_skips_sensitive_and_caps_budget(tmp_path: Path):
    vault = _longctx_vault(tmp_path)
    ctx = rg.raw_contexts(vault, ["Mem0"])
    assert len(ctx) == 1 and "bộ nhớ dài hạn" in ctx[0] and "bí mật" not in ctx[0]
    assert sum(map(len, rg.raw_contexts(vault, ["Mem0"], budget=50))) == 50
    assert rg.raw_contexts(vault, ["Tự viết"]) == [] and rg.raw_contexts(vault, ["Ma"]) == []


def test_compare_long_context_end_to_end(tmp_path: Path, monkeypatch):
    vault = _longctx_vault(tmp_path)
    before = {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()}

    import secondbrain.embeddings as emb
    import secondbrain.llm as llm

    def fake(prompt: str, **_kw) -> str:
        if "Trả lời câu hỏi CHỈ dựa trên NGỮ CẢNH" in prompt:
            return "Mem0 là bộ nhớ dài hạn."
        if "CÂU TRẢ LỜI có nêu đúng" in prompt:
            return '[{"claim": "bộ nhớ dài hạn", "stated": 1}]'
        if "câu hỏi khác nhau" in prompt:
            return '{"questions": ["Mem0 là gì?"], "noncommittal": 0}'
        raise AssertionError(f"prompt lạ: {prompt[:80]}")

    from secondbrain import wiki

    monkeypatch.setattr(emb, "embed", lambda ts: [[1.0, 0.0] for _ in ts])
    monkeypatch.setattr(llm, "complete", fake)
    asked: list[dict] = []
    monkeypatch.setattr(wiki, "answer", lambda v, q, **kw: (
        asked.append(kw) or {"answer": "Mem0 là bộ nhớ dài hạn."}))
    golden = [
        {"question": "Mem0 là kiến trúc bộ nhớ gì?", "gold_notes": ["Mem0"],
         "answer": "Bộ nhớ dài hạn", "type": "single-hop"},
        {"question": "Trang tự viết nói gì?", "gold_notes": ["Tự viết"], "answer": "x"},
        {"question": "Không có đáp án tham chiếu", "gold_notes": ["Mem0"]},
    ]
    res = rg.compare_long_context(vault, golden, k=3)
    assert asked == [{"k": 3, "task": "compile", "refine": False}]    # production, không ghi trang
    assert res["rows"][0]["system"]["answer_correctness"] == 1.0

    assert {p: p.read_bytes() for p in vault.rglob("*") if p.is_file()} == before
    assert res["skipped_no_raw"] == 1 and len(res["rows"]) == 1
    row = res["rows"][0]
    assert row["wiki"]["answer_correctness"] == row["raw"]["answer_correctness"] == 1.0
    assert row["raw"]["ctx_chars"] > row["wiki"]["ctx_chars"] > 0
    text = rg.report_long_context(res)
    assert "| Nguồn thô (oracle) | 1.000 | 1.000 |" in text and "hoà **1** / 1" in text
