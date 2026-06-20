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


def embed_cached(texts: list[str], cache_path) -> list[list[float]]:
    """Embed với cache đĩa theo hash nội dung — chỉ embed text MỚI/ĐỔI.

    Dùng chung cho wiki search + auto-link → tránh embed lại toàn corpus mỗi lần (O(n²)).
    Cache tự prune entry không còn dùng. Cùng text → cùng hash → tái dùng vector.
    """
    import hashlib
    import json
    from pathlib import Path

    cache_path = Path(cache_path)
    cache: dict[str, list[float]] = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            cache = {}

    # Khoá băm gồm CẢ tên model → đổi SB_EMBEDDING_MODEL sẽ tự miss, không tái dùng
    # vector model cũ (khác số chiều → search hỏng âm thầm).
    model = get_settings().embedding_model
    hashes = [hashlib.sha1(f"{model}\x00{t}".encode()).hexdigest() for t in texts]
    miss = [i for i, h in enumerate(hashes) if h not in cache]
    if miss:
        for i, v in zip(miss, embed([texts[i] for i in miss]), strict=False):
            cache[hashes[i]] = v
        keep = set(hashes)
        cache = {h: cache[h] for h in cache if h in keep}
        try:
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache), encoding="utf-8")
        except OSError:
            pass
    return [cache[h] for h in hashes]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0
