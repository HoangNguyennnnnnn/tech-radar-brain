---
aliases:
- LLM Wiki
- LLM-Wiki
- Karpathy LLM Wiki
source_count: 5
sources:
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- 00_Inbox\2026-06-20_gist_LLM_Wiki.md
status: draft
summary: 'Pattern (Karpathy): LLM biên dịch kiến thức MỘT LẦN vào wiki markdown liên
  kết chéo rồi giữ cập nhật, thay vì RAG tra-cứu-lại mỗi query.'
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# LLM Wiki Pattern by Andrej Karpathy

**Nguồn:** [[2026-06-20_llm-wiki_GitHub]], 00_Inbox/2026-06-20_gist_LLM_Wiki_2.md

"[[Large Language Model|LLM]] Wiki" là một mô hình xây dựng hệ thống [[Personal Knowledge Management]] (Second Brain) bằng cách sử dụng AI (LLM) làm "thủ thư" thay vì chỉ dùng công nghệ [[Retrieval Augmented Generation|RAG]] truyền thống. 

Mô hình này chia làm 3 thành phần chính:
1. [[Wiki Compiler]]: Cơ chế biên dịch lõi và so sánh với RAG.
2. [[Nightly Dreaming (LLM Wiki)]]: AI tự suy nghĩ ban đêm, tạo tri thức mới.
3. [[Learning Layers (LLM Wiki)]]: Tự tạo Flashcards để rèn luyện trí não.

## Triết lý
Công việc nhàm chán nhất của việc giữ một kho kiến thức không phải là đọc hay suy nghĩ, mà là **bảo trì** (bookkeeping): cập nhật link, sửa mâu thuẫn, tóm tắt lại. Con người thường bỏ cuộc vì việc bảo trì quá mệt, nhưng AI thì không bao giờ chán. 
- Con người: Tìm nguồn, đặt câu hỏi, định hướng.
- AI: Làm tất cả phần còn lại.

## Các Bản Triển Khai Thực Tế và Công Cụ (Implementations)
Dựa trên triết lý này, cộng đồng đã phát triển các ứng dụng và kho công cụ để tự động hóa hoàn toàn quy trình:
- [[LLM Wiki App (nashsu)]]: Ứng dụng Desktop đa nền tảng với giao diện đồ họa 3 cột, Graph View, Vector Search và Chrome Clipper. Nhấn mạnh vào 2-step Ingest và Insights.
- [[LLM Wiki App (lucasastorian)]]: Phiên bản open-source tập trung mạnh vào **sự duy trì tự động (autonomous maintenance)** qua "Claude Routine" định kỳ và MCP.
- [[Awesome LLM Knowledge Bases]]: Danh sách tổng hợp tất cả các hệ sinh thái công cụ hỗ trợ xây dựng [[Personal Knowledge Management|PKM]] với LLM (từ trình Parser, Compiler đến RAG và Viewer).
- **[[Wiki Compiler]]**: Các trình biên dịch biến tài liệu thô thành Wiki được liên kết chặt chẽ (VD: [[Wiki Compiler App (ussumant)]], [[Wiki Compiler App (atomicstrata)]], [[Wiki Compiler App (zhangpelf)]]). Đặc biệt có cơ chế [[Nightly Dreaming (LLM Wiki)]] tự động sinh tri thức.

## Liên quan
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
- [[Tong-quan-ve-MCP-Second-Brain]]
- [[LlamaIndex]]
- [[GLM 5.2 vs. Opus]]
- [[Augmentation (LLM)]]
- [[LLM-as-Judge Evaluation]]
- [[Self-RAG]]
- [[AI Hermes (Nous Research)]]

## Cập nhật [2026-07-24]

LLM Wiki Pattern by Andrej Karpathy là một phương pháp xây dựng [[Knowledge base|cơ sở tri thức]] cá nhân (personal knowledge bases) sử dụng các [[Large Language Model]] thay vì phương pháp [[Retrieval Augmented Generation]] truyền thống.

## Ý tưởng cốt lõi
Khác với RAG truyền thống — nơi LLM phải tìm kiếm và tổng hợp lại từ đầu các đoạn dữ liệu thô trên mỗi câu hỏi mà không có sự tích lũy — LLM Wiki Pattern by Andrej Karpathy vận hành thông qua việc LLM liên tục xây dựng và duy trì một [[Knowledge base]] dưới dạng các tệp markdown có liên kết chéo ([[Obsidian (software)]]).
- **Nguồn thô (Raw sources):** Bộ sưu tập tài liệu gốc (bài báo, tài liệu, tệp dữ liệu) được giữ nguyên vẹn, đóng vai trò là nguồn chân lý.
- **Wiki:** Thư mục gồm các tệp markdown do LLM tự động tạo và quản lý (tóm tắt, trang thực thể, trang khái niệm, so sánh, tổng hợp).
- **Lược đồ (Schema):** Tệp cấu hình hướng dẫn LLM cách cấu trúc wiki, quy ước và quy trình làm việc (ví dụ: file `CLAUDE.md` hoặc `AGENTS.md`).

