"""Lớp quan hệ có kiểu (relations.py): trích theo luật, kiểm số với note thô, ghép theo loại lỗi."""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from types import SimpleNamespace

import yaml
from secondbrain import conjecture as cj
from secondbrain import relations as R

TODAY = dt.date(2026, 12, 18)
P_SNOW = "Radar — Detector mù khi tuyết dày"
C_SFDA = "Radar — Thích nghi detector không cần dữ liệu gốc"
C_PRICE = "Radar — Giá camera giao thông giảm"
C_LOOP = "Radar — Vòng lặp tự cải thiện kỹ năng robot"


def _page(vault: Path, title: str, kind: str, body: str) -> None:
    d = vault / "_Wiki"
    d.mkdir(parents=True, exist_ok=True)
    meta = {"type": "note", "tags": ["type/radar", f"radar-kind/{kind}"], "source_count": 2,
            "updated": "2026-12-15"}
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    (d / f"{title}.md").write_text(f"---\n{fm}---\n\n# {title}\n\n{body}\n", encoding="utf-8")


def _vault(tmp_path: Path) -> Path:
    v = tmp_path / "radar-vault"
    _page(v, P_SNOW, "vấn-đề",
          "## Vấn đề\n- Camera giao thông mất khả năng nhận diện người khi tuyết rơi dày, "
          "tỷ lệ lỗi tăng mạnh · 🗓 2026-12-10\n"
          "- Quốc hội tranh cãi về quy định camera giao thông · 🗓 2026-12-11\n\n"
          "## Nguồn (1)\n- [[2026-12-10_radar_snow|Snow]]")
    _page(v, C_SFDA, "nghiên-cứu",
          "## Điểm chính\n- REUNION giảm 30% lỗi nhận diện người đi bộ trong thời tiết xấu "
          "trên RSOD mà không cần dữ liệu gốc.\n\n## Nguồn (1)\n- [[2026-12-11_radar_reunion|R]]")
    _page(v, C_PRICE, "thông-tin",
          "## Điểm chính\n- Chip mới giúp giảm 20% giá camera giao thông nhận diện người.\n\n"
          "## Nguồn (1)\n- [[2026-12-12_radar_price|P]]")
    _page(v, C_LOOP, "nghiên-cứu",
          "## Điểm chính\n- RePract tạo vòng lặp tự cải thiện kỹ năng lắp ráp, tăng tỷ lệ thành "
          "công từ 52.3% lên 71.7%.\n\n## Nguồn (1)\n- [[2026-12-13_radar_loop|L]]")
    inbox = v / "00_Inbox"
    inbox.mkdir(parents=True)
    (inbox / "2026-12-11_radar_reunion.md").write_text(
        "REUNION cuts pedestrian detection errors by 30% under adverse weather.", encoding="utf-8")
    (inbox / "2026-12-13_radar_loop.md").write_text(
        "RePract raises success from 52.3% to 70.0%.", encoding="utf-8")   # 71.7 không có
    return v


def test_lexicon_avoids_known_ambiguities():
    # 'vòng lặp tự cải thiện' ≠ lỗi lặp vô hạn; 'chi phí pháp lý' ≠ chi phí tính toán
    assert "vòng-lặp" not in R.failures("RePract tạo vòng lặp tự cải thiện kỹ năng")
    assert "vòng-lặp" in R.failures("Mô hình lập luận lặp vô tận khi bị nén 3-bit")
    assert "tốn-tài-nguyên" not in R.failures("Gánh nặng chi phí pháp lý khổng lồ cho nền tảng")
    assert "tốn-tài-nguyên" in R.failures("Chi phí ghi cache chiếm 54-68% ngân sách input")
    # 'MAP' (cực đại hậu nghiệm) không phải mAP; 'một lần' không phải 'nhanh gấp N lần'
    def objs(sentence: str) -> set[str]:
        return {f.obj for f in R.result_facts("T", sentence)}

    assert "chính-xác" not in objs("chọn token ảnh bằng MAP giúp ổn định")
    assert "tốc-độ" not in objs("Tinh chỉnh 1 lần giúp robot chuyển giao")
    assert "tốc-độ" in objs("SurgJev giúp trả lời nhanh gấp 1.8 lần")


def test_improvement_needs_the_good_direction():
    up = R.result_facts("T", "Phương pháp X tăng độ chính xác từ 40% lên 55% trên GSM8K")
    imp = [f for f in up if f.relation == "cải-thiện"]
    assert imp and imp[0].obj == "chính-xác" and imp[0].direction == "tăng"
    assert any(f.relation == "trên" and f.obj == "GSM8K" for f in up)
    # tác dụng phụ không phải kết quả
    assert not [f for f in R.result_facts("T", "Cách này làm giảm độ chính xác 5 điểm")
                if f.relation == "cải-thiện" and f.obj == "chính-xác"]
    assert not [f for f in R.result_facts("T", "Bước kiểm tra tăng chi phí 12%")
                if f.relation == "cải-thiện"]
    # 'trên GitHub' không phải benchmark; 'on' trong một từ không được khớp
    assert R._benchmark("OpenAI cập nhật siêu dữ liệu trên GitHub") == ""
    assert R._benchmark("MXC (Microsoft eXecution Container) cô lập mã") == ""


