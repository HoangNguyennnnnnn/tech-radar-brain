---
type: concept
aliases:
- Trí nhớ hội thoại
- Conversation memory
- Chat memory architecture
source_count: 0
sources: []
status: draft
summary: Ghi chép quyết định kiến trúc về việc chọn bộ nhớ ngoài cho hệ thống chạy
  trên API model thay vì các kỹ thuật nén KV-cache hay kiến trúc Recurrent.
tags:
- type/concept
- project/algorithms
updated: '2026-11-30'
---

# Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)

> Câu hỏi: giữ nhiều đoạn hội thoại + nhớ ngữ cảnh mà vẫn **rẻ token + nhanh** — chọn hướng SOTA nào?
> Trang này ghi lại **quyết định kiến trúc** (2026-07-23) + vì sao. Bối cảnh: hệ thống chạy trên
> **API model** (Gemini/Claude qua litellm) — KHÔNG tự train, KHÔNG kiểm soát nội bộ model.

## Loại ngay 2 nhóm KHÔNG hợp hệ thống

| Nhóm SOTA | Ví dụ | Vì sao KHÔNG dùng ở đây |
|---|---|---|
| **Nén KV-cache** | SeKV, FreqDepthKV, IndexMem, Meta-Soft, End-to-End Compression | Tác động vào **[[KV Cache]] nội bộ lúc inference** → cần kiểm soát engine/trọng số model. Ta gọi **API đóng** (Gemini/Claude), không chạm được. (Chỉ hưởng gián tiếp qua **prompt caching** của nhà cung cấp.) |
| **Kiến trúc Recurrent/Associative** | Associative Recurrent Memory, SSM | Đổi **kiến trúc model + phải train**. Ta không train model. |

> Nói thẳng: đây là kỹ thuật cho ai **tự host/tự train** model. Với app RAG trên API, chúng lạc tuyến.

## Chọn Nhóm 3 — Bộ nhớ dài hạn (external memory) — và ta ĐÃ có sẵn phần lớn

Bộ nhớ ngoài, model đóng băng — đúng tầng của [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]. Đối chiếu:

| Paper SOTA | Ý tưởng | Đã có trong hệ thống |
|---|---|---|
| **AtomMem** | Phân rã thành *atomic facts* | `_Atomic/` + phân rã đa-trang khi ingest (Karpathy) |
| **Infini Memory** | *Topic document* cập-nhật-được theo thời gian | Radar 2-lớp + tích hợp zero-loss + decay ([[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)|Vòng đời tri thức]]) |
| **Mandol** | Hợp nhất *vector + graph* | [[Thuật toán — Hybrid Search]] ([[Cosine similarity|cosine]]) + [[Thuật toán — Graph Boost (PPR)|graph PPR]] |
| **MemoRAG** | *Bộ nhớ toàn cục* sinh nháp DẪN retrieval | `index.md` (bản đồ toàn cục, dòng = `summary`) bù cho hybrid retrieval |
| **RaMem** | *Contextual reinstatement* — khôi phục ký ức theo ngữ cảnh hiện tại | Retrieval hybrid mỗi lượt hỏi |

→ Kết luận: **không cần hệ bộ-nhớ-chat riêng biệt**; dùng chính vault làm trí nhớ dài hạn.

## Trí nhớ hội thoại 3 TẦNG (đã cài, thay "nhớ 6 tin gần nhất")

Cửa sổ trượt cứng ("chỉ giữ N tin cuối") là cách **yếu nhất** — nó **QUÊN HẲN** phần cũ. Thay bằng:

1. **Tầng 1 — Verbatim gần** (working memory): giữ NGUYÊN VĂN ~6 tin gần nhất. SOTA *"Verbatim
   Chunks Beat Extracted Artifacts"* (arXiv 2601.00821): lượt gần để nguyên văn chính xác hơn là trích.
2. **Tầng 2 — Tóm tắt hồi quy** (episodic): lượt CŨ tràn khỏi cửa sổ được **nén dồn vào 1 bản tóm tắt
   bền** (`summarize_dialogue`, SOTA *recursive summarization* arXiv 2308.15022). Chạy **async** (model
   rẻ, output ngắn) sau mỗi lượt → không chặn UI. **Token bounded mà KHÔNG quên.**
3. **Tầng 3 — Vault = trí nhớ dài hạn xuyên phiên**: câu trả lời giá trị → lưu vào wiki
   (`save_learning`/`ingest`) → phiên sau **truy hồi lại như mọi kiến thức** (đúng tinh thần [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]:
   biên dịch 1 lần, tra lại mãi — ≈ MemoRAG global-memory-guided RAG). Không cần vector-DB log chat riêng.

Gửi lên LLM mỗi lượt = **[tóm tắt tầng 2] + [verbatim tầng 1] + [trang vault truy hồi]** — nhỏ, bounded.

## Vì sao chọn thế (rẻ + nhanh)

- **Rẻ token:** tầng 1 nhỏ, tầng 2 bị nén trần, tầng 3 chỉ nạp trang liên quan → prompt không phình
  theo độ dài hội thoại (khác nhồi full lịch sử).
- **Nhanh:** chat dùng **model rẻ nhanh** (Gemini Flash, `task="cheap"`) + **mẫu súc tích** (`_TEMPLATE_CHAT`,
  ≤5 câu) → cắt OUTPUT token (nút thắt độ trễ thật). Đo thực: câu trả lời **6k→~700 ký tự**, độ trễ ấm
  **~19s→~6s**. Nén tầng-2 chạy async nên không cộng vào thời gian chờ.
- **Prompt caching** (Anthropic, chế độ "Sâu"/Claude): prefix ổn định ([[Hồ sơ chủ nhân (persona)|persona]] + trang) cache-read rẻ ~90%,
  giảm latency — hướng tối ưu tiếp theo cho chế độ deep.

## Hướng mở rộng (chưa cài)
- **Turn-retrieval (RaMem/MemoRAG đầy đủ):** embed từng lượt, truy hồi lượt cũ LIÊN QUAN thay vì chỉ
  tóm tắt tuyến tính — tốt cho hội thoại rất dài, nhiều chủ đề. Cần lưu embedding theo lượt.
- **Streaming token:** hiện câu trả lời dần → cảm giác tức thì (cần đổi giao thức bridge sang chunk).

## Liên quan
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]
- [[A-MEM (Agentic Memory)]]
- [[So sánh Các Phương pháp Nén Ngữ cảnh và Đánh giá SOTA]]
- [[Mem0]]
- [[Agentic RAG]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[KV Cache]]
- [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]] · [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]
- [[Thuật toán — Hybrid Search]] · [[Thuật toán — Graph Boost (PPR)]]

## Đã thay thế (lịch sử)
- [2026-09-18] ~~`index.md` (bản đồ toàn cục) + index-first retrieval~~ → `index.md` (bản đồ toàn cục, dòng = `summary`) bù cho hybrid retrieval