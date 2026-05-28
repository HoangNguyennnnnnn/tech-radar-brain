"""Tests cho Phase 18 — Temporal Knowledge Freshness."""

from __future__ import annotations

from datetime import date, timedelta
from unittest.mock import MagicMock

from secondbrain.insight_agent import detect_stale_triples
from secondbrain.query import _freshness_weight

# ── _freshness_weight ─────────────────────────────────────────────────────────

def test_freshness_fresh_triple_full_weight():
    today = date.today().isoformat()
    # mới hôm nay → ~1.0
    assert _freshness_weight(today, halflife_days=180) > 0.99


def test_freshness_halflife_is_half():
    old = (date.today() - timedelta(days=180)).isoformat()
    w = _freshness_weight(old, halflife_days=180)
    assert abs(w - 0.5) < 0.05


def test_freshness_empty_returns_one():
    assert _freshness_weight("", halflife_days=180) == 1.0


def test_freshness_invalid_returns_one():
    assert _freshness_weight("not-a-date", halflife_days=180) == 1.0


def test_freshness_very_old_near_zero():
    ancient = (date.today() - timedelta(days=3650)).isoformat()
    assert _freshness_weight(ancient, halflife_days=180) < 0.01


# ── detect_stale_triples ──────────────────────────────────────────────────────

def test_detect_stale_triples_returns_empty_no_session():
    assert detect_stale_triples(None) == []


def test_detect_stale_triples_parses_rows():
    session = MagicMock()
    session.run.return_value.data.return_value = [
        {"src": "Python", "rel": "SUPPORTS", "tgt": "Type Hints", "valid_from": "2020-01-01"},
    ]
    stale = detect_stale_triples(session, older_than_days=365)
    assert len(stale) == 1
    assert stale[0]["src"] == "Python"
    assert stale[0]["valid_from"] == "2020-01-01"


def test_detect_stale_triples_handles_error():
    session = MagicMock()
    session.run.side_effect = RuntimeError("neo4j down")
    assert detect_stale_triples(session) == []
