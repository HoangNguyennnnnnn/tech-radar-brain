"""Adapter LLM dùng chung — bọc litellm để toàn bộ tooling gọi LLM qua một cửa.

Đổi provider (Gemini/Claude/OpenAI/Ollama) chỉ bằng `SB_LLM_MODEL` trong .env,
không sửa code. `litellm` được import lười (chỉ khi gọi) để base install gọn nhẹ.

Chống-quota: nếu model chính lỗi (quota/auth/network), tự thử lần lượt các model
trong `SB_LLM_FALLBACK` (vd "ollama/llama3.2") để pipeline không sập khi cloud 429.
"""

from __future__ import annotations

import logging

from .config import get_settings

logger = logging.getLogger("secondbrain.llm")


def _model_chain(model_override: str | None) -> list[str]:
    """Danh sách model để thử lần lượt: [chính] + [fallback...]."""
    s = get_settings()
    primary = model_override or s.llm_model
    chain = [primary]
    for m in (s.llm_fallback or "").split(","):
        m = m.strip()
        if m and m not in chain:
            chain.append(m)
    return chain


def complete(
    prompt: str,
    *,
    system: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
) -> str:
    """Gọi LLM một lượt, trả về text. Tự fallback qua các model dự phòng nếu lỗi."""
    import litellm  # lazy import — cần `uv sync --extra ai`

    s = get_settings()
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    temp = s.llm_temperature if temperature is None else temperature

    chain = _model_chain(model)
    last_exc: Exception | None = None
    for i, m in enumerate(chain):
        try:
            resp = litellm.completion(model=m, messages=messages, temperature=temp)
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
