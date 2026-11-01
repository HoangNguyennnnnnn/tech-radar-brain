---
type: persona
updated: 2026-11-01
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Chuyên sâu về các kiến trúc RAG thế hệ mới (Agentic RAG, GraphRAG, Self-RAG, Corrective RAG, Advanced RAG). Tập trung vào việc tối ưu hóa truy hồi thông qua các mô hình như 4-Signal Relevance Model và các thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER). (Bằng chứng: "Bản đồ — Các biến thể RAG SOTA (moc)", "Bản đồ — RAG và Truy hồi (moc)", "4-Signal Relevance Model (concept)", "Tool — Ingest & WiCER (guide)", "Fact Pinning (concept)", "BatchWiCER and Compilation Architecture (concept)")
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu cơ chế tiến hóa bộ nhớ (Memory Evolution) dựa trên A-MEM và Mem0, với khả năng xử lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Evolve, v.v.) và các cơ chế như Propagation, Supersede, Mâu thuẫn. (Bằng chứng: "Tool — Memory Evolution (tổng quan) (guide)", "A-MEM (Agentic Memory) (concept)", "Case 1 — ADD (khái niệm mới) (guide)" đến "Case 8 — Propagation (lan toả sau update) (guide)")
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Tập trung giải quyết "Context Bottleneck" thông qua các kỹ thuật nén KV Cache (Cartridges, LCLMs, Attention Matching, KVZip) và tối ưu hóa phần cứng (FlashAttention, AWQ). (Bằng chứng: "Context Bottleneck (concept)", "Cartridges (KV Cache Compression) (concept)", "Attention Matching (KV Cache Compression) (concept)", "AWQ (Activation-aware Weight Quantization) (concept)")
*   **Thị giác máy tính (Computer Vision)**: Nghiên cứu chuyên sâu về ước lượng hướng nhìn (Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion), bao gồm các thành phần như Backbone đa mức, Cross-attention điều kiện hoá theo khuôn mặt, Geometry-aware ROI tokens, Reliability-aware eye fusion. (Bằng chứng: "ERCF (Eye-ROI Context Fusion) (concept)" và các trang con "ERCF — Backbone đa mức...", "ERCF — Cross-attention...", "ERCF — Geometry-aware ROI tokens...", "ERCF — Reliability-aware eye fusion...")
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" dựa trên Obsidian, mô hình Two-Vault, và cấu trúc MOC (Map of Content), với các công cụ như Bases plugin và quy trình vận hành note hằng ngày. (Bằng chứng: "Bản đồ — Quản lý tri thức (moc)", "Bản đồ — Hướng dẫn sử dụng (moc)", "Obsidian (software) (concept)", "Bases plugin (concept)", "Hướng dẫn — Vận hành note hằng ngày (mẫu + quy trình) (guide)")
*   **Kỹ thuật hệ thống & MCP**: Thành thạo việc tích hợp giao thức MCP (Model Context Protocol) để kết nối trực tiếp tri thức cục bộ với AI editor (Antigravity) và các công cụ như `wiki_ingest`, `wiki_save`. (Bằng chứng: "Antigravity (concept)", "Hồ sơ chủ nhân (persona) (guide)" mô tả MCP, "2026-07-26 Ghi chú" về tích hợp Antigravity với MCP)
*   **Tài chính định lượng & Toán học**: Ứng dụng các mô hình thống kê (ARCH/GARCH, Black-Scholes) và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator, Network-free AI), quan tâm đến các khái niệm như Abnormal Stock Volatility, Cryptocurrency, DeFi. (Bằng chứng: "ARCH models (concept)", "Black-Scholes model (concept)", "Applications of Network-free AI (note)", "Abnormal Stock Volatility (concept)", "Cryptocurrency (concept)", "DeFi (concept)")
*   **AI Agent**: Quan tâm sâu sắc đến các hệ thống AI Agent tự trị (Autonomous Agent) như AutoGPT, Hermes Agent, và các khái niệm như Agentic System with Latent Context, AgentShield, ECC (Agent Harness Performance Optimization System). (Bằng chứng: "AI Agent (concept)", "AutoGPT (note)", "AI Hermes (Nous Research) (entity)", "AgentShield (concept)", "ECC (Agent Harness Performance Optimization System) (concept)")