## Các thao tác chính (Operations)
- **Ingest (Nạp dữ liệu):** LLM đọc nguồn mới, thảo luận với người dùng, viết trang tóm tắt, cập nhật [[Wiki Index]], cập nhật các trang thực thể/khái niệm liên quan và ghi log. Một nguồn đơn lẻ có thể ảnh hưởng đến 10-15 trang wiki.
- **Query (Truy vấn):** Đặt câu hỏi dựa trên wiki, LLM tìm kiếm các trang liên quan, đọc và tổng hợp câu trả lời kèm trích dẫn. Các câu trả lời có giá trị có thể được lưu ngược lại vào wiki.
- **Lint (Kiểm tra sức khỏe):** Định kỳ yêu cầu LLM rà soát mâu thuẫn giữa các trang, các tuyên bố lỗi thời, trang mồ côi (orphan pages) hoặc các khoảng trống dữ liệu.

## Indexing và Logging
- **`index.md`:** Danh mục hướng nội dung của toàn bộ wiki, được LLM cập nhật sau mỗi lần ingest để tránh phải phụ thuộc hoàn toàn vào hệ thống RAG dựa trên embedding.
- **`log.md`:** Bản ghi nhật ký theo trình tự thời gian (append-only) ghi lại các hoạt động ingest, query và lint.

Xem thêm các công cụ hỗ trợ và phương pháp vận hành tại [[Hướng dẫn — Second Brain vận hành thế nào]], [[Tool — Capture (nạp nguồn)]], [[Tool — Ingest & WiCER]], [[Tool — Lint & Hygiene]].

## Cập nhật [2026-07-24]

LLM Wiki Pattern by Andrej Karpathy (hay còn gọi là workflow KB dựa trên LLM theo Andrej Karpathy) định nghĩa một mô hình vận hành tri thức cá nhân và hệ thống, trở nên viral qua bài đăng trên mạng xã hội vào tháng 4/2026 với hơn 1.7 triệu lượt xem. 

Mô hình này xoay quanh chu trình: Dữ liệu thô từ nhiều nguồn được thu thập, sau đó được LLM biên dịch thành các trang wiki định dạng Markdown liên kết chéo (`.md`), tiếp tục được vận hành bởi các công cụ dòng lệnh (CLI) và agent LLM để hỏi đáp, linting và nâng cấp wiki tăng dần, toàn bộ kết quả có thể trực quan hóa và xem trực tiếp trên [[Obsidian (software)]]. Người dùng hiếm khi phải viết hoặc chỉnh sửa wiki thủ công — đây là lãnh địa tự trị của LLM.

Vòng đời chuẩn của workflow bao gồm:
1. **[[Tool — Capture (nạp nguồn)]] / Ingest**: Chuyển đổi các nguồn dữ liệu thô (web, PDF, tài liệu) thành Markdown sạch.
2. **Wiki Compilation**: Tổng hợp và cấu trúc hóa các mảnh Markdown thành hệ thống wiki liên kết chặt chẽ.
3. **[[Tool — Lint & Hygiene]] / Linting**: Kiểm tra tính nhất quán, phát hiện liên kết hỏng, trang mồ côi hoặc lỗ hổng bao phủ tri thức.
4. View / Đọc và điều hướng (ví dụ trên [[Obsidian (software)]] hoặc các [[IDE & Viewers]]).
5. **[[Tool — Truy hồi (Search, Query, Ask)]] / Query**: Truy vấn tự nhiên, [[Semantic Search|tìm kiếm ngữ nghĩa]] và RAG.
6. **[[Tool — Memory Evolution (tổng quan)]] / Enhance**: Tự động cải tiến, cập nhật và mở rộng [[Knowledge base]].

Hệ sinh thái công cụ hỗ trợ mô hình này bao gồm các framework và thư viện mã nguồn mở chuyên biệt như `karpathy-kb-template`, `wiki-compiler`, và `kb-lint`, kết hợp chặt chẽ với các xu hướng [[Personal Knowledge Management]], [[Retrieval Augmented Generation]], và [[AI Agent]].

Xem thêm liên quan: [[Hướng dẫn — Second Brain vận hành thế nào]], [[Zettelkasten]], [[Two-Vault Model (LLM Wiki)]].

## Cập nhật [2026-07-24]

LLM Wiki Pattern by Andrej Karpathy là một mô hình thiết kế hệ thống tri thức do Andrej Karpathy đề xuất, chuyển trọng tâm xử lý từ thời điểm truy vấn (query time) sang thời điểm biên dịch (compile time). 

