---
aliases:
- Obsidian
source_count: 3
sources:
- '[[Obsidian_software|Wikipedia: Obsidian (software)]]'
- 00_Inbox\Obsidian_software.md
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: review
summary: Ứng dụng PKM cá nhân chạy trên file Markdown, miễn phí cá nhân, mạnh về wiki-link
  + graph view.
tags:
- type/concept
- domain/pkm
type: concept
updated: '2026-07-24'
---

**Obsidian** is a proprietary personal [[Knowledge_base|knowledge base]] and note-taking application that operates on Markdown files. 
- **Loại:** Thực thể (Entity)
- **Bí danh (Aliases):** Obsidian App, Obsidian Vault
- **Bản quyền:** Miễn phí cho sử dụng cá nhân và thương mại; chỉ các dịch vụ cloud, giấy phép thương mại tùy chọn và phiên bản early access mới tính phí.
- **Nền tảng:** Hỗ trợ desktop (macOS, Windows, Linux) và di động (iOS, Android), nhưng **không có ứng dụng web**.
- **Đặc trưng dữ liệu:** Không khóa dữ liệu (no lock-in). Một "Vault" thực chất là một thư mục chứa các file `.md` thông thường trên máy cục bộ.
- **Hệ sinh thái:** Hỗ trợ Canvas, cộng đồng plugins phong phú, được sử dụng rộng rãi cho [[Personal Knowledge Management|PKM]] và [[Zettelkasten]].

## Vai trò trong dự án LLM Wiki
Obsidian đóng vai trò là **giao diện (frontend)** lý tưởng để người dùng đọc, duyệt và tương tác với cấu trúc thư mục `wiki/` trong [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]] / [[LLM Wiki Pattern by Andrej Karpathy]]:
- **Tương thích hoàn hảo:** Wikilink kiểu Obsidian, frontmatter YAML, callout đều khớp hoàn toàn với quy ước của wiki.
- **Cập nhật tức thời:** Vì hoạt động trên Markdown thuần, khi AI agent (như [[Claude Code]]) ghi file vào thư mục, Obsidian sẽ hiển thị thay đổi ngay lập tức mà không cần cơ sở dữ liệu trung gian.

## Các tính năng cốt lõi hỗ trợ Wiki
- **Graph View (Native):** Trực quan hóa các mối liên kết wikilink thành sơ đồ mạng lưới, giúp phát hiện các cụm tri thức trung tâm, các nút cô lập hoặc khoảng trống tri thức.
- **Backlinks:** Tự động theo dõi và hiển thị các trang trỏ đến nội dung hiện tại mà không cần duy trì thủ công.
- **Dataview Plugin:** Cho phép thực hiện các truy vấn dữ liệu có cấu trúc trực tiếp trên các file markdown, ví dụ lọc các trang có độ tin cậy thấp để tiếp tục nghiên cứu:
  ```dataview
  TABLE type, confidence, updated
  FROM "concepts"
  WHERE confidence = "low"
  SORT updated ASC
  ```

## Liên quan
- [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]]
- [[Claude Code]]

## Nguồn
- Wikipedia: Obsidian (software)
- Blog Starmorph: How to Build Karpathy's LLM Wiki: The Complete Guide to AI-Maintained Knowledge Bases

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

The Three Operations: Ingest, Query, Lint 
 The LLM Wiki pattern defines three core operations. Karpathy frames the system using a compiler analogy: raw/ is source code, the LLM is the compiler, wiki/ is the executable output, lint is tests, and queries are runtime. 
 Ingest 
 You drop a new source into raw/ and tell the LLM to process it. 
 > I added a new article to raw/articles/. Please ingest it. 
 The LLM: 
 Reads the document and discusses key takeaways 
 Creates a summary page in wiki/sources/ 
 Cascades updates across 10-15 related wiki pages 
 Creates new concept or entity pages if needed 
 Updates index.md with new entries 
 Appends to log.md with affected pages and noteworthy findings 
 A single ingest operation can touch dozens of wiki pages as the LLM traces implications across the knowledge graph. 
 Query 
 You ask questions against the wiki. The LLM searches index.md , reads relevant pages, and synthesizes answers with [[wiki-link]] citations. 
 > What are the key differences between sparse and dense retrieval? 
 The LLM navigates via the index instead of brute-force loading all documents into context. Valuable answers optionally get filed as permanent wiki pages — knowledge compounds . 
 Lint 
 Periodic health checks. The LLM scans for: 
 Contradictions — claims that conflict between pages 
 Orphan pages — wiki pages with no incoming links 
 Missing concepts — topics referenced but not yet given their own page 
 Stale claims — assertions superseded by newer sources 
 Investigation gaps — areas where more research is needed 
 Think of it as eslint for knowledge. You can schedule lint operations (daily, weekly) or run them ad hoc. 
 > Please lint the wiki. Focus on contradictions and stale claims. 
 Setting Up Your LLM Wiki with Claude Code 
 Step 1: Create the directory structure 
 mkdir -p ~/research/my-topic/{raw/{articles,papers,repos,data,images},wiki/{concepts,entities,sources,comparisons},outputs} touch ~/research/my-topic/wiki/index.md touch ~/research/my-topic/wiki/log.md 
 Step 2: Initialize Git 
 cd ~/research/my-topic git init echo "outputs/*.pdf" >> .gitignore 
 Version control is essential. Every wiki update becomes a trackable diff. You can revert bad ingests, review how concepts evolved, and use git log as an audit trail. 
 Step 3: Create the CLAUDE.md schema 
 This is the critical step. See the full schema section below for a complete template. 
 Step 4: Add your first sources 
 Drop markdown files, PDFs, or code into raw/ . Use the Obsidian Web Clipper or a tool like Markdownload to convert web articles. 
 Step 5: Run Claude Code and ingest 
 cd ~/research/my-topic claude 
 > I've added 3 articles to raw/articles/. Please ingest them all,