## Giá trị & ưu tiên
*   **Đơn giản & Tinh gọn**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Hiệu quả chi phí**: Luôn cân nhắc chi phí API (token) và hiệu năng phần cứng (ví dụ: quyết định chọn AWQ thay vì GPTQ dựa trên số liệu). (Bằng chứng: "AWQ hay GPTQ — chọn mặc định cho model mới (note)")
*   **Kiểm chứng bằng số liệu**: Ưu tiên các giải pháp có benchmark cụ thể (ví dụ: 2WikiMultiHopQA, RAG Benchmarks, RULER, LongBench, GSM8K) thay vì lý thuyết suông. (Bằng chứng: "2WikiMultiHopQA (Benchmark) (concept)", "Experimental Results and Scoring Performance of Context Compression (concept)" liệt kê RULER, LongBench, GSM8K)
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm liền mạch giữa công cụ soạn thảo và cơ sở tri thức (đặc biệt là MCP với Antigravity), cũng như các quy trình tự động hóa tri thức định kỳ (Claude Routines, Nightly Dreaming). (Bằng chứng: "2026-07-26 Ghi chú" về Antigravity, "Claude Routines và Quy trình Tự động hóa tri thức (concept)", "Tool — Dream (Nightly Dreaming) (guide)")
*   **Tính an toàn**: Chú trọng thiết lập Guardrails, Error Book và các cơ chế tự sửa lỗi để hệ thống không bị sập (ví dụ: AgentShield, An toàn AI). (Bằng chứng: "Tham chiếu — Guardrails & Edge cases (guide)", "Tool — Error Book (tự sửa lỗi) (guide)", "AgentShield (concept)", "An toàn AI (concept)")

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Ưu tiên xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết. (Bằng chứng: "2026-07-26 Ghi chú: 今日はAntigravityにMCPを統合してみた。ローカルの知識ベースとAIエディタが直結して、とても素晴らしい体験だった！" - cho thấy việc triển khai và trải nghiệm thực tế là ưu tiên)
*   **Tư duy hệ thống**: Phân tách rõ ràng các mối quan tâm (Separation of Concerns), thiết kế kiến trúc 3 lớp và phân loại vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách) với 8 trạng thái cụ thể. (Bằng chứng: "Kiến trúc — Triết lý, 3 lớp & module (guide)", "Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách) (moc)", "Tool — Memory Evolution (tổng quan) (guide)" và các Case 1-8)
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu. (Bằng chứng: "bhagyeshsp (Learning Sprints) (concept)" - mô tả các đợt chạy nước rút học tập 15-30 phút để cập nhật tiến độ và thiết lập mục tiêu)
*   **Tự động hóa bảo trì**: Có xu hướng xây dựng các "Agent tự trị" để tự quản lý, tự sửa lỗi (Error Book), tự kiểm tra sức khỏe (Lint/Hygiene) và tự liên kết tri thức (Nightly Dreaming). (Bằng chứng: "Tool — Error Book (tự sửa lỗi) (guide)", "Tool — Lint & Hygiene (guide)", "Tool — Dream (Nightly Dreaming) (guide)")
*   **Phản biện chi phí**: Luôn đặt câu hỏi về tính kinh tế của giải pháp kỹ thuật trước khi triển khai. (Bằng chứng: "AWQ hay GPTQ — chọn mặc định cho model mới (note)" - ghi chú quyết định của chủ nhân vault dựa trên cơ sở kỹ thuật và số liệu chi phí)

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP, WiCER, ERCF*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển theo pattern LLM-Wiki, bao gồm các hướng dẫn sử dụng và kiến trúc kỹ thuật chi tiết. (Bằng chứng: "Bản đồ — Hướng dẫn sử dụng (moc)", "Bản đồ — Kiến trúc kỹ thuật (moc)", "Hướng dẫn — Second Brain vận hành thế nào (guide)")
*   **Lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0, xử lý các trường hợp ADD, MERGE, Evolve, v.v. (Bằng chứng: "Tool — Memory Evolution (tổng quan) (guide)", các trang Case 1-8)
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ `wiki_ingest` và `wiki_save` để AI Agent tương tác chuẩn xác. (Bằng chứng: "Hồ sơ chủ nhân (persona) (guide)" mô tả MCP, "Hướng dẫn — Lệnh & MCP tools (guide)")
*   **Bù đắp dữ liệu**: Xử lý các nguồn URL "untraceable" từ `alphaxiv.org` và HuggingFace đang thiếu ở các trang RAG. (Bằng chứng: "Todo: [ ] (Tuỳ chọn) Bù capture cho 8 nguồn URL `alphaxiv.org`/HuggingFace đang "untraceable" ở các trang RAG.")
*   **Tích hợp Antigravity**: Đã tích hợp thành công giao thức MCP vào Antigravity, kết nối trực tiếp tri thức cục bộ với AI editor. (Bằng chứng: "2026-07-26 Ghi chú: 今日はAntigravityにMCPを統合してみた。ローカルの知識ベースとAIエディタが直結して、とても素晴らしい体験だった！")
*   **(suy luận)**: Đang quan tâm đến việc phát triển ứng dụng desktop bằng Deno, dựa trên sự tồn tại của trang wiki "Deno Desktop". (Bằng chứng: "Deno Desktop (concept)")

---
*Tự sinh từ vault 2026-11-01 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
