---
aliases:
- Memory Evolution
- Tiến hoá trí nhớ
- add/update/supersede
source_count: 3
sources:
- '[[2026-06-21_250419413_Mem0_Building_Production-Ready]]'
- '[[2026-06-20_gist_LLM_Wiki_2]]'
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg]]'
status: evergreen
summary: 'Cập nhật trí nhớ như bộ não thật: ADD/UPDATE/NOOP + supersede (giữ lịch
  sử) + tự nối láng giềng + lan toả — theo Mem0 & A-MEM, không ghi đè mù.'
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-07-25'
---

# Tool — Memory Evolution (tổng quan)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Lõi v4.0, theo [[A-MEM (Agentic Memory)]] + [[Mem0]].
> File: `wiki.py`. Mỗi case có note riêng (cuối trang). Trang này giải thích **vì sao "tiến hoá" chứ không chỉ "thêm"**.

## 1. Vấn đề: chỉ ADD thì bộ não hỏng dần

Bộ não thật **cập nhật** ký ức khi có thông tin mới: bổ sung chi tiết, sửa cái sai, gắn cờ mâu thuẫn, nối ý liên
quan. Nếu một hệ chỉ biết **ADD trang mới** cho mỗi nguồn → nhanh chóng: (a) **trùng lặp** (5 trang gần giống về
cùng khái niệm), (b) **mất fact** (bản mới đè bản cũ), (c) **mâu thuẫn âm thầm** (hai trang nói trái nhau mà không
ai biết). Memory Evolution là tầng logic quyết định *"nên ADD, UPDATE, hay bỏ qua"* cho mỗi lần ghi.

## 2. Bốn hành động cơ bản (kiểu Mem0)

[[Mem0]] định nghĩa bộ nhớ LLM tiến hoá qua 4 thao tác — dự án ánh xạ như sau:

| Thao tác | Khi nào | Hàm |
|---|---|---|
| **ADD** | khái niệm CHƯA có trang | `write_page` |
| **UPDATE** | khái niệm ĐÃ có → **bổ sung**, không ghi đè | `merge_page` |
| **NOOP** | nội dung mới ⊂ trang cũ (không thêm gì) | `resolve_action` → noop |
| **DELETE/SUPERSEDE** | claim cũ SAI → đưa vào "Đã thay thế (lịch sử)", không xoá trắng | `supersede_claim` |

## 3. Quyết định trung tâm — `resolve_action()`

```
title trùng (sau safe_title)   → "noop" nếu body mới ⊂ trang cũ; ngược lại "update"
title gần trùng (difflib ≥ 0.9) → "update" trỏ trang đó (tránh tách đôi một khái niệm vì lệch chữ)
còn lại                        → "add"
```
- **`difflib ≥ 0.9`** bắt các biến thể tên ("[[GraphRAG]]" vs "[[GraphRAG|Graph RAG]]") → gộp về một trang thay vì tạo trùng.
- **NOOP khi body ⊂ trang cũ:** re-ingest một nguồn không đổi sẽ không ghi gì → *idempotent* (bổ trợ cho ledger hash).

## 4. Tự nối láng giềng + lan toả (kiểu A-MEM)

- **`evolve_neighbors` (Case 7):** sau khi ghi một trang, tìm các trang **giống nghĩa** ([[Cosine similarity|cosine]] cao) mà **chưa nối**
  → tự thêm liên kết wikilink 2 chiều. Đồ thị tự **dày lên** theo thời gian — đúng tinh thần **[[A-MEM (Agentic Memory)|A-MEM]]** ([[A-MEM (Agentic Memory)|agentic memory]] tiến
  hoá kiểu [[Zettelkasten]]: ký ức mới tự tạo liên kết tới ký ức cũ liên quan).
- **Lan toả (`pages_referencing`, Case 8):** đổi một trang → trả về **danh sách trang trỏ tới nó** (`review_neighbors`)
  để rà lại → "cập nhật một chỗ, nhắc kiểm các chỗ liên đới" (giống củng cố trí nhớ lan toả).

## 5. Nguyên tắc AN TOÀN (không phá huỷ)

Case 2/5/6 **không bao giờ ghi đè mù**: MERGE luôn **giữ fact cũ** (append), mâu thuẫn thì **gắn cờ `> ⚠️ Mâu thuẫn:`**
(AI KHÔNG tự quyết bên nào đúng — để bạn duyệt), claim sai thì đưa vào **`## Đã thay thế (lịch sử)`** chứ không xoá.
→ giữ được "vì sao từng tin điều X" — khác memory ghi đè phẳng của chatbot thường. Xoá thật chỉ khi bạn đồng ý.

## 6. Tám case (bấm để xem chi tiết + ví dụ thật)

