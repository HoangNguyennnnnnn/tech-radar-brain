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

    # Fallback chain khi model chính lỗi quota/auth (csv litellm model ids) — thử lần lượt.
    # XẾP TỪ MODEL XỊN → GIẢM DẦN: chạy bản tốt nhất trước, hết quota/lỗi thì tụt xuống bản nhẹ hơn.
    #   3.5-flash (chính) → 3.1-flash-lite (500 req/ngày, "ngựa thồ" hiếm cạn) → 2.5-flash →
    #   2.5-flash-lite (đáy, quota rộng nhất). Thêm "ollama/qwen3" nếu muốn chạy local khi offline.
    llm_fallback: str = (
        "gemini/gemini-3.1-flash-lite,gemini/gemini-2.5-flash,gemini/gemini-2.5-flash-lite"
    )

    # Embedding (fastembed). Vault ĐA NGỮ (Việt/Nhật/Anh) → default ĐA NGỮ (không cần prefix).
    # Lưu ý: BAAI/bge-m3 KHÔNG có trong fastembed; e5-large có nhưng cần prefix query:/passage:.
    # (Trước default bge-small-en CHỈ tiếng Anh → cosine VN/JP kém; đổi đa ngữ để khớp vault.)
    embedding_model: str = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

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
