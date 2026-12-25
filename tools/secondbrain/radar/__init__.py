"""Tech-Radar — tự hút tin công nghệ/AI (RSS) → 00_Inbox → gom note 2 lớp theo chủ đề.

Vòng lặp đêm (GitHub Action):
  1. `radar.crawl()`  — fetch các feed RSS/Atom MIỄN PHÍ → lưu tin MỚI vào 00_Inbox (0 LLM).
     Chống lặp bằng ledger link đã thấy (`_Wiki/_meta/.radar_seen.json`) → mỗi tin chỉ nạp 1 lần.
  2. `radar.synthesize_notes()` — Gemini GOM tin thành chủ đề 2 lớp: note TÓM TẮT (Điểm chính)
     ↔ note CHI TIẾT (kho tích luỹ). CHỈ thông tin, không ý tưởng KD.

Hợp pháp + $0: chỉ dùng RSS/Atom (kênh feed công khai), KHÔNG scrape HTML thẳng.

Package `radar/`: score (chấm điểm từng tin) → sources (nguồn có tín hiệu + tự chỉnh) → feeds →
notes → trends → links → topics → queue → pipeline → today (xem docstring từng file). Mọi tên cũ
của `radar.py` vẫn re-export ở đây → `radar.X` không đổi.
"""

from __future__ import annotations

from .feeds import (
    _MIN_DT,
    _TOPIC_RE,
    _TOPIC_TERMS,
    DEFAULT_FEEDS,
    RadarReport,
    _capture_dt,
    _feed_cap,
    _fetch_feeds,
    _inbox_sources,
    _is_relevant,
    _load_seen,
    _parse_hf_daily,
    _parse_pub,
    _raw_record,
    _recent_radar_records,
    _save_seen,
    _seen_path,
    base_caps,
    crawl,
    enrich_inbox,
    feed_table,
    load_feeds,
    logger,
)
from .links import (
    _REF_ARXIV_RE,
    _REF_NUM_RE,
    _brandish,
    _relink_inline_sources,
    _title_aliases,
    backfill_aliases,
    relink_pages,
)
from .notes import (
    _CLUSTER_LABELS,
    _DETAIL_MAX_CHARS,
    _DETAIL_MERGE_PROMPT,
    _DETAIL_SUFFIX,
    _EMPTY,
    _KIND_BADGE,
    _KINDS,
    _LINK_GATE,
    _NOTES_PROMPT,
    _PROSE_KEYS,
    _age_days,
    _archive_cold_topics,
    _cite,
    _extract_section,
    _has_recent_problem,
    _integrate_detail,
    _kind_from_post,
    _kind_from_text,
    _merge_aliases,
    _merge_problems,
    _merged_cites,
    _parse_clusters,
    _render_raw_note,
    _resolve_kind,
    _roll_detail_archive,
    _topic_notes,
    _union_problem_lines,
    _upsert_summary_note,
    _write_detail_note,
)
from .pipeline import (
    synthesize_notes,
)
from .queue import (
    capture_date,
    cited_slugs,
    log_slugs,
    logged_slugs,
    processed_slugs,
    queue_records,
    radar_health,
    render_health,
    source_class,
)
from .score import explain as score_explain
from .score import kind_of, score_item
from .sources import (
    _parse_github_repos,
    _parse_hf_models,
    candidate_sites,
    evolve_feeds,
    extra_feeds,
    find_feed,
    mirror_of,
    tuned_caps,
)
from .today import items_in_window as today_items
from .today import today_report
from .topics import (
    _CITE_KEY_RE,
    _TOPIC_MATCH_THRESHOLD,
    _active_summaries,
    _build_detail,
    _build_summary,
    _count_topic_refs,
    _existing_summary_index,
    _match_existing_topic,
    _read_aliases,
    _redirect_links,
    _section_after,
    _stemify,
    _summary_topic_texts,
    _topic_ref_pat,
    _union_cites,
    _union_lines,
    dedupe_by_sources,
    judge_same_topic,
    judged_dedupe,
    known_distinct,
    merge_topics,
    rekind_legacy,
    source_dupes,
    topic_dupes,
)
from .trends import (
    _TERM_RE,
    _TERM_STOP,
    _build_trending_topics,
    _term_tokens,
    term_trends,
)
