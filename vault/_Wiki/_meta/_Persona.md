---
type: persona
updated: 2026-10-25
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Chuyên sâu về các kiến trúc RAG thế hệ mới (Agentic RAG, GraphRAG, Self-RAG, Corrective RAG, Advanced RAG). Tập trung vào việc tối ưu hóa truy hồi thông qua các mô hình như 4-Signal Relevance Model và các thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER).
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu cơ chế tiến hóa bộ nhớ (Memory Evolution) dựa trên A-MEM và Mem0, với khả năng xử lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Evolve, v.v.) và các cơ chế như Propagation, Supersede, Mâu thuẫn.
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Tập trung giải quyết "Context Bottleneck" thông qua các kỹ thuật nén KV Cache (Cartridges, LCLMs, Attention Matching, KVZip) và tối ưu hóa phần cứng (FlashAttention, AWQ).
*   **Thị giác máy tính (Computer Vision)**: Nghiên cứu chuyên sâu về ước lượng hướng nhìn (Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion), bao gồm các thành phần như Backbone đa mức, Cross-attention điều kiện hoá theo khuôn mặt, Geometry-aware ROI tokens, Reliability-aware eye fusion.
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" dựa trên Obsidian, mô hình Two-Vault, và cấu trúc MOC (Map of Content), với các công cụ như Bases plugin và quy trình vận hành note hằng ngày.
*   **Kỹ thuật hệ thống & MCP**: Thành thạo việc tích hợp giao thức MCP (Model Context Protocol) để kết nối trực tiếp tri thức cục bộ với AI editor (Antigravity) và các công cụ như `wiki_ingest`, `wiki_save`.
*   **Tài chính định lượng & Toán học**: Ứng dụng các mô hình thống kê (ARCH/GARCH, Black-Scholes) và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator, Network-free AI), quan tâm đến các khái niệm như Abnormal Stock Volatility, Cryptocurrency, DeFi.
*   **AI Agent**: Quan tâm sâu sắc đến các hệ thống AI Agent tự trị (Autonomous Agent) như AutoGPT, Hermes Agent, và các khái niệm như Agentic System with Latent Context, AgentShield, ECC (Agent Harness Performance Optimization System).

## Giá trị & ưu tiên
*   **Đơn giản & Tinh gọn**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Hiệu quả chi phí**: Luôn cân nhắc chi phí API (token) và hiệu năng phần cứng (ví dụ: quyết định chọn AWQ thay vì GPTQ dựa trên số liệu).
*   **Kiểm chứng bằng số liệu**: Ưu tiên các giải pháp có benchmark cụ thể (ví dụ: 2WikiMultiHopQA, RAG Benchmarks, RULER, LongBench, GSM8K) thay vì lý thuyết suông.
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm liền mạch giữa công cụ soạn thảo và cơ sở tri thức (đặc biệt là MCP với Antigravity), cũng như các quy trình tự động hóa tri thức định kỳ (Claude Routines, Nightly Dreaming).
*   **Tính an toàn**: Chú trọng thiết lập Guardrails, Error Book và các cơ chế tự sửa lỗi để hệ thống không bị sập (ví dụ: AgentShield, An toàn AI).

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Ưu tiên xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết (ví dụ: tích hợp Antigravity với MCP và đánh giá "trải nghiệm tuyệt vời").
*   **Tư duy hệ thống**: Phân tách rõ ràng các mối quan tâm (Separation of Concerns), thiết kế kiến trúc 3 lớp và phân loại vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách) với 8 trạng thái cụ thể.
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu (ví dụ: thực hiện các "Learning Sprints" 15-30 phút để cập nhật tiến độ và thiết lập mục tiêu).
*   **Tự động hóa bảo trì**: Có xu hướng xây dựng các "Agent tự trị" để tự quản lý, tự sửa lỗi (Error Book), tự kiểm tra sức khỏe (Lint/Hygiene) và tự liên kết tri thức (Nightly Dreaming).
*   **Phản biện chi phí**: Luôn đặt câu hỏi về tính kinh tế của giải pháp kỹ thuật trước khi triển khai (ví dụ: cân nhắc chi phí khi chọn AWQ).

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP, WiCER, ERCF*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển theo pattern LLM-Wiki, bao gồm các hướng dẫn sử dụng và kiến trúc kỹ thuật chi tiết.
*   **Lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0, xử lý các trường hợp ADD, MERGE, Evolve, v.v.
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ `wiki_ingest` và `wiki_save` để AI Agent tương tác chuẩn xác.
*   **Bù đắp dữ liệu**: Xử lý các nguồn URL "untraceable" từ `alphaxiv.org` và HuggingFace đang thiếu ở các trang RAG.
*   **Tích hợp Antigravity**: Đã tích hợp thành công giao thức MCP vào Antigravity, kết nối trực tiếp tri thức cục bộ với AI editor.
*   **(suy luận)**: Đang quan tâm đến việc phát triển ứng dụng desktop bằng Deno, dựa trên sự tồn tại của trang wiki "Deno Desktop".

---
*Tự sinh từ vault 2026-10-25 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
