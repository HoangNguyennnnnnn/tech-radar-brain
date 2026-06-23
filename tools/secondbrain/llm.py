"""Adapter LLM dùng chung — bọc litellm để toàn bộ tooling gọi LLM qua một cửa.

Architecture (Phase 6–8):
  1. PRIMARY: Antigravity IDE (SB_LLM_MODEL=antigravity)
     - When called via MCP from Antigravity, use IDE's LLM (no explicit call needed)
     - Antigravity manages authentication & model selection

  2. FALLBACK: Local Ollama (SB_LLM_FALLBACK=ollama/mistral)
     - When running standalone from CLI, skip "antigravity", go straight to Ollama
     - No API keys needed, runs locally

Đổi provider chỉ bằng `SB_LLM_MODEL` trong .env, không sửa code.
`litellm` được import lười (chỉ khi gọi) để base install gọn nhẹ.

Chống-quota: nếu model chính lỗi (quota/auth/network), tự thử lần lượt các model
trong `SB_LLM_FALLBACK` (vd "ollama/llama3.2") để pipeline không sập khi cloud 429.
"""

from __future__ import annotations

import logging

from .config import get_settings

logger = logging.getLogger("secondbrain.llm")


def _model_chain(model_override: str | None) -> list[str]:
    """Danh sách model để thử lần lượt: [chính] + [fallback...].

    Special handling for "antigravity":
    - When SB_LLM_MODEL=antigravity, skip it if NOT running under Antigravity
    - Go straight to fallback (local Ollama) for standalone CLI usage
    """
    s = get_settings()
    primary = model_override or s.llm_model
    chain = []

    # Skip "antigravity" if not running under Antigravity IDE
    # (Antigravity MCP would set a marker env var when calling)
    if primary == "antigravity":
        import os
        is_under_antigravity = os.getenv("ANTIGRAVITY_MCP_MODE") == "true"
        if not is_under_antigravity:
            # Not under Antigravity → skip antigravity, go straight to fallback
            logger.info("SB_LLM_MODEL=antigravity but not under Antigravity IDE; using fallback")
        else:
            # Under Antigravity → include antigravity in chain
            chain.append(primary)
    else:
        chain.append(primary)

    # Add fallbacks
    for m in (s.llm_fallback or "").split(","):
        m = m.strip()
        if m and m not in chain:
            chain.append(m)

    # Ensure at least one model in chain
    if not chain:
        chain.append("ollama/mistral")  # ultimate fallback
        logger.warning("No models in chain; using ultimate fallback: ollama/mistral")

    return chain


def complete(
    prompt: str,
    *,
    system: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
) -> str:
    """Gọi LLM một lượt, trả về text. Tự fallback qua các model dự phòng nếu lỗi.

    Priority:
    1. Antigravity IDE (if SB_LLM_MODEL=antigravity and under Antigravity)
    2. Local Ollama fallback (SB_LLM_FALLBACK)
    """
    import litellm  # lazy import — cần `uv sync --extra ai`

    s = get_settings()
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    temp = s.llm_temperature if temperature is None else temperature

    chain = _model_chain(model)
    logger.debug(f"LLM chain: {' → '.join(chain)}")

    last_exc: Exception | None = None
    for i, m in enumerate(chain):
        try:
            logger.info(f"Calling LLM: {m}")
            # num_retries: litellm tự thử lại với backoff khi lỗi tạm (429/503 quá tải) → bớt rớt
            resp = litellm.completion(
                model=m, messages=messages, temperature=temp, num_retries=3,
            )
            logger.info(f"✓ {m} responded ({len(resp.choices[0].message.content or '')} chars)")
            return resp.choices[0].message.content or ""
        except Exception as e:  # quota/auth/network — thử model kế tiếp nếu còn
            last_exc = e
            if i + 1 < len(chain):
                logger.warning(
                    "Model %s lỗi (%s); thử fallback %s",
                    m, type(e).__name__, chain[i + 1],
                )
                continue
            raise
    assert last_exc is not None  # không bao giờ tới đây (chain luôn ≥ 1)
    raise last_exc
