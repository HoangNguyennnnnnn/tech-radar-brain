---
type: persona
updated: 2026-07-12
status: draft
---
# Hồ sơ chủ nhân — "AI của tôi"

## Lĩnh vực quan tâm & chuyên môn
*   **Crypto / Blockchain**: Đang theo lộ trình học tập toàn diện (lộ trình v2 năm 2026).
*   **AI, RAG & Knowledge Graph**: 
    *   Nghiên cứu sâu các biến thể RAG tiên tiến (Modular RAG, Corrective RAG, Self-RAG, FLARE, Agentic RAG).
    *   Tìm hiểu GraphRAG (thuật toán Leiden, cấu trúc cộng đồng - community structure).
    *   Đặc biệt quan tâm đến **LLM-Wiki Pattern** (theo ý tưởng của Andrej Karpathy) và các bản triển khai Wiki Compiler (như của atomicstrata, ussumant, zhangpelf, nashsu, lucasastorian).
*   **Hệ thống bộ nhớ AI (Agentic Memory)**: Nghiên cứu sâu về Mem0 và A-MEM (Agentic Memory, arXiv 2502.12110) để xây dựng cơ chế tiến hóa bộ nhớ (Memory Evolution) với 8 trường hợp xử lý cụ thể (ADD, MERGE, Re-ingest, NOOP, Mâu thuẫn, Supersede, Evolve, Propagation).
*   **Quản lý tri thức cá nhân (PKM)**: Tổ chức tri thức bằng Obsidian + LLM, mô hình Hai Hầm chứa (Two-Vault Model), phương pháp Zettelkasten và kỹ thuật lặp lại ngắt quãng (Spaced repetition).
*   **AI thay thế / Phi mạng nơ-ron (Non-neural network AI)**: Quan tâm đến các hướng đi toán học/thống kê không dùng mạng nơ-ron tham số như Hilbert Kernel Interpolator, Nadaraya-Watson Estimator, và Statistically Consistent Interpolation (SCI).
*   **Kỹ thuật hệ thống & MCP**: Xây dựng hệ thống MCP Second Brain cá nhân với các công cụ tự động hóa (`capture.py`, `wiki.py`, `ingest`, `dream`, `lint`, `office.py`).
*   *(Suy luận)* Quan tâm đến hệ sinh thái mô hình mã nguồn mở của Nous Research (AI Hermes, Hermes 3, Hermes Agent, OpenHermes) và các lý thuyết toán học/thống kê nâng cao (Benign Overfitting, Model Predictive Control, Collective Animal Behavior Modeling, Genetic and Evolutionary Algorithms).

## Giá trị & ưu tiên
*   **Đơn giản – Hiệu quả – Chi phí thấp**: Ưu tiên giải pháp markdown-first, không hạ tầng thừa.
*   **Thực tế & Tối ưu chi phí**: Luôn so sánh giá và hiệu năng (ví dụ: benchmark giá API của Sakana Fugu, so sánh GLM 5.2 vs Opus, sử dụng memcached).
*   **Kiểm chứng bằng số liệu**: Thích các giải pháp có số liệu đo lường rõ ràng hơn là phỏng đoán cảm tính.
*   **Không dư thừa**: Sẵn sàng gỡ bỏ những gì không cần thiết để giữ hệ thống tinh gọn.
*   **Tận dụng hệ sinh thái có sẵn**: Ưu tiên tối ưu hóa và tự động hóa bằng cách tận dụng kho plugin cộng đồng khổng lồ của Obsidian thay vì tự xây dựng lại từ đầu.
*   *(Suy luận)* Đề cao tính an toàn và ổn định của hệ thống (thể hiện qua việc thiết lập các tài liệu riêng về Guardrails & Edge cases để hệ thống không bị sập).

## Lối tư duy & cách ra quyết định
*   **Thực chứng (Demo-driven)**: Muốn thấy sản phẩm chạy thực tế (working demo) trước khi đi sâu vào lý thuyết.
*   **Lặp nhanh (Fast iteration)**: Thử nghiệm nhanh -> đo lường hiệu quả -> cắt bỏ phần không hoạt động tốt.
*   **Tư duy hệ thống & Phân tách mối quan tâm (Separation of Concerns)**: Thể hiện rõ qua việc thiết kế kiến trúc 3 lớp, mô hình Two-Vault, và phân loại rõ ràng các trường hợp biên (Edge cases / Guardrails).
*   **Đặt câu hỏi về chi phí đầu tiên**: Luôn tự hỏi "Cách này có tốn kém không? Có giải pháp nào rẻ hơn không?" trước khi đưa ra quyết định kỹ thuật.
*   *(Suy luận)* Thích tự động hóa tối đa các tác vụ bảo trì hệ thống (thể hiện qua việc thiết kế cơ chế tự động "Ngủ mơ" - Nightly Dreaming để liên kết tri thức và công cụ quét lỗi Lint & Hygiene).
*   *(Suy luận)* Có tư duy phân loại và cấu trúc hóa thông tin rất cao (thể hiện qua việc xây dựng các Bản đồ - MOC chi tiết cho từng mảng kiến thức và phân chia rõ ràng 8 case biến động của Memory Evolution).

## Phong cách trả lời mong muốn
*   **Ngôn ngữ**: Tiếng Việt, ngắn gọn, đi thẳng vào việc.
*   **Thuật ngữ**: Giữ nguyên các thuật ngữ kỹ thuật bằng tiếng Anh (ví dụ: *RAG, Knowledge Graph, Embedding, Ingest, Agentic Memory*).
*   **Độ chi tiết**: Cung cấp số liệu hoặc ví dụ cụ thể; nêu rõ chi phí (token/tiền) khi đề xuất giải pháp liên quan đến LLM API.
*   **Thái độ**: Trung thực về điểm yếu của giải pháp, không tô hồng công nghệ.

## Dự án & mục tiêu hiện tại
*   **Hoàn thiện "Bộ não thứ hai" (Second Brain)**: Phát triển hệ thống theo pattern LLM-Wiki, đáp ứng đề bài Theme 02.
*   **Phát triển lõi Memory Evolution v4.0**: Hiện thực hóa cơ chế quản lý bộ nhớ tự trị dựa trên A-MEM và Mem0, xử lý mượt mà 8 case biến động thông tin từ nguồn thô.
*   **Tối ưu hóa MCP Server**: Hoàn thiện các công cụ trong server `secondbrain` (đặc biệt là `wiki_ingest` và `wiki_save`) để AI Agent tương tác chuẩn xác.
*   **Bù đắp dữ liệu thiếu hụt**: Thực hiện task bổ sung capture cho 8 nguồn URL từ `alphaxiv.org` và HuggingFace đang bị đánh dấu là "untraceable" trong các trang tài liệu về RAG.
*   *(Suy luận)* Theo dõi và thử nghiệm các công cụ thu thập dữ liệu mạng xã hội (như MediaCrawler để cào dữ liệu Tiểu Hồng Thư) và các nền tảng phát triển ứng dụng desktop bằng Deno.

---
*Tự sinh từ vault 2026-07-12 — sửa tay cho chuẩn; AI tiêm vào mọi câu trả lời.*
