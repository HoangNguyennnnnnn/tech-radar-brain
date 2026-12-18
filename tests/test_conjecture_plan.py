"""Conjecture: dịch kết quả A → B (loại suy xa) + chọn bộ ý nên thử kiểu ACORN."""

from __future__ import annotations

import datetime as dt
import json
import math
from pathlib import Path

import pytest
import yaml
from secondbrain import conjecture as cj
from secondbrain.vault_io import load_note

TODAY = dt.date(2026, 12, 18)
P_VAC = "Radar — Robot hút bụi kẹt trong vòng lặp vô hạn"
C_OPD = "Radar — Chưng cất on-policy cho mô hình ngôn ngữ lượng tử hoá"
C_VAC = "Radar — Robot hút bụi thế hệ mới"
C_CHIP = "Radar — Giá chip nhớ tăng"


def _page(vault: Path, title: str, meta: dict, body: str) -> Path:
    d = vault / "_Wiki"
    d.mkdir(parents=True, exist_ok=True)
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    path = d / f"{title}.md"
    path.write_text(f"---\n{fm}---\n\n# {title}\n\n{body}\n", encoding="utf-8")
    return path


def _radar(kind: str, n: int = 3, updated: str = "2026-12-15") -> dict:
    return {"type": "note", "tags": ["type/radar", f"radar-kind/{kind}"], "source_count": n,
            "updated": updated}


@pytest.fixture()
def tvault(tmp_path: Path) -> Path:
    v = tmp_path / "radar-vault"
    _page(v, P_VAC, _radar("vấn-đề"),
          "## Vấn đề\n- Robot hút bụi rơi vào vòng lặp vô hạn quanh chân bàn, không tự thoát ra"
          " · 🗓 2026-12-10\n\n## Nguồn (1)\n- [[2026-12-10_radar_vac|Vac]]")
    _page(v, C_OPD, _radar("nghiên-cứu", n=4),
          "## Điểm chính\n- Chưng cất on-policy giảm 60% số câu rơi vào vòng lặp vô hạn của mô hình"
          " ngôn ngữ lượng tử hoá 3-bit.\n- Mô hình ngôn ngữ lượng tử hoá chạy được trên GPU nhỏ."
          "\n\n## Nguồn (1)\n- [[2026-12-11_radar_opd|OPD]]")
    _page(v, C_VAC, _radar("thông-tin"),
          "## Điểm chính\n- Robot hút bụi thế hệ mới giảm số lần kẹt quanh chân bàn, ít rơi vào "
          "vòng lặp hơn.\n- Robot hút bụi có camera và bản đồ phòng.\n\n"
          "## Nguồn (1)\n- [[2026-12-12_radar_newvac|New vac]]")
    _page(v, C_CHIP, _radar("thông-tin", updated="2026-10-01"),
          "## Điểm chính\n- Giá chip nhớ DRAM tăng mạnh do nhu cầu trung tâm dữ liệu.")
    return v


def test_transfer_prefers_far_result_over_same_domain(tvault: Path):
    near = cj.transfer_candidates(tvault, use_embeddings=False, today=TODAY, alpha=0.0)
    assert near[0].capability.title == C_VAC          # chỉ xét 'cùng bệnh' → bài cùng lĩnh vực
    top = cj.transfer_candidates(tvault, use_embeddings=False, today=TODAY)[0]
    assert top.capability.title == C_OPD and top.mode == "transfer"
    assert top.source_result.startswith("Chưng cất on-policy giảm 60%")   # câu KẾT QUẢ, có số
    assert "vòng lặp vô hạn" in top.target_pain
    assert top.domain_sim < top.sim                   # giống ở mức câu hơn hẳn mức trang
    brief = top.to_brief()
    assert brief["mode"] == "transfer" and brief["source_result"] == top.source_result


def test_result_sentences_need_effect_verb_and_prefer_numbers():
    sig = cj.Signal("x", "nghiên-cứu", ["Mô hình chạy trên GPU nhỏ.",
                                         "Cách A giúp đọc tài liệu nhanh hơn.",
                                         "Cách B giảm 30% lỗi."])
    assert cj.result_sentences(sig) == ["Cách B giảm 30% lỗi.",
                                        "Cách A giúp đọc tài liệu nhanh hơn."]


