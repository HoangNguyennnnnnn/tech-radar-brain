"""Test embeddings.py — định tuyến EmbeddingGemma (onnxruntime) vs fastembed, không tải model."""
from __future__ import annotations

import numpy as np
import secondbrain.embeddings as emb


def test_embed_routes_gemma_alias(monkeypatch):
    """model là alias EmbeddingGemma → đi _gemma_embed, TUYỆT ĐỐI không đụng fastembed _model."""
    seen: dict = {}

    def fake_gemma(texts, **kw):
        seen["t"] = list(texts)
        return [[1.0]] * len(texts)

    def boom_model(name):
        raise AssertionError("fastembed _model không được gọi cho alias Gemma")

    monkeypatch.setattr(emb, "_gemma_embed", fake_gemma)
    monkeypatch.setattr(emb, "_model", boom_model)
    out = emb.embed(["a", "b"], model="onnx-community/embeddinggemma-300m-ONNX")
    assert seen["t"] == ["a", "b"] and len(out) == 2


def test_embed_routes_fastembed_for_other_models(monkeypatch):
    """model thường (mpnet/qwen…) → đi fastembed _model, không đụng path Gemma."""
    class FakeModel:
        def embed(self, texts):
            return [np.asarray([0.5, 0.5], dtype=np.float32) for _ in texts]

    def boom_gemma(*a, **k):
        raise AssertionError("_gemma_embed không được gọi cho model thường")

    monkeypatch.setattr(emb, "_model", lambda name: FakeModel())
    monkeypatch.setattr(emb, "_gemma_embed", boom_gemma)
    out = emb.embed(["x"], model="sentence-transformers/paraphrase-multilingual-mpnet-base-v2")
    assert out == [[0.5, 0.5]]


def test_gemma_embed_batches_and_orders(monkeypatch):
    """_gemma_embed: tokenize theo lô + lấy `sentence_embedding`, ghép ĐÚNG thứ tự qua các lô."""
    class Enc:
        def __init__(self, ids):
            self.ids = ids
            self.attention_mask = [1] * len(ids)

    class FakeTok:
        def encode_batch(self, texts):
            return [Enc([1, 2, 3]) for _ in texts]

    class FakeSess:
        def run(self, names, feed):
            assert names == ["sentence_embedding"]
            n = feed["input_ids"].shape[0]
            return [np.arange(n * 4, dtype=np.float32).reshape(n, 4)]

    monkeypatch.setattr(emb, "_gemma", lambda: (FakeTok(), FakeSess()))
    out = emb._gemma_embed(["a", "b", "c"], batch=2)   # 2 lô: [a,b] rồi [c]
    assert len(out) == 3 and all(len(r) == 4 for r in out)
    assert out[0] == [0.0, 1.0, 2.0, 3.0] and out[2] == [0.0, 1.0, 2.0, 3.0]


def test_similarity_vectors_use_gemma_sts_prompt_only_for_gemma(monkeypatch):
    # EmbeddingGemma so 2 CÂU cần task prompt (trần câu cùng nghĩa ~0.85 → ~0.92); khác: nguyên văn.
    from secondbrain import embeddings as emb

    seen: list[list[str]] = []
    monkeypatch.setattr(emb, "embed", lambda ts: seen.append(ts) or [[1.0] for _ in ts])
    for model, prefixed in [("onnx-community/embeddinggemma-300m-ONNX", True),
                            ("sentence-transformers/paraphrase-multilingual-mpnet-base-v2", False)]:
        monkeypatch.setattr(emb, "get_settings",
                            lambda m=model: type("S", (), {"embedding_model": m})())
        emb.similarity_vectors(["câu hỏi"])
        assert seen[-1][0].startswith(emb._STS_PROMPT) is prefixed
