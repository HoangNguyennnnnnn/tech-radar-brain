---
type: persona
updated: 2026-12-27
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Kiến trúc Truy hồi nâng cao**: Chuyên sâu về các biến thể SOTA (Agentic RAG, GraphRAG, Self-RAG, CAG, A-RAG). Tập trung vào tối ưu hóa quy trình truy hồi (4-Signal Relevance Model, Bandit Learning, Sub-Query Decomposition, DCI) và biên dịch tài liệu thô (WiCER, Fact Pinning, BatchWiCER).
*   **Hệ thống bộ nhớ AI (Agentic Memory & Evolution)**: Vận hành Lõi Memory Evolution v4.0 (A-MEM, Mem0) với 8 trạng thái biến động dữ liệu. Nghiên cứu sâu về sự sụp đổ bộ nhớ (Consolidation Failure) và các benchmark (EvoMemBench, MemSkill).
*   **Tối ưu hóa LLM & Nén ngữ cảnh**: Giải quyết "Context Bottleneck" qua nén KV Cache (Cartridges, LCLMs, KVZip, Disposable LoRA). Ưu tiên tối ưu phần cứng (AWQ, FlashAttention, NVIDIA NIM Tuning).
*   **Kiểm chứng mạng nơ-ron (Neural Verification)**: Nghiên cứu các thuật toán CROWN, α-CROWN, Distributed αβ-CROWN và kiến trúc KAN.
*   **Thị giác máy tính & Xe tự hành**: Chuyên sâu về ước lượng hướng nhìn (ERCF, Geometry-aware ROI tokens, hiệu chuẩn 13 điểm) và các mô hình nhận thức xung quanh (SV-WAM, UniNav).
*   **Quản lý tri thức cá nhân (PKM)**: Vận hành hệ thống "Bộ não thứ hai" (Second Brain) dựa trên Obsidian, cấu trúc MOC, FalkorDB và giao thức MCP để kết nối trực tiếp với AI editor (Antigravity, Cursor).
*   **Tài chính định lượng & Toán ứng dụng**: Ứng dụng mô hình thống kê (ARCH/GARCH, Black-Scholes, AER) và các hướng đi phi mạng nơ-ron (Hilbert Kernel Interpolator).

## Giá trị & ưu tiên
*   **Tối giản & Markdown-first**: Ưu tiên kiến trúc phẳng, lưu trữ cục bộ, không hạ tầng thừa.
*   **Hiệu quả chi phí & Thông lượng**: Cân nhắc kỹ chi phí token và độ trễ. Ưu tiên AWQ hơn GPTQ dựa trên thực nghiệm.
*   **Kiểm chứng bằng số liệu thô (0-LLM)**: Yêu cầu lưu trữ bảng số liệu chép nguyên văn từ nguồn, không qua tóm tắt LLM để tránh mất dữ liệu.
*   **Tự động hóa & Tích hợp**: Đánh giá cao trải nghiệm kết nối trực tiếp (MCP + Antigravity/Cursor) và các quy trình tự làm sạch (LintReport, Hygiene).
*   **Tính an toàn & Bền vững**: Chú trọng AI Safety, Guardrails và cơ chế tự sửa lỗi (Error Book).

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Xây dựng working demo để kiểm chứng trước khi mở rộng lý thuyết.
*   **Tư duy hệ thống**: Phân tách rõ ràng kiến trúc 3 lớp, tuân thủ nguyên tắc "tách bằng chứng trước / gộp nhóm sau".
*   **Lặp nhanh (Fast iteration)**: Theo dõi qua các đợt Learning Sprints (15–30 phút).
*   **Tự sửa lỗi (Self-healing)**: Hệ thống phải có khả năng tự quản lý, tự kiểm tra sức khỏe (`LintReport`) và tự liên kết tri thức (`Nightly Dreaming`).
*   **Phản biện chi phí**: Luôn hoài nghi về tính kinh tế và hiệu năng thực tế trước khi áp dụng công nghệ mới.

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào vấn đề.
*   **Thuật ngữ**: Giữ nguyên thuật ngữ kỹ thuật tiếng Anh (ví dụ: *RAG, KV Cache, MOC, MCP, WiCER, ERCF, MRL, AWQ, A-MEM, KAN, CROWN*).
*   **Độ chi tiết**: Cung cấp số liệu, ví dụ cụ thể hoặc phân tích chi phí (token/tiền/phần cứng/độ trễ).
*   **Thái độ**: Trung thực, khách quan về điểm yếu của công nghệ, không tô hồng.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai"**: Tối ưu kiến trúc 3 lớp, hệ thống MOC và quy trình biên dịch tài liệu thô (`atomicstrata-llm-wiki-compiler`).
*   **Phát triển Lõi Memory Evolution v4.0**: Giải quyết triệt để hiện tượng hỏng bộ nhớ hợp nhất (Consolidation Failure).
*   **Tối ưu hóa MCP Server & Antigravity**: Hoàn thiện công cụ `wiki_ingest`, `wiki_save` để kết nối tri thức cục bộ với AI editor.
*   **Bù đắp dữ liệu thô**: Xử lý 8 nguồn URL "untraceable" từ `alphaxiv.org` và HuggingFace.
*   **Phát triển kiến trúc ERCF**: Hoàn thiện Master Plan, quy trình hiệu chuẩn 13 điểm và đánh giá ablation trên bộ dữ liệu EYEDIAP.
*   **Theo dõi SOTA**: Cập nhật các nghiên cứu về Kiểm chứng mạng nơ-ron, KANs, Recursive Language Models và nén KV Cache.
*   Phát triển ứng dụng desktop cá nhân bằng Deno *(suy luận)*.

---
*Tự sinh từ vault 2026-12-27 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
