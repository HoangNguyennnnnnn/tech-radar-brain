"""Adapter embedding dùng chung — bọc fastembed (ONNX, chạy local, không cần torch).

Dùng cho auto-link (Phase 2). `fastembed` import lười để base install gọn nhẹ.
"""

from __future__ import annotations

import math
from functools import lru_cache

from .config import get_settings


@lru_cache
def _model(name: str):
    from fastembed import TextEmbedding  # lazy import — cần `uv sync --extra ai`

    return TextEmbedding(model_name=name)


def embed(texts: list[str], *, model: str | None = None) -> list[list[float]]:
    s = get_settings()
    vectors = _model(model or s.embedding_model).embed(list(texts))
    return [v.tolist() for v in vectors]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0
