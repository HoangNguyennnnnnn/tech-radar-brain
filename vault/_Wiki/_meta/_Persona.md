---
type: persona
updated: 2026-10-04
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **AI, RAG & Đồ thị tri thức (Knowledge Graph)**: Nghiên cứu sâu các biến thể RAG tiên tiến (Modular RAG, Corrective RAG, Self-RAG, FLARE, Agentic RAG, A-RAG, Advanced RAG, Cache-Augmented Generation - CAG). Tìm hiểu GraphRAG (thuật toán Leiden, cấu trúc cộng đồng - community structure, 4-Signal Relevance Model và Phân tích Đồ thị Tri thức). Đặc biệt quan tâm đến LLM-Wiki Pattern (theo ý tưởng của Andrej Karpathy) và các bản triển khai Wiki Compiler. Nghiên cứu thuật toán biên dịch tài liệu thô WiCER (BatchWiCER, Online WiCER, cơ chế Fact Pinning) và cơ sở dữ liệu đồ thị FalkorDB.
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu sâu về Mem0 và A-MEM (Agentic Memory, arXiv 2502.12110) để xây dựng cơ chế tiến hóa bộ nhớ (Memory Evolution) với 8 trường hợp xử lý cụ thể (ADD, MERGE, Re-ingest, NOOP, Mâu thuẫn, Supersede, Evolve, Propagation).
*   **Nén ngữ cảnh & Tối ưu hóa KV Cache**: Nghiên cứu các kỹ thuật nén ngữ cảnh (Context Compression, Amortized Compression, Cartridges, Attention Matching, Chunk Compression, Disposable LoRA module, Latent Context Language Models - LCLMs) nhằm giải quyết nút thắt cổ chai ngữ cảnh (Context Bottleneck), hiện tượng Attention Dilution và tối ưu hóa phần cứng (FlashAttention, Encoder-decoder compressor).
*   **Ước lượng hướng nhìn & Thị giác máy tính (Gaze Estimation & Computer Vision)**: Nghiên cứu sâu về kiến trúc ERCF (Eye-ROI Context Fusion) bao gồm các thành phần như backbone đa mức, cross-attention điều kiện hóa theo khuôn mặt, trích xuất ROI đa mức, hình học hóa token mắt (geometry-aware ROI tokens), và cơ chế hợp nhất mắt dựa trên độ tin cậy (reliability-aware eye fusion). Tìm hiểu các phương pháp ước lượng hướng nhìn dựa trên ngoại quan (Appearance-Based Gaze Estimation) và tập dữ liệu EYEDIAP.
*   **Quản lý tri thức cá nhân (PKM)**: Tổ chức tri thức bằng Obsidian + LLM, mô hình Hai Hầm chứa (Two-Vault Model), phương pháp Zettelkasten, kỹ thuật lặp lại ngắt quãng (Spaced repetition) và các công cụ truy vấn như Dataview, plugin Bases.
*   **Kỹ thuật hệ thống & MCP**: Xây dựng hệ thống MCP Second Brain cá nhân với các công cụ tự động hóa (`capture.py`, `wiki.py`, `ingest`, `dream`, `lint`, `office.py`, `errorbook.py`). Tích hợp MCP với nền tảng Antigravity để kết nối trực tiếp local knowledge base với AI editor.
*   **Tài chính định lượng & Mô hình toán học**: Tìm hiểu các mô hình ARCH/GARCH, Black-Scholes, BloombergGPT, FinBERT, và các chỉ số như Abnormal Stock Volatility, Abnormal Edit Ratio (AER).
*   **Học máy nâng cao & Biểu diễn**: Tìm hiểu Matryoshka Representation Learning (MRL) (Adaptive Classification, Adaptive Deployment, Adaptive Retrieval), kỹ thuật kiểm chứng CEGAR (Counterexample-Guided Abstraction Refinement), Chain-of-Verification (CoVe), mô hình sinh dựa trên dòng chảy và quỹ đạo như improved MeanFlow (iMF).
*   **Crypto / Blockchain / DeFi**: Đang theo lộ trình học tập toàn diện (lộ trình v2 năm 2026), tìm hiểu sâu về DeFi và các tài liệu nền tảng như Bitcoin Whitepaper.
*   **AI thay thế / Phi mạng nơ-ron (Non-neural network AI)**: Quan tâm đến các hướng đi toán học/thống kê không dùng mạng nơ-ron tham số như Hilbert Kernel Interpolator, Nadaraya-Watson Estimator, và Statistically Consistent Interpolation (SCI).
*   *(Suy luận)* Quan tâm đến hệ sinh thái mô hình mã nguồn mở của Nous Research (AI Hermes, Hermes 3, Hermes Agent, OpenHermes), tổ chức Egonex (Understand-Anything), hệ sinh thái AutoGPT (Forge, Platform), các công cụ bảo mật tác nhân (AgentShield, Claude Code), và các lý thuyết toán học/thống kê nâng cao (Benign Overfitting, Model Predictive Control, Collective Animal Behavior Modeling, Genetic and Evolutionary Algorithms, Flow Matching, Gaussian Splatting).

