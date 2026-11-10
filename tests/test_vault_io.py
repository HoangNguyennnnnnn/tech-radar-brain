"""Test cho vault_io: parse frontmatter, wikilinks, validate schema."""

from __future__ import annotations

from pathlib import Path

from secondbrain import vault_io

VALID = """\
---
created: 2026-05-28
tags: [domain/ai, type/learning]
status: evergreen
confidence: high
related: ["[[Khac]]"]
last_reviewed: 2026-05-28
---
Nội dung có liên kết [[Note_A]] và [[Note_B|alias]] và tag #domain/ai.
"""

INVALID = """\
---
status: bogus
confidence: super
---
Thiếu created và tags.
"""


def _write(dirpath: Path, name: str, text: str) -> Path:
    p = dirpath / name
    p.write_text(text, encoding="utf-8")
    return p


def test_load_note_parses_meta_and_body(tmp_path: Path):
    p = _write(tmp_path, "ok.md", VALID)
    note = vault_io.load_note(p)
    assert note.meta["status"] == "evergreen"
    assert note.tags == ["domain/ai", "type/learning"]
    assert "liên kết" in note.body


def test_wikilinks_extracted_without_alias_or_anchor(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path, "ok.md", VALID))
    assert note.wikilinks == ["Note_A", "Note_B"]


def test_validate_passes_for_valid_note(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path, "ok.md", VALID))
    assert vault_io.validate_frontmatter(note) == []


def test_validate_flags_missing_and_bad_fields(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path, "bad.md", INVALID))
    issues = vault_io.validate_frontmatter(note)
    joined = " | ".join(issues)
    assert "created" in joined
    assert "tags" in joined
    assert "status" in joined
    assert "confidence" in joined


def test_iter_notes_skips_template_dirs(tmp_path: Path):
    (tmp_path / "_Atomic").mkdir()
    (tmp_path / "_Templates").mkdir()
    _write(tmp_path / "_Atomic", "real.md", VALID)
    _write(tmp_path / "_Templates", "tpl.md", VALID)
    names = [n.path.name for n in vault_io.iter_notes(tmp_path)]
    assert names == ["real.md"]


def test_save_note_keeps_field_order_with_type_first(tmp_path):
    # YAML dump mặc định SORT key → `type:` rời dòng đầu (trái _SCHEMA) + xáo field mỗi lần ghi.
    from secondbrain.vault_io import Note, load_note, save_note

    p = tmp_path / "n.md"
    save_note(Note(path=p, meta={"tags": ["a"], "type": "concept", "updated": "2026-01-01",
                                 "aliases": ["X"]}, body="thân\n"))
    head = p.read_text(encoding="utf-8").split("---")[1].strip().splitlines()
    assert [ln.split(":")[0] for ln in head if not ln.startswith("-")] == [
        "type", "tags", "updated", "aliases"]
    assert load_note(p).meta["aliases"] == ["X"]


def test_fast_yaml_loader_parses_same_as_default(tmp_path: Path):
    # `load_note` dùng CSafeLoader (libyaml) cho nhanh — phải cho ra ĐÚNG kết quả của loader
    # thuần Python mà `python-frontmatter` dùng mặc định, kể cả ngày/list/unicode/chuỗi nhiều dòng.
    import frontmatter

    tricky = (
        "---\n"
        "type: concept\n"
        "updated: 2026-09-23\n"
        "tags: [type/concept, chủ-đề/AI]\n"
        'aliases: ["Mô hình ngôn ngữ", "大規模言語モデル"]\n'
        "source_count: 3\n"
        "verified: true\n"
        "summary: >-\n"
        "  Câu tóm tắt trải\n"
        "  nhiều dòng.\n"
        "---\n"
        "Thân trang có [[Liên kết]].\n"
    )
    p = _write(tmp_path, "tricky.md", tricky)
    fast = vault_io.load_note(p)
    plain = frontmatter.load(str(p))
    assert fast.meta == dict(plain.metadata)
    assert fast.body == plain.content


def test_load_note_without_frontmatter_keeps_body_despite_hr_lines(tmp_path: Path):
    # Trang agent ghi thẳng file (không frontmatter) nhưng có dòng kẻ `---`: trước đây đoạn giữa
    # hai dòng kẻ bị parse như YAML → ScannerError làm gate chặn, hoặc mất chữ đầu thân.
    body = (
        "# ERCF v2\n\n> **Một ảnh → backbone**\n\n---\n\n# 1. SOTA\n\n"
        "| a | b |\n|---|---|\n| [x](https://e.x) | y: z |\n\n---\n\nKết.\n"
    )
    p = _write(tmp_path, "nofm.md", body)
    n = vault_io.load_note(p)
    assert n.meta == {}
    assert n.body == body.strip()


def test_load_note_frontmatter_after_bom(tmp_path: Path):
    # PowerShell (Out-File) ghi UTF-8 CÓ BOM — frontmatter vẫn phải được nhận.
    p = tmp_path / "bom.md"
    p.write_text("\ufeff---\ntype: concept\n---\nThân.\n", encoding="utf-8")
    n = vault_io.load_note(p)
    assert n.meta == {"type": "concept"}
    assert n.body == "Thân."


def test_load_note_cache_returns_independent_meta_and_sees_changes(tmp_path: Path):
    # Cache theo (mtime, size): note CŨ (mtime lùi 1 giờ) được cache; sửa meta trên kết quả không
    # được rò vào lần đọc sau; file đổi (mtime/size khác) phải parse lại.
    import os
    import time

    p = _write(tmp_path, "c.md", "---\naliases: [A]\n---\nthân cũ\n")
    old = time.time() - 3600
    os.utime(p, (old, old))
    first = vault_io.load_note(p)
    first.meta["aliases"].append("RÒ")
    first.meta["x"] = 1
    again = vault_io.load_note(p)
    assert again.meta == {"aliases": ["A"]} and again.body == "thân cũ"
    p.write_text("---\naliases: [B]\n---\nthân mới dài hơn\n", encoding="utf-8")
    os.utime(p, (old + 5, old + 5))
    assert vault_io.load_note(p).meta == {"aliases": ["B"]}


def test_load_note_does_not_trust_cache_for_just_written_file(tmp_path: Path):
    # Racy: ghi 2 lần liên tiếp CÙNG kích thước trong cùng nhịp mtime — không được trả bản cũ.
    p = _write(tmp_path, "r.md", "---\nv: 1\n---\nAAAA\n")
    assert vault_io.load_note(p).body == "AAAA"
    p.write_text("---\nv: 2\n---\nBBBB\n", encoding="utf-8")
    assert vault_io.load_note(p).body == "BBBB"
