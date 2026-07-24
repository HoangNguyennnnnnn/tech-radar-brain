"""Test llm.py — model chain + fallback logic (mock litellm)."""

from __future__ import annotations

import sys
import types
from unittest.mock import MagicMock

import pytest
from secondbrain import llm
from secondbrain.config import get_settings


@pytest.fixture(autouse=True)
def _clear_settings_cache():
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


# ── _model_chain ──────────────────────────────────────────────────────────────

def test_chain_just_primary_when_no_fallback(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "")  # Empty string = no fallback
    get_settings.cache_clear()
    assert llm._model_chain(None) == ["gemini/x"]


def test_chain_with_fallback(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2, ollama/qwen2.5:3b")
    get_settings.cache_clear()
    assert llm._model_chain(None) == ["gemini/x", "ollama/llama3.2", "ollama/qwen2.5:3b"]


def test_chain_override_takes_precedence(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2")
    get_settings.cache_clear()
    assert llm._model_chain("anthropic/claude") == ["anthropic/claude", "ollama/llama3.2"]


def test_chain_dedupes(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "ollama/llama3.2")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2,gemini/x")
    get_settings.cache_clear()
    assert llm._model_chain(None) == ["ollama/llama3.2", "gemini/x"]


# ── multi-AI routing theo task ────────────────────────────────────────────────

def test_chain_routes_by_task(monkeypatch: pytest.MonkeyPatch):
    # compile→Claude, cheap→Gemini, privacy→Ollama; task chưa cấu hình → llm_model mặc định.
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/default")
    monkeypatch.setenv("SB_LLM_COMPILE", "anthropic/claude-x")
    monkeypatch.setenv("SB_LLM_CHEAP", "gemini/flash")
    monkeypatch.setenv("SB_LLM_PRIVACY", "ollama/qwen3")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2")
    get_settings.cache_clear()
    assert llm._model_chain(None, task="compile")[0] == "anthropic/claude-x"
    assert llm._model_chain(None, task="cheap")[0] == "gemini/flash"
    assert llm._model_chain(None, task="privacy")[0] == "ollama/qwen3"
    assert llm._model_chain(None, task="default")[0] == "gemini/default"
    assert llm._model_chain(None, task="compile")[-1] == "ollama/llama3.2"   # vẫn có fallback


def test_task_falls_back_to_default_model_when_unset(monkeypatch: pytest.MonkeyPatch):
    # SB_LLM_COMPILE rỗng (ghi đè cả .env) → task=compile dùng llm_model.
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/default")
    # "" → model_for rơi về llm_model (đừng delenv: .env vẫn nạp)
    monkeypatch.setenv("SB_LLM_COMPILE", "")
    monkeypatch.setenv("SB_LLM_FALLBACK", "")
    get_settings.cache_clear()
    assert llm._model_chain(None, task="compile") == ["gemini/default"]


def test_complete_routes_task_to_model(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/default")
    monkeypatch.setenv("SB_LLM_COMPILE", "anthropic/claude-x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "")
    get_settings.cache_clear()
    fake = _fake_litellm([_ok_response("compiled")])
    monkeypatch.setitem(sys.modules, "litellm", fake)
    assert llm.complete("hi", task="compile") == "compiled"
    assert fake.completion.call_args.kwargs["model"] == "anthropic/claude-x"  # type: ignore[attr-defined]


# ── complete() with fallback ─────────────────────────────────────────────────

def _fake_litellm(side_effects: list) -> types.ModuleType:
    """Tạo module litellm giả với .completion() có side_effects theo thứ tự."""
    mod = types.ModuleType("litellm")
    mod.completion = MagicMock(side_effect=side_effects)  # type: ignore[attr-defined]
    return mod


def _ok_response(text: str) -> object:
    """Object mimicking litellm response shape."""
    msg = types.SimpleNamespace(content=text)
    choice = types.SimpleNamespace(message=msg)
    return types.SimpleNamespace(choices=[choice])


def test_complete_uses_primary_when_ok(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2")
    get_settings.cache_clear()

    fake = _fake_litellm([_ok_response("from primary")])
    monkeypatch.setitem(sys.modules, "litellm", fake)

    assert llm.complete("hi") == "from primary"
    assert fake.completion.call_count == 1  # type: ignore[attr-defined]
    assert fake.completion.call_args.kwargs["model"] == "gemini/x"  # type: ignore[attr-defined]


def test_complete_falls_back_on_primary_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2")
    get_settings.cache_clear()

    fake = _fake_litellm([
        RuntimeError("RateLimitError 429"),
        _ok_response("from fallback"),
    ])
    monkeypatch.setitem(sys.modules, "litellm", fake)

    assert llm.complete("hi") == "from fallback"
    assert fake.completion.call_count == 2  # type: ignore[attr-defined]
    assert fake.completion.call_args_list[1].kwargs["model"] == "ollama/llama3.2"  # type: ignore[attr-defined]
    # Free-tier: không retry cùng model (num_retries=0) — nhảy fallback ngay.
    assert fake.completion.call_args_list[0].kwargs["num_retries"] == 0  # type: ignore[attr-defined]


def test_is_quota_exhausted_detects_gemini_daily_cap():
    assert llm._is_quota_exhausted(
        RuntimeError('RESOURCE_EXHAUSTED free_tier_requests quotaValue": "20"')
    )
    assert llm._is_quota_exhausted(
        RuntimeError("You exceeded your current quota, please check your plan")
    )
    assert not llm._is_quota_exhausted(RuntimeError("connection reset"))


def test_complete_jumps_fallback_on_daily_quota_message(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/gemini-2.5-flash")
    monkeypatch.setenv("SB_LLM_FALLBACK", "gemini/gemini-2.5-flash-lite")
    get_settings.cache_clear()
    fake = _fake_litellm([
        RuntimeError(
            'litellm.RateLimitError: geminiException - {"error":{"code":429,'
            '"status":"RESOURCE_EXHAUSTED","message":"GenerateRequestsPerDay…free_tier_requests"}}'
        ),
        _ok_response("lite ok"),
    ])
    monkeypatch.setitem(sys.modules, "litellm", fake)
    assert llm.complete("hi") == "lite ok"
    assert fake.completion.call_args_list[1].kwargs["model"] == "gemini/gemini-2.5-flash-lite"  # type: ignore[attr-defined]


def test_complete_raises_when_chain_exhausted(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/x")
    monkeypatch.setenv("SB_LLM_FALLBACK", "ollama/llama3.2")
    get_settings.cache_clear()

    fake = _fake_litellm([RuntimeError("primary fail"), RuntimeError("fallback fail")])
    monkeypatch.setitem(sys.modules, "litellm", fake)

    with pytest.raises(RuntimeError, match="fallback fail"):
        llm.complete("hi")
    assert fake.completion.call_count == 2  # type: ignore[attr-defined]
