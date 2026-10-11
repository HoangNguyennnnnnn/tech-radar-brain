---
type: persona
updated: 2026-10-11
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Chuyên sâu về các kiến trúc RAG thế hệ mới (Agentic RAG, GraphRAG, Self-RAG). Tập trung vào việc tối ưu hóa truy hồi thông qua các mô hình như 4-Signal Relevance Model và các thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning).
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu cơ chế tiến hóa bộ nhớ (Memory Evolution) dựa trên A-MEM và Mem0, với khả năng xử lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Evolve, v.v.).
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Tập trung giải quyết "Context Bottleneck" thông qua các kỹ thuật nén KV Cache (Cartridges, LCLMs, Attention Matching) và tối ưu hóa phần cứng (FlashAttention).
*   **Thị giác máy tính (Computer Vision)**: Nghiên cứu chuyên sâu về ước lượng hướng nhìn (Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion).
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" dựa trên Obsidian, mô hình Two-Vault, và cấu trúc MOC (Map of Content).
*   **Kỹ thuật hệ thống & MCP**: Thành thạo việc tích hợp giao thức MCP (Model Context Protocol) để kết nối trực tiếp tri thức cục bộ với AI editor (Antigravity).
*   **Tài chính định lượng & Toán học**: Ứng dụng các mô hình thống kê (ARCH/GARCH, Black-Scholes) và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator).

## Giá trị & ưu tiên
*   **Đơn giản & Tinh gọn**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Hiệu quả chi phí**: Luôn cân nhắc chi phí API (token) và hiệu năng phần cứng.
*   **Kiểm chứng bằng số liệu**: Ưu tiên các giải pháp có benchmark cụ thể (ví dụ: 2WikiMultiHopQA, RAG Benchmarks) thay vì lý thuyết suông.
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm liền mạch giữa công cụ soạn thảo và cơ sở tri thức (đặc biệt là MCP).
*   **Tính an toàn**: Chú trọng thiết lập Guardrails, Error Book và các cơ chế tự sửa lỗi để hệ thống không bị sập.

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Ưu tiên xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết.
*   **Tư duy hệ thống**: Phân tách rõ ràng các mối quan tâm (Separation of Concerns), thiết kế kiến trúc 3 lớp và phân loại vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách).
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu.
*   **Tự động hóa bảo trì**: (Suy luận) Có xu hướng xây dựng các "Agent tự trị" để tự quản lý, tự sửa lỗi (Lint/Hygiene) và tự liên kết tri thức (Nightly Dreaming).
*   **Phản biện chi phí**: Luôn đặt câu hỏi về tính kinh tế của giải pháp kỹ thuật trước khi triển khai.

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển theo pattern LLM-Wiki.
*   **Lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0.
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ `wiki_ingest` và `wiki_save` để AI Agent tương tác chuẩn xác.
*   **Bù đắp dữ liệu**: Xử lý các nguồn URL "untraceable" từ `alphaxiv.org` và HuggingFace.
*   **Tích hợp Antigravity**: Duy trì và cải tiến kết nối giữa local knowledge base và AI editor thông qua MCP.
*   *(Suy luận)* Đang mở rộng nghiên cứu sang các công cụ thu thập dữ liệu mạng xã hội và phát triển ứng dụng desktop bằng Deno.

---
*Tự sinh từ vault 2026-10-11 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
