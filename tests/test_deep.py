"""Đọc sâu kiểu RLM-lite: code lọc note thô → model đọc theo lô có trần → code gộp + kiểm chéo."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml
from secondbrain import deep


def _raw(vault: Path, name: str, title: str, body: str, **meta) -> None:
    d = vault / "00_Inbox"
    d.mkdir(parents=True, exist_ok=True)
    fm = {"title": title, "source": f"https://x/{name}", "created": name[:10],
          "tags": ["type/radar"], **meta}
    (d / f"{name}.md").write_text(
        f"---\n{yaml.safe_dump(fm, allow_unicode=True)}---\n\n# {title}\n\n{body}\n",
        encoding="utf-8")


@pytest.fixture()
def vault(tmp_path: Path) -> Path:
    v = tmp_path / "radar-vault"
    (v / "_Wiki" / "_meta").mkdir(parents=True)
    _raw(v, "2026-10-05_radar_nvidia", "NVIDIA Auto-Ontology cho agent",
         "Bộ công cụ ontology giúp agent phân tích dữ liệu doanh nghiệp, đạt 24,9% trên BIRD.")
    _raw(v, "2026-11-12_radar_unicom", "China Unicom UniDataAgent",
         "Agent dựa trên ontology trả lời câu hỏi thành báo cáo.")
    _raw(v, "2026-12-01_radar_health", "Ontology trong y tế",
         "Chuẩn hoá thuật ngữ bệnh viện bằng ontology, không có agent nào.")
    _raw(v, "2026-12-02_radar_chip", "Giá chip nhớ tăng", "DRAM tăng giá mạnh.")
    _raw(v, "2026-09-01_radar_old", "Agent ontology đời đầu", "Ontology agent năm ngoái.")
    _raw(v, "2026-11-20_radar_private", "Ghi chú nội bộ ontology agent",
         "Kế hoạch agent ontology của khách hàng.", classification="confidential")
    for k in range(30):                      # nhiều note khớp → vượt trần số lần gọi
        _raw(v, f"2026-11-{k % 28 + 1:02d}_radar_bulk{k}", f"Agent ontology tin {k}",
             "Agent dùng ontology. " + "chữ đệm " * 150)
    return v


def test_select_terms_dates_and_sensitive(vault: Path):
    sel = deep.select(vault, "", terms=["ontology", "agent"], since="2026-10-01")
    stems = {n.stem for n in sel["notes"]}
    assert "2026-10-05_radar_nvidia" in stems and "2026-11-12_radar_unicom" in stems
    assert "2026-12-01_radar_health" in stems          # 'agent' có trong thân ('không có agent')
    assert "2026-12-02_radar_chip" not in stems         # không khớp từ khoá
    assert "2026-09-01_radar_old" not in stems          # ngoài khoảng ngày
    assert "2026-11-20_radar_private" not in stems and sel["sensitive_skipped"] == 1
    auto = deep.select(vault, 'tin về "auto-ontology" của NVIDIA')
    assert auto["terms"][0] == "auto-ontology" and not auto["require_all"]
    assert auto["notes"][0].stem == "2026-10-05_radar_nvidia"


def test_batches_respect_budget_and_call_cap(vault: Path):
    notes = deep.select(vault, "", terms=["ontology", "agent"])["notes"]
    out = deep.batches(notes, budget=3000, max_calls=3)
    assert len(out) == 3
    assert all(sum(len(n.text) + len(n.title) + 40 for n in b) <= 3000 or len(b) == 1
               for b in out)
    assert sum(len(b) for b in out) < len(notes)        # phần còn lại = chưa đọc (báo độ phủ)


def _fake(calls: list[str]):
    def complete(prompt: str, **_) -> str:
        calls.append(prompt)
        if prompt.startswith("Câu hỏi:"):
            return "Có tin về agent dùng ontology [[2026-10-05_radar_nvidia]]."
        items = re.findall(r"^\[(\d+)\] \(([^)]*)\) (.*)$", prompt, re.M)
        out = []
        for i, _date, title in items:
            rel = "y tế" not in title
            out.append({"i": int(i), "relevant": rel,
                        "facts": [f"Tin: {title}"] if rel else [],
                        "entities": (["NVIDIA"] if "NVIDIA" in title else
                                     ["China Unicom"] if "Unicom" in title else [])})
        return "```json\n" + json.dumps(out, ensure_ascii=False) + "\n```"
    return complete


def test_deep_query_aggregates_counts_and_crosscheck(vault: Path):
    calls: list[str] = []
    res = deep.deep_query(vault, "agent ontology", terms=["ontology", "agent"],
                          since="2026-10-01", max_calls=2, complete=_fake(calls))
    cov = res["coverage"]
    assert res["mode"] == "llm" and cov["calls"] == 3          # 2 lô + 1 câu trả lời
    assert cov["matched"] == 33 and 0 < cov["read"] < cov["matched"]
    assert cov["sensitive_skipped"] == 1
    chk = res["check"]
    assert chk["model_relevant"] <= chk["read"] and 0 < chk["precision_of_filter"] <= 1
    assert res["result"]["relevant_by_month"]
    assert all(f["source"] for f in res["result"]["facts"])
    assert "[[2026-10-05_radar_nvidia]]" in res["answer"]
    assert "Độ phủ" in deep.summarize(res)


def test_deep_query_code_only_and_llm_failure(vault: Path):
    res = deep.deep_query(vault, "agent ontology", terms=["ontology", "agent"], use_llm=False)
    assert res["mode"] == "code" and res["coverage"]["calls"] == 0
    assert sum(res["code_only"]["matched_by_month"].values()) == res["coverage"]["matched"]

    def boom(*_a, **_k):
        raise RuntimeError("không có LLM")

    bad = deep.deep_query(vault, "agent ontology", terms=["ontology", "agent"], complete=boom)
    assert bad["mode"] == "code" and bad["coverage"]["llm_errors"] >= 1


def test_parse_day():
    assert deep.parse_day("2026-09-01") == "2026-09-01" and deep.parse_day("") == ""
    assert len(deep.parse_day("90d")) == 10


def test_mcp_wiki_deep(vault: Path):
    from secondbrain.mcp_server import _TOOLS, MCPServer

    assert "wiki_deep" in {t["name"] for t in _TOOLS}
    server = MCPServer(vault_path=vault)
    res = server._dispatch("wiki_deep", {"question": "agent ontology",
                                         "terms": ["ontology", "agent"], "llm": False})
    assert res["coverage"]["matched"] > 0 and "Độ phủ" in res["summary"]
    assert server._dispatch("wiki_deep", {"question": " "})["error"]
