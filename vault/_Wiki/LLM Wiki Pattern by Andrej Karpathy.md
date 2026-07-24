---
aliases:
- LLM Wiki
- LLM-Wiki
- Karpathy LLM Wiki
source_count: 6
sources:
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- 00_Inbox\2026-06-20_gist_LLM_Wiki.md
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
summary: 'Pattern (Karpathy): LLM biên dịch kiến thức MỘT LẦN vào wiki markdown liên
  kết chéo rồi giữ cập nhật, thay vì RAG tra-cứu-lại mỗi query.'
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

**Nguồn:** [[2026-06-20_llm-wiki_GitHub]], 2026-06-20_gist_LLM_Wiki_2.md
**Type:** concept
**Aliases:** [Karpathy LLM Wiki, AI-Maintained Knowledge Base, LLM-Wiki]
**Summary:** Khái niệm cốt lõi do Andrej Karpathy đề xuất, trong đó LLM agent tự động xây dựng và duy trì một hệ thống tri thức markdown cấu trúc thay vì dùng RAG truyền thống.

"LLM Wiki" (hay workflow KB dựa trên LLM theo Andrej Karpathy) là một mô hình kiến trúc phần mềm và quản lý tri thức cá nhân [[Personal Knowledge Management]] (Second Brain) sử dụng các [[Large Language Model|LLM]] làm "thủ thư" tự động, được công bố và trở nên viral vào tháng 04/2026 với hơn 1.7 triệu lượt xem trên mạng xã hội.

Thay vì phụ thuộc vào phương pháp [[Retrieval Augmented Generation|Retrieval Augmented Generation (RAG)]] truyền thống với độ phức tạp cao — nơi hệ thống phải tìm kiếm và tổng hợp lại từ đầu các đoạn dữ liệu thô trên mỗi câu hỏi mà không có sự tích lũy — LLM Wiki Pattern chuyển trọng tâm xử lý từ thời điểm truy vấn (query time) sang thời điểm biên dịch (compile time). LLM hoạt động như một "trình biên dịch" để liên tục xây dựng, củng cố và duy trì một [[Knowledge base|cơ sở tri thức]] dưới dạng các tệp markdown có liên kết chéo chặt chẽ, có thể trực quan hóa trực tiếp trên [[Obsidian (software)]].

## Triết lý cốt lõi
- **Bảo trì tự động (Bookkeeping):** Công việc nhàm chán nhất của việc giữ một kho kiến thức không phải là đọc hay suy nghĩ, mà là bảo trì (cập nhật link, sửa mâu thuẫn, tóm tắt lại). Con người thường bỏ cuộc vì việc bảo trì quá mệt, nhưng AI thì không bao giờ chán.
  - *Con người:* Tìm nguồn, đặt câu hỏi, định hướng.
  - *AI:* Làm tất cả phần việc bảo trì tẻ nhạt còn lại. Người dùng hiếm khi phải viết hoặc chỉnh sửa wiki thủ công — đây là lãnh địa tự trị của LLM.
- **Tính tích lũy (Compounding):** Thay vì chỉ index tài liệu để tìm kiếm thời gian thực, tri thức trong LLM Wiki có tính tích lũy theo thời gian. Các khái niệm trùng lặp giữa các nguồn được gộp chung thành một trang, các câu trả lời đã lưu trở thành ngữ cảnh tương lai, các trang cũ được phát hiện và sửa chữa, giúp [[AI Agent]] tiêu thụ một gói bằng chứng ổn định thay vì đọc lại các tệp thô từ đầu.

## Kiến trúc ba lớp (Three-Layer Architecture)
Hệ thống được tổ chức thành các thư mục rõ ràng nhằm phân tách rõ nguồn dữ liệu, tri thức đã qua xử lý và quy tắc vận hành:
- **Layer 1: Raw Sources (`raw/`):** Kho chứa tài liệu nguồn tĩnh, bất biến (immutable) như bài báo, PDF, ghi chú, mã nguồn, tập dữ liệu, hình ảnh. LLM chỉ đọc chứ không bao giờ chỉnh sửa các file này, đóng vai trò là nguồn chân lý duy nhất (source of truth).
- **Layer 2: The Wiki (`wiki/`):** Không gian chứa các trang markdown do LLM tự động sinh ra và duy trì, bao gồm các trang Khái niệm (Concept Pages), Thực thể (Entity Pages), bản tóm tắt nguồn, và các trang so sánh. Thư mục này luôn đi kèm danh mục hướng nội dung [[Wiki Index]] (`wiki/index.md`) và nhật ký vận hành [[Wiki Log]] (`wiki/log.md`). Người dùng có thể xem trực quan qua [[Obsidian (software)]] (Graph View) hoặc các [[IDE & Viewers]].
- **Layer 3: The Schema (`CLAUDE.md` hoặc `AGENTS.md`):** File cấu hình quan trọng nhất định nghĩa cấu trúc wiki, quy tắc đặt tên, template, quy ước và quy trình vận hành cho LLM agent.

