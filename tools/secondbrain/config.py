"""Cấu hình tập trung, đọc từ biến môi trường / .env.

Quy ước: các thiết lập của app dùng tiền tố `SB_` (vd `SB_VAULT_PATH`).
Riêng API key giữ tên chuẩn (`GEMINI_API_KEY`, `ANTHROPIC_API_KEY`) để litellm /
langchain tự nhận ra — `load_dotenv()` nạp chúng vào os.environ.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Nạp .env vào os.environ để các SDK (litellm, langchain, neo4j) thấy được API key.
load_dotenv()

# Vault mặc định = <repo>/vault (suy từ vị trí file này, KHÔNG phụ thuộc thư mục đang đứng).
# Nhờ vậy `sb` / MCP server đọc đúng "bộ não" dù chạy ở bất kỳ đâu trên máy.
# config.py ở tools/secondbrain/ → parent.parent.parent = repo root.
_DEFAULT_VAULT = Path(__file__).resolve().parent.parent.parent / "vault"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SB_", env_file=".env", extra="ignore")

    # Đường dẫn — tuyệt đối theo repo; override bằng SB_VAULT_PATH (tốt nhất dùng absolute path).
    vault_path: Path = _DEFAULT_VAULT

    # LLM — chuỗi model theo định dạng litellm, đổi provider chỉ bằng cách sửa biến này.
    #   Gemini : "gemini/gemini-2.0-flash"     (cần GEMINI_API_KEY)
    #   Claude : "anthropic/claude-sonnet-4-5" (cần ANTHROPIC_API_KEY)
    #   Local  : "ollama/qwen3"                (cần Ollama đang chạy)
    llm_model: str = "gemini/gemini-2.0-flash"
    llm_temperature: float = 0.2

    # Fallback chain khi model chính lỗi quota/auth (csv litellm model ids).
    #   vd "ollama/llama3.2,ollama/qwen2.5:3b" — cần Ollama đang chạy local.
    # Để rỗng = không fallback. Phục vụ chống-quota: cloud hết → local đỡ.
    llm_fallback: str = ""

    # Embedding (fastembed). Vault tiếng Việt nên đổi sang model đa ngữ,
    # vd "intfloat/multilingual-e5-large" hoặc "BAAI/bge-m3".
    embedding_model: str = "BAAI/bge-small-en-v1.5"

    # Ngưỡng auto-link (Phase 2)
    cosine_threshold: float = 0.75       # link "yếu" (cùng domain)
    strong_link_threshold: float = 0.85  # link "mạnh" (cùng concept)

    # Neo4j (Phase 3)
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "secondbrain"

    # Phase 12 — Noise Filter (Selective Memory Gate)
    noise_filter_enabled: bool = False
    noise_threshold: float = 0.6
    noise_keep_knowledge_ref: bool = True

    # Phase 14 — Adaptive Retrieval (Dynamic Weighted PageRank)
    pagerank_enabled: bool = False
    subgraph_max_nodes: int = 50
    edge_weight_threshold: float = 0.3

    # Phase 16 — Dynamic Memory Decay (FadeMem-style)
    decay_enabled: bool = False
    decay_lambda: float = 0.05          # tốc độ decay cơ sở
    decay_beta_long: float = 0.8        # sub-linear cho long_term (decay chậm)
    decay_beta_short: float = 1.2       # super-linear cho short_term (decay nhanh)
    decay_archive_threshold: float = 0.3  # < ngưỡng → đề xuất archive
    decay_prune_threshold: float = 0.1    # < ngưỡng → đề xuất prune khỏi graph
    decay_layer_threshold: float = 0.5    # importance ≥ ngưỡng → long_term

    # Phase 16B — Real-time conflict detection on insert
    conflict_detect_on_insert: bool = False
    conflict_similarity_threshold: float = 0.85

    # Phase 18 — Temporal freshness (boost recent triples)
    freshness_enabled: bool = False
    freshness_halflife_days: int = 180  # triple cũ hơn → score giảm


@lru_cache
def get_settings() -> Settings:
    return Settings()
