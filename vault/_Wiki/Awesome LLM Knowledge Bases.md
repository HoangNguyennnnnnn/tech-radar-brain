---
source_count: 2
sources:
- 00_Inbox/2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg.md
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Awesome LLM Knowledge Bases

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg.md`

**Awesome LLM Knowledge Bases** là một danh sách tuyển chọn (curated list) các công cụ và quy trình làm việc (workflows) dành riêng cho việc xây dựng [[Knowledge base|Cơ sở Tri thức]] Cá nhân (Personal Knowledge Bases) được hỗ trợ bởi [[Large Language Model|LLM]], theo định hướng của [[LLM Wiki Pattern by Andrej Karpathy|LLM Wiki Pattern]].

Quy trình chuẩn được hệ thống hóa qua danh sách này bao gồm: **Ingest → Compile → Lint → View → Query → Enhance → Repeat**.

## Hệ sinh thái Công cụ (Ecosystem)

Danh sách này phân loại các công cụ thành các nhóm chính phục vụ cho từng khâu của quy trình:

### 1. Data Ingestion (Thu thập và chuyển đổi dữ liệu)
Các công cụ giúp chuyển đổi web, PDF, tài liệu thành định dạng markdown sạch sẽ để LLM dễ đọc:
- **Web Clippers/Converters:** [[Obsidian (software)|Obsidian]] Web Clipper, Markdownload, Jina Reader (đọc JS-rendered pages), Firecrawl, Crawl4AI.
- **Document Parsers:** Docling (IBM), Marker (xử lý PDF/EPUB/layout phức tạp), Unstructured, Zerox (Vision OCR), MinerU, MarkItDown.

### 2. Wiki Compilation & Linting (Tổng hợp và Kiểm tra)
- **Compilation:** `wiki-compiler`, Fabric, Khoj, Quivr, [[Mem0]] (memory layer).
- **Linting:** `kb-lint` (tìm link hỏng, trang mồ côi, mâu thuẫn thuật ngữ), Markdownlint, [[Obsidian (software)|Obsidian]] Linter, Vale.

### 3. IDE & Viewers (Trình xem và chỉnh sửa)
Nơi con người tương tác với wiki:
- **[[Obsidian (software)|Obsidian]]:** Tiêu chuẩn vàng cho markdown local, hỗ trợ graph view. Kèm các plugin như [[Obsidian (software)|Obsidian]] Copilot, Smart Connections, [[Dataview]].
- **Các lựa chọn khác:** Logseq, Notion, Foam/Dendron (VS Code), SiYuan.

### 4. LLM Agents & Frameworks (Đại diện AI)
Các công cụ CLI/Agent thực hiện việc thao tác với wiki:
- [[Claude Code]], Cursor, Aider, OpenAI Codex CLI.
- Các framework orchestrator: CrewAI, AutoGen, Pydantic AI.

### 5. RAG & Search (Truy xuất)
Nếu wiki quá lớn, các công cụ [[Retrieval Augmented Generation|RAG]] hỗ trợ: [[LlamaIndex]], [[LangChain]], Haystack, RAGFlow, và các [[Vector Database|Vector DB]] như Chroma, Qdrant, Milvus.

### 6. Khác
- **Visualization:** [[Marp]] (Slide), Mermaid (Sơ đồ), Markmap, Excalidraw.
- **Fine-tuning:** Distilabel, Unsloth, Axolotl (Dùng dữ liệu wiki để fine-tune mô hình cá nhân).

Danh sách này là kim chỉ nam hữu ích để lựa chọn các mảnh ghép (building blocks) phù hợp khi bạn muốn tự xây dựng một hệ thống LLM Wiki cho riêng mình, thay vì dùng một giải pháp đóng gói sẵn.

## Liên quan
- [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]
- [[SingggggYee-awesome-llm-knowledge-bases]]
- [[Understand-Anything]]
- [[Nightly Dreaming (LLM Wiki)]]
- [[Learning Layers (LLM Wiki)]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Wiki App (lucasastorian)]]
- [[atomicstrata-llm-wiki-compiler]]
- [[Personal Knowledge Management]]
- [[AI Hermes (Nous Research)]]
- [[Wiki Log]]
- [[Wiki Index]]
- [[Open Knowledge Format (OKF)]]
- [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]]
- [[Synthetic Data & Fine-tuning (Knowledge Bases)]]
- [[LLM Agents & Frameworks]]
- [[Wiki Compiler]]
- [[Wiki Compiler App (zhangpelf)]]
- [[LLM Wiki App (nashsu)]]
- [[LlamaIndex]]
- [[Structured Knowledge Compilation]]
- [[Knowledge Graph]]


- **Type**: Repository / Resource List
- **Summary**: Danh sách tổng hợp các công cụ và tài nguyên để xây dựng kho tri thức cá nhân ([[Personal Knowledge Management|PKM]]) được hỗ trợ bởi LLM.
- **Aliases**: awesome-llm-knowledge-bases, SingggggYee repo.