def _tcard(cand: cj.Candidate, **over) -> dict:
    card = {
        "id": cand.id, "problem": cand.problem.title, "capability": cand.capability.title,
        "mode": "transfer", "source_result": cand.source_result, "target_pain": cand.target_pain,
        "title": "Chưng cất từ chuyên gia chữa robot kẹt vòng lặp",
        "hypothesis": "Ở mô hình lượng tử hoá, chưng cất on-policy đã giảm 60% vòng lặp. Nếu dùng "
                      "phiên bản tương ứng cho robot hút bụi thì số lần kẹt giảm so với hiện tại.",
        "mechanism": "Học trên chính quỹ đạo hay kẹt dạy cách thoát đúng chỗ.",
        "who_cares": "Hãng robot hút bụi",
        "cheapest_test": "Mô phỏng phòng có chân bàn, so số lần kẹt. Khoảng 1 tuần.",
        "kill_criteria": "Số lần kẹt giảm dưới 20%",
        "mapping": [["mô hình lượng tử hoá", "robot hút bụi"],
                    ["chuỗi token lặp", "đường đi lặp"],
                    {"a": "mô hình đầy đủ (thầy)", "b": "người điều khiển giỏi"}],
        "breaks_if": "Robot kẹt vì cảm biến chứ không vì chính sách điều khiển",
        "feasibility": {k: True for k in cj.FEASIBILITY},
        "ratings": {"impact": 3, "novelty": 4, "testability": 4, "breadth": 3},
    }
    card.update(over)
    return card


def test_transfer_card_needs_mapping_and_renders_translation(tvault: Path):
    cand = cj.transfer_candidates(tvault, use_embeddings=False, today=TODAY)[0]
    bad = _tcard(cand, mapping=[["vòng lặp token", "vòng lặp đường đi"]], breaks_if="")
    errs = cj.validate_card(bad)
    assert any("mapping" in e for e in errs) and any("breaks_if" in e for e in errs)
    assert cj.validate_card(_tcard(cand)) == []
    out = cj.save_cards(tvault, [_tcard(cand)], today=TODAY)
    assert out["saved"] and out["plan"]["try_next"][0]["page"] == out["saved"][0]["page"]
    page = tvault / "_Wiki" / f"{cj.PAGE_PREFIX}Chưng cất từ chuyên gia chữa robot kẹt vòng lặp.md"
    meta = load_note(page).meta
    assert meta["conjecture_mode"] == "transfer" and meta["test_weeks"] == 1.0
    body = page.read_text(encoding="utf-8")
    assert "## Phép dịch A → B" in body and "| mô hình lượng tử hoá | robot hút bụi |" in body
    assert "| mô hình đầy đủ (thầy) | người điều khiển giỏi |" in body
    assert "Chưng cất on-policy giảm 60%" in body and "cảm biến" in body
    again = cj.transfer_candidates(tvault, use_embeddings=False, today=TODAY)
    assert cand.id not in {c.id for c in again}       # cặp đã thành giả thuyết thì không lặp lại


@pytest.mark.parametrize(("text", "feasible", "weeks"), [
    ("1 ngày: mô phỏng trên lưới tham số, so 3 chính sách. 1 tuần: lặp lại trên dữ liệu ICLR.",
     True, 0.2),                                     # câu ĐẦU có thời lượng = tín hiệu sớm nhất
    ("Qwen3-1.7B prune 50% → đo MATH-500; LoRA 2.000 câu. 1 GPU, khoảng 1 tuần.", True, 1.0),
    ("Gán ô lưới (ngày, địa điểm); logistic/GBM. Khoảng 1–2 tuần.", True, 2.0),   # cận trên
    ("Chụp 40 đoạn + đo máy. 1 ngày thực địa + 1 tuần phân tích.", False, 1.2),   # '+' cộng lại
    ("Khoảng 3-4 tuần (chạy WRF).", False, 4.0),
    ("So mAP theo mức khó.", True, 2.0),             # không có thời lượng → theo checklist
    ("So mAP theo mức khó.", False, 4.0),
])
def test_test_weeks_parsing(text: str, feasible: bool, weeks: float):
    assert cj.test_weeks(text, feasible_2w=feasible) == pytest.approx(weeks)


def test_fit_pass_model_prior_and_learning():
    prior = cj.fit_pass_model([])
    assert prior["alpha"] == pytest.approx(math.log(0.3 / 0.7), abs=1e-3)
    assert prior["beta"] == pytest.approx(cj.SLOPE_PRIOR) and prior["n"] == 0
    flipped = cj.fit_pass_model([(0.85, 0), (0.8, 0), (0.45, 1), (0.5, 1)])
    assert flipped["beta"] < prior["beta"]           # điểm cao lại trượt → điểm bớt được tin
    failing = cj.fit_pass_model([(0.65, 0)] * 6)
    assert cj.pass_probability(0.65, failing) < cj.pass_probability(0.65, prior)
    passing = cj.fit_pass_model([(0.65, 1)] * 6)
    assert cj.pass_probability(0.65, passing) > cj.pass_probability(0.65, prior)


def _idea(vault: Path, name: str, problem: str, triage: float, weeks: float,
          status: str = "đề-xuất", impact: float = 0.75) -> Path:
    title = cj.PAGE_PREFIX + name
    meta = {"type": "note", "tags": ["type/conjecture"],
            "conjecture_pair": f"{problem}||năng lực {name}", "conjecture_status": status,
            "triage": triage, "scores": {"impact": impact}, "test_weeks": weeks,
            "elo": 1000, "matches": 0}
    return _page(vault, title, meta, "## Bài thử nhỏ nhất\nthử nhanh\n")


def _plan_vault(tmp_path: Path) -> Path:
    v = tmp_path / "v"
    _idea(v, "gấu A", "Gấu", 0.80, 1.0)
    _idea(v, "gấu B", "Gấu", 0.80, 1.0)
    _idea(v, "tuyết", "Tuyết", 0.72, 1.0)
    _idea(v, "xe buýt", "Xe buýt", 0.70, 3.0)
    _idea(v, "vạch kẻ", "Đường", 0.60, 0.2, status="đang-thử")
    _idea(v, "cũ", "Cũ", 0.90, 0.2, status="bác-bỏ")
    return v


def test_plan_budget_coverage_active_and_explore(tmp_path: Path):
    v = _plan_vault(tmp_path)
    res = cj.plan(v, weeks=2, today=TODAY)
    picked = [p["title"] for p in res["picks"]]
    assert sum(p["weeks"] for p in res["picks"]) <= 2
    assert cj.PAGE_PREFIX + "tuyết" in picked        # ý gấu thứ hai giảm điểm → nhường vấn đề khác
    assert sum("gấu" in t for t in picked) == 1
    assert [i["title"] for i in res["active"]] == [cj.PAGE_PREFIX + "vạch kẻ"]
    assert res["resolved"] == 1 and res["calibration"]["n"] == 1
    assert cj.PAGE_PREFIX + "cũ" not in picked       # đã bác-bỏ → không chọn lại
    extra = res["explore"]["title"]
    assert extra not in picked and extra != cj.PAGE_PREFIX + "vạch kẻ"
    assert cj.plan(v, weeks=2, today=TODAY)["explore"]["title"] == extra   # cùng ngày, cùng suất
    assert 0 < res["p_any_pass"] < 1
    wide = cj.plan(v, weeks=10, today=TODAY)
    assert {p["title"] for p in wide["picks"]} >= {cj.PAGE_PREFIX + n for n in
                                                    ("gấu A", "gấu B", "tuyết", "xe buýt")}


def test_set_status_and_plan_and_write_board(tmp_path: Path):
    v = _plan_vault(tmp_path)
    with pytest.raises(ValueError):
        cj.set_status(v, "gấu", "đang-thử")           # khớp 2 trang → phải ghi rõ hơn
    with pytest.raises(ValueError):
        cj.set_status(v, "tuyết", "xong")
    out = cj.plan_and_write(v, weeks=4, updates=[{"page": "tuyết", "status": "bác-bỏ"},
                                                 {"page": "không có", "status": "bác-bỏ"}],
                            today=TODAY)
    assert out["updated"] == [{"page": cj.PAGE_PREFIX + "tuyết", "status": "bác-bỏ"}]
    assert out["errors"] and out["calibration"]["n"] == 2
    meta = load_note(v / "_Wiki" / f"{cj.PAGE_PREFIX}tuyết.md").meta
    assert meta["conjecture_status"] == "bác-bỏ"
    assert all("tuyết" not in r["page"] for r in out["try_next"])
    board = (v / "_Wiki" / f"{cj.BOARD_TITLE}.md").read_text(encoding="utf-8")
    assert "## Nên thử tiếp (ngân sách 4 tuần)" in board and "Khả năng qua" in board
    assert f"[[{cj.PAGE_PREFIX}vạch kẻ]]" in board


def test_mcp_brief_transfer_and_plan(tvault: Path, monkeypatch: pytest.MonkeyPatch):
    from secondbrain import embeddings
    from secondbrain.mcp_server import _TOOLS, MCPServer

    def _offline(*_a, **_k):
        raise RuntimeError("offline")

    monkeypatch.setattr(embeddings, "embed_cached", _offline)
    assert "conjecture_plan" in {t["name"] for t in _TOOLS}
    server = MCPServer(vault_path=tvault)
    brief = server._dispatch("conjecture_brief", {"mode": "transfer", "n": 3})
    assert brief["mode"] == "transfer" and "mapping" in brief["instructions"]
    first = brief["candidates"][0]
    cand = cj.Candidate(first["id"], cj.Signal(first["problem"], "vấn-đề", ["x"]),
                        cj.Signal(first["capability"], "nghiên-cứu", ["y"]), 0.5, [], {}, 0.5,
                        mode="transfer", source_result=first["source_result"],
                        target_pain=first["target_pain"])
    saved = server._dispatch("conjecture_save", {"cards": [_tcard(cand)]})
    assert saved["saved"], json.dumps(saved, ensure_ascii=False)
    page = saved["saved"][0]["page"]
    plan = server._dispatch("conjecture_plan",
                            {"weeks": 2, "updates": [{"page": page, "status": "đang-thử"}]})
    assert plan["updated"] and plan["in_progress"][0]["page"] == page
