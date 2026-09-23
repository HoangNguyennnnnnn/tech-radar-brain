"""Test tiếng NHẬT — mọi ca đặc biệt: CJK không dấu-cách, Latin lẫn kana, full-width,
katakana alias, mask, longest-match, tokenizer BM25, chuẩn hoá tên. (đa ngữ VN/JP/EN)."""

from __future__ import annotations

from pathlib import Path

from secondbrain import wiki, wikilink


def _page(vault: Path, name: str, body: str = "x", **meta) -> None:
    wd = vault / "_Wiki"
    wd.mkdir(parents=True, exist_ok=True)
    fm = {"type": "concept", "updated": "2026-07-01", **meta}
    front = "\n".join(f"{k}: {v}" for k, v in fm.items())
    (wd / f"{name}.md").write_text(f"---\n{front}\n---\n# {name}\n\n{body}\n", encoding="utf-8")


# ── Wikilink: CJK không có dấu cách ───────────────────────────────────────────

def test_jp_cjk_alias_links_without_spaces(tmp_path: Path):
    """Trang CJK nối được dù text CJK dính liền (không dấu cách)."""
    _page(tmp_path, "大規模言語モデル", summary="LLM")
    idx = wikilink.build_alias_index(tmp_path)
    out = wikilink.link_pass("これは大規模言語モデルについての話です。", idx).new_text
    assert "[[大規模言語モデル]]" in out


def test_jp_cjk_longest_match_wins(tmp_path: Path):
    """Overlap CJK → giữ match DÀI nhất (言語モデル chứ không phải モデル)."""
    _page(tmp_path, "モデル", summary="model")
    _page(tmp_path, "言語モデル", summary="language model")
    idx = wikilink.build_alias_index(tmp_path)
    out = wikilink.link_pass("それは言語モデルです。", idx).new_text
    assert "[[言語モデル]]" in out
    assert "[[モデル]]" not in out                       # con ngắn KHÔNG nối chồng


# ── Wikilink: Latin lẫn trong kana/kanji (BUG chính) ──────────────────────────

def test_jp_latin_alias_adjacent_to_kana_links(tmp_path: Path):
    """Latin 'GPT' đứng SÁT kana (GPTは) VẪN nối — kana đóng vai ranh giới từ."""
    _page(tmp_path, "GPT", summary="model")
    out = wikilink.link_pass("GPTは強力です。", wikilink.build_alias_index(tmp_path)).new_text
    assert "[[GPT]]" in out


def test_jp_latin_between_kana_links(tmp_path: Path):
    _page(tmp_path, "Transformer", summary="arch")
    out = wikilink.link_pass(
        "そのTransformerは有名。", wikilink.build_alias_index(tmp_path)
    ).new_text
    assert "[[Transformer]]" in out


def test_jp_latin_inside_latin_word_not_linked(tmp_path: Path):
    """Kiểm soát: 'GPT' TRONG 'GPTX' (Latin liền) KHÔNG nối — biên Latin vẫn nghiêm."""
    _page(tmp_path, "GPT", summary="model")
    out = wikilink.link_pass("GPTX is other.", wikilink.build_alias_index(tmp_path)).new_text
    assert "[[GPT]]" not in out


# ── Wikilink: full-width + katakana alias ─────────────────────────────────────

def test_jp_fullwidth_latin_matches_halfwidth(tmp_path: Path):
    """Full-width ＧＰＴ khớp alias 'GPT' (gập full→half, giữ offset 1:1)."""
    _page(tmp_path, "GPT", summary="model")
    out = wikilink.link_pass("ＧＰＴは便利。", wikilink.build_alias_index(tmp_path)).new_text
    assert "[[" in out                                    # có nối (qua full-width fold)


def test_jp_katakana_alias_resolves(tmp_path: Path):
    """Alias katakana nối về trang tên Latin."""
    _page(tmp_path, "Transformer", summary="arch", aliases="[トランスフォーマー]")
    out = wikilink.link_pass(
        "トランスフォーマーは強い。", wikilink.build_alias_index(tmp_path)
    ).new_text
    assert "[[トランスフォーマー|Transformer]]" in out or "[[Transformer" in out


# ── Wikilink: mask + min-length CJK ───────────────────────────────────────────

def test_jp_no_link_inside_code_fence(tmp_path: Path):
    _page(tmp_path, "大規模言語モデル", summary="LLM")
    idx = wikilink.build_alias_index(tmp_path)
    out = wikilink.link_pass("```\n大規模言語モデルのコード\n```", idx).new_text
    assert "[[" not in out


def test_jp_single_kanji_too_short_skipped(tmp_path: Path):
    """Alias CJK 1 ký tự (本) quá ngắn → không vào index; 2 ký tự (日本) thì có."""
    _page(tmp_path, "本", summary="book")
    _page(tmp_path, "日本", summary="Japan")
    idx = wikilink.build_alias_index(tmp_path)
    assert wikilink._norm("日本") in idx.alias_pages
    assert wikilink._norm("本") not in idx.alias_pages


# ── _has_cjk: phủ hết block Nhật ──────────────────────────────────────────────

def test_has_cjk_covers_japanese_scripts():
    assert wikilink._has_cjk("ひ")            # hiragana
    assert wikilink._has_cjk("カ")            # katakana
    assert wikilink._has_cjk("語")            # kanji
    assert wikilink._has_cjk("ﾓ")            # half-width katakana
    assert not wikilink._has_cjk("GPT")       # Latin
    assert not wikilink._has_cjk("ＧＰＴ")     # full-width Latin KHÔNG phải CJK


# ── wiki: chuẩn hoá tên + tokenizer BM25 cho tiếng Nhật ───────────────────────

def test_norm_name_preserves_kanji(tmp_path: Path):
    n = wiki._norm_name("大規模言語モデル")
    assert "言語" in n and n                              # giữ kanji, không rỗng


def test_tok_cjk_emits_bigrams_for_bm25(tmp_path: Path):
    """Tiếng Nhật không dấu cách → tokenizer phải sinh bigram ký tự để BM25 khớp sub-term."""
    toks = wiki._tok("言語モデル")
    assert "モデ" in toks and "デル" in toks               # bigram
    assert all(len(t) >= 1 for t in toks)

    # Tối ưu tốc độ: CHỈ soi CJK 1 lần/chuỗi rồi mới soi từng từ. Câu TRỘN phải giữ nguyên hành vi
    # — từ CJK vẫn có bigram, từ Latin thì không (nếu không sẽ nở token rác cho mọi vault Việt/Anh).
    mixed = wiki._tok("evaluate 言語モデル benchmark")
    assert "モデ" in mixed and "言語モデル" in mixed
    assert not any(t in mixed for t in ("ev", "va", "be", "en"))
    assert "モデ" not in wiki._tok("evaluate benchmark only latin")


def test_search_finds_japanese_page(tmp_path: Path):
    """End-to-end: query katakana khớp trang qua BM25 bigram (không cần embedding chuẩn)."""
    _page(tmp_path, "Transformer", body="トランスフォーマー 深層学習", summary="arch")
    _page(tmp_path, "Cooking", body="料理 レシピ 関係", summary="food")
    hits = wiki.search(tmp_path, "トランスフォーマー", k=2, use_vector=False)
    assert hits and hits[0].title == "Transformer"       # trang đúng lên đầu (BM25 bigram)
