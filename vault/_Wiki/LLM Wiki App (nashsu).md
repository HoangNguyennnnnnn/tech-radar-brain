---
source_count: 3
sources:
- 00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md
- '[[2026-06-21_httpsrawgithubusercontentcomnashsullm_wi|2026-06-21 httpsrawgithubusercontentcomnashsullm
  wi]]'
- '[[2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr|2026-06-20 GitHub - nashsullm
  wiki LLM Wiki is a cr]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# LLM Wiki App (nashsu)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md`

**[[Large Language Model|LLM]] Wiki App** là một ứng dụng Desktop đa nền tảng (macOS, Windows, Linux) mã nguồn mở, được xây dựng dựa trên lý thuyết của [[LLM Wiki Pattern by Andrej Karpathy|LLM Wiki Pattern]]. Ứng dụng này tự động hóa việc biến các tài liệu của bạn thành một [[Knowledge base|cơ sở tri thức]] ([[Knowledge base]]) có tổ chức, liên kết chặt chẽ.

## Điểm khác biệt so với Bản gốc (Pattern của Karpathy)
Thay vì chỉ là một bản thiết kế trừu tượng dùng CLI, dự án này đã phát triển thành một ứng dụng hoàn chỉnh với giao diện 3 cột và nhiều tính năng mở rộng:

1. **Thêm `purpose.md`**: Ngoài `schema.md` (quy tắc cấu trúc), ứng dụng thêm `purpose.md` để định nghĩa mục tiêu, câu hỏi trọng tâm và phạm vi nghiên cứu của wiki.
2. **Two-Step [[Chain-of-Thought]] Ingest**: Quá trình nạp dữ liệu (Ingest) được chia làm 2 bước rõ ràng để tăng chất lượng:
   - *Bước 1 (Phân tích)*: Đọc nguồn, trích xuất entities, concepts, và phát hiện mâu thuẫn.
   - *Bước 2 (Tạo)*: Viết các file wiki, cập nhật `index.md`, `log.md`.
   - Có cơ chế cache SHA256 để bỏ qua các file không thay đổi.
3. **Async Review System**: Hệ thống duyệt không đồng bộ, LLM tự động gắn cờ các nội dung cần con người kiểm tra (nhân lực can thiệp mà không làm nghẽn tiến trình Ingest).

## Tính năng Nổi bật (Key Features)
- **[[Knowledge Graph]] & [[Community structure|Community Detection]]**: 
  - Mô hình đánh giá độ liên quan 4 tín hiệu (Direct link, Source overlap, Adamic-Adar, Type affinity).
  - Sử dụng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] **Louvain** để tự động gộp cụm các mảng kiến thức.
- **Graph Insights**: Tự động phân tích biểu đồ để tìm ra các "Surprising Connections" (liên kết bất ngờ) và "Knowledge Gaps" (các điểm mù kiến thức, trang mồ côi).
- **Deep Research**: 
  - Tích hợp tìm kiếm web (Tavily, SerpApi, SearXNG). Khi phát hiện lỗ hổng kiến thức, LLM có thể tự động tạo query, tìm kiếm, tổng hợp và nạp (ingest) lại kết quả vào wiki.
- **Vector [[Semantic Search]]**: Hỗ trợ [[Semantic Search|tìm kiếm theo ngữ nghĩa]] thông qua [[Vector Database|LanceDB]] (tùy chọn) bên cạnh tìm kiếm từ khóa truyền thống (Tokenized search).
- **API & MCP Server**: Tích hợp sẵn Local HTTP API và MCP Server (cổng 19828) cho phép các AI Agents khác (như Claude Code) tương tác trực tiếp với wiki.
- **[[Multimodal AI|Multimodal]] & Multi-format**: Hỗ trợ bóc tách hình ảnh từ PDF, parse DOCX, PPTX, Excel, và có cả **Chrome Web Clipper** để lưu thẳng trang web vào wiki.

## Liên quan
- [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]]
- [[Compilation Gap]]
- [[LlamaIndex]]
- [[Learning Layers (LLM Wiki)]]
- [[IDE & Viewers]]
- [[Wiki Compiler App (ussumant)]]
- [[Nightly Dreaming (LLM Wiki)]]
- [[Wiki Compiler]]
- [[Awesome LLM Knowledge Bases]]
- [[GLM 5.2 vs. Opus]]
- [[Wiki Compiler Implementations (Insight)]]

## Cập nhật [2026-07-24]

LLM Wiki App (nashsu) là một ứng dụng máy tính để bàn đa nền tảng mã nguồn mở, hiện thực hóa và mở rộng [[LLM Wiki Pattern by Andrej Karpathy]]. Ứng dụng này tự động đọc tài liệu nguồn, xây dựng một [[Knowledge base]] (kho tri thức) có cấu trúc liên kết chặt chẽ bằng [[Large Language Model]] và duy trì tính cập nhật theo thời gian thay vì dùng phương pháp [[Retrieval Augmented Generation]] truyền thống (luôn tìm kiếm và trả lời từ đầu).

## Kiến trúc và Các tính năng cốt lõi

Ứng dụng kế thừa nền tảng cốt lõi từ[[LLM Wiki Pattern by Andrej Karpathy]] gồm 3 lớp ([[Kiến trúc — Triết lý, 3 lớp & module]]), 3 thao tác cốt lõi, cùng cú pháp wikilink và tương thích hoàn toàn với [[Obsidian (software)]]. Ngoài ra, hệ thống tích hợp các cải tiến sau:

