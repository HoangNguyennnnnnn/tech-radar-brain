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

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md`

**[[Large Language Model|LLM]] Wiki App (nashsu)** là một ứng dụng Desktop đa nền tảng (macOS, Windows, Linux) mã nguồn mở, hiện thực hóa và mở rộng lý thuyết của [[LLM Wiki Pattern by Andrej Karpathy]]. 

Ứng dụng này tự động hóa việc đọc tài liệu nguồn thô để xây dựng và duy trì một [[Knowledge base|cơ sở tri thức]] ([[Knowledge base]]) có cấu trúc liên kết chặt chẽ. Khác với phương pháp [[Retrieval Augmented Generation]] truyền thống (luôn tìm kiếm và trả lời từ đầu mỗi lần truy vấn), ứng dụng này thực hiện biên dịch tri thức tăng dần hoặc [[Huấn luyện tiền liên tục (Continual Pre-training)]] thông qua LLM.

## Kiến trúc & Triết lý Cốt lõi
Ứng dụng giữ lại nền tảng cốt lõi từ [[LLM Wiki Pattern by Andrej Karpathy]], bao gồm:
- **Kiến trúc 3 lớp**: Raw Sources, Wiki, và Schema (Xem thêm: [[Kiến trúc — Triết lý, 3 lớp & module]]).
- **3 thao tác chính**: Ingest (Nạp), Query (Truy vấn), và Lint (Kiểm lỗi).
- **Khả năng tương thích hoàn toàn**: Sử dụng cú pháp wikilink, tương thích hoàn toàn với [[Obsidian (software)]] dưới dạng một [[Two-Vault Model (LLM Wiki)]].

---

## Điểm cải tiến so với Bản gốc (Pattern của Karpathy)
Thay vì chỉ là một bản thiết kế trừu tượng chạy bằng CLI, dự án của `nashsu` đã phát triển thành một ứng dụng hoàn chỉnh với nhiều tính năng nâng cao:

### 1. [[Purpose.md — Linh hồn của Wiki|Purpose.md]]
Ngoài `schema.md` (quy tắc cấu trúc), ứng dụng bổ sung file `purpose.md` để xác định mục tiêu, các câu hỏi trọng tâm, phạm vi nghiên cứu và luận điểm tiến hóa của wiki. File này được LLM đọc trong mọi lần nạp (ingest) và truy vấn để giữ vững ngữ cảnh nhất quán.

### 2. Quy trình nạp tài liệu CoT 2 bước (Two-Step [[Chain-of-Thought]] Ingest)
Quá trình nạp dữ liệu được chia làm 2 bước rõ ràng để tối ưu hóa chất lượng:
- **Bước 1 (Phân tích)**: Đọc nguồn, trích xuất thực thể (entities), khái niệm (concepts), phát hiện các tranh luận và mâu thuẫn.
- **Bước 2 (Tạo)**: Viết các file wiki, tóm tắt nguồn với frontmatter `sources[]`, cập nhật [[Wiki Index]] (`index.md`), `overview.md` và `log.md`.
- **Tối ưu hóa hiệu năng**: Hỗ trợ cơ chế cache SHA256 để bỏ qua các file không thay đổi (incremental cache), hàng đợi nạp tuần tự có khả năng phục hồi sau sự cố, nhập thư mục đệ quy và tự động theo dõi thư mục nguồn.

### 3. [[Knowledge Graph]] & Mô hình Độ liên quan 4 tín hiệu
Hệ thống xây dựng mô hình đánh giá độ liên quan dựa trên 4 tín hiệu:
- **Direct link** (Liên kết trực tiếp qua wikilinks): Trọng số $3.0$
- **Source overlap** (Chồng chéo nguồn qua `sources[]`): Trọng số $4.0$
- **[[Adamic-Adar]]**: Trọng số $1.5$
- **Type affinity** (Ái lực loại trang): Trọng số $1.0$

### 4. Phát hiện cộng đồng & Graph Insights
- **Phát hiện cộng đồng**: Sử dụng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Leiden algorithm]] / [[Louvain algorithm]] để tự động phát hiện và gộp cụm các mảng kiến thức độc lập dựa trên cấu trúc liên kết đồ thị, đi kèm chấm điểm độ gắn kết (cohesion scoring).
- **Graph Insights**: Tự động phân tích cấu trúc biểu đồ để tìm ra các "Surprising Connections" (liên kết bất ngờ) và "Knowledge Gaps" (các điểm mù kiến thức, trang mồ côi).

### 5. Deep Research & Tìm kiếm nâng cao
- **Deep Research**: Tích hợp tìm kiếm đa truy vấn qua web (Tavily, SerpApi, hoặc SearXNG). Khi phát hiện lỗ hổng kiến thức ([[Knowledge Gap]]), LLM có thể tự động tạo query, tìm kiếm, tổng hợp và nạp (ingest) lại kết quả vào wiki.
- **Đường ống truy vấn tối ưu**: Kết hợp tìm kiếm từ khóa truyền thống (Tokenized search) với [[Semantic Search|tìm kiếm ngữ nghĩa]] qua [[Vector Database]] [[Vector Database|LanceDB]] (tùy chọn), mở rộng đồ thị (Graph Expansion) và kiểm soát ngân sách ngữ cảnh (Budget Control).

### 6. Async Review System (Hệ thống duyệt bất đồng bộ)
Hệ thống cho phép LLM tự động gắn cờ các nội dung cần con người kiểm tra (Human curates, LLM maintains) mà không làm nghẽn tiến trình Ingest.

---

## Giao diện & Công cụ tích hợp
- **Giao diện 3 cột**: Bố cục trực quan gồm Cây tri thức/file + Khung chat + Xem trước (Preview), đi kèm thanh bên biểu tượng và các mẫu kịch bản định cấu hình sẵn.
- **[[Multimodal AI|Multimodal]] & Multi-format**: Hỗ trợ bóc tách hình ảnh từ PDF, parse các định dạng DOCX, PPTX, Excel.
- **Chrome Web Clipper**: Tiện ích mở rộng giúp lưu thẳng trang web đang xem vào wiki.
- **API & MCP Server**: Tích hợp sẵn Local HTTP API (`127.0.0.1:19828`) và MCP Server (cổng 19828) cho phép các AI Agents khác (như Claude Code) tương tác trực tiếp với wiki. Hỗ trợ cài đặt nhanh kỹ năng [[AI Agent]] qua lệnh `npx skills add ...`.

---

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]] (hoặc [[LLM Wiki App (lucasastorian)]])
- [[Wiki Compiler App (ussumant)]]
- [[Wiki Compiler]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Compilation Gap]]
- [[Learning Layers (LLM Wiki)]]
- [[Nightly Dreaming (LLM Wiki)]]
- [[LlamaIndex]]
- [[IDE & Viewers]]
- [[Awesome LLM Knowledge Bases]]
- [[GLM 5.2 vs. Opus]]