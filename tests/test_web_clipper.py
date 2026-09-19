"""Obsidian Web Clipper: template `docs/web-clipper/second-brain.json` + clip mặc định
(`Clippings/`) đều hợp lệ và được pipeline thấy (validate · panel Nạp wiki · sync) — không cần
chuyển/sửa tay."""

from __future__ import annotations

import json
import re
from pathlib import Path

from secondbrain import vault_io, web_bridge
from secondbrain.vault_io import REQUIRED_FIELDS, VALID_CONFIDENCE, VALID_STATUS

TEMPLATE = Path(__file__).parents[1] / "docs" / "web-clipper" / "second-brain.json"
SAMPLE = {"date": "2026-09-19", "published": "2026-09-01", "title": "Bài viết mẫu",
          "url": "https://example.com/bai-viet", "author": "Tác giả", "description": "Mô tả",
          "content": "Nội dung bài.", "site": "Example"}


def _render(tpl: str) -> str:
    """Thay biến `{{name}}` / `{{name|filter…}}` bằng giá trị mẫu (đủ để kiểm schema)."""
    return re.sub(r"\{\{(\w+)[^}]*\}\}", lambda m: SAMPLE[m.group(1)], tpl)


def _clip(vault: Path, folder: str, name: str, props: dict, body: str) -> Path:
    """Ghi note y như Obsidian ghi từ Web Clipper (multitext → YAML list)."""
    fm = []
    for k, v in props.items():
        if isinstance(v, list):
            fm.append(f"{k}:\n" + "\n".join(f"  - {x}" for x in v))
        else:
            fm.append(f'{k}: "{v}"' if ":" in v else f"{k}: {v}")
    p = vault / folder / f"{name}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("---\n" + "\n".join(fm) + f"\n---\n{body}\n", encoding="utf-8")
    return p


def test_template_matches_clipper_schema_and_vault_schema():
    t = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    assert {"schemaVersion", "name", "behavior", "noteNameFormat", "path", "noteContentFormat",
            "properties", "triggers"} <= set(t)
    assert t["behavior"] == "create" and t["path"] == "00_Inbox"
    props = {p["name"]: p for p in t["properties"]}
    assert set(REQUIRED_FIELDS) | {"source", "type"} <= set(props)
    assert props["status"]["value"] in VALID_STATUS
    assert props["confidence"]["value"] in VALID_CONFIDENCE
    assert "clippings" in props["tags"]["value"] and props["tags"]["type"] == "multitext"
    # tên file có NGÀY đứng đầu → không trùng tên trang wiki (quy ước slug raw ≠ tên trang)
    assert _render(t["noteNameFormat"]).startswith("2026-09-19_")


def test_clip_from_template_is_valid_and_listed_for_ingest(tmp_path: Path):
    t = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    props = {p["name"]: ([x.strip() for x in _render(p["value"]).split(",")]
                         if p["type"] == "multitext" else _render(p["value"]))
             for p in t["properties"]}
    f = _clip(tmp_path, t["path"], _render(t["noteNameFormat"]), props,
              _render(t["noteContentFormat"]))
    note = vault_io.load_note(f)
    assert vault_io.validate_frontmatter(note) == []
    assert note.meta["source"] == SAMPLE["url"] and note.body.startswith("# Bài viết mẫu")
    items = web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})["items"]
    assert [i["name"] for i in items] == [f.name]


def test_default_clipper_template_in_clippings_folder_works(tmp_path: Path, monkeypatch):
    # Người dùng CHƯA import template: Web Clipper ghi 'Clippings/<title>.md',
    # không có status/confidence.
    f = _clip(tmp_path, "Clippings", "Bài viết mẫu",
              {"title": "Bài viết mẫu", "source": SAMPLE["url"], "created": "2026-09-19",
               "tags": ["clippings"]}, "Nội dung.")
    assert vault_io.validate_frontmatter(vault_io.load_note(f)) == []
    bad = _clip(tmp_path, "Clippings", "Thiếu nguồn", {"created": "2026-09-19",
                                                       "tags": ["clippings"]}, "x")
    issues = vault_io.validate_frontmatter(vault_io.load_note(bad))
    assert issues == ["thiếu field bắt buộc: source"]
    assert web_bridge.handle({"cmd": "inbox_list", "vault": str(tmp_path)})["total"] == 2

    from secondbrain.wiki import ingestion

    seen: list[str] = []
    monkeypatch.setattr(ingestion, "recompile_all", lambda *a, **k: {"ok": 0, "total": 0})
    monkeypatch.setattr(ingestion, "ingest", lambda v, rel, **k: seen.append(rel) or {})
    ingestion.sync_vault(tmp_path, verify=False)
    assert seen == ["Clippings/Bài viết mẫu.md", "Clippings/Thiếu nguồn.md"]
