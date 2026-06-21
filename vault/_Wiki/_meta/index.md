---
type: moc
updated: 2026-06-21
---

# Index — Catalog wiki

> 57 trang. Đọc file này TRƯỚC khi query để tìm trang liên quan.

## Concepts

- [[A-MEM (Agentic Memory)]] — A-MEM (Agentic Memory, arXiv 2502.12110, NeurIPS 2025) là hệ thống bộ nhớ tự quản cho · coverage: low (1 nguồn)
- [[GraphRAG]] — GraphRAG = [[Retrieval_augmented_generation|RAG]] nhưng truy hồi trên một · coverage: medium (3 nguồn)
- [[Knowledge Graph]] — Knowledge base dùng mô hình dữ liệu đồ thị (node = thực thể: đối tượng/sự kiện/khái · coverage: medium (3 nguồn)
- [[LLM Wiki Pattern by Andrej Karpathy]] — Nguồn: [[2026-06-20_llm-wiki_GitHub]], 00_Inbox/2026-06-20_gist_LLM_Wiki_2.md · coverage: unsourced
- [[Mem0]] — Mem0 (arXiv 2504.19413) là kiến trúc bộ nhớ dài hạn cho AI agent, tập trung · coverage: low (1 nguồn)
- [[Personal Knowledge Management]] — PKM là quy trình một người thu thập – phân loại – lưu – tìm – chia sẻ kiến thức phục vụ · coverage: medium (2 nguồn)
- [[Retrieval Augmented Generation]] — RAG cho phép một [[Large_language_model|Large Language Model]] truy xuất và chèn thông tin · coverage: low (1 nguồn)
- [[Semantic Search]] — Tìm kiếm theo nghĩa thay vì khớp từ khoá (lexical). Hiểu *ý định* của người hỏi và ngữ · coverage: medium (2 nguồn)
- [[Vector Database]] — Cơ sở dữ liệu lưu embedding (vector) của dữ liệu trong không gian vector, dùng thuật toán · coverage: low (1 nguồn)

## Entities

- [[AI Hermes (Nous Research)]] — AI Hermes là hệ sinh thái mô hình + công cụ mã nguồn mở của Nous Research — sứ mệnh đưa · coverage: low (1 nguồn)
- [[Hermes 3 (LLM)]] — Hermes 3 là dòng LLM tổng quát của [[AI Hermes (Nous Research)]], fine-tune trên Llama · coverage: low (1 nguồn)
- [[Hermes Agent]] — Hermes Agent là AI agent tự cải thiện (self-improving) mã nguồn mở của · coverage: low (1 nguồn)

## Hướng dẫn

- [[Case 1 — ADD (khái niệm mới)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: — · sau: [[Case 2 — MERGE (nguồn khác bổ 
- [[Case 2 — MERGE (nguồn khác bổ sung)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 1 — ADD (khái niệm mới)]] · sau: [
- [[Case 3 — Re-ingest (ghi đè trang của nguồn)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 2 — MERGE (nguồn khác bổ sung)]] ·
- [[Case 4 — NOOP (tránh trùng lặp)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 3 — Re-ingest (ghi đè trang của ng
- [[Case 5 — Mâu thuẫn (thông tin trái nhau)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 4 — NOOP (tránh trùng lặp)]] · sau
- [[Case 6 — Supersede (claim cũ sai)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 5 — Mâu thuẫn (thông tin trái nhau
- [[Case 7 — Evolve (tự nối láng giềng)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 6 — Supersede (claim cũ sai)]] · s
- [[Case 8 — Propagation (lan toả sau update)]] — [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 7 — Evolve (tự nối láng giềng)]] ·
- [[Hướng dẫn — Lệnh & MCP tools]] — Tra cứu nhanh. Workflow đầy đủ ở [[Hướng dẫn — Sử dụng hằng ngày]].
- [[Hướng dẫn — Second Brain vận hành thế nào]] — [!abstract] Tóm tắt 1 câu
- [[Hướng dẫn — Sử dụng hằng ngày]] — [!tip] Vòng lặp 1 ngày
- [[Kiến trúc — Hai chế độ chạy]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Điểm dễ nhầm nhất của project.
- [[Kiến trúc — Luồng dữ liệu end-to-end]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Đi từ nguồn thô tới câu trả lời.
- [[Kiến trúc — Triết lý, 3 lớp & module]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]].
- [[Tham chiếu — Cấu hình & cài đặt]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]].
- [[Tham chiếu — Guardrails & Edge cases]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Những gì giữ hệ thống an toàn & không sập.
- [[Tool — Capture (nạp nguồn)]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `capture.py`, `office.py`.
- [[Tool — Dream (Nightly Dreaming)]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `dream`. Nền: [[Nightly Dr
- [[Tool — Ingest & WiCER]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `ingest()`.
- [[Tool — Lint & Hygiene]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `lint` (`LintReport`).
- [[Tool — Memory Evolution (tổng quan)]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Lõi v4.0, theo [[A-MEM (Agentic Memory)]] + 
- [[Tool — Truy hồi (Search, Query, Ask)]] — Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `search`/`query_context`/`

## Maps

- [[Bản đồ — Hướng dẫn sử dụng]] — MOC: điểm vào để học cách dùng "bộ não thứ hai". Bắt đầu từ trên xuống.
- [[Bản đồ — Kiến trúc kỹ thuật]] — MOC kỹ thuật: giải thích toàn bộ tool ở mức module/hàm. Dành cho người muốn hiểu sâu
- [[Bản đồ — Quản lý tri thức]] — MOC: bản đồ về cách *tổ chức & truy hồi tri thức cá nhân*, và vì sao dự án chọn LLM-Wiki.
- [[Bản đồ — RAG và Truy hồi]] — MOC (Map of Content): trang điều hướng gom mọi trang về *truy hồi tăng cường sinh* và

## Note

- [[AutoGPT]] — AutoGPT (bởi Significant-Gravitas) là một trong những nền tảng AI Agent tự trị (Autonomous · coverage: low (1 nguồn)
- [[Awesome LLM Knowledge Bases]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg.md` · coverage: low (1 nguồn)
- [[Cloud Automation (Zero-Cost)]] — Cloud Automation (Zero-Cost) là giải pháp đưa các tác vụ tự động hóa của Second Brain (như · coverage: unsourced
- [[ECC (Agent Harness System)]] — ECC (phát triển bởi *affaan-m*) là một "hệ điều hành" (Harness/Operator System) dành riêng · coverage: low (1 nguồn)
- [[Gemini API Free Tier]] — Gemini API Free Tier là chương trình miễn phí của Google cho phép sử dụng các mô hình Gemi · coverage: unsourced
- [[Learning Layers (LLM Wiki)]] — Learning Layers (Lớp Học tập/Mastery Systems) là một khái niệm nâng cao giúp biến hệ thống · coverage: unsourced
- [[LLM Router (Cost Optimization)]] — LLM Router (Bộ định tuyến Mô hình) là một chiến lược tối ưu chi phí cốt lõi trong kiến trú · coverage: unsourced
- [[LLM Wiki App (lucasastorian)]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc.md` · coverage: low (1 nguồn)
- [[LLM Wiki App (nashsu)]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md` · coverage: low (1 nguồn)
- [[Nightly Dreaming (LLM Wiki)]] — Nightly Dreaming (Ngủ mơ hàng đêm) là một cơ chế tự động hóa bậc cao trong kiến trúc [[LLM · coverage: low (1 nguồn)
- [[OpenHermes (Dataset)]] — OpenHermes (Tiêu biểu là phiên bản OpenHermes 2.5) là một tập dữ liệu (dataset) và chuỗi m · coverage: low (1 nguồn)
- [[SOTA Second Brain v3.0]] — SOTA Second Brain v3.0 là bản thiết kế nâng cấp toàn diện dựa trên triết lý [[LLM Wiki Pat · coverage: unsourced
- [[Tong-quan-ve-MCP-Second-Brain]] — Hệ thống MCP secondbrain của tôi có những công cụ gì và phân biệt chúng như thế nào? · coverage: unsourced
- [[Two-Vault Model (LLM Wiki)]] — Two-Vault Model (Mô hình Hai Hầm chứa) hay còn gọi là Separation of Concerns, là một giải  · coverage: unsourced
- [[Understand-Anything (Graph Tool)]] — Understand-Anything (bởi Egonex-AI) là một công cụ phân tích tự động, giúp chuyển đổi bất  · coverage: low (1 nguồn)
- [[Wiki Compiler]] — Wiki Compiler (Trình biên dịch Wiki) là một cách gọi khác, mang tính kỹ thuật và thực thi  · coverage: medium (3 nguồn)
- [[Wiki Compiler App (atomicstrata)]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T.md` · coverage: low (1 nguồn)
- [[Wiki Compiler App (ussumant)]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud.md` · coverage: low (1 nguồn)
- [[Wiki Compiler App (zhangpelf)]] — Nguồn: `00_Inbox/2026-06-20_GitHub_-_zhangpelfwiki-compiler_GitHub.md` · coverage: low (1 nguồn)
