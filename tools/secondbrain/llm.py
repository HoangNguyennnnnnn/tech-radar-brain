"""Adapter LLM dùng chung — bọc litellm để toàn bộ tooling gọi LLM qua một cửa.

Multi-AI routing theo TASK (xem `config.Settings.model_for`): mỗi `complete(prompt, task=...)`
chọn model hợp việc — compile (suy luận nặng) · cheap (batch rẻ) · privacy (local) · default.
Đổi provider chỉ bằng biến `.env` (SB_LLM_*), không sửa code; `litellm` import lười cho base gọn.

Chống-quota: model chính lỗi (quota/auth/network) → tự thử lần lượt các model trong
`SB_LLM_FALLBACK` để pipeline không sập khi cloud 429. `antigravity` (chạy trong Antigravity IDE)
bị bỏ qua khi standalone → rơi thẳng xuống fallback.
"""

from __future__ import annotations

import logging

from .config import get_settings

logger = logging.getLogger("secondbrain.llm")


def _is_quota_exhausted(exc: BaseException) -> bool:
    """True khi quota NGÀY/free-tier cạn (retry cùng model vô ích — phải đổi model).

    Phân biệt với 429 RPM tạm: vẫn nhảy fallback (mỗi model free-tier có bucket riêng),
    nhưng log rõ để khỏi tưởng 'hết token' toàn bộ.
    """
    msg = str(exc).lower()
    needles = (
        "resource_exhausted",
        "exceeded your current quota",
        "free_tier_requests",
        "generaterequestsperday",
        "quota exceeded",
        "quotaexhausted",
    )
    return any(n in msg for n in needles)


def _model_chain(model_override: str | None, task: str = "default") -> list[str]:
    """Danh sách model để thử lần lượt: [chính theo task] + [fallback...].

    `task`: default | compile (suy luận nặng) | cheap (batch rẻ) | privacy (local) — route tới
    model phù hợp qua `Settings.model_for` → dùng NHIỀU AI (Claude/Gemini/Ollama) đúng việc.

    Special handling for "antigravity":
    - When SB_LLM_MODEL=antigravity, skip it if NOT running under Antigravity
    - Go straight to fallback (local Ollama) for standalone CLI usage
    """
    s = get_settings()
    primary = model_override or s.model_for(task)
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
    task: str = "default",
) -> str:
    """Gọi LLM một lượt, trả về text. Tự fallback qua các model dự phòng nếu lỗi.

    `task` route tới model phù hợp (multi-AI): compile (mạnh) · cheap (rẻ/batch) · privacy (local).
    Priority: model của task → fallback chain (SB_LLM_FALLBACK) → antigravity-skip khi standalone.
    """
    import litellm  # lazy import — cần `uv sync --extra ai`

    s = get_settings()
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    temp = s.llm_temperature if temperature is None else temperature

    chain = _model_chain(model, task=task)
    logger.debug("LLM chain (task=%s): %s", task, " → ".join(chain))

    last_exc: Exception | None = None
    for i, m in enumerate(chain):
        try:
            logger.info(f"Calling LLM: {m}")
            # num_retries=0: free-tier mỗi model có RPD riêng — 429/quota → ĐỔI model ngay
            # (retry cùng gemini-2.5-flash khi RPD=20 đã cạn chỉ đốt thời gian + spam lỗi).
            resp = litellm.completion(
                model=m, messages=messages, temperature=temp, num_retries=0,
            )
            logger.info(f"✓ {m} responded ({len(resp.choices[0].message.content or '')} chars)")
            return resp.choices[0].message.content or ""
        except Exception as e:  # quota/auth/network — thử model kế tiếp nếu còn
            last_exc = e
            if i + 1 < len(chain):
                why = "quota ngày/free-tier cạn" if _is_quota_exhausted(e) else type(e).__name__
                logger.warning(
                    "Model %s lỗi (%s); thử fallback %s",
                    m, why, chain[i + 1],
                )
                continue
            raise
    assert last_exc is not None  # không bao giờ tới đây (chain luôn ≥ 1)
    raise last_exc