def test_problem_facts_skip_policy_sentences():
    assert R.problem_facts("T", "Quốc hội tranh cãi về quy định camera giao thông") == []
    facts = R.problem_facts("T", "Agent bịa lời gọi công cụ, 95% hội thoại thất bại")
    assert {f.obj for f in facts if f.relation == "gặp"} == {"ảo-giác"}
    assert any(f.relation == "đo-bằng" and f.obj == "lỗi" and f.direction == "giảm" for f in facts)


def test_numbers_are_checked_against_raw_notes(tmp_path: Path):
    v = _vault(tmp_path)
    facts = R.extract(v)
    sfda = [f for f in facts if f.subject == C_SFDA and f.relation == "cải-thiện"]
    loop = [f for f in facts if f.subject == C_LOOP and f.relation == "cải-thiện"]
    assert sfda and all(f.verified is True for f in sfda)      # 30 có trong note thô
    assert loop and all(f.verified is False for f in loop)     # 71.7 không có: tóm tắt lệch số
    st = R.stats(facts)
    assert st["numbers_checked"] >= 2 and st["numbers_verified"] < st["numbers_checked"]
    assert all(f.sentence for f in facts)                      # mỗi quan hệ mang câu nguồn


def test_number_matching_rules(tmp_path: Path):
    raw = tmp_path / "00_Inbox" / "raw-x.md"
    raw.parent.mkdir(parents=True)
    raw.write_text("Prefill 4.5x, ảnh 3.30× nhanh hơn, chính xác 98.11%.", encoding="utf-8")
    ix = R.RawIndex(tmp_path)

    def ok(*nums: str) -> bool | None:
        fact = R.Fact("t", "cải-thiện", "tốc-độ", "câu", numbers=list(nums))
        return R.verify(fact, {"raw-x"}, ix)

    assert ok("4,5") is True and ok("3,30") is True     # số dính chữ/ký hiệu trong note thô
    assert ok("98") is True                             # làm tròn số ≥ 10
    assert ok("3") is False                             # số nhỏ không được khớp kiểu làm tròn
    assert R.numbers("Khung (Bài 36) giảm 38% số quyết định") == ["38"]   # số thứ tự bị bỏ


def test_typed_candidates_require_shared_failure(tmp_path: Path):
    v = _vault(tmp_path)
    cands = cj.generate(v, mode="typed", n=5, use_embeddings=False, today=TODAY)
    caps = {c.capability.title for c in cands}
    assert C_SFDA in caps                       # cùng 'đổi môi trường' + cùng chỉ số lỗi
    assert C_PRICE not in caps                  # trùng chữ 'camera giao thông', khác cái hỏng
    assert C_LOOP not in caps                   # 'vòng lặp' tốt, không phải lỗi lặp
    c = next(c for c in cands if c.capability.title == C_SFDA)
    assert c.mode == "typed" and "Quốc hội" not in c.target_pain
    assert any("đổi môi trường" in b for b in c.bridge)
    brief = c.to_brief()
    assert brief["source_result"] and brief["shared_failure_and_metric"] == c.bridge
    assert cj.card_prompt(c).startswith(cj.TRANSFER_INSTRUCTIONS[:40])   # thẻ dạng A → B


def test_cli_relations_writes_json(tmp_path: Path, monkeypatch):
    from secondbrain import cli

    v = _vault(tmp_path)
    monkeypatch.setattr(cli, "get_settings", lambda: SimpleNamespace(vault_path=v))
    out = tmp_path / "rel.json"
    cli.radar_relations(sample=2, out=str(out), seed=1)
    import json

    rows = json.loads(out.read_text(encoding="utf-8"))
    assert rows and {"subject", "relation", "obj", "sentence", "verified"} <= set(rows[0])


def test_cli_relations_sample_keeps_relation_labels(tmp_path: Path, monkeypatch):
    import pytest
    from secondbrain import cli

    console_mod = pytest.importorskip("rich.console")
    if not hasattr(console_mod.Console, "export_text"):
        pytest.skip("cần thư viện rich thật (môi trường này dùng bản giả)")
    v = _vault(tmp_path)
    monkeypatch.setattr(cli, "get_settings", lambda: SimpleNamespace(vault_path=v))
    rec = console_mod.Console(record=True, width=300)
    monkeypatch.setattr(cli, "console", rec)
    cli.radar_relations(sample=50, out=None, seed=1)
    assert "[cải-thiện → " in rec.export_text()   # Rich không được nuốt nhãn như thẻ style