## Ba thao tác vận hành chính (Operations)
Vòng đời chuẩn của workflow bao gồm các hoạt động được thực thi bởi CLI hoặc Agent:
1. **Ingest (Nạp dữ liệu):** Sử dụng [[Tool — Capture (nạp nguồn)]] hoặc [[Tool — Ingest & WiCER]]. Khi đưa nguồn mới vào `raw/`, LLM sẽ đọc hiểu, thảo luận với người dùng, viết trang tóm tắt trong `wiki/sources/`, cập nhật hàng loạt trang liên quan (một nguồn đơn lẻ có thể ảnh hưởng đến 10-15 trang wiki), đồng thời cập nhật [[Wiki Index]] và ghi nhật ký.
2. **Query (Truy vấn):** Sử dụng [[Tool — Truy hồi (Search, Query, Ask)]] kết hợp [[Semantic Search|tìm kiếm ngữ nghĩa]]. Đặt câu hỏi dựa trên wiki, LLM tìm kiếm các trang liên quan thông qua [[Wiki Index]] thay vì quét toàn bộ dữ liệu thô, đọc và tổng hợp câu trả lời kèm trích dẫn. Các câu trả lời có giá trị cao có thể được lưu ngược lại vào wiki để làm giàu tri thức.
3. **Lint (Kiểm tra sức khỏe):** Sử dụng [[Tool — Lint & Hygiene]]. Định kỳ yêu cầu LLM rà soát toàn bộ hệ thống nhằm phát hiện mâu thuẫn giữa các trang, các tuyên bố lỗi thời (stale claims), trang mồ côi (orphan pages), liên kết hỏng hoặc các khoảng trống dữ liệu cần bổ sung.

## Các thành phần chính của mô hình
Mô hình này chia làm 3 thành phần chức năng chính:
1. [[Wiki Compiler]]: Cơ chế biên dịch lõi biến tài liệu thô thành Wiki được liên kết chặt chẽ và so sánh với RAG.
2. [[Nightly Dreaming (LLM Wiki)]]: Cơ chế AI tự suy nghĩ ban đêm, rà soát và tự động sinh tri thức mới từ các liên kết ngầm.
3. [[Learning Layers (LLM Wiki)]]: Tự động tạo Flashcards từ hệ thống Wiki để rèn luyện trí não cho người dùng.
4. [[Two-Vault Model (LLM Wiki)]]: Mô hình phân tách không gian lưu trữ giữa ghi chú cá nhân của con người và tri thức do AI quản lý.

## Các Bản Triển Khai Thực Tế và Công Cụ (Implementations)
Dựa trên triết lý này, cộng đồng đã phát triển các ứng dụng và kho công cụ để tự động hóa hoàn toàn quy trình:
- **[[LLM Wiki App (nashsu)]]:** Ứng dụng Desktop đa nền tảng với giao diện đồ họa 3 cột, Graph View, Vector Search và Chrome Clipper. Nhấn mạnh vào 2-step Ingest và Insights.
- **[[LLM Wiki App (lucasastorian)]]:** Phiên bản open-source tập trung mạnh vào sự duy trì tự động (autonomous maintenance) qua "Claude Routine" định kỳ và MCP.
- **[[Awesome LLM Knowledge Bases]]:** Danh sách tổng hợp tất cả các hệ sinh thái công cụ hỗ trợ xây dựng [[Personal Knowledge Management|PKM]] với LLM (từ trình Parser, Compiler đến RAG và Viewer).
- **Các trình biên dịch chuyên biệt:** Biến tài liệu thô thành Wiki liên kết chặt chẽ, tiêu biểu như [[Wiki Compiler App (ussumant)]], [[Wiki Compiler App (atomicstrata)]] (với công cụ nổi bật [[atomicstrata/llm-wiki-compiler]]), và [[Wiki Compiler App (zhangpelf)]].

## Liên quan
- [[Hướng dẫn — Second Brain vận hành thế nào]]
- [[Zettelkasten]]
- [[Claude Code]]
- [[QMD (Local Search Engine)]]
- [[Tong-quan-ve-MCP-Second-Brain]]
- [[Generation-time correction (LLM)]]
- [[LCLM (Latent Context Language Models)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[LLMLingua]]
- [[Hallucination (LLM)]]
- [[A-MEM (Agentic Memory)]]
- [[Long-Context Language Model Inference]]
- [[LM vs LM]]
- [[Thuật toán — Radar Concept Auto-Builder]]
- [[LLM Serving]]
- [[Long-Term Memory (AI)]]
- [[Frontier LLMs]]
- [[Self-verification (LLM)]]
- [[LangChain]]
- [[vLLM]]
- [[Knowledge Integration (AI)]]
- [[LlamaIndex]]
- [[GLM 5.2 vs. Opus]]
- [[Augmentation (LLM)]]
- [[LLM-as-Judge Evaluation]]
- [[Self-RAG]]
- [[AI Hermes (Nous Research)]]
- [[Tool — Memory Evolution (tổng quan)]]