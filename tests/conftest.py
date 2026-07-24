"""Cấu hình chung cho test — cách ly khỏi .env của máy dev (kết quả DETERMINISTIC).

Cờ OPT-IN per-query (SB_RERANKER…) nếu bật trong .env sẽ chạy trong MỌI search → đè
recency/relevance (đã dính: test_search_recency_prior_is_mild fail khi reranker CE bật). Gỡ khỏi
env test để không phụ thuộc cấu hình máy chạy.
"""

from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def _neutralize_optin_env(monkeypatch: pytest.MonkeyPatch):
    for var in ("SB_RERANKER", "SB_BENCH_RERANK"):
        monkeypatch.delenv(var, raising=False)
