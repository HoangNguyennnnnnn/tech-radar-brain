---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-03
---

# RAG thế hệ mới và quản lý tri thức bằng đồ thị — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — RAG thế hệ mới và quản lý tri thức bằng đồ thị]] · 6 nguồn · 🗓 2026-09-03

## Tổng hợp đầy đủ

- **Hạn chế của RAG truyền thống và giải pháp không vector**: RAG dựa trên vector thường tìm kiếm bằng độ tương đồng ngữ nghĩa, dẫn đến việc bỏ sót các thông tin liên quan nhưng không tương đồng về mặt từ vựng trong các tài liệu dài. `PageIndex` (14) giải quyết vấn đề này bằng cách loại bỏ cơ sở dữ liệu vector và việc chia nhỏ văn bản (chunking). Lấy cảm hứng từ AlphaGo, PageIndex xây dựng cấu trúc cây chỉ mục (PageIndex File System) để LLM có thể lập luận trên toàn bộ kho tài liệu. Phiên bản SDK mới tích hợp tính năng PageIndex Flash giúp trích xuất cấu trúc cây từ PDF trong vài giây bằng thuật toán heuristic dựa trên bố cục thay vì dùng LLM.
- **Đồ thị tri thức cho mã nguồn và văn bản**:
  - `Code-Graph-RAG` (17): Phân tích cú pháp toàn bộ monorepo [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] bằng Tree-sitter, trích xuất các hàm, lớp, phương thức và mối quan hệ giữa chúng để lưu vào cơ sở dữ liệu đồ thị Memgraph. Người dùng có thể truy vấn cấu trúc mã bằng ngôn ngữ tự nhiên, phát hiện mã trùng lặp dựa trên AST và thực hiện vá lỗi phẫu thuật (surgical patching) có xem trước diff.
  - `Hyper-Extract` (56): Công cụ dòng lệnh sử dụng LLM để trích xuất tri thức từ văn bản phi cấu trúc thành các cấu trúc đồ thị, siêu đồ thị hoặc dữ liệu không gian - thời gian có kiểu dữ liệu chặt chẽ. Công cụ hỗ trợ xuất trực tiếp sang Obsidian dưới dạng các ghi chú liên kết bằng wikilinks.
- **Hệ thống quản lý tri thức cá nhân (Second Brain)**:
  - `LLM Wiki` (37): Ứng dụng desktop tự động xây dựng wiki liên kết từ tài liệu người dùng thông qua chuỗi suy nghĩ (CoT) 2 bước. Ứng dụng hỗ trợ trích xuất ảnh từ PDF, chú thích ảnh bằng mô hình thị giác và xây dựng đồ thị tri thức 4 tín hiệu.
  - `OpenKnowledge` (5): Trình soạn thảo Markdown WYSIWYG tích hợp AI (Claude, Codex) qua giao thức MCP, hỗ trợ đồng bộ tự động không cần mã nguồn thông qua Git/GitHub.
  - `Patent-disclosure-skill` (47): Kỹ năng chuyên biệt cho việc khai thác điểm sáng chế và tự động viết tài liệu giao nộp sáng chế (phát minh, giải pháp hữu ích, kiểu dáng công nghiệp), đồng thời hỗ trợ đọc hiểu và chuyển đổi tài liệu sáng chế thành ghi chú Obsidian để xây dựng kho tri thức sáng chế cá nhân.

---

## Nguồn (6)
- [[2026-09-03_radar_inkeepopen-knowledge|inkeep/open-knowledge]] · [link](https://github.com/inkeep/open-knowledge)
- [[2026-09-03_radar_VectifyAIPageIndex|VectifyAI/PageIndex]] · [link](https://github.com/VectifyAI/PageIndex)
- [[2026-09-03_radar_vitali87code-graph-rag|vitali87/code-graph-rag]] · [link](https://github.com/vitali87/code-graph-rag)
- [[2026-09-01_radar_nashsullm_wiki|nashsu/llm_wiki]] · [link](https://github.com/nashsu/llm_wiki)
- [[2026-09-01_radar_handsomestWeipatent-disclosure|handsomestWei/patent-disclosure-skill]] · [link](https://github.com/handsomestWei/patent-disclosure-skill)
- [[2026-08-31_radar_yifanfeng97Hyper-Extract|yifanfeng97/Hyper-Extract]] · [link](https://github.com/yifanfeng97/Hyper-Extract)