- **[[Purpose.md]] (Linh hồn của Wiki):** Khác với Schema (rules & config) định nghĩa quy tắc cấu trúc, `purpose.md` xác định mục tiêu, các câu hỏi trọng tâm, phạm vi nghiên cứu và luận điểm tiến hóa của wiki, được LLM đọc trong mọi lần nạp và truy vấn.
- **Quy trình nạp tài liệu CoT 2 bước (Two-Step [[Chain-of-Thought]] Ingest):** Chia nhỏ quá trình nạp thành Bước 1 (Phân tích thực thể, tranh luận, mâu thuẫn) và Bước 2 (Tạo file wiki, tóm tắt nguồn với frontmatter `sources[]`, cập nhật [[Wiki Index]] và `overview.md`).
- **Tối ưu hóa nạp tài liệu:** Hỗ trợ SHA256 incremental cache, hàng đợi nạp tuần tự có khả năng phục hồi sau sự cố, nhập thư mục đệ quy và tự động theo dõi thư mục nguồn.
- **Mô hình độ liên quan 4 tín hiệu (4-Signal Relevance Model):** Kết hợp liên kết trực tiếp (wikilinks, trọng số 3.0), chồng chéo nguồn (`sources[]`, trọng số 4.0), [[Adamic-Adar]] (1.5) và ái lực loại trang (1.0).
- **Phát hiện cộng đồng Louvain ([[Leiden algorithm]] / Louvain):** Tự động phát hiện các cụm tri thức độc lập dựa trên cấu trúc liên kết đồ thị, kèm theo chấm điểm độ gắn kết (cohesion scoring).
- **Graph Insights:** Tự động phân tích cấu trúc đồ thị để tìm các kết nối đáng ngạc nhiên và các khoảng trống tri thức ([[Knowledge Gap]]) nhằm kích hoạt Deep Research.
- **Đường ống truy vấn tối ưu:** Kết hợp tìm kiếm từ khóa, [[Vector Database]] qua LanceDB ([[Semantic Search|tìm kiếm ngữ nghĩa]] [[Semantic Search]]), mở rộng đồ thị (Graph Expansion) và kiểm soát ngân sách ngữ cảnh (Budget Control).

## Giao diện và Công cụ tích hợp
- Bố cục 3 cột (Cây tri thức/file + Khung chat + Xem trước) cùng thanh bên biểu tượng và các mẫu kịch bản định cấu hình sẵn.
- Tích hợp Chrome Web Clipper, Local HTTP API (`127.0.0.1:19828`), MCP Server và kỹ năng [[AI Agent]] cài đặt nhanh qua lệnh `npx skills add …`.

---

## Cập nhật [2026-07-24]

LLM Wiki App (nashsu) là một ứng dụng desktop đa nền tảng mã nguồn mở dựa trên [[LLM Wiki Pattern by Andrej Karpathy]], được thiết kế để tự động chuyển đổi tài liệu thô thành một [[Knowledge base|cơ sở tri thức]] có cấu trúc và liên kết chặt chẽ ([[Knowledge base]]). Khác với [[Retrieval Augmented Generation]] truyền thống (truy xuất và trả lời từ đầu mỗi lần), ứng dụng này thực hiện [[Huấn luyện tiền liên tục (Continual Pre-training)]] hoặc biên dịch tri thức tăng dần thông qua LLM.

== Kiến trúc & Tính năng Cốt lõi ==
Ứng dụng giữ lại triết lý cốt lõi từ [[LLM Wiki Pattern by Andrej Karpathy]], bao gồm kiến trúc 3 lớp (Raw Sources, Wiki, Schema), 3 thao tác chính (Ingest, Query, Lint), và khả năng tương thích hoàn toàn với [[Obsidian (software)]] dưới dạng một [[Two-Vault Model (LLM Wiki)]].

Bên cạnh đó, dự án cải tiến và bổ sung nhiều tính năng nâng cao:
- **Two-Step [[Chain-of-Thought]] Ingest**: Tách quy trình nạp tài liệu thành 2 bước tuần tự gồm Phân tích cấu trúc (trích xuất thực thể, tranh luận, mâu thuẫn) và Tạo lập wiki (tạo trang, cập nhật index, log).
- **[[Purpose.md — Linh hồn của Wiki]]**: Xác định định hướng, mục tiêu và câu hỏi trọng tâm của wiki, hỗ trợ LLM giữ ngữ cảnh xuyên suốt trong quá trình nạp và truy vấn.
- **[[Knowledge Graph]] & Hệ thống Độ liên quan**: Xây dựng mô hình 4 tín hiệu (Direct link, Source overlap, [[Adamic-Adar]], Type affinity) tích hợp thuật toán [[Leiden algorithm]] / [[Louvain algorithm]] để phát hiện cụm tri thức tự động.
- **Deep Research**: Tích hợp tìm kiếm đa truy vấn qua Tavily, SerpApi hoặc SearXNG kết hợp tự động nạp kết quả vào wiki.
- **Async Review System**: Hệ thống bất đồng bộ cho phép LLM gắn cờ các mục cần con người phán đoán (Human curates, LLM maintains).
- **MCP Server & Local HTTP API**: Cung cấp giao diện lập trình và tích hợp [[AI Agent]] dễ dàng.

== Xem thêm ==
- [[Wiki Compiler]]
- [[LLM Wiki App (lucasastorian)]]
- LLM Wiki App (ussumant)