---
type: persona
updated: 2026-11-22
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Chuyên sâu về các kiến trúc RAG thế hệ mới (Agentic RAG, GraphRAG, Self-RAG). Tập trung vào tối ưu hóa truy hồi thông qua các mô hình như 4-Signal Relevance Model và các thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER).
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu cơ chế tiến hóa bộ nhớ (Memory Evolution) dựa trên A-MEM và Mem0, xử lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Evolve, v.v.).
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Giải quyết "Context Bottleneck" qua nén KV Cache (Cartridges, LCLMs, Attention Matching, KVZip) và tối ưu hóa phần cứng (FlashAttention, AWQ).
*   **Thị giác máy tính (Computer Vision)**: Nghiên cứu chuyên sâu về ước lượng hướng nhìn (Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion).
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" trên Obsidian, mô hình Two-Vault, cấu trúc MOC (Map of Content) và plugin Bases.
*   **Kỹ thuật hệ thống & MCP**: Tích hợp giao thức MCP (Model Context Protocol) để kết nối trực tiếp tri thức cục bộ với AI editor (Antigravity).
*   **Tài chính định lượng & Toán học**: Ứng dụng mô hình thống kê (ARCH/GARCH, Black-Scholes) và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator, Network-free AI).
*   **AI Agent**: Phát triển các hệ thống tự trị (Autonomous Agent) như AutoGPT, Hermes Agent, AgentShield và ECC.

## Giá trị & ưu tiên
*   **Đơn giản & Tinh gọn**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Hiệu quả chi phí**: Cân nhắc kỹ chi phí API (token) và hiệu năng phần cứng (ví dụ: chọn AWQ thay vì GPTQ dựa trên số liệu).
*   **Kiểm chứng bằng số liệu**: Ưu tiên các giải pháp có benchmark cụ thể (2WikiMultiHopQA, RAG Benchmarks, RULER, LongBench, GSM8K).
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm liền mạch giữa công cụ soạn thảo và cơ sở tri thức (MCP + Antigravity), cùng các quy trình tự động hóa (Claude Routines, Nightly Dreaming).
*   **Tính an toàn**: Chú trọng Guardrails, Error Book và cơ chế tự sửa lỗi để hệ thống vận hành bền vững.

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết.
*   **Tư duy hệ thống**: Phân tách rõ ràng các mối quan tâm (Separation of Concerns), thiết kế kiến trúc 3 lớp và phân loại vòng đời tri thức (8 trạng thái).
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu (Learning Sprints 15-30 phút).
*   **Tự động hóa bảo trì**: Xây dựng các "Agent tự trị" để tự quản lý, tự sửa lỗi (Error Book), tự kiểm tra sức khỏe (Lint) và tự liên kết tri thức (Nightly Dreaming).
*   **Phản biện chi phí**: Luôn đặt câu hỏi về tính kinh tế của giải pháp kỹ thuật trước khi triển khai.

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP, WiCER, ERCF*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển theo pattern LLM-Wiki, hoàn thiện các hướng dẫn sử dụng và kiến trúc kỹ thuật.
*   **Lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0.
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ `wiki_ingest` và `wiki_save` để AI Agent tương tác chuẩn xác.
*   **Bù đắp dữ liệu**: Xử lý các nguồn URL "untraceable" từ `alphaxiv.org` và HuggingFace.
*   **Tích hợp Antigravity**: Đã tích hợp thành công MCP vào Antigravity; đang tiếp tục tối ưu hóa trải nghiệm kết nối tri thức cục bộ.
*   **(suy luận)**: Đang nghiên cứu khả năng phát triển ứng dụng desktop bằng Deno (dựa trên trang wiki "Deno Desktop").

---
*Tự sinh từ vault 2026-11-01 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*

---
*Tự sinh từ vault 2026-11-22 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
