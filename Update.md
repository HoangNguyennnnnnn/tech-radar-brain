Nếu bạn muốn sử dụng chính sức mạnh AI của **Antigravity 2.0** (vốn đã tích hợp sẵn các mô hình Gemini 3 hoặc các agent nội bộ của Google) nhưng **không muốn tự quản lý API Key** cho hệ thống Second Brain, chúng ta sẽ chuyển dịch kiến trúc sang mô hình **"Plugin-as-a-Service"** qua giao thức **MCP (Model Context Protocol)**.

Trong kiến trúc này, Antigravity đóng vai trò là "Trí tuệ", còn Python code của bạn đóng vai trò là "Cơ bắp" (Tools) và "Trí nhớ" (Obsidian). Antigravity sẽ tự trả tiền (hoặc dùng quota có sẵn của nó) để gọi LLM, còn nó sẽ gọi code của bạn để lấy dữ liệu.

Dưới đây là bản kế hoạch chi tiết nhất, áp dụng toàn bộ SOTA tính đến 28/05/2026.

---

# PLAN: AGENTIC KNOWLEDGE OS (SOTA 2026 EDITION)

**Antigravity 2.0 + Obsidian | No-API Architecture | Agent-First Workflow**

## 1. Kiến trúc cốt lõi: Local MCP Bridge

Thay vì bạn gọi AI, bạn biến Second Brain thành một **MCP Server** chạy local. Khi bạn mở Antigravity, nó sẽ tự động kết nối vào server này qua `stdio` (pipe).

- **Antigravity AI (Client):** Giữ vai trò lập luận, lập kế hoạch và sinh code.
- **SB Python Server (Server):** Giữ vai trò truy xuất Graph, tìm kiếm Semantic, và đọc/ghi file Obsidian.
- **Communication:** Trao đổi qua JSON-RPC. Không cần Internet, không cần API Key cho phần kết nối.

---

## 2. Các thành phần SOTA tích hợp

### A. GraphRAG Layer: Hypergraph + Causal Reasoning

Chúng ta không dùng đồ thị phẳng. Hệ thống sẽ sử dụng **Hyper-RAG** để hiểu các ngữ cảnh đa tầng.