| # | Case | Hàm | Note |
|---|---|---|---|
| 1 | Khái niệm mới | `write_page` | [[Case 1 — ADD (khái niệm mới)]] |
| 2 | Nguồn khác bổ sung khái niệm cũ | `merge_page` | [[Case 2 — MERGE (nguồn khác bổ sung)]] |
| 3 | Re-ingest chính nguồn đó | `write_page` (ghi đè) | [[Case 3 — Re-ingest (ghi đè trang của nguồn)]] |
| 4 | Lưu lại y hệt | `resolve_action`→noop | [[Case 4 — NOOP (tránh trùng lặp)]] |
| 5 | Thông tin trái nhau | `merge_page(contradicts=)` | [[Case 5 — Mâu thuẫn (thông tin trái nhau)]] |
| 6 | Claim cũ SAI/lỗi thời | `supersede_claim` | [[Case 6 — Supersede (claim cũ sai)]] |
| 7 | Tự nối trang giống nhau | `evolve_neighbors` | [[Case 7 — Evolve (tự nối láng giềng)]] |
| 8 | Lan toả sau khi đổi 1 trang | `pages_referencing` | [[Case 8 — Propagation (lan toả sau update)]] |

## 7. Nguồn (THẬT)

- **[[Mem0]]** — hệ memory cho LLM agent với thao tác ADD/UPDATE/DELETE/NOOP (xem [[Mem0]]).
- **[[A-MEM (Agentic Memory)]]** — ký ức tự tiến hoá + tự tạo liên kết kiểu [[Zettelkasten]] (xem [[A-MEM (Agentic Memory)]]).
- Liên hệ [[Forgetting curve]] / [[Spaced repetition]]: giữ-và-củng-cố thay vì ghi đè.

## 8. MCP tools liên quan
`wiki_save` (trả `decision` + `auto_linked`) · `wiki_update` (`+contradicts`, `review_neighbors`) · `wiki_supersede`.

## Liên quan
- [[Tool — Ingest & WiCER]] · [[Tool — Error Book (tự sửa lỗi)]] · [[A-MEM (Agentic Memory)]] · [[Mem0]]

## Cập nhật [2026-07-25]

## Cập nhật từ truy vấn (Reactive CEGAR)

> Câu hỏi: giải thích chi tiết hơn

**Fact đã pin:**
- [[Mem0]] đạt được 26% cải thiện tương đối trong chỉ số "LLM-as-a-Judge" so với OpenAI.
- [[Mem0]] với bộ nhớ đồ thị (graph memory) đạt điểm tổng thể cao hơn khoảng 2% so với cấu hình cơ sở.
- Mem0 giúp giảm 91% độ trễ p95 và tiết kiệm hơn 90% chi phí token so với phương pháp ngữ cảnh đầy đủ (full-context).

arXiv:2504.19413 (cs) 
 [Submitted on 28 Apr 2025] 
 Title: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory 
 Authors: Prateek Chhikara , Dev Khant , Saket Aryan , Taranjeet Singh , Deshraj Yadav 
 View a PDF of the paper titled Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory, by Prateek Chhikara and 4 other authors 
 View PDF HTML (experimental) Abstract: Large Language Models (LLMs) have demonstrated remarkable prowess in generating contextually coherent responses, yet their fixed context windows pose fundamental challenges for maintaining consistency over prolonged multi-session dialogues. We introduce Mem0, a scalable memory-centric architecture that addresses this issue by dynamically extracting, consolidating, and retrieving salient information from ongoing conversations. Building on this foundation, we further propose an enhanced variant that leverages graph-based memory representations to capture complex relational structures among conversational elements. Through comprehensive evaluations on LOCOMO benchmark, we systematically compare our approaches against six baseline categories: (i) established memory-augmented systems, (ii) [[Retrieval Augmented Generation]] (RAG) with varying chunk sizes and k-values, (iii) a full-context approach that processes the entire conversation history, (iv) an open-source memory solution, (v) a proprietary model system, and (vi) a dedicated memory management platform. Empirical results show that our methods consistently outperform all existing memory systems across four question categories: single-hop, temporal, [[Thuật toán — Multi-hop & Bandit|multi-hop]], and open-domain. Notably, Mem0 achieves 26% relative improvements in the LLM-as-a-Judge metric over OpenAI, while Mem0 with graph memory achieves around 2% higher overall score than the base configuration. Beyond accuracy gains, we also markedly reduce computational overhead compared to full-context method. In particular, Mem0 attains a 91% lower p95 latency and saves more than 90% token cost, offering a compelling balance between advanced reasoning capabilities and practical deployment constraints. Our findings highlight critical role of structured, persistent memory mechanisms for long-term conversational coherence, paving the way for more reliable and efficient LLM-driven AI agents. Subjects: Computation and Language (cs.CL) ; Artificial Intelligence (cs.AI) Cite as: arXiv:2504.19413 [cs.CL] (or arXiv:2504.19413v1 [cs.CL] for this version) https://doi.org/10.48550/arXiv.2504.19413 Focus to learn more arXiv-issued DOI via DataCite

Submission history 
 From: Prateek Chhikara [ view email ] 
 [v1] Mon, 28 Apr 2025 01:46:35 UTC (946 KB)