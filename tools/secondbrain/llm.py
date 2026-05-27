"""Adapter LLM dùng chung — bọc litellm để toàn bộ tooling gọi LLM qua một cửa.

Đổi provider (Gemini/Claude/OpenAI/Ollama) chỉ bằng `SB_LLM_MODEL` trong .env,
không sửa code. `litellm` được import lười (chỉ khi gọi) để base install gọn nhẹ.
"""

from __future__ import annotations

from .config import get_settings


def complete(
    prompt: str,
    *,
    system: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
) -> str:
    """Gọi LLM một lượt, trả về text."""
    import litellm  # lazy import — cần `uv sync --extra ai`

    s = get_settings()
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    resp = litellm.completion(
        model=model or s.llm_model,
        messages=messages,
        temperature=s.llm_temperature if temperature is None else temperature,
    )
    return resp.choices[0].message.content or ""
