<alphaxiv-thinking-title title="Analyzing project and planning research" />

Tôi sẽ nghiên cứu các hướng SOTA liên quan đến dự án: GraphRAG, PKM systems, memory architecture cho LLM, và knowledge graph reasoning. Để chạy song song cho nhanh.

<alphaxiv-thinking-title title="Reading key papers in parallel" />

<alphaxiv-thinking-title title="Composing comprehensive improvement analysis" />

Được rồi, tôi đã đọc các paper SOTA gần nhất và tổng hợp Obsidian ecosystem hiện tại. Đây là phân tích đầy đủ:

---

## 🔍 Tổng quan: Dự án đang ở đâu so với SOTA?

Kiến trúc hiện tại của bạn **gần với Microsoft GraphRAG gốc (2024)**, nhưng cộng đồng nghiên cứu đã có nhiều bước tiến đáng kể trong 2025–2026. Dưới đây là roadmap cải thiện theo từng tầng.

---

## 📊 Lớp GraphRAG — Nâng cấp SOTA

### Vấn đề cốt lõi với kiến trúc GraphRAG hiện tại của bạn

[From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://alphaxiv.org/abs/2404.16130) (Microsoft, gốc của approach bạn đang dùng) có một nhược điểm quan trọng:

> "GraphRAG adopt a tightly coupled entity-event homogeneous structure, hindering the integration of original context and summary information into the graph. This results in inconsistencies in retrieval methods (separating local and global retrieval) and leads to coarse-grained retrieval."

[GraphRAG Limitation](https://alphaxiv.org/abs/2504.11544?page=1)

Bạn hiện có schema đồng nhất (5 node type: Concept, Project, Person, Event, Idea). Vấn đề: truy xuất local và global bị **tách rời nhân tạo**, và khi retrieve một entity thì **kéo theo toàn bộ relations** không phân biệt relevance.

---

### Cải thiện 1: NodeRAG — Heterogeneous Graph Structure

[NodeRAG: Structuring Graph-based RAG with Heterogeneous Nodes](https://alphaxiv.org/abs/2504.11544) (Columbia/Penn/Lehigh, Apr 2025) đề xuất graph với nhiều _loại node khác nhau_, mỗi loại có vai trò riêng trong retrieval pipeline:

> "NodeRAG, a graph-centric framework introducing heterogeneous graph structures that enable the seamless and holistic integration of graph-based methodologies into the RAG workflow."

[NodeRAG Overview](https://alphaxiv.org/abs/2504.11544?page=1)

**Áp dụng vào Second Brain:**

| Node Type (NodeRAG)        | Mapping vào vault của bạn                                          |
| -------------------------- | ------------------------------------------------------------------ |
| **Text chunk node**        | Đoạn văn cụ thể trong note (hiện bạn chỉ lưu title-level)          |
| **Entity node**            | Giữ nguyên Concept/Person/Project/Event/Idea                       |
| **Relation node**          | Biến edge thành _first-class node_ (e.g., "Quyết định chọn Neo4j") |
| **Attribute node**         | Properties của entity (confidence, domain, date)                   |
| **Community summary node** | Giữ nguyên, nhưng kết nối trực tiếp vào graph thay vì tách riêng   |
| **High-level element**     | Narrative/Insight note trong `_Meta/`                              |

Kết quả: local và global search **cùng một graph traversal**, không còn hai pipeline riêng. Retrieval precision trên multi-hop benchmarks cải thiện rõ rệt.

---

### Cải thiện 2: HyperGraphRAG — Quan hệ n-chiều

[HyperGraphRAG: Retrieval-Augmented Generation via Hypergraph-Structured Knowledge Representation](https://alphaxiv.org/abs/2503.21322) (NUS/NTU, Mar 2025) giải quyết giới hạn của triple `(Subject, Predicate, Object)`:

- **Binary triple hiện tại:** `(Claude_Code) → [SUPPORTS] → (MCP_Protocol)`
- **Hyperedge:** `{Claude_Code, MCP_Protocol, Antigravity, JSON-RPC}` với context "MCP Bridge Architecture" — biểu diễn **quan hệ n-chiều** trong một edge duy nhất

**Ý nghĩa thực tế cho Second Brain:** Khi bạn note về một quyết định kiến trúc phức tạp (ví dụ Phase 6 MCP Bridge), nó liên quan đến nhiều entity _đồng thời_, không phải theo chuỗi binary. HyperEdge capture được điều này chính xác hơn.

Dự án của bạn đã mention "Hyper-RAG" trong tech stack, nhưng `graph.py` vẫn dùng triples. Đây là gap thực sự.

---

### Cải thiện 3: ArchRAG — Attributed Community Detection

[ArchRAG: Attributed Community-based Hierarchical Retrieval-Augmented Generation](https://alphaxiv.org/abs/2502.09891) (CUHK-Shenzhen, Feb 2025) cải thiện bước community detection: thay vì chỉ dùng Leiden (structural clustering), ArchRAG **kết hợp node attributes** (như domain tag, confidence level, date) vào quá trình phân cụm.

**Lợi ích cho vault của bạn:** Community của "domain/ai-orchestration" và "domain/systems-design" sẽ không bị trộn lẫn chỉ vì chúng có nhiều link với nhau — attributes giúp tạo ra các community có nghĩa ngữ nghĩa hơn.

---

### Cải thiện 4: Deep GraphRAG — Adaptive Integration

[Deep GraphRAG: A Balanced Approach to Hierarchical Retrieval and Adaptive Integration](https://alphaxiv.org/abs/2601.11144) (Ant Group/Zhejiang, Jan 2026) giải quyết trade-off local vs global bằng **adaptive routing**: tự động chọn mức độ graph traversal (local 1-hop, community-level, hay global summary) dựa vào query complexity.

**Áp dụng vào `query.py`:** Thay vì hard-code hybrid search (BM25 + Vector + Graph), thêm một query classifier nhỏ để route:

- _"Khái niệm X là gì?"_ → local entity search
- _"Các chủ đề chính tuần này?"_ → community summary
- _"Quyết định nào ảnh hưởng đến architecture?"_ → multi-hop graph traversal

---

## 🧠 Lớp Memory — Nâng cấp SimpleMem

Hiện tại bạn dùng **SimpleMem** (auto-summarize rarely-accessed notes vào community summaries). Đây là approach passive và static. SOTA đã tiến xa hơn:

### Memory Consolidation chủ động

Lấy cảm hứng từ bộ nhớ người (hippocampus/neocortex), có thể thêm:

- **Working memory** — context window của session hiện tại (đã có qua MCP)
- **Episodic memory** — note cụ thể với timestamp (đã có)
- **Semantic memory** — community summaries (đã có)
- **⭐ Procedural memory** — _chưa có_ — patterns cách bạn thường capture/organize. Ví dụ: "khi gặp `type/learning` + `domain/ai`, thường link tới `_Atomic/Agent_Design.md`" → có thể học và auto-suggest

### Memory Decay cải thiện

Thay vì confidence-based intervals đơn giản (low 7d/medium 21d/high 60d), SOTA recommendation:

**FSRS (Free Spaced Repetition Scheduler)** — thuật toán ML-based thay thế SM-2, được dùng trong Obsidian Spaced Repetition plugin (> 500K downloads). FSRS dùng 4 tham số `(D, S, R, t)` (difficulty, stability, retrievability, elapsed time) để predict xác suất quên chính xác hơn so với interval cố định.

```python
# Thay vì:
REVIEW_INTERVALS = {"low": 7, "medium": 21, "high": 60}

# Có thể tích hợp:
# pip install fsrs4anki-helper  # hoặc port thuật toán
def fsrs_next_review(stability: float, difficulty: float, retrievability: float) -> int:
    # R = e^(-t/S), target R = 0.9
    return int(-stability * math.log(0.9))
```

---

## 🗺️ Obsidian Native Features — Khai thác chưa đủ

### 1. Canvas (Core Plugin từ v1.6, Oct 2025)

Canvas là **visual board** trong Obsidian — kết nối notes, web pages, media thành bản đồ không gian. Đây là tính năng mạnh mà dự án chưa khai thác:

**Cơ hội tự động hóa:**

```python
# Phase 9: Auto-generate Canvas từ community detection
def community_to_canvas(community_nodes: list[Node], summary: str) -> str:
    """Tạo .canvas JSON từ một community cluster"""
    # Obsidian Canvas format: JSON với nodes/edges
    canvas = {
        "nodes": [
            {"id": n.id, "type": "file", "file": n.note_path,
             "x": layout_x(i), "y": layout_y(i), "width": 250, "height": 60}
            for i, n in enumerate(community_nodes)
        ],
        "edges": [...]
    }
    return json.dumps(canvas)
```

Kết quả: mỗi community trong Neo4j có thể tương ứng với một **Canvas file** trong `_Meta/Maps/`, cho phép visualize knowledge graph _trực tiếp trong Obsidian_ mà không cần Neo4j Bloom.

### 2. Properties (Native YAML UI)

Obsidian Properties (introduced v1.4) biến YAML frontmatter thành UI có thể click. Plugin **Dataview** và **Templater** đã tích hợp. Bạn có thể thêm property type hints:

```yaml
# Thêm vào vault/_Meta/obsidian-properties.json
{
  "confidence": { "type": "dropdown", "options": ["low", "medium", "high"] },
  "last_reviewed": { "type": "date" },
  "related": { "type": "multitext" },
}
```

### 3. Obsidian Bases (Plugin mới, 2025-2026)

**Bases** là tính năng database-like (table view với filter/sort) tương tự Notion database nhưng trên flat Markdown. Plugin đang trong giai đoạn early access. Có thể replace một số Dataview queries phức tạp bằng Bases views đơn giản hơn.

### 4. Enhanced Canvas Plugin

Plugin **Enhanced Canvas** (community) bổ sung backlinks vào Canvas — khi một file được đặt trên Canvas, nó tự động tạo backlink. Kết hợp với auto-generate Canvas từ communities → có thể trace **tại sao một note nằm trong community nào**.

---

## 🤖 Lớp Agentic — Từ Reactive sang Proactive

Hiện tại `insight_agent.py` detect new concepts, orphans, contradictions, overdue reviews. Đây là **reactive** (báo cáo sau). SOTA trend là **proactive agentic PKM**:

### Agentic Workflow Suggestions

**A. Contradiction Resolution Agent** (nâng cấp từ `sb contradictions --detect`):

- Hiện tại: detect và list
- Upgrade: khi phát hiện CONTRADICTS edge, agent tự sinh "Reconciliation Note" đề xuất cách giải quyết mâu thuẫn, link tới cả hai note, tag `status: review`

**B. Knowledge Gap Detection**:

- So sánh community summaries với query history (câu hỏi người dùng đã hỏi `sb ask`)
- Nếu câu hỏi thường trả lời thiếu tự tin → đó là vùng knowledge gap → trigger ghi note mới

**C. Cross-Domain Insight Agent**:

```
"Note A (domain/ai-orchestration) có SUPPORTS tới Note B (domain/systems-design)"
→ Agent detect pattern cross-domain → sinh Insight note
```

---

## 📋 Roadmap Phase 9–11 Đề Xuất

| Phase        | Nội dung                                                              | Effort | Impact       |
| ------------ | --------------------------------------------------------------------- | ------ | ------------ |
| **Phase 9**  | NodeRAG-style heterogeneous nodes (refactor `extract.py`, `graph.py`) | High   | 🔴 Very High |
| **Phase 9**  | Canvas auto-generation từ communities (`sb graph canvas`)             | Medium | 🟡 High      |
| **Phase 10** | HyperGraphRAG: hyperedge extraction cho n-ary relations               | High   | 🔴 High      |
| **Phase 10** | FSRS spaced repetition thay cho fixed intervals                       | Low    | 🟡 Medium    |
| **Phase 10** | ArchRAG attributed community detection (YAML properties → node attrs) | Medium | 🟡 Medium    |
| **Phase 11** | Adaptive query routing (Deep GraphRAG style)                          | Medium | 🟡 High      |
| **Phase 11** | Contradiction Resolution Agent (proactive)                            | Medium | 🟢 Medium    |
| **Phase 11** | Knowledge gap detection từ query history                              | High   | 🟢 Medium    |

---

## 💡 Quick Wins — Làm ngay, không cần Phase mới

Một số cải thiện nhỏ nhưng impactful có thể làm ngay:

1. **Thêm `chunk_id` vào Note nodes**: Mỗi section H2/H3 trong note là một chunk node riêng → retrieval granularity tốt hơn nhiều so với file-level
2. **Property `importance: low|medium|high|critical`** vào YAML schema — dùng để weigh community summary generation
3. **`sb graph canvas --community <id>`**: Generate Canvas cho một community cụ thể từ Neo4j
4. **Query caching**: `query.py` lưu recent queries + answers → so sánh drift theo thời gian ("tuần trước câu này trả lời khác không?")
5. **Obsidian URI scheme** trong MCP tool `reflect_to_brain`: Thay vì chỉ lưu file, cũng gọi `obsidian://open?vault=...&file=...` để auto-open note vừa tạo trong Obsidian

---

## 🔑 Ưu tiên nếu chỉ làm một thứ

**NodeRAG-style heterogeneous node upgrade** là cải thiện có giá trị nhất. Nó giải quyết architectural issue cốt lõi: graph hiện tại của bạn không distinguish được context text, entity, relation, và summary — dẫn đến retrieval không nhất quán giữa local và global queries. Tất cả các improvement khác (hyperedge, adaptive routing, community attribution) đều hoạt động tốt hơn trên nền heterogeneous graph.
