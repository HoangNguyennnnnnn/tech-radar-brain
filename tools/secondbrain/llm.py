"""Adapter LLM dùng chung — bọc litellm để toàn bộ tooling gọi LLM qua một cửa.

Multi-AI routing theo TASK (xem `config.Settings.model_for`): mỗi `complete(prompt, task=...)`
chọn model hợp việc — compile (suy luận nặng) · cheap (batch rẻ) · privacy (local) · default.
Đổi provider chỉ bằng biến `.env` (SB_LLM_*), không sửa code; `litellm` import lười cho base gọn.

Chống-quota: model chính lỗi (quota/auth/network) → tự thử lần lượt các model trong
`SB_LLM_FALLBACK` để pipeline không sập khi cloud 429. `antigravity` (chạy trong Antigravity IDE)
bị bỏ qua khi standalone → rơi thẳng xuống fallback.
"""

from __future__ import annotations

import json
import logging
import os
import re

from .agent_host import AGENT_HOSTED_LLM_MODELS, should_delegate_to_agent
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


def _gemini_keys() -> list[str]:
    """Các Gemini API key để XOAY VÒNG (gấp đôi quota free-tier): GEMINI_API_KEY [+ _2 …].

    Free-tier tính quota theo KEY/project → 2 key = 2 bucket RPD. complete() thử key kế khi key
    trước dính quota/429, TRƯỚC khi hạ xuống model fallback yếu hơn. Rỗng → litellm tự đọc env.
    """
    out: list[str] = []
    for var in ("GEMINI_API_KEY", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3"):
        v = (os.environ.get(var) or "").strip()
        if v and v not in out:
            out.append(v)
    return out


def _attempts(chain: list[str]) -> list[tuple[str, str | None]]:
    """Làm phẳng [model] → [(model, api_key)]: model ``gemini/`` thử LẦN LƯỢT mọi key (xoay vòng);
    model khác 1 lần (``None`` → litellm tự đọc key env). Giữ thứ tự: cạn CẢ key của model MẠNH
    rồi mới hạ cấp fallback → tận dụng tối đa quota trước khi giảm chất lượng."""
    keys = _gemini_keys()
    out: list[tuple[str, str | None]] = []
    for m in chain:
        if m.startswith("gemini/") and len(keys) > 1:
            out.extend((m, k) for k in keys)
        else:
            out.append((m, None))
    return out


def _model_chain(model_override: str | None, task: str = "default") -> list[str]:
    """Danh sách model để thử lần lượt: [chính theo task] + [fallback...].

    `task`: default | compile (suy luận nặng) | cheap (batch rẻ) | privacy (local) — route tới
    model phù hợp qua `Settings.model_for` → dùng NHIỀU AI (Claude/Gemini/Ollama) đúng việc.

    Pseudo-model IDE (antigravity, cursor, …): không gọi litellm — host agent hoặc fallback .env.
    """
    s = get_settings()
    primary = model_override or s.model_for(task)
    chain: list[str] = []

    if primary.strip().lower() not in AGENT_HOSTED_LLM_MODELS:
        chain.append(primary)
    elif not should_delegate_to_agent():
        logger.info("SB_LLM_MODEL=%s standalone → dùng fallback chain", primary)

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
    attempts = _attempts(chain)              # (model, key) — model gemini xoay vòng đủ key trước
    logger.debug("LLM chain (task=%s): %s", task, " → ".join(chain))

    last_exc: Exception | None = None
    for idx, (m, key) in enumerate(attempts):
        try:
            logger.info(f"Calling LLM: {m}")
            # num_retries=0: free-tier mỗi model có RPD riêng — 429/quota → ĐỔI (key rồi model) ngay
            # (retry cùng bucket đã cạn chỉ đốt thời gian + spam lỗi).
            kw = {"api_key": key} if key else {}
            resp = litellm.completion(
                model=m, messages=messages, temperature=temp, num_retries=0, **kw,
            )
            logger.info(f"✓ {m} responded ({len(resp.choices[0].message.content or '')} chars)")
            return resp.choices[0].message.content or ""
        except Exception as e:  # quota/auth/network — thử (key kế / model kế) nếu còn
            last_exc = e
            if idx + 1 < len(attempts):
                why = "quota ngày/free-tier cạn" if _is_quota_exhausted(e) else type(e).__name__
                logger.warning("Model %s lỗi (%s); thử %s", m, why, attempts[idx + 1][0])
                continue
            raise
    assert last_exc is not None  # không bao giờ tới đây (attempts luôn ≥ 1)
    raise last_exc


def parse_json(text: str, want: type | None = None):
    """JSON trong output LLM (chịu ```json fence / lời dẫn quanh). Không parse được → None.

    `want=list|dict`: chỉ bóc đúng loại đó (object bọc ngoài array → lấy array bên trong).
    """
    pat = {list: r"\[.*\]", dict: r"\{.*\}"}.get(want, r"[\[{].*[\]}]")
    m = re.search(pat, text or "", re.S)
    if not m:
        return None
    try:
        data = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    return data if want is None or isinstance(data, want) else None