Thay vì phương pháp RAG truyền thống (lấy các đoạn văn bản thô lặp đi lặp lại và yêu cầu mô hình tái tạo mối quan hệ cho mỗi câu hỏi), LLM Wiki Pattern by Andrej Karpathy thực hiện:
1. Biến các tài liệu thô thành các trang wiki có định kiểu, liên kết chặt chẽ (`...`) kèm theo trích dẫn, metadata và trạng thái kiểm duyệt ngay từ bước biên dịch.
2. Các truy vấn, gói ngữ cảnh (context packs), tệp xuất và công cụ MCP sẽ hoạt động trực tiếp trên cấu trúc tri thức đã biên dịch này.

Công cụ tiêu biểu hiện thực hóa pattern này là [[atomicstrata/llm-wiki-compiler]]. Mô hình này giúp tri thức có tính tích lũy (compounding): các khái niệm trùng lặp giữa các nguồn được gộp chung thành một trang, các câu trả lời đã lưu trở thành ngữ cảnh tương lai, các trang cũ được phát hiện và sửa chữa, giúp [[AI Agent]] tiêu thụ một gói bằng chứng ổn định thay vì đọc lại các tệp thô từ đầu.

## Cập nhật [2026-07-24]

LLM Wiki Pattern by Andrej Karpathy là một phương pháp luận và kiến trúc xây dựng [[Knowledge base|cơ sở tri thức]] cá nhân (personal knowledge bases) do Andrej Karpathy đề xuất. Khác với [[Retrieval Augmented Generation]] (RAG) truyền thống — nơi hệ thống tìm kiếm các đoạn văn bản thô từ tập tài liệu mỗi khi có câu hỏi và bắt LLM phải tổng hợp lại từ đầu — mô hình này sử dụng LLM để **tăng trưởng và duy trì một wiki cá nhân liên tục (persistent, compounding wiki)**.

## Ý tưởng cốt lõi
- **Tích lũy thay vì truy xuất từ đầu**: Thay vì chỉ index tài liệu để tìm kiếm thời gian thực, LLM sẽ đọc nguồn mới, trích xuất thông tin, cập nhật các trang entity/concept, ghi nhận mâu thuẫn và củng cố hệ thống [[Knowledge base]] theo thời gian.
- **Phân công lao động**: Con người đóng vai trò định hướng, lựa chọn nguồn, khám phá và đặt câu hỏi; LLM thực hiện công việc lập "sổ sách" tẻ nhạt như tóm tắt, liên kết chéo ([[Wiki Compiler]]), cập nhật, và dọn dẹp.
- **[[Obsidian (software)|Obsidian]] như một IDE**: Người dùng thường sử dụng [[Obsidian (software)]] kết hợp với LLM Agent (như Claude Code, OpenAI Codex) để vừa trò chuyện cập nhật wiki, vừa quan sát trực quan biểu đồ liên kết (`Graph View`).

## Kiến trúc 3 tầng
1. **Raw sources**: Bộ sưu tập tài liệu nguồn tĩnh (bài báo, PDF, ghi chú) đóng vai trò là nguồn sự thật duy nhất (source of truth), LLM chỉ đọc chứ không sửa đổi.
2. **The wiki**: Thư mục chứa các tệp Markdown do LLM tạo ra bao gồm các bản tóm tắt, trang khái niệm, trang thực thể và các phép so sánh.
3. **The schema**: Tệp cấu hình quy tắc (ví dụ: `CLAUDE.md` hoặc `AGENTS.md`) định nghĩa cấu trúc wiki, quy ước và luồng công việc cho LLM.

## Các hoạt động vận hành chính
- **Ingest**: Nạp nguồn mới, LLM đọc, thảo luận với người dùng, cập nhật trang tóm tắt, cập nhật hàng loạt trang liên quan và ghi log.
- **Query**: Đặt câu hỏi dựa trên wiki, LLM tìm kiếm các trang liên quan, tổng hợp câu trả lời có trích dẫn. Các câu trả lời có giá trị cao có thể được lưu ngược lại vào wiki.
- **Lint**: Kiểm tra sức khỏe định kỳ của wiki nhằm phát hiện mâu thuẫn, thông tin lỗi thời, trang mồ côi (orphan pages) hoặc thiếu liên kết chéo.

## Theo dõi và Chỉ mục
- [[Wiki Index]]: Danh mục nội dung theo chủ đề giúp LLM điều hướng mà không cần cơ sở hạ tầng vector RAG phức tạp ở quy mô vừa.
- [[Wiki Log]]: Bản ghi nhật ký theo thời gian (append-only) ghi lại các thao tác ingest, query, lint để nắm bắt lịch sử tiến hóa của wiki.

Xem thêm: [[Tool — Capture (nạp nguồn)]], [[Tool — Truy hồi (Search, Query, Ask)]], [[Tool — Lint & Hygiene]], Memex (Vannevar Bush).

## Cập nhật [2026-07-24]

Nguồn bổ sung: LLM Wiki gist của Karpathy mô tả ý tưởng dùng LLM để xây dựng và duy trì wiki cá nhân tự động. Source raw được compile thành các trang wiki có liên kết chéo, tương tự Wikipedia. Trích lại từ gist gốc trên GitHub.