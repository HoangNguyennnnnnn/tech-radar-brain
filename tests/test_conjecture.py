"""Conjecture engine: tín hiệu, ghép cặp chưa nối, thẻ + điểm, Elo, ghi trang/bảng, MCP."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import pytest
import yaml
from secondbrain import conjecture as cj
from secondbrain.vault_io import load_note, patch_frontmatter

TODAY = dt.date(2026, 12, 18)
P_SNOW = "Radar — Camera giao thông mù khi tuyết dày"
P_STAFF = "Radar — Thiếu nhân lực bảo trì hạ tầng"
C_DETECT = "Radar — Phát hiện vật thể trong thời tiết xấu không cần dữ liệu gốc"
C_LINKED = "Radar — Detector tuyết đã được nối"
C_SAMESRC = "Radar — Bài cùng nguồn về camera tuyết"
C_CHIP = "Radar — Giá chip nhớ tăng"
C_AGENT = "Radar — Agent lập lịch bảo trì thiết bị"


def _page(vault: Path, title: str, meta: dict, body: str) -> None:
    d = vault / "_Wiki"
    d.mkdir(parents=True, exist_ok=True)
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (d / f"{title}.md").write_text(f"---\n{fm}---\n\n# {title}\n\n{body}\n", encoding="utf-8")


def _radar(kind: str, n: int = 3, updated: str = "2026-12-15", detail: bool = False) -> dict:
    tags = ["type/radar", f"radar-kind/{kind}"] + (["radar-detail"] if detail else [])
    return {"type": "note", "tags": tags, "source_count": n, "updated": updated}


@pytest.fixture()
def vault(tmp_path: Path) -> Path:
    v = tmp_path / "radar-vault"
    _page(v, P_SNOW, _radar("vấn-đề"),
          "## Điểm chính\n- Tuyết dày che camera.\n\n"
          "## Vấn đề\n- Camera giao thông mất khả năng nhận diện xe khi tuyết rơi dày"
          f" · 🗓 2026-12-10\n\nXem [[{C_LINKED}]].\n\n"
          "## Nguồn (1)\n- [[2026-12-10_radar_snow_cam|Snow cam]] · [link](https://x/1)")
    _page(v, P_STAFF, _radar("vấn-đề", n=5),
          "## Vấn đề\n- Thiếu kỹ sư bảo trì hạ tầng ở vùng nông thôn, lịch bảo trì bị trễ"
          " · 🗓 2026-12-12\n\n## Nguồn (1)\n- [[2026-12-12_radar_staff|Staff]]")
    _page(v, C_DETECT, _radar("nghiên-cứu", n=4),
          "## Điểm chính\n- Detector thích nghi với tuyết dày, sương, mưa mà không cần dữ liệu gốc"
          " — nhận diện xe và người tốt hơn khi tuyết rơi.\n\n"
          "## Nguồn (1)\n- [[2026-12-11_radar_reunion|REUNION]]")
    _page(v, C_LINKED, _radar("nghiên-cứu"),
          "## Điểm chính\n- Camera nhận diện xe khi tuyết rơi dày bằng detector mới.\n\n"
          "## Nguồn (1)\n- [[2026-12-09_radar_other|Other]]")
    _page(v, C_SAMESRC, _radar("thông-tin"),
          "## Điểm chính\n- Camera giao thông khi tuyết rơi dày nhận diện xe kém.\n\n"
          "## Nguồn (1)\n- [[2026-12-10_radar_snow_cam|Snow cam]]")
    _page(v, C_CHIP, _radar("thông-tin", updated="2026-10-01"),
          "## Điểm chính\n- Giá chip nhớ DRAM tăng mạnh do nhu cầu trung tâm dữ liệu.")
    _page(v, C_AGENT, _radar("xu-hướng"),
          "## Điểm chính\n- Agent tự lập lịch bảo trì thiết bị hạ tầng, giảm trễ lịch bảo trì.\n\n"
          "## Nguồn (1)\n- [[2026-12-13_radar_agent|Agent]]")
    _page(v, C_DETECT + " — Chi tiết", _radar("nghiên-cứu", detail=True),
          "## Điểm chính\n- bản chi tiết, phải bị bỏ qua")
    (v / "_Wiki" / "_meta").mkdir(parents=True, exist_ok=True)
    (v / "_Wiki" / "_meta" / cj.SEEDS_FILE).write_text(
        "# Vấn đề tôi quan tâm\n- Hokkaido thiếu người dọn tuyết vào mùa đông\n", encoding="utf-8")
    return v


def _card(cand: cj.Candidate, **over) -> dict:
    card = {
        "id": cand.id, "problem": cand.problem.title, "capability": cand.capability.title,
        "title": "Detector thích nghi tuyết cho camera giao thông",
        "hypothesis": "Nếu thích nghi detector không cần dữ liệu gốc thì mAP khi tuyết tăng so với"
                      " detector gốc",
        "mechanism": "Ngữ cảnh nhóm còn lại khi ngoại hình hỏng.",
        "who_cares": "Đơn vị quản lý giao thông",
        "facets": {"purpose": "nhận diện khi tuyết", "mechanism": "SFDA", "evaluation": "mAP"},
        "cheapest_test": "Chạy trên 200 ảnh camera tuyết có nhãn, so mAP với detector gốc",
        "kill_criteria": "mAP không tăng ≥2 điểm",
        "assumptions": ["Có ảnh camera tuyết"],
        "feasibility": {"data_available": True, "open_model_or_code": True,
                        "single_machine": True, "test_within_2_weeks": False,
                        "no_special_access": False},
        "ratings": {"impact": 4, "novelty": 5, "testability": 5, "breadth": 1},
    }
    card.update(over)
    return card


def test_harvest_kinds_and_seeds(vault: Path):
    problems, caps = cj.harvest(vault)
    assert {p.title for p in problems} == {P_SNOW, P_STAFF, cj.SEED_PREFIX
                                           + "Hokkaido thiếu người dọn tuyết vào mùa đông"}
    titles = {c.title for c in caps}
    assert C_DETECT in titles and C_AGENT in titles
    assert not any("Chi tiết" in t for t in titles)          # bản chi tiết radar bị bỏ
    snow = next(p for p in problems if p.title == P_SNOW)
    assert snow.items == ["Camera giao thông mất khả năng nhận diện xe khi tuyết rơi dày"]
    assert snow.date == "2026-12-15" and "2026-12-10_radar_snow_cam" in snow.sources


def test_candidates_skip_known_links_same_source_and_diversify(vault: Path):
    cands = cj.candidates(vault, n=10, use_embeddings=False, today=TODAY)
    pairs = {(c.problem.title, c.capability.title) for c in cands}
    assert (P_SNOW, C_DETECT) in pairs
    assert (P_SNOW, C_LINKED) not in pairs                    # vault đã nối
    assert (P_SNOW, C_SAMESRC) not in pairs                   # cùng nguồn thô = cùng tin
    probs = [c.problem.title for c in cands]
    assert len(probs) == len(set(probs))                      # mỗi vấn đề ≤1 ứng viên
    assert all(sum(c.capability.title == t for c in cands) <= 2 for t in {c.capability.title
                                                                         for c in cands})
    snow = next(c for c in cands if c.problem.title == P_SNOW)
    assert snow.bridge and snow.id == cj.pair_id(P_SNOW, C_DETECT)


def test_focus_filters_problems(vault: Path):
    cands = cj.candidates(vault, n=10, focus="Hokkaido", use_embeddings=False, today=TODAY)
    assert cands and all(c.problem.kind == "seed" for c in cands)
    both = cj.candidates(vault, n=10, focus="tuyết Hokkaido", use_embeddings=False, today=TODAY)
    assert {c.problem.kind for c in both} == {"seed"}           # AND: mọi từ đều phải có
    snow = cj.candidates(vault, n=10, focus="tuyết", use_embeddings=False, today=TODAY)
    assert {c.problem.title for c in snow} >= {P_SNOW}


def test_bridge_shows_longest_shared_phrase_not_cross_word_bigram():
    a = cj._tok("Rủi ro gián đoạn trung tâm dữ liệu tại Nga")
    b = cj._tok("Áp lực năng lượng trung tâm dữ liệu AI")
    grams = cj._shared_grams(a, b)
    assert ("trung", "tâm", "dữ", "liệu") in grams
    assert ("tâm", "dữ") not in grams and ("dữ", "liệu") not in grams
    assert cj._VN_SYLLABLE.fullmatch("quan") and cj._VN_SYLLABLE.fullmatch("chung")
    assert not cj._VN_SYLLABLE.fullmatch("linux") and not cj._VN_SYLLABLE.fullmatch("github")


def test_validate_and_score_card(vault: Path):
    cand = next(c for c in cj.candidates(vault, use_embeddings=False, today=TODAY)
                if c.problem.title == P_SNOW)
    good = _card(cand)
    assert cj.validate_card(good) == []
    s = cj.score_card(good, cand.problem, cand.capability, TODAY)
    assert s["feasibility"] == pytest.approx(0.6)             # 3/5 mục checklist
    assert s["novelty"] == pytest.approx(0.5)                 # mới 5 nhưng hẹp 1 → kéo xuống
    assert 0 <= s["triage"] <= 1
    bad = _card(cand, kill_criteria="", ratings={"impact": 7, "novelty": 3, "testability": 3,
                                                  "breadth": 3})
    errs = cj.validate_card(bad)
    assert any("kill_criteria" in e for e in errs) and any("impact" in e for e in errs)


def test_elo_and_swiss():
    a, b = cj.elo_update(1000, 1000, 1.0)
    assert a > 1000 > b and a + b == pytest.approx(2000)
    assert cj.elo_update(1000, 1000, 0.5) == (1000, 1000)
    pairs = cj.swiss_pairs(["x", "y", "z", "w"], {"x": 1100, "y": 1050, "z": 1000, "w": 950},
                           played={frozenset(("x", "y"))})
    assert ("x", "y") not in pairs and len(pairs) == 2


def test_save_cards_pages_board_elo_and_user_status(vault: Path):
    cands = cj.candidates(vault, n=10, use_embeddings=False, today=TODAY)
    snow = next(c for c in cands if c.problem.title == P_SNOW)
    staff = next(c for c in cands if c.problem.title == P_STAFF)
    out = cj.save_cards(vault, [_card(snow), _card(staff, title="Agent lập lịch bảo trì vùng xa"),
                                {"id": "x"}], today=TODAY)
    assert len(out["saved"]) == 2 and out["rejected"][0]["id"] == "x"
    page = vault / "_Wiki" / f"{cj.PAGE_PREFIX}Detector thích nghi tuyết cho camera giao thông.md"
    meta = load_note(page).meta
    assert meta["conjecture_status"] == "đề-xuất" and meta["elo"] == cj.ELO_START
    assert "type/conjecture" in meta["tags"] and "2026-12-10_radar_snow_cam" in meta["sources"]
    body = page.read_text(encoding="utf-8")
    assert f"[[{cj.BOARD_TITLE}]]" in body and f"[[{P_SNOW}]]" in body   # link sống
    assert out["next_pairs"]

    patch_frontmatter(page, {"conjecture_status": "đang-thử"})          # người dùng đổi
    res = cj.save_cards(vault, [_card(snow)], matches=[
        {"a": snow.id, "b": staff.id, "winner": "a"}], today=TODAY)
    meta = load_note(page).meta
    assert meta["conjecture_status"] == "đang-thử"                       # giữ quyết định người
    assert meta["elo"] > cj.ELO_START and meta["matches"] == 1
    assert res["ranking"][0]["id"] == snow.id
    board = (vault / "_Wiki" / f"{cj.BOARD_TITLE}.md").read_text(encoding="utf-8")
    assert "Detector thích nghi tuyết" in board and "đang-thử" in board
    again = cj.candidates(vault, n=10, use_embeddings=False, today=TODAY)
    assert snow.id not in {c.id for c in again}                          # cặp đã thành giả thuyết


def test_run_llm_position_bias_becomes_tie(vault: Path):
    cands = cj.candidates(vault, n=3, use_embeddings=False, today=TODAY)
    assert len(cands) == 3
    bad = cands[0].id

    def fake(prompt: str, **_) -> str:
        if prompt.startswith(cj.CARD_INSTRUCTIONS[:30]):
            data = json.loads(prompt.split("ỨNG VIÊN:\n", 1)[1])
            cand = next(c for c in cands if c.id == data["id"])
            card = _card(cand, title="Thẻ " + cand.id)
            if cand.id == bad:
                card["kill_criteria"] = ""                 # thẻ thiếu 'bỏ nếu' → bị loại
            return "```json\n" + json.dumps(card) + "\n```"
        return "A\nluôn chọn vị trí đầu"                 # judge thiên vị vị trí

    out = cj.run_llm(vault, cands, rounds=1, complete=fake)
    assert len(out["saved"]) == 2 and not out["llm_failed"]
    assert [r["id"] for r in out["rejected"]] == [bad]               # còn sau vòng đấu
    assert all(r["elo"] == round(cj.ELO_START) for r in out["ranking"])  # đảo thứ tự → hoà


def test_mcp_conjecture_tools(vault: Path, monkeypatch: pytest.MonkeyPatch):
    from secondbrain import embeddings
    from secondbrain.mcp_server import _TOOLS, MCPRequest, MCPServer

    def _offline(*_a, **_k):
        raise RuntimeError("offline")

    monkeypatch.setattr(embeddings, "embed_cached", _offline)
    assert {"conjecture_brief", "conjecture_save"} <= {t["name"] for t in _TOOLS}
    server = MCPServer(vault_path=vault)
    req = MCPRequest(method="tools/call", id=1,
                     params={"name": "conjecture_brief", "arguments": {"n": 3}})
    data = json.loads(server.handle_request(req).result["content"][0]["text"])
    assert data["candidates"] and "feasibility" in data["instructions"]
    first = data["candidates"][0]
    card = {**_card(cj.Candidate(first["id"], cj.Signal(first["problem"], "vấn-đề", ["x"]),
                                 cj.Signal(first["capability"], "nghiên-cứu", ["y"]),
                                 0.5, [], {}, 0.5))}
    saved = server._dispatch("conjecture_save", {"cards": [card]})
    assert saved["saved"] and saved["board"] == cj.BOARD_TITLE


def test_radar_commands_pick_sibling_radar_vault(tmp_path: Path, monkeypatch):
    # .env để SB_VAULT_PATH=vault → `sb radar …` phải tự sang radar-vault anh em, không chạy nhầm.
    from types import SimpleNamespace

    from secondbrain import cli

    personal, radar = tmp_path / "vault", tmp_path / "radar-vault"
    personal.mkdir()

    def use(p: Path) -> None:
        monkeypatch.setattr(cli, "get_settings", lambda: SimpleNamespace(vault_path=p))

    use(personal)
    assert cli._radar_vault() == personal                 # chưa có radar-vault → giữ nguyên
    radar.mkdir()
    assert cli._radar_vault() == radar                    # có anh em → dùng radar-vault
    use(radar)
    assert cli._radar_vault() == radar                    # đã trỏ đúng → giữ


def test_cli_save_writes_external_cards(vault: Path, tmp_path: Path, monkeypatch):
    # Thẻ viết ngoài (Claude/người) → `sb radar conjecture --save f.json` kiểm + ghi trang + bảng.
    from types import SimpleNamespace

    from secondbrain import cli

    monkeypatch.setattr(cli, "get_settings", lambda: SimpleNamespace(vault_path=vault))
    cands = cj.candidates(vault, n=10, use_embeddings=False, today=TODAY)
    snow = next(c for c in cands if c.problem.title == P_SNOW)
    f = tmp_path / "cards.json"
    f.write_text(json.dumps({"cards": [_card(snow), {"id": "bad"}], "matches": []},
                            ensure_ascii=False), encoding="utf-8")
    cli.radar_conjecture(n=8, focus="", rounds=2, apply=False, mode="pairs", plan=False,
                         weeks=4.0, mark="", status="", save=str(f))
    page = vault / "_Wiki" / f"{cj.PAGE_PREFIX}Detector thích nghi tuyết cho camera giao thông.md"
    assert page.exists() and "type/conjecture" in load_note(page).meta["tags"]
    assert (vault / "_Wiki" / f"{cj.BOARD_TITLE}.md").exists()


def test_label_lines_are_not_problems(tmp_path: Path):
    # Dòng nhãn ('ĐIỂM CHính:') hay mẩu quá ngắn lọt vào mục '## Vấn đề' không thành vấn đề.
    v = tmp_path / "radar-vault"
    _page(v, "Radar — Trang lỗi định dạng", _radar("vấn-đề"),
          "## Vấn đề\n- ĐIỂM CHính:\n- Quá ngắn\n"
          "- Robot gắp vật trong kệ chật thất bại gần như hoàn toàn · 🗓 2026-12-18")
    problems, _ = cj.harvest(v)
    page = next(p for p in problems if p.title == "Radar — Trang lỗi định dạng")
    assert page.items == ["Robot gắp vật trong kệ chật thất bại gần như hoàn toàn"]


def test_transfer_cache_is_gitignored():
    # Cache embedding của chế độ dịch kết quả (vài MB) không được lọt vào commit.
    gi = (Path(__file__).resolve().parents[1] / ".gitignore").read_text(encoding="utf-8")
    assert "**/.transfer.embcache.*" in gi
