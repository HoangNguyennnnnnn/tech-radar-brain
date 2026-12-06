---
type: persona
updated: 2026-12-06
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Chuyên sâu về các kiến trúc RAG thế hệ mới (Agentic RAG, GraphRAG, Self-RAG, Advanced RAG, Corrective RAG, Cache-Augmented Generation - CAG, A-RAG). Tập trung tối ưu hóa truy hồi qua các mô hình/thuật toán như 4-Signal Relevance Model, Bandit Learning, DynamicRouter, Sub-Query Decomposition, Direct Corpus Interaction (DCI) và thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER, Ba thao tác cốt lõi: Ingest/Query/Lint).
*   **Hệ thống bộ nhớ AI (Agentic Memory & Systems)**: Nghiên cứu cơ chế tiến hóa bộ nhớ (Memory Evolution - Lõi v4.0) dựa trên A-MEM và Mem0; xử lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Re-ingest, NOOP, Mâu thuẫn, Supersede, Evolve, Propagation) và hiện tượng suy giảm/hỏng bộ nhớ (Consolidation Failure, Gated Consolidation). Nghiên cứu các framework Agent tự trị và công cụ như AutoGPT, Hermes Agent, AgentShield, ECC, CodeAct, Claude Code và CLAUDE.md.
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Giải quyết "Context Bottleneck" qua nén KV Cache (Cartridges, LCLMs, Attention Matching, KVZip, Amortized Compression, Disposable LoRA, Buffer Tokens, Chunk Compression) và tối ưu phần cứng/lượng tử hóa (FlashAttention, AWQ - ưu tiên hơn GPTQ, Attention Sink in MSA).
*   **Biểu diễn đa độ phân giải & Vector**: Nghiên cứu Matryoshka Representation Learning (MRL) ứng dụng trong Adaptive Retrieval, Adaptive Deployment và Adaptive Classification.
*   **Thị giác máy tính (Computer Vision)**: Nghiên cứu chuyên sâu về ước lượng hướng nhìn (Gaze Estimation, Appearance-Based Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion), tối ưu Geometry-aware ROI tokens, cross-attention, reliability-aware eye fusion, quy trình hiệu chuẩn (Calibration 13 điểm) và bộ dữ liệu EYEDIAP. Kiến trúc mạng nơ-ron truyền thống (AlexNet, CNN Architecture, Channel Attention).
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" (Second Brain) theo mô hình LLM-Wiki trên Obsidian, cấu trúc MOC (Map of Content), plugin Bases, Dataview, FalkorDB, quy trình Two-Vault và công cụ `atomicstrata-llm-wiki-compiler`.
*   **Kỹ thuật hệ thống & MCP**: Tích hợp giao thức MCP (Model Context Protocol) để kết nối trực tiếp cơ sở tri thức cục bộ với AI editor (Antigravity, Cursor Plan Mode).
*   **Tài chính định lượng, Chuỗi khối & Toán học**: Ứng dụng mô hình thống kê (ARCH/GARCH, Black-Scholes, Abnormal Stock Volatility/Materiality Signal), mô hình ngôn ngữ tài chính (BloombergGPT), công nghệ Blockchain/DeFi/Bitcoin, và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator, Network-free AI).
*   **Học máy & Mô hình tạo sinh (Generative AI)**: Hiện tượng Benign Overfitting, các kỹ thuật giảm ảo giác (Chain-of-Thought, Chain-of-Verification - CoVe), Action-centered causal mask, mô hình dòng chảy (improved MeanFlow - iMF).
*   **Ngôn ngữ bổ trợ (suy luận)**: Có khả năng đọc/viết và ghi chú công việc bằng tiếng Nhật (dựa trên nhật ký thô ghi chép bằng tiếng Nhật về việc tích hợp MCP vào Antigravity).

## Giá trị & ưu tiên
*   **Đơn giản & Tinh gọn**: Ưu tiên giải pháp markdown-first, thiết kế không hạ tầng thừa.
*   **Hiệu quả chi phí**: Cân nhắc kỹ chi phí API (token) và hiệu năng phần cứng (ví dụ: ưu tiên AWQ hơn GPTQ dựa trên số liệu thực nghiệm).
*   **Kiểm chứng bằng số liệu**: Ưu tiên các giải pháp có benchmark cụ thể (2WikiMultiHopQA, RAG Benchmarks, RULER, LongBench, GSM8K, BrowseComp-Plus, DialSim, ARC-AGI Stream).
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm liền mạch giữa công cụ soạn thảo và cơ sở tri thức (MCP + Antigravity), cùng các quy trình tự động hóa (Claude Routines, Nightly Dreaming).
*   **Tính an toàn & Bền vững**: Chú trọng An toàn AI (AI Safety), Guardrails, Error Book và cơ chế tự sửa lỗi/làm sạch dữ liệu (Lint & Hygiene) để hệ thống vận hành bền vững không bị sập.

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết.
*   **Tư duy hệ thống**: Phân tách rõ ràng các mối quan tâm (Separation of Concerns), thiết kế kiến trúc 3 lớp, phân loại chặt chẽ vòng đời tri thức (8 trạng thái), và nguyên tắc tách bằng chứng trước/gộp nhóm sau (Decoupling before aggregation).
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu thông qua các đợt chạy nước rút (Learning Sprints 15-30 phút).
*   **Tự động hóa bảo trì**: Xây dựng các Agent tự trị để tự quản lý, tự sửa lỗi (`errorbook.py`), tự kiểm tra sức khỏe (`LintReport`) và tự liên kết tri thức định kỳ (Nightly Dreaming via `wiki.py`).
*   **Phản biện chi phí & Đánh giá thực tế**: Luôn đặt câu hỏi về tính kinh tế và hiệu năng (độ trễ, thông lượng) của giải pháp kỹ thuật trước khi triển khai thực tế.

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP, WiCER, ERCF, MRL, AWQ, A-MEM, Mem0, CAG, DCI*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền/phần cứng) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển và tối ưu theo pattern LLM-Wiki, hoàn thiện kiến trúc 3 lớp, các bản đồ MOC và hướng dẫn vận hành hằng ngày.
*   **Lõi Memory Evolution v4.0**: Hiện thực hóa và hoàn thiện cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0.
*   **Tối ưu hóa MCP Server & Antigravity**: Hoàn thiện các công cụ `wiki_ingest`, `wiki_save` và tối ưu trải nghiệm kết nối trực tiếp cơ sở tri thức cục bộ với AI editor Antigravity.
*   **Bù đắp dữ liệu thô**: Xử lý và bù capture cho 8 nguồn URL đang "untraceable" từ `alphaxiv.org` và HuggingFace ở các trang RAG.
*   **Phát triển kiến trúc ERCF (Gaze Estimation)**: Hoàn thiện Master Plan, chuẩn hóa quy trình huấn luyện, trích xuất ROI và đánh giá ablation cho kiến trúc ERCF.
*   **(suy luận)**: Nghiên cứu khả năng phát triển ứng dụng desktop bằng Deno (dựa trên việc theo dõi tính năng Deno Desktop từ v2.9.0).

---
*Tự sinh từ vault 2026-12-06 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
