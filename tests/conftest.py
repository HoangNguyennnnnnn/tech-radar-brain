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


@pytest.fixture(autouse=True)
def _no_real_llm(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch):
    """Test KHÔNG gọi LLM thật (mạng, quota, không tất định). Đường cập nhật giờ SỬA TẠI CHỖ bằng
    LLM (OKF) nên nhiều test cũ đi qua `llm.complete` mà không patch → treo chờ API. Chặn = lỗi
    ngay → code lùi về nhánh 0-LLM như khi hết quota. Test cần LLM thì tự monkeypatch đè lên."""
    if request.module.__name__.endswith("test_llm"):
        return
    import secondbrain.llm as llm

    def _blocked(*_a, **_k):
        raise RuntimeError("LLM thật bị chặn trong test — monkeypatch llm.complete")

    monkeypatch.setattr(llm, "complete", _blocked)
