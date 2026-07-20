---
type: note
created: 2026-06-22
tags: [type/note]
status: draft
confidence: low
---

# Todo List của hệ thống Second Brain

## Đang chờ xử lý (Pending)
- [ ] (Tuỳ chọn) Bù capture cho 8 nguồn URL `alphaxiv.org`/HuggingFace đang "untraceable" ở các trang RAG.
- [ ] (Để nguyên) 13 note inbox còn lại là off-mission/junk/redundant (2 lộ trình Crypto, daily note/
      Untitled/Bao_cao/Todo_Plugins, nguồn 2 trang đã xoá ECC+Understand-Anything, 4 nguồn LLM-Wiki đã
      có trang, GraphRAG_v1 đã gộp v2, Embedding Cache rỗng) → không ingest.

## Hoàn thành (Done)
- [x] Ingest backlog on-mission còn lại theo cách **Karpathy** (inline grounded link, dùng tools):
      merge [[GraphRAG]] (kiến trúc 4 bước, +1 nguồn) + 5 concept mới ([[Community structure]],
      [[Named entity recognition]], [[Leiden algorithm]], [[Ontology (information science)]],
      [[Knowledge base]]) → autolink --semantic quét cross-ref → lint 0 broken.
- [x] Tool mới `sb wiki autolink [--semantic] [--apply]`: quét cả vault gắn [[link]] cho mention chưa
      nối (alias-aware); `--semantic` = cổng cosine chống đồng âm (0 token). Áp 14 link, lint sạch.
- [x] Cải tiến `wiki_save`: Auto-linker từ Exact Match → **Fuzzy Match** — xử lý viết tắt
      (AI ↔ Artificial Intelligence, qua acronym) + ký hiệu (`&` ↔ `and`). `resolve_action` dùng
      `resolve_link_target` → không tạo trang trùng. (test_wiki: norm_name/acronym/symbol_variant)
- [x] Cải tiến `wiki_save`: đọc **Alias** trong frontmatter (`aliases:`) → link `[[AI]]` tự quy về
      trang đích; lint/check_links alias-aware (không báo broken). `write_page`/`save_page`/MCP nhận `aliases`.
- [x] Xử lý bài chưa phân loại trong `00_Inbox` (phần on-mission): ingest 7 trang concept nền
      ([[Large Language Model]], [[Transformer (deep learning)]], [[Cosine similarity]],
      [[Prompt engineering]], [[Spaced repetition]], [[Forgetting curve]], [[Obsidian (software)]])
      + nối vào 2 MOC. **Bỏ qua** (có chủ đích): lộ trình Crypto, daily note/Untitled/Bao_cao (rác),
      nguồn của 2 trang vừa xoá (ECC, Understand-Anything).
- [x] Dọn 6 trang cũ/lệch-mission (SOTA v3.0, Cloud Automation, Gemini Free Tier, LLM Router, ECC,
      Understand-Anything) + vá 12 link inbound → lint 0 broken.
- [x] Sửa lỗi link mồ côi cho bài `Genetic and Evolutionary Algorithms` và `Symbolic AI`.
- [x] Chạy `wiki_dream` để gom 5 bài weak-ties thành một trang `Wiki Compiler Implementations (Insight)`.