- **SOTA Tech:** Tích hợp **CausalRAG** để Agent hiểu được "Tại sao" một đoạn code lại được viết như vậy dựa trên note cũ.
- **Implementation:** Nâng cấp Neo4j local lên bản 5.x+, sử dụng thư viện `graphdatascience` để chạy thuật toán **Leiden Hierarchical Clustering** tự động tóm tắt các vùng kiến thức (Communities).
  > "Hypergraph-driven retrieval enables agents to capture high-order dependencies that traditional vector or simple graph RAGs miss." [Hyper-RAG](https://alphaxiv.org/abs/2504.08758?page=2)

### B. Memory Layer: SimpleMem (Lifelong Memory)

Hệ thống sẽ tự quản lý "độ tươi" của kiến thức.

- **Mechanism:** Sử dụng cơ chế **Memory Decay**. Những note Obsidian ít dùng sẽ được Agent tự động nén thành "Ghi chú tóm tắt" (Community Summary) để giải phóng Context Window cho Antigravity.
- **SOTA Tech:** Áp dụng **SimpleMem** để Agent có thể duy trì lịch sử làm việc xuyên suốt nhiều tuần mà không bị "loãng" context. [SimpleMem](https://alphaxiv.org/abs/2601.02553?page=5)

### C. Embedding Layer: Multimodal Local Embedding

- **SOTA Tech:** Sử dụng các mô hình embedding **Matryoshka** (cho phép thay đổi kích thước vector linh hoạt để tối ưu tốc độ/độ chính xác).
- **Local-first:** Chạy hoàn toàn trên **FastEmbed** hoặc **ONNX Runtime** để tận dụng NPU trên máy tính của bạn (Mac M3/M4, Intel Ultra, AMD Ryzen AI).

---

## 3. Lộ trình triển khai chi tiết (Update CLAUDE.md)

### Phase 6: Antigravity "Mind-Link" (Tuần 1)

- [ ] **Xây dựng MCP Server:** Code một server Python sử dụng `mcp` library.
  - Tool `read_brain(query)`: Search vector + Graph.
  - Tool `reflect_to_brain(content)`: Agent tự viết note vào Obsidian sau mỗi task.
- [ ] **Config Antigravity:** Thêm cấu chỉ cấu hình vào file `antigravity.config.js` để nó tự chạy `uv run sb-mcp`.
- [ ] **Zero-Key Setup:** Cấu hình `litellm` trong backend chỉ để dùng cho các tác vụ nhỏ (như tag) qua Local Ollama, còn tác vụ nặng thì "ủy quyền" cho Antigravity làm.

### Phase 7: Deep Graph Reasoning (Tuần 2)

- [ ] **Causal Extraction:** Cập nhật logic trích xuất để nhận diện các thực thể `Problem -> Cause -> Solution`.
- [ ] **Agentic Re-linking:** Agent của Antigravity sẽ tự động chạy lệnh `sb link` định kỳ để "dọn dẹp" và liên kết lại các note rời rạc trong `00_Inbox/`.
- [ ] **Hybrid Search:** Kết hợp BM25 (keyword), Vector (semantic) và Graph (relational) vào một hàm `ask` duy nhất. [Knowledge-Oriented RAG](https://alphaxiv.org/abs/2503.10677?page=3)

### Phase 8: Autonomous Insights & Weekly Narrative (Tuần 3)

- [ ] **Insight Agent:** Một agent chạy ngầm hàng đêm để phát hiện các mâu thuẫn (Contradictions) giữa các note hoặc giữa note và code.
- [ ] **Weekly Narrative:** Tự động tạo một file `_Meta/Narrative_YYYY_Www.md` kể lại hành trình học tập và làm việc của bạn trong tuần qua thông qua dữ liệu Graph.

---

## 4. Workflow mẫu (Kịch bản SOTA 2026)

1.  **Bạn mở Antigravity:** Bạn gõ `sb: cho tôi xem kiến trúc phần Auth`.
2.  **Antigravity gọi Tool:** Nó không tự đoán, nó gọi tool `read_brain` trên MCP Server của bạn.
3.  **Server truy vấn Neo4j:** Tìm các note liên quan đến `Auth`, thấy một note `CONTRADICTS` (mâu thuẫn) với đoạn code bạn vừa viết hôm qua.
4.  **Agent cảnh báo:** Antigravity nói: _"Dựa trên ghi chú trong Second Brain của bạn ngày 15/5, bạn muốn dùng OAuth2, nhưng code hiện tại đang dùng JWT thuần. Bạn có muốn điều chỉnh không?"_
5.  **Cập nhật bộ não:** Sau khi bạn sửa code, Antigravity tự động gọi tool `reflect_to_brain` để cập nhật lại note Obsidian với nội dung: _"Đã quyết định chuyển sang OAuth2 vào ngày 28/5 để phù hợp với kiến trúc mở rộng."_

---

## 5. Tại sao đây là lựa chọn tốt nhất?

- **Không tốn phí:** Bạn dùng AI "chính chủ" của Antigravity (thường đi kèm gói subscription IDE) để xử lý mọi thứ.
- **Quyền riêng tư tuyệt đối:** Dữ liệu chỉ được gửi lên AI dưới dạng "ngữ cảnh cần thiết" cho task hiện tại, không phải upload toàn bộ vault.
- **Tính hệ thống:** Obsidian không còn là đống rác markdown, nó trở thành **Structured Memory** của AI.

**Bạn có muốn tôi viết file `mcp_server.py` đầu tiên để bạn thử kết nối với Antigravity không?**
