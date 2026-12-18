"""Tiêu điểm radar theo mục tiêu (kiểu ACORN): đọc tin, mục tiêu, hiệu chỉnh, chọn, phản hồi."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import numpy as np
import pytest
import yaml
from secondbrain import focus as F

TODAY = dt.date(2026, 12, 18)
ONTO = ("Ontology guided agents for enterprise data analytics: a semantic layer lets an LLM agent "
        "pick the right tables and refuse wrong queries")
SNOW = ("Snow removal robot for Hokkaido streets: autonomous plow helps cities short of snow "
        "removal workers")
LOOP = ("Pruned reasoning models fall into infinite repetition loops; on-policy distillation "
        "from the dense teacher fixes the loops")


def _note(vault: Path, name: str, title: str, body: str, url: str = "",
          kind: str = "rss-capture") -> None:
    d = vault / "00_Inbox"
    d.mkdir(parents=True, exist_ok=True)
    meta = {"type": kind, "source": url or f"text:{abs(hash(name)) % 10**8}"}
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (d / f"{name}.md").write_text(f"---\n{fm}---\n\n# {title}\n\n> Nguồn: {url}\n\n{body}\n",
                                  encoding="utf-8")


def _page(vault: Path, title: str, meta: dict, body: str) -> None:
    d = vault / "_Wiki"
    d.mkdir(parents=True, exist_ok=True)
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (d / f"{title}.md").write_text(f"---\n{fm}---\n\n# {title}\n\n{body}\n", encoding="utf-8")


FILLER = ["Stock market closes higher on bank earnings {i}", "New smartphone launch with bigger "
          "battery {i}", "Football club signs striker in record deal {i}", "Coffee prices rise "
          "after drought {i}", "City opens new public library branch {i}"]


@pytest.fixture()
def vault(tmp_path: Path) -> Path:
    v = tmp_path / "radar-vault"
    meta = v / "_Wiki" / "_meta"
    meta.mkdir(parents=True)
    (meta / "problem-seeds.md").write_text(
        "# seeds\n- Hokkaido snow removal crews are short of workers in winter\n", encoding="utf-8")
    (meta / F.WATCH_FILE).write_text(
        "# watch\n- Ontology guided agents for enterprise data analytics\n", encoding="utf-8")
    _page(v, "Giả thuyết — Pruned reasoning loops", {
        "type": "note", "tags": ["type/conjecture"], "conjecture_status": "đang-thử"},
        "## Giả thuyết\nOn-policy distillation fixes infinite repetition loops in pruned "
        "reasoning models\n\n## Vì sao\n...")
    _page(v, "Giả thuyết — Dropped idea", {
        "type": "note", "tags": ["type/conjecture"], "conjecture_status": "bác-bỏ"},
        "## Giả thuyết\nSomething rejected\n")
    day = TODAY.isoformat()
    for j in range(3):                                  # 3 bài gần trùng cùng một chuyện
        _note(v, f"{day}_radar_onto_{j}", f"Ontology agents for enterprise analytics {j}", ONTO,
              f"https://example.com/onto{j}")
    _note(v, f"{day}_radar_snow", "Snow removal robot for Hokkaido", SNOW,
          "https://example.com/snow")
    _note(v, f"{day}_radar_loop", "Pruned reasoning models loop forever", LOOP,
          "https://arxiv.org/abs/2612.00001")
    for i in range(30):
        _note(v, f"{day}_radar_fill{i}", FILLER[i % 5].format(i=i),
              FILLER[(i + 2) % 5].format(i=i), f"https://example.com/f{i}")
    for back in range(1, 8):                            # kho tham chiếu những ngày trước
        d = (TODAY - dt.timedelta(days=back)).isoformat()
        for i in range(10):
            _note(v, f"{d}_radar_old{i}", FILLER[i % 5].format(i=100 + i), "old news", "")
    _note(v, "2026-12-17_arxiv_261200009_Ontology_agent", "Ontology guided data agent paper",
          ONTO + " (paper)", "", kind="text-capture")   # tin tự capture = nhãn dương ngầm
    return v


def test_read_item_and_inbox(vault: Path):
    inbox = F.Inbox(vault)
    radar = inbox.between(TODAY, TODAY)
    assert len(radar) == 35 and all(not it.manual for it in radar)
    snow = next(it for it in radar if it.slug.endswith("radar_snow"))
    assert snow.title == "Snow removal robot for Hokkaido"
    assert snow.url == "https://example.com/snow" and "autonomous plow" in snow.text
    assert [m.slug for m in inbox.manual()] == ["2026-12-17_arxiv_261200009_Ontology_agent"]
    assert len(inbox.between(TODAY - dt.timedelta(days=3), TODAY - dt.timedelta(days=1))) == 30


def test_targets_weights_and_exclusion(vault: Path):
    ts = {t.title: t for t in F.targets(vault)}
    assert ts["Giả thuyết — Pruned reasoning loops"].weight == 1.0          # đang-thử
    assert "Giả thuyết — Dropped idea" not in ts                            # bác-bỏ bị bỏ
    assert "distillation" in ts["Giả thuyết — Pruned reasoning loops"].text
    kinds = sorted(t.kind for t in ts.values())
    assert kinds == ["hypothesis", "seed", "watch"]
    assert all(t.weight == 0.8 for t in ts.values() if t.kind != "hypothesis")


def test_calibrate_prior_shrink_and_floors():
    assert F.calibrate([])["mu1"] == F.PRIOR_MU1
    c = F.calibrate([2.0, 2.2, 1.8])
    assert 2.0 < c["mu1"] < F.PRIOR_MU1 and c["n_pos"] == 3
    low = F.calibrate([0.1] * 50)
    assert low["mu1"] == 1.5 and low["sd1"] >= 1.0                         # sàn giữ đơn điệu
    assert F.calibrate([1e9])["mu1"] < 10                                   # nhãn lạ bị chặn


def test_log_bf_monotone_and_clamped():
    c = F.calibrate([])
    zs = np.linspace(0, 10, 41)
    lb = F.log_bf(zs, c)
    assert np.all(np.diff(lb) > 0)
    assert float(F.log_bf(-3.0, c)) == pytest.approx(float(F.log_bf(0.0, c)))
    q = F.relevance(np.array([[0.0, 4.0, 8.0]]), c, 0.001)
    assert 0 < q[0, 0] < q[0, 1] < q[0, 2] < 1


def test_select_diminishing_returns_vs_max_score():
    q = np.array([[0.9, 0.0], [0.85, 0.0], [0.8, 0.0], [0.0, 0.6]])
    w = np.array([1.0, 1.0])
    picks, stopped = F.select(q, w, 2)
    assert [i for i, _ in picks] == [0, 3] and not stopped                 # không chọn trùng
    assert F.select_max_score(q, w, 2) == [0, 1]                           # max-score chọn trùng
    picks, stopped = F.select(np.array([[0.9, 0.0], [0.001, 0.0]]), w, 2)
    assert len(picks) == 1 and stopped                                      # dừng khi hết giá trị


def test_focus_end_to_end(vault: Path):
    res = F.focus(vault, days=1, k=4, today=TODAY, use_embeddings=False)
    notes = [p["note"] for p in res["picks"]]
    assert res["n_items"] == 35 and res["calibration"]["backend"] == "tfidf"
    assert res["calibration"]["n_pos"] == 1
    assert sum("radar_onto_" in n for n in notes) == 1                    # 1 trong 3 bài trùng
    assert any(n.endswith("radar_snow") for n in notes)
    assert any(n.endswith("radar_loop") for n in notes)
    by_target = {p["note"]: p["target"] for p in res["picks"]}
    assert by_target[f"{TODAY}_radar_loop"] == "Giả thuyết — Pruned reasoning loops"
    assert res["explore"] and res["explore"]["note"] not in notes
    assert {t["kind"] for t in res["targets"]} == {"hypothesis", "seed", "watch"}
    assert all(c["note"] not in notes for c in res["candidates"])


def test_feedback_negative_excluded_positive_counted(vault: Path):
    snow = f"{TODAY}_radar_snow"
    assert F.record_feedback(vault, "missing_note", True)["ok"] is False
    out = F.record_feedback(vault, snow + ".md", False, today=TODAY)
    assert out["ok"] and out["recorded"]["note"] == snow
    res = F.focus(vault, days=1, k=4, today=TODAY, use_embeddings=False)
    assert snow not in [p["note"] for p in res["picks"]]
    F.record_feedback(vault, f"{TODAY}_radar_loop", True, today=TODAY)
    res = F.focus(vault, days=1, k=4, today=TODAY, use_embeddings=False)
    assert res["calibration"]["n_pos"] == 2
    lines = (vault / "_Wiki" / "_meta" / F.FEEDBACK_FILE).read_text(encoding="utf-8")
    assert [json.loads(x)["useful"] for x in lines.splitlines()] == [False, True]


def test_review_with_fake_llm_overrides_for_this_run(vault: Path):
    def fake(prompt: str, **_) -> str:
        return '{"target": null, "relevant": false, "reason": "không liên quan"}'

    res = F.focus(vault, days=1, k=4, today=TODAY, use_embeddings=False, review=2, complete=fake)
    reviewed = {r["note"] for r in res["reviews"]}
    assert len(reviewed) == 2 and not reviewed & {p["note"] for p in res["picks"]}
    assert res["calibration"]["n_pos"] == 1                   # nhãn LLM không hiệu chỉnh


def test_write_page(vault: Path):
    res = F.focus(vault, days=1, k=3, today=TODAY, use_embeddings=False)
    F.write_page(vault, res)
    page = (vault / "_Wiki" / f"{F.PAGE_TITLE}.md").read_text(encoding="utf-8")
    assert "## Đọc trước" in page and "(https://example.com/" in page
    assert "[[Giả thuyết — Pruned reasoning loops]]" in page and "[!warning]" in page


def test_story_matching_rules():
    m = F.Item("2026-12-18_arxiv_261218004_Ontology-Driven", "Ontology-Driven Agents", "", "", "")
    r = F.Item("2026-12-15_radar_x", "Ontology-Driven Agents for Industrial Ops",
               "https://arxiv.org/abs/2612.18004", "", "")
    assert F._story_score(m, r, F.Counter()) == 9.0                         # trùng arXiv id
    a = F.Item("a", "DoorDash DSG giảm 98% chi phí search grounding", "", "", "")
    b = F.Item("b", "DoorDash reduced LLM search costs by 98% without losing accuracy", "", "", "")
    c = F.Item("c", "Automating feature flag cleanup at DoorDash", "", "", "")
    freq = F.Counter({"doordash": 2})
    assert F._story_score(a, b, freq) > F._story_score(a, c, freq) == 0.0


def test_backtest_runs(vault: Path):
    _note(vault, f"{TODAY}_radar_snow2", "Hokkaido snow plow robots", SNOW + " again",
          "https://example.com/snowpaper")
    _note(vault, f"{TODAY}_Snow_capture", "Snow capture", SNOW, "https://example.com/snowpaper",
          kind="url-capture")
    res = F.backtest(vault, k=3, use_embeddings=False)
    assert set(res["summary"]) == {"focus", "max_score", "random"}
    kinds = {p["positive"]: p["injected"] for p in res["points"]}
    assert kinds["Hokkaido snow plow robots"] is False                     # tìm thấy trong radar
    assert kinds["Ontology guided data agent paper"] is True               # chèn vào kho
    n = res["summary"]["focus"]["of"]
    assert n == 2 and res["summary"]["focus"]["hits"] >= res["summary"]["max_score"]["hits"]


def test_mcp_focus_tools(vault: Path, monkeypatch: pytest.MonkeyPatch):
    from secondbrain import embeddings
    from secondbrain.mcp_server import _TOOLS, MCPServer

    def _offline(*_a, **_k):
        raise RuntimeError("offline")

    monkeypatch.setattr(embeddings, "embed_cached", _offline)
    assert {"radar_focus", "radar_focus_feedback"} <= {t["name"] for t in _TOOLS}
    server = MCPServer(vault_path=vault)
    out = server._dispatch("radar_focus_feedback", {"note": f"{TODAY}_radar_snow",
                                                    "useful": True})
    assert out["ok"] and out["n_feedback"] == 1
    res = server._dispatch("radar_focus", {"days": 3650, "k": 2})
    assert "steps" in res and len(res["picks"]) <= 2