> create wiki pages, and update the index. 
 Claude Code will read each source, create structured wiki pages, establish cross-references, and update the index — all in a single operation. 
 The Schema: Your Most Important File 
 The schema file ( CLAUDE.md ) is what makes the pattern work. Without it, the LLM produces inconsistent output. With it, the LLM becomes a reliable knowledge worker. Here is a production-ready template: 
 # Research Wiki: [Your Topic] ## Project Structure - `raw/` — Immutable source documents. Never modify files here. - `wiki/` — LLM-generated and maintained markdown pages. - `wiki/index.md` — Master content catalog. Update on every operation. - `wiki/log.md` — Append-only operation log. - `outputs/` — Generated reports, presentations, lint results. ## Page Types and Conventions Every wiki page must have YAML frontmatter: --- title: Page Title type: concept | entity | source-summary | comparison sources: - raw/papers/filename.md related: - "related-concept" created: YYYY-MM-DD updated: YYYY-MM-DD confidence: high | medium | low --- ### Naming - Filenames: kebab-case matching the concept (e.g., attention-mechanism.md) - Cross-references: use wikilinks for all internal links - Source references: always link back to raw/ file paths ## Workflows ### Ingest 1. Read the source document in raw/ 2. Discuss key takeaways with the user 3. Create wiki/sources/[ source-name ].md summary 4. Update or create concept/entity pages as needed 5. Update wiki/index.md with new entries 6. Append to wiki/log.md ### Query 1. Read wiki/index.md to identify relevant pages 2. Read those pages and synthesize an answer 3. Cite sources using wikilinks 4. If the answer is novel and valuable, offer to save it as a new wiki page ### Lint 1. Scan all wiki pages for contradictions 2. Identify orphan pages (no incoming links) 3. Flag missing concepts referenced but not created 4. Find stale claims superseded by newer sources 5. Save results to outputs/lint-YYYY-MM-DD.md 
 Customize this template for your domain. A machine learning wiki might add conventions for tracking paper citations and benchmark results. A competitive intelligence wiki might add conventions for confidence levels and source freshness. 
 Using Obsidian as the Frontend 
 Obsidian is the recommended frontend for viewing and navigating the wiki. Open the wiki/ directory as an Obsidian vault and you get: 
 Graph View 
 Every wikilink the LLM creates becomes a visible connection in Obsidian's graph view. As the wiki grows, the graph reveals natural knowledge clusters — which concepts are central, which are isolated, where the gaps are. 
 Backlinks 
 Click any wiki page and see every other page that references it. This is enormously valuable for understanding how concepts connect without having to manually maintain relationship lists. 
 Dataview Queries 
 If you install the Dataview plugin, you can query across all wiki pages: 
 ```dataview
TABLE type, confidence, updated
FROM "concepts"
WHERE confidence = "low"
SORT updated ASC
``` 
 This query surfaces your least-confident knowledge — the areas where more research is needed. 
 QMD for Search 
 Tobi Lutke (Shopify CEO) built QMD , a local search engine for markdown files. It uses hybrid BM25/vector search with LLM re-ranking. Karpathy recommends it as the search layer for LLM Wikis. It's available as both a CLI and an MCP server, so Claude Code can use it to navigate large wikis efficiently. 
 related 
 Local LLM Inference in 2026: The Complete Guide Run models locally for Obsidian AI plugins and local LLM Wiki agents — Ollama, LM Studio, vLLM, and more.

You might also like 
 Obsidian + Claude Code: The Complete Integration Guide 
 March 10, 2026 · 14 min read 
 obsidian claude-code developer-tools 
 AI Token Throughput Tracking Tools: The Complete Guide for Developers (2026) 
 March 27, 2026 · 22 min read 
 ai developer-tools claude-code 
 10 More CLI Tools for AI Coding: Part 2 Terminal Workflow Guide 
 March 8, 2026 · 13 min read 
 cli terminal developer-tools