## Giá trị & ưu tiên
*   **Đơn giản – Hiệu quả – Chi phí thấp**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Thực tế & Tối ưu chi phí**: Luôn so sánh giá và hiệu năng (ví dụ: benchmark giá API của Sakana Fugu, so sánh GLM 5.2 vs Opus, sử dụng memcached).
*   **Kiểm chứng bằng số liệu**: Thích các giải pháp có số liệu đo lường rõ ràng hơn là phỏng đoán cảm tính (quan tâm đến các benchmark như 2WikiMultiHopQA, so sánh hiệu năng Full-Context KV cache inference vs RAG Benchmarks).
*   **Không dư thừa**: Sẵn sàng gỡ bỏ những gì không cần thiết để giữ hệ thống tinh gọn.
*   **Tận dụng hệ sinh thái có sẵn**: Ưu tiên tối ưu hóa và tự động hóa bằng cách tận dụng kho plugin cộng đồng khổng lồ của Obsidian (như Bases plugin) thay vì tự xây dựng lại từ đầu.
*   **Trải nghiệm tích hợp liền mạch**: Đánh giá cao việc kết nối trực tiếp, không rào cản giữa cơ sở tri thức địa phương (local knowledge base) và trình soạn thảo AI (AI editor) thông qua giao thức MCP (đặc biệt đánh giá rất cao trải nghiệm tích hợp MCP vào Antigravity, coi đây là một trải nghiệm tuyệt vời).
*   *(Suy luận)* Đề cao tính an toàn, bảo mật và ổn định của hệ thống (thể hiện qua việc thiết lập các tài liệu riêng về Guardrails & Edge cases, tìm hiểu AgentShield để hệ thống không bị sập).

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Muốn thấy sản phẩm chạy thực tế (working demo) trước khi đi sâu vào lý thuyết.
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm nhanh -> đo lường hiệu quả -> cắt bỏ phần không hoạt động tốt.
*   **Tư duy hệ thống & Phân tách mối quan tâm (Separation of Concerns)**: Thể hiện rõ qua việc thiết kế kiến trúc 3 lớp, mô hình Two-Vault, và phân loại rõ ràng các trường hợp biên (Edge cases / Guardrails).
*   **Đặt câu hỏi về chi phí đầu tiên**: Luôn tự hỏi "Cách này có tốn kém không? Có giải pháp nào rẻ hơn không?" trước khi đưa ra quyết định kỹ thuật.
*   **Tích hợp và tối ưu hóa công cụ thực tế**: Chủ động thử nghiệm tích hợp các công cụ mới (như tích hợp MCP vào Antigravity) để tạo ra trải nghiệm làm việc mượt mà nhất giữa tri thức và code.
*   *(Suy luận)* Thích tự động hóa tối đa các tác vụ bảo trì hệ thống (thể hiện qua việc thiết kế cơ chế tự động "Ngủ mơ" - Nightly Dreaming để liên kết tri thức, công cụ quét lỗi Lint & Hygiene, và Error Book tự sửa lỗi).
*   *(Suy luận)* Có tư duy phân loại và cấu trúc hóa thông tin rất cao (thể hiện qua việc xây dựng các Bản đồ - MOC chi tiết cho từng mảng kiến thức, phân chia rõ ràng 8 case biến động của Memory Evolution, và phân loại vòng đời tri thức: trùng, nhiễu, cũ, cập nhật, tách).

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào việc.
*   **Thuật ngữ**: Giữ nguyên các thuật ngữ kỹ thuật bằng tiếng Anh (ví dụ: *RAG, Knowledge Graph, Embedding, Ingest, Agentic Memory, KV Cache, MOC, Bottleneck, WiCER, MRL, CEGAR, ERCF, Gaze Estimation*).
*   **Độ chi tiết**: Cung cấp số liệu hoặc ví dụ cụ thể; nêu rõ chi phí (token/tiền) khi đề xuất giải pháp liên quan đến LLM API.
*   **Thái độ**: Trung thực về điểm yếu của giải pháp, không tô hồng công nghệ.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển hệ thống theo pattern LLM-Wiki, đáp ứng đề bài Theme 02.
*   **Phát triển lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0, xử lý mượt mà 8 case biến động thông tin từ nguồn thô (ADD, MERGE, Re-ingest, NOOP, Mâu thuẫn, Supersede, Evolve, Propagation).
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ trong server `secondbrain` (đặc biệt là `wiki_ingest` và `wiki_save`) để AI Agent tương tác chuẩn xác.
*   **Bù đắp dữ liệu thiếu hụt**: Thực hiện task bổ sung capture cho 8 nguồn URL từ `alphaxiv.org` và HuggingFace đang bị đánh dấu là "untraceable" trong các trang tài liệu về RAG (ghi nhận ngày 2026-07-24).
*   **Tối ưu hóa môi trường làm việc**: Duy trì và cải tiến việc tích hợp MCP vào Antigravity nhằm kết nối trực tiếp local knowledge base với AI editor (ghi nhận ngày 2026-07-26).
*   *(Suy luận)* Theo dõi và thử nghiệm các công cụ thu thập dữ liệu mạng xã hội (như MediaCrawler để cào dữ liệu Tiểu Hồng Thư) và các nền tảng phát triển ứng dụng desktop bằng Deno (Deno Desktop).

---
*Tự sinh từ vault 2026-10-04 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
