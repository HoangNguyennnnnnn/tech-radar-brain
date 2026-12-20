---
type: persona
updated: 2026-12-20
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Kiến trúc Truy hồi nâng cao**: Nghiên cứu sâu các biến thể SOTA của RAG (Agentic RAG, GraphRAG, Self-RAG, Advanced RAG, Corrective RAG, Cache-Augmented Generation - CAG, A-RAG). Tối ưu hóa quy trình truy hồi đa bước thông qua 4-Signal Relevance Model, Bandit Learning & Sub-Query Decomposition, Direct Corpus Interaction (DCI) và các thuật toán biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER, 3 thao tác cốt lõi: Ingest/Query/Lint).
*   **Hệ thống bộ nhớ AI (Agentic Memory & Evolution)**: Xây dựng và vận hành Lõi Memory Evolution v4.0 dựa trên A-MEM và Mem0; quản lý 8 trạng thái biến động dữ liệu (ADD, MERGE, Re-ingest, NOOP, Mâu thuẫn, Supersede, Evolve, Propagation). Theo dõi sát các nghiên cứu về hỏng/sụp đổ bộ nhớ (Consolidation Failure, Gated Consolidation, theo dõi benchmark EvoMemBench, MemSkill, Useful Memories NeurIPS 2026). Nghiên cứu khung Agent tự trị và công cụ nâng cao (AutoGPT, Hermes Agent, AgentShield, ECC, CodeAct, Claude Code, CLAUDE.md).
*   **Tối ưu hóa LLM, Nén ngữ cảnh & Kiểm chứng Mạng nơ-ron**: Giải quyết "Context Bottleneck" qua nén KV Cache (Cartridges, LCLMs, Attention Matching, KVZip, Amortized Compression, Disposable LoRA, Buffer Tokens, Chunk Compression), tối ưu phần cứng/lượng tử hóa (FlashAttention, AWQ — ưu tiên chọn mặc định hơn GPTQ, Attention Sink in MSA, NVIDIA NIM Tuning). Đột phá trong kiểm chứng mạng nơ-ron (Neural Network Verification: CROWN, α-CROWN, Distributed αβ-CROWN) và các kiến trúc mới (KAN - Kolmogorov-Arnold Networks, Recursive Language Models).
*   **Biểu diễn đa độ phân giải & Vector**: Ứng dụng Matryoshka Representation Learning (MRL) trong Adaptive Retrieval, Adaptive Deployment và Adaptive Classification.
*   **Thị giác máy tính (Computer Vision) & Xe tự hành**: Nghiên cứu sâu ước lượng hướng nhìn (Appearance-Based Gaze Estimation) với kiến trúc ERCF (Eye-ROI Context Fusion), Geometry-aware ROI tokens, reliability-aware eye fusion, quy trình hiệu chuẩn 13 điểm (Calibration) và bộ dữ liệu EYEDIAP. Nghiên cứu mạng truyền thống (AlexNet, CNN Architecture, Channel Attention) và mô hình nhận thức góc nhìn xung quanh xe tự hành (SV-WAM, UniNav).
*   **Quản lý tri thức cá nhân (PKM) & LLM-Wiki**: Vận hành hệ thống "Bộ não thứ hai" (Second Brain) theo mô hình LLM-Wiki trên Obsidian, cấu trúc MOC (Map of Content), plugin Bases, Dataview, FalkorDB, mô hình Two-Vault và bộ công cụ `atomicstrata-llm-wiki-compiler`.
*   **Kỹ thuật hệ thống & Giao thức MCP**: Tích hợp giao thức MCP (Model Context Protocol) để nối trực tiếp cơ sở tri thức cục bộ với các AI editor (Antigravity, Cursor Plan Mode).
*   **Tài chính định lượng, Chuỗi khối & Toán ứng dụng**: Ứng dụng mô hình thống kê (ARCH/GARCH, Black-Scholes, Materiality Signal / Abnormal Edit Ratio - AER), mô hình ngôn ngữ tài chính (BloombergGPT), công nghệ Blockchain/DeFi/Bitcoin, và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator, Network-free AI).
*   **Học máy & Mô hình tạo sinh (Generative AI)**: Hiện tượng Benign Overfitting, các kỹ thuật giảm ảo giác (Chain-of-Thought, Chain-of-Verification - CoVe), Action-centered causal mask, mô hình dòng chảy (improved MeanFlow - iMF).
*   **Năng lực ngôn ngữ bổ trợ**: Đọc, viết và ghi chép thực tế bằng tiếng Nhật để làm việc với các hệ thống kỹ thuật (minh chứng qua ghi chú thực tế việc tích hợp MCP vào Antigravity bằng tiếng Nhật: *"今日はAntigravityにMCPを統合してみた..."*).

## Giá trị & ưu tiên
*   **Tối giản & Markdown-first**: Ưu tiên giải pháp kiến trúc phẳng, lưu trữ markdown cục bộ, thiết kế không hạ tầng thừa.
*   **Hiệu quả chi phí & Thông lượng thực tế**: Cân nhắc kỹ chi phí API (token), độ trễ (latency) và thông lượng (throughput) phần cứng (ví dụ: ưu tiên chọn AWQ làm mặc định hơn GPTQ dựa trên thực nghiệm; theo dõi tối ưu thông lượng 2x qua NVIDIA NIM Tuning).
*   **Kiểm chứng bằng số liệu thô (0-LLM)**: Luôn tham chiếu các benchmark chuẩn (2WikiMultiHopQA, RAG Benchmarks, RULER, LongBench, GSM8K, BrowseComp-Plus, DialSim, ARC-AGI Stream, EvoMemBench, MemSkill) và lưu trữ bảng số liệu chép nguyên văn từ nguồn (không qua tóm tắt LLM để tránh mất số).
*   **Tự động hóa & Tích hợp liền mạch**: Đánh giá cao trải nghiệm kết nối trực tiếp cơ sở tri thức cục bộ với công cụ lập trình (MCP + Antigravity/Cursor) và các quy trình tự động hóa tri thức (Claude Routines, Nightly Dreaming).
*   **Tính an toàn & Bền vững hệ thống**: Chú trọng An toàn AI (AI Safety, AgentShield), Guardrails, Error Book và các cơ chế tự làm sạch/kiểm tra sức khỏe tri thức (LintReport, Hygiene) để hệ thống vận hành bền vững không bị sập.

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Xây dựng working demo để kiểm chứng trực tiếp trước khi mở rộng lý thuyết hay tối ưu hóa.
*   **Tư duy hệ thống & Phân tách trách nhiệm (Separation of Concerns)**: Phân tách rõ ràng kiến trúc 3 lớp, phân loại chặt chẽ vòng đời tri thức (8 trạng thái biến động), tuân thủ nguyên tắc tách bằng chứng trước / gộp nhóm sau (Decoupling before aggregation).
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm -> Đo lường -> Cắt bỏ/Tối ưu thông qua các đợt chạy nước rút (Learning Sprints 15–30 phút theo dõi qua `progress.md`).
*   **Tự động hóa bảo trì & Tự sửa lỗi (Self-healing)**: Xây dựng các Agent tự trị để tự quản lý, tự sửa lỗi (`errorbook.py`), tự kiểm tra sức khỏe (`LintReport`) và tự liên kết tri thức định kỳ (Nightly Dreaming qua `wiki.py`).
*   **Phản biện chi phí & Hoài nghi thực tế**: Luôn đặt câu hỏi về tính kinh tế, hiện tượng suy giảm/sụp đổ bộ nhớ theo thời gian (Consolidation Failure / Useful Memories Become Faulty) và hiệu năng thực tế trước khi áp dụng công nghệ mới.

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, Knowledge Graph, KV Cache, MOC, Agentic Memory, MCP, WiCER, ERCF, MRL, AWQ, A-MEM, Mem0, CAG, DCI, KAN, CROWN, SV-WAM, iMF*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền/phần cứng/độ trễ) khi đề xuất giải pháp.
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển và tối ưu theo mô hình LLM-Wiki, hoàn thiện kiến trúc 3 lớp, hệ thống các bản đồ MOC, quy trình biên dịch tài liệu thô (`atomicstrata-llm-wiki-compiler`, BatchWiCER) và hướng dẫn vận hành hằng ngày.
*   **Phát triển Lõi Memory Evolution v4.0**: Hiện thực hóa và hoàn thiện cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0; giải quyết triệt để hiện tượng hỏng bộ nhớ hợp nhất (Consolidation Failure).
*   **Tối ưu hóa MCP Server & Antigravity**: Hoàn thiện các công cụ `wiki_ingest`, `wiki_save` và tối ưu trải nghiệm kết nối trực tiếp cơ sở tri thức cục bộ với AI editor Antigravity/Cursor.
*   **Bù đắp dữ liệu thô (Data Backfill)**: Xử lý bù capture cho 8 nguồn URL đang bị đánh dấu "untraceable" từ `alphaxiv.org` và HuggingFace ở các trang về RAG.
*   **Phát triển kiến trúc ERCF (Gaze Estimation)**: Hoàn thiện Master Plan, chuẩn hóa quy trình huấn luyện, trích xuất ROI tokens, quy trình hiệu chuẩn 13 điểm và đánh giá ablation cho kiến trúc ERCF trên bộ dữ liệu EYEDIAP.
*   **Theo dõi & Đánh giá các nghiên cứu SOTA**: Cập nhật các hướng đi mới nhất về Kiểm chứng mạng nơ-ron (Neural Verification - CROWN/αβ-CROWN, Distributed αβ-CROWN), KANs, Recursive Language Models, các kỹ thuật nén KV Cache và tối ưu thông lượng qua NVIDIA NIM Tuning.
*   Phát triển ứng dụng desktop cá nhân bằng Deno *(suy luận: dựa trên việc theo dõi và ghi chép tính năng Deno Desktop từ v2.9.0)*.

---
*Tự sinh từ vault 2026-12-20 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
