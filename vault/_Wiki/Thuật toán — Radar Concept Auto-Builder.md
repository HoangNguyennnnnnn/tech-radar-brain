---
aliases:
- Concept Auto-Builder
- Tự xây concept
- grow_concepts
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-24'
summary: "Thuật toán tự động xây dựng trang khái niệm cho các chủ đề nổi bật trong radar mà chưa có trang nội dung."
---

# Thuật toán — Radar Concept Auto-Builder

Tự **xây trang khái niệm** cho concept nổi trong radar mà CHƯA có trang. Nguyên tắc: *"không biết thì tự tra để xây, có rồi thì link tới"*. File `tools/secondbrain/concepts.py` → `grow_concepts()`. Chạy đêm tự động qua `scripts/nightly.ps1`.

## Cách chạy (mô hình "cả hai vault")
1. **Digest** chủ đề radar (tiêu đề + tóm tắt, 0 LLM) + danh sách trang ĐÃ CÓ (cả 2 vault) → prompt.
2. **LLM tự tra** (task `cheap`, từ tin radar + kiến thức, KHÔNG web): đề xuất ≤`cap` concept/entity đáng-tra-cứu-lại (bỏ từ vựng chung + thứ đã có) → JSON `[{title, aliases, body}]`.
3. Mỗi concept:
   - **Vault CÁ NHÂN** (bộ não chính): trang khái niệm **đầy đủ**, `type=concept`, `status=draft`; bỏ link `[…]` nguồn-radar (tránh dangling xuyên-vault).
   - **Kho RADAR**: **stub** ngắn (định nghĩa + deep-link `obsidian://` về trang đầy đủ) → để wikilink tên-trang trong radar **resolve** được (2 vault tách biệt nên không link chéo được, dùng deep-link).
4. **Autolink** cả 2 vault → mọi lần nhắc nối về trang concept/stub (tiêu đề luôn qua [[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]]).

Concept **đã có trang** → bỏ qua (autolink title-match tự nối). Trang mới **draft** → chờ duyệt, không để LLM bịa trôi vào bộ nhớ thật.

## Ăn khớp với df-filter
[[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]] chặn nối '[[AI Agent]]' về trang TIN lẻ; khi '[[AI Agent]]' đã có **trang concept riêng** (title), autolink nối về đúng nó → hai cơ chế bổ trợ nhau.

## Cách dùng
```bash
sb radar concepts                    # DRY-RUN preview (0 LLM)
sb radar concepts --apply --cap 10   # LLM tự xây (cần key gemini: SB_LLM_CHEAP)
# Tự động mỗi đêm:
powershell -File scripts\schedule-nightly.ps1
```

## Liên quan
- [[Personal Knowledge Management]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[AutoGPT]]
- [[Agentic RAG]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Nightly Dreaming (LLM Wiki)]] · [[Two-Vault Model (LLM Wiki)]]