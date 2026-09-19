"""LLM-Wiki core (Phase 21) — ingest / query / lint trên markdown thuần, 0 Neo4j.

Triết lý (Karpathy "LLM Wiki"): biên dịch kiến thức MỘT LẦN vào wiki markdown liên kết
chéo trong `vault/_Wiki/`, giữ nó luôn cập nhật — thay vì RAG tra-cứu-lại mỗi query.

Hai file điều hướng:
  - index.md : catalog content-oriented, đọc đầu tiên khi query.
  - log.md   : append-only chronological, prefix `## [YYYY-MM-DD] op | title`.

Search local: hybrid BM25 (keyword) + cosine (embedding) trên trang wiki — đủ ở quy mô vừa.

Package `wiki/`: mỗi module 1 trách nhiệm (xem docstring từng file). Mọi tên cũ của
`wiki.py` vẫn re-export ở đây → `from secondbrain import wiki; wiki.X` không đổi.
Hàm SEAM (search, load_persona, _page_vectors, _judge_answerable, _frontier_vectors) được
gọi nội bộ qua package (`_w.X`) → monkeypatch `wiki.X` vẫn tác dụng như khi còn 1 file.
"""

from __future__ import annotations

from ..vault_io import Note, iter_notes, load_note, save_note
from .answering import (
    _DEEPER_MARKERS,
    _cite_pages,
    _recent_activity_block,
    _wants_deeper,
    answer,
    refine_from_counterexample,
)
from .base import (
    _NAV_TYPES,
    _SRC_LIMIT,
    DEEPLINK_RE,
    WIKI_SUBDIR,
    _clip,
    _is_active,
    add_fact_pins,
    all_notes_outside_wiki,
    deeplink,
    deeplink_target,
    embcache_path,
    fact_pins_path,
    get_fact_pins,
    index_path,
    iter_wiki_pages,
    load_fact_pins,
    log_event,
    log_path,
    log_query_stream,
    meta_dir,
    query_stream_path,
    recent_log,
    sibling_vaults,
    wiki_dir,
)
from .consolidation import (
    _consolidate_once,
    _consolidate_prompt,
    _consolidate_verified,
    _extract_quantitative_blocks,
    bloated_pages,
    consolidate,
    consolidate_page,
    enrich_from_raw,
    enrich_thin_pages,
    refresh_from_raw,
    thin_pages,
)
from .ingestion import (
    _PAGE_RE,
    _compile_prompt,
    _diagnose_lost,
    _facts_as_src_note,
    _judge_answerable,
    _parse_pages,
    _probe_question,
    _synthesize,
    _synthesize_from_facts,
    _synthesize_verified,
    _write_pages_evolving,
    ingest,
    ingest_folder,
    recompile,
    recompile_all,
    sync_vault,
)
from .ledger import (
    _bundle_raw_notes,
    _ingest_ledger,
    _ledger_key,
    _load_ledger,
    _resolve_in_vault,
    _resolve_source_cite,
    _save_ledger,
    _src_hash,
    is_source_ingested,
    load_raw_sources,
    mark_source_ingested,
    mark_sources_from_cites,
)
from .maintenance import (
    AutolinkReport,
    DreamReport,
    LintReport,
    WikiMetrics,
    _autolink_body,
    _autolink_segment,
    _casefold_collisions,
    _semantic_confirm,
    archive_page,
    autolink,
    dream,
    epistemic_status,
    forgotten_sources,
    generate_insight,
    lint,
    lint_gate,
    measure,
    measure_report,
    unlink_broken_links,
    weak_ties,
)
from .memory import (
    _append_related_link,
    _novel_blocks,
    _redirect_deeplinks,
    _redirect_links,
    evolve_neighbors,
    merge_page,
    merge_pages,
    rename_page,
    resolve_action,
    save_page,
    supersede_claim,
)
from .multihop import (
    _DIVERSITY_W,
    _OPEN_ENDED,
    _UCB_C,
    _bandit_pick,
    _frontier_vectors,
    _is_open_ended,
    _traverse,
    answer_multihop,
    wiki_read,
)
from .pages import (
    _HDR2,
    _ILLEGAL_FS,
    _SANITIZE_LINK_RE,
    _WIN_RESERVED,
    LinkSanitizeCtx,
    _alias_map,
    _name_variants,
    _normalize_wikilinks,
    _page_aliases,
    _strip_leading_frontmatter,
    build_link_sanitize_ctx,
    canonical_title,
    check_links,
    clean_wiki_artifacts,
    page_digest,
    pages_referencing,
    pages_with_facts_dump,
    rebuild_index,
    resolve_link_target,
    safe_title,
    sanitize_latex_math,
    sanitize_wikilinks,
    strip_ingest_artifacts,
    write_page,
)
from .persona import (
    _PERSONA_PROMPT,
    build_persona,
    load_persona,
)
from .privacy import (
    _CARD_CANDIDATE,
    _CARD_NETWORKS,
    _SECRET_PATTERNS,
    _has_card_number,
    _has_secret_content,
    _luhn_ok,
    is_sensitive_note,
)
from .retrieval import (
    SearchHit,
    _assoc_graph,
    _emb_text,
    _enrich_page_bodies,
    _link_graph,
    _page_vectors,
    _ppr,
    find_duplicates,
    query_context,
    search,
    search_raw,
)
from .templates import (
    _DIALOGUE_SUMMARY_PROMPT,
    _HEADER_TRANSLATIONS,
    _INSTRUCTION_TRANSLATIONS,
    _LANG_DISPLAY,
    _MODE_HINTS,
    _REPORT_NOISE,
    _REPORT_TEMPLATES,
    _TEMPLATE_CHAT,
    _TEMPLATE_COMPARE,
    _TEMPLATE_DAILY,
    _TEMPLATE_DECISION,
    _TEMPLATE_DEEPDIVE,
    _TEMPLATE_NEWS,
    _TEMPLATE_PLAN,
    _TEMPLATE_QA,
    _TEMPLATE_RESEARCH,
    _TEMPLATE_STUDY,
    _apply_lang,
    deprioritize_noise,
    detect_mode,
    report_template,
    summarize_dialogue,
)
from .text import (
    _MATH_RE,
    _NUM_RE,
    _RECENCY_HALFLIFE_DAYS,
    _STOP,
    _WORD_RE,
    _acronym,
    _bm25_prep,
    _bm25_scores,
    _content_words,
    _first_prose,
    _has_cjk,
    _norm_name,
    _norm_text,
    _page_age_days,
    _recency_score,
    _sorted_norm,
    _tok,
    coverage_label,
)
