<alphaxiv-thinking-title title="Phân tích Theme 02 và tìm papers SOTA" />

<alphaxiv-thinking-title title="Đọc chi tiết các papers quan trọng nhất" />

<alphaxiv-thinking-title title="Tổng hợp kế hoạch SOTA" />

# Kế hoạch SOTA cho Theme 02 — Xây dựng Bộ não Thứ hai

Dựa trên nghiên cứu thực nghiệm mới nhất (2025–2026), đây là kế hoạch tham khảo với các phương pháp tiên tiến nhất hiện nay.

---

## 🔍 Bối cảnh: Vấn đề cốt lõi cần giải quyết

Nghiên cứu trực tiếp trên người dùng Obsidian tại IBM Research Brazil cho thấy một điều rất quan trọng:

> _"The strategy participants use to create and organize their knowledge in Obsidian is strongly related to their intended retrieval strategy for that knowledge."_

[Key Finding](https://alphaxiv.org/abs/2509.20187?page=6)

Nói cách khác: **cách bạn lưu ghi chú ngay từ đầu phải được thiết kế ngược từ cách bạn muốn tìm lại nó**. Đây là nguyên tắc kiến trúc quan trọng nhất cho toàn bộ kế hoạch.

Người dùng thực tế cũng xác định **4 chiến lược truy xuất** phổ biến: tìm kiếm text, click tag, theo link trong note, và theo folder — và mỗi chiến lược đòi hỏi cấu trúc Vault khác nhau. [Retrieval Strategies](https://alphaxiv.org/abs/2509.20187?page=6)

---

## 📐 Kiến trúc Tổng thể Đề xuất (SOTA Stack)

Thay vì chỉ dùng Antigravity + Obsidian đơn thuần, kế hoạch SOTA tích hợp một **Personal Knowledge Graph (PKG)** làm lõi ngữ nghĩa, lấy cảm hứng từ kiến trúc **EpisTwin** (Politecnico di Bari, 2026):

> _"Rather than treating the LLM as a probabilistic knowledge store, we use it as a structural architect to populate and reason over a Personal Knowledge Graph."_

[Architecture Motivation](https://alphaxiv.org/abs/2603.06290?page=1)

```
┌──────────────────────────────────────────────────────────┐
│                    INPUT LAYER                           │
│  Obsidian Notes │ Meeting notes │ Web clips │ Research   │
└─────────────────────────┬────────────────────────────────┘
                          │ Auto-ingest
┌─────────────────────────▼────────────────────────────────┐
│              PKG CONSTRUCTOR (Antigravity AI)            │
│  • LLM trích xuất semantic triples từ Markdown           │
│  • Multimodal: text + image + metadata                   │
│  • Community Detection (Leiden Algorithm)                │
└─────────────────────────┬────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────┐
│           PERSONAL KNOWLEDGE GRAPH (Neo4j / Local)      │
│  Nodes: Concepts, Projects, People, Events, Ideas        │
│  Edges: relates_to, derived_from, contradicts, supports  │
└──────────┬──────────────┬────────────────────────────────┘
           │ GraphRAG     │ Vector Search fallback
┌──────────▼──────────────▼────────────────────────────────┐
│              REASONING ENGINE                            │
│  • Graph-RAG (đa hop, cross-source)                      │
│  • Agentic Q&A qua Obsidian plugin / chat interface      │
└──────────────────────────────────────────────────────────┘
```

---

## 📅 Kế hoạch Triển khai Chi tiết (8 tuần)

### **Phase 1 — Foundation (Tuần 1–2): Setup & Vault Architecture**

**Mục tiêu**: Dựng nền tảng đúng chuẩn, tránh refactor về sau.

- **Folder Structure** — Áp dụng **PARA method** (Projects / Areas / Resources / Archives), nhưng mở rộng thêm layer `_Atomic` chứa các note khái niệm đơn vị nhỏ nhất:
  ```
  Vault/
  ├── 00_Inbox/          ← Capture nhanh, xử lý sau
  ├── 01_Projects/       ← Dự án đang active
  ├── 02_Areas/          ← Lĩnh vực dài hạn (backend, security...)
  ├── 03_Resources/      ← Kiến thức tham khảo
  ├── 04_Archives/       ← Đã hoàn thành
  └── _Atomic/           ← Single-concept notes (Evergreen notes)
  ```
- **Naming Convention**: `YYYY-MM-DD_Topic_Context.md` cho daily notes; `[CONCEPT] Ten_Khai_Niem.md` cho atomic notes
- **Metadata YAML chuẩn hóa** cho mọi note:
  ```yaml
  ---
  created: 2026-03-10
  tags: [project/symphony, domain/ai-orchestration, type/learning]
  status: draft | review | evergreen
  related: [[Agent_Design]], [[LangGraph]]
  confidence: low | medium | high
  ---
  ```
- **Daily Note Template** tích hợp 3 block: `#capture` (ghi nhanh) → `#process` (xử lý cuối ngày) → `#link` (liên kết sang note khác)
- **Sync & Backup**: Obsidian Sync **hoặc** iCloud/Git repo private (Git cho phép version history + diff)

---

### **Phase 2 — AI Integration (Tuần 3–4): Antigravity + Auto-linking**

**Mục tiêu**: Làm cho AI làm việc thay bạn trong khâu tổ chức.

- **Auto-tagging pipeline** với Antigravity:
  - Khi tạo note mới → Antigravity đọc nội dung → gợi ý tags dựa trên toàn bộ Vault
  - Prompt mẫu cho Antigravity: _"Đây là note mới. Dựa trên các tags hiện có trong vault {tag_list}, gợi ý 3-5 tags phù hợp và giải thích lý do"_
- **Auto-link suggestion**: Tích hợp plugin **Smart Connections** (SOTA Obsidian plugin dùng local embedding) kết hợp Antigravity để:
  - Tìm notes có **cosine similarity > 0.75** với note hiện tại
  - Phân biệt link "mạnh" (cùng concept) vs link "yếu" (cùng domain)
- **Summarization tự động**: Cuối mỗi tuần, Antigravity chạy batch summarize toàn bộ notes trong `00_Inbox/` → tạo "Weekly Digest" note

---

### **Phase 3 — Knowledge Graph (Tuần 5–6): Nâng cấp lên PKG**

**Mục tiêu**: Từ flat notes → semantic graph có thể query bằng ngôn ngữ tự nhiên.

Đây là bước phân biệt giữa PKB thông thường và **SOTA Personal AI**. Kiến trúc EpisTwin chỉ ra rằng RAG thuần vector không đủ cho cross-source reasoning — cần graph topology.

> _"EpisTwin's robust performance confirms that the PKG successfully preserves the topological dependencies between these isolated sources."_

[PKG Advantage](https://alphaxiv.org/abs/2603.06290?page=7)

- **Triple Extraction**: Dùng LLM (GPT-4o mini hoặc local Qwen3) đọc từng note → trích xuất semantic triples: `(Concept A) → [relates_to] → (Concept B)`
- **Graph Database**: Lưu vào **Neo4j** (local instance) hoặc đơn giản hơn là **Obsidian Canvas** cho visualize
- **Community Detection**: Chạy Leiden algorithm trên graph → tự động nhóm các notes liên quan thành "thematic clusters" → mỗi cluster có AI-generated summary
- **GraphRAG Query**: Khi cần hỏi _"Tôi đã học gì về AI Orchestration liên quan đến security?"_ → agent traverse graph thay vì vector search → kết quả chính xác hơn, trace được nguồn gốc

---

### **Phase 4 — Measurement & Optimization (Tuần 7–8): Đo lường & Tinh chỉnh**

**Mục tiêu**: Kiểm chứng đúng theo yêu cầu của tài liệu gốc.

| Chỉ số đánh giá                 | Cách đo                                                     | Target    |
| ------------------------------- | ----------------------------------------------------------- | --------- |
| **Tỷ lệ tái sử dụng kiến thức** | Đếm số lần link từ note mới dẫn đến note cũ / tổng note mới | > 40%     |
| **Tốc độ tìm kiếm**             | Thời gian từ câu hỏi → tìm ra note đúng (stopwatch test)    | < 30 giây |
| **Độ chính xác auto-tag**       | Human review: tag AI gợi ý có đúng không?                   | > 80%     |
| **Knowledge Graph coverage**    | % notes được kết nối vào PKG                                | > 70%     |
| **Retrieval precision**         | Trong top-5 gợi ý, bao nhiêu note thực sự liên quan         | > 3/5     |

---

## ⚠️ Rủi ro & Giải pháp (theo tài liệu + nghiên cứu)

| Rủi ro                         | Giải pháp SOTA                                                                                                                                                                                                                                         |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Thông tin lỗi thời**         | Thêm `last_reviewed` trong YAML + Spaced Repetition plugin (Obsidian SR) để nhắc review định kỳ                                                                                                                                                        |
| **Chi phí nhập liệu quá cao**  | Áp dụng rule "Inbox First" — capture nhanh, xử lý batch cuối ngày, không ép format ngay lập tức                                                                                                                                                        |
| **Bảo mật thông tin nhạy cảm** | Tách Vault: `Vault_Work` (đồng bộ) vs `Vault_Private` (local only); dùng **Obsidian plugin Encrypt** cho notes nhạy cảm; EpisTwin chứng minh local LLM đảm bảo _"physical sovereignty"_ [Data Sovereignty](https://alphaxiv.org/abs/2603.06290?page=8) |
| **Plugin security**            | Chỉ dùng plugins có > 50K downloads + open source; review code nếu cần                                                                                                                                                                                 |
| **Vault quá phức tạp**         | Nghiên cứu IBM Research khuyến nghị: cung cấp template mặc định để tránh "blank page" overwhelm [Design Recommendation](https://alphaxiv.org/abs/2509.20187?page=8)                                                                                    |

---

## 📦 Deliverables gợi ý (mapping với tài liệu gốc)

| Sản phẩm đầu ra        | Nội dung cụ thể                                                                          |
| ---------------------- | ---------------------------------------------------------------------------------------- |
| **Sample Vault**       | Vault mẫu với PARA structure + YAML templates + 20 atomic notes mẫu                      |
| **Workflow Diagram**   | Sơ đồ: Capture → Process → Link → Graph → Query                                          |
| **Plugin Setup Guide** | Danh sách plugin ưu tiên: Smart Connections, Dataview, Templater, Calendar, Obsidian-Git |
| **Báo cáo đo lường**   | Kết quả 4 chỉ số chính sau 4 tuần vận hành thực tế                                       |

---

## 🎯 Tóm tắt Nguyên tắc Cốt lõi

Điểm khác biệt lớn nhất của kế hoạch SOTA này so với cách làm thông thường là **thiết kế ngược từ truy xuất**: trước khi tạo note, hỏi _"tôi sẽ tìm lại nó bằng cách nào?"_. Kết hợp với lớp Knowledge Graph phía trên Obsidian, hệ thống không chỉ là "nơi lưu trữ" mà trở thành một **reasoning partner** thực sự — đúng tinh thần "bộ não thứ hai" mà tài liệu đề ra.
