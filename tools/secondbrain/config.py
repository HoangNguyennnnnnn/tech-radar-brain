"""Cấu hình tập trung, đọc từ biến môi trường / .env.

Quy ước: các thiết lập của app dùng tiền tố `SB_` (vd `SB_VAULT_PATH`).
Riêng API key giữ tên chuẩn (`GEMINI_API_KEY`, `ANTHROPIC_API_KEY`) để litellm
tự nhận ra — `load_dotenv()` nạp chúng vào os.environ.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Nạp .env vào os.environ để litellm thấy được API key.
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
    #   Gemini : "gemini/gemini-3.5-flash"     (cần GEMINI_API_KEY; bản flash mới/mạnh nhất)
    #   Claude : "anthropic/claude-sonnet-4-5" (cần ANTHROPIC_API_KEY)
    #   Local  : "ollama/qwen3"                (cần Ollama đang chạy)
    llm_model: str = "gemini/gemini-3.5-flash"       # mặc định (task="default")
    llm_temperature: float = 0.2

    # Multi-AI routing theo TASK (dùng NHIỀU AI thay vì 1 mình) — rỗng => rơi về llm_model.
    #   compile: suy luận NẶNG (ingest/persona/verify/answer) → nên model mạnh, vd Claude.
    #   cheap  : batch RẺ (radar, T2-linking, paraphrase) → model rẻ/quota rộng (Gemini Flash).
    #   privacy: note nhạy cảm / offline → model LOCAL, vd "ollama/qwen3" (không gửi cloud).
    llm_compile: str = ""
    llm_cheap: str = ""
    llm_privacy: str = ""

    # Fallback chain khi model chính lỗi quota/auth/429 (csv litellm model ids) — thử lần lượt.
    # XẾP THEO RPD (request/ngày) CAO TRƯỚC: nút thắt free-tier là SỐ REQUEST chứ không phải token
    # → dẫn bằng 2 bản Flash-Lite 500 req/ngày (3.1 & 3.5) rồi mới tới các bản 20 req/ngày.
    #   3.1-flash-lite (500/ngày) → 3.5-flash-lite (500) → 2.5-flash-lite → 2.5-flash (20).
    # Thêm "ollama/qwen3" nếu muốn chạy local khi offline. (tenacity bật retry-backoff cho 429 tạm.)
    llm_fallback: str = (
        "gemini/gemini-3.1-flash-lite,gemini/gemini-3.5-flash-lite,"
        "gemini/gemini-2.5-flash-lite,gemini/gemini-2.5-flash"
    )

    # Embedding đa ngữ (Việt/Nhật/Anh). MẶC ĐỊNH EmbeddingGemma-300M (int8 ONNX, onnxruntime thẳng
    # — xem embeddings._gemma_embed): A/B thắng rõ mpnet+Qwen3 cả EN lẫn JA, dense+hybrid (dense EN
    # 74.5→91.0, JA 51.5→75.5 hit@1) chỉ chậm ~20% embed 1-lần — docs/eval/bench-embeddinggemma.md.
    # Đổi qua SB_EMBEDDING_MODEL: mpnet (…mpnet-base-v2, nhanh hơn ~20% chất kém hơn) · Qwen3
    # (electroglyph/Qwen3-Embedding-0.6B-onnx-uint8, đa-hop EN mạnh nhưng CPU 3.5× chậm).
    embedding_model: str = "onnx-community/embeddinggemma-300m-ONNX"

    # Ngưỡng auto-link + search (cosine embedding, local)
    cosine_threshold: float = 0.75       # link "yếu" (cùng domain)
    strong_link_threshold: float = 0.85  # link "mạnh" (cùng concept)

    def model_for(self, task: str) -> str:
        """Model PRIMARY cho 1 loại task (multi-AI routing). Rỗng/không rõ → llm_model mặc định."""
        return {
            "compile": self.llm_compile,
            "cheap": self.llm_cheap,
            "privacy": self.llm_privacy,
        }.get(task, "") or self.llm_model


@lru_cache
def get_settings() -> Settings:
    return Settings()
