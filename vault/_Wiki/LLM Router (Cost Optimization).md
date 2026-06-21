---
source_count: 0
sources: []
status: draft
tags:
- type/note
type: note
updated: '2026-06-20'
---

# LLM Router (Cost Optimization)

**LLM Router** (Bộ định tuyến Mô hình) là một chiến lược tối ưu chi phí cốt lõi trong kiến trúc [[SOTA Second Brain v3.0]], giúp giảm **85% chi phí vận hành** bằng cách tự động phân luồng tác vụ tới các mô hình AI có mức giá khác nhau.

## Nguyên lý hoạt động
Thay vì dùng 1 model đắt tiền (ví dụ GPT-4o) cho mọi thứ từ dọn dẹp link gãy đến viết Insight sáng tạo, LLM Router phân loại tác vụ thành 3 tầng:

| Tầng | Mô hình | Chi phí/lần | Dùng cho |
|---|---|---|---|
| **Tier 1 (Miễn phí)** | Ollama + Llama 3.1 8B (Q4_K_M) | $0.00 | `wiki_lint`, format, gắn tag, flashcards |
| **Tier 2 (Rẻ)** | OpenRouter Llama 70B `:floor` | ~$0.05 | Tóm tắt, liên kết chéo, [[Nightly Dreaming (LLM Wiki)]] |
| **Tier 3 (Premium)** | GPT-4o / Claude Opus | ~$3–$5 | Insight Generation, giải quyết mâu thuẫn phức tạp |

## Bảng so sánh Chi phí Embedding
| Model | Loại | Chi phí / 1M tokens | Ghi chú |
|---|---|---|---|
| **nomic-embed-text v1.5** | Local (Ollama) | **$0.00** | Khuyến nghị — vượt ada-002, hỗ trợ 8K context |
| all-MiniLM-L6-v2 | Local | $0.00 | Nhẹ nhất, phù hợp máy yếu |
| OpenAI text-embedding-3-small | API | $0.02 | Backup nếu không có GPU |

## Yêu cầu Phần cứng cho Local LLM
| Model | Tham số | RAM/VRAM cần | GPU khuyến nghị |
|---|---|---|---|
| Phi-3 Mini | 3.8B | ~3–4 GB | Bất kỳ / chạy CPU được |
| Llama 3.1 8B | 8B | ~6–8 GB | RTX 3060 12GB |
| Qwen 2.5 7B | 7B | ~6–8 GB | RTX 3060 12GB |
| Qwen3.6-35B-A3B (MoE) | 35B (3B active) | ~8–12 GB | RTX 4060 Ti 16GB |