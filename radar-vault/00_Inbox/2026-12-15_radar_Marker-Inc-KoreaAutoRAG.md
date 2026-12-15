---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Marker-Inc-Korea/AutoRAG
---

# Marker-Inc-Korea/AutoRAG

> Nguồn: https://github.com/Marker-Inc-Korea/AutoRAG

Your Personal Librarian Agent. Ask anything on your computer, organize files, remember important info and files. 

AutoRAG Agent 
Your personal librarian agent: an open-source (Apache-2.0) local-first agentic RAG harness that finds, reads, verifies, and cites anything on your computer. 

Dazzi: the AutoRAG desktop app 
Dazzi is the official desktop app powered by AutoRAG Agent. Download it for Mac and Windows at dazziapp.com — a real Finder with the open-source AutoRAG engine in this repository behind it. 
Using the open-source engine directly? Jump to CLI, MCP & TypeScript SDK or Install it with your agent . 

Fast file search. Hybrid keyword + meaning search with a reranker finds files by what is inside them, and every answer links the passage it came from. 
Messengers, mail, and more. Slack, KakaoTalk, Discord, Telegram, WhatsApp, every inbox you sign in to, GitHub, Obsidian, and your past coding-agent sessions (Claude Code, Codex, and 18 more) are searched alongside your files. 
Preview anything. Press Space for Quick Look: Markdown, code, PDF, video, audio, Office, and HWP/HWPX, without opening another app. 
File-based automations. Watch a folder, pick a trigger, and let the agent triage or organize new files for you. 
Duplicate detection. final , final-v3 , and (1) copies collapse into one row tagged Latest, Similar, or Identical. 
Remote access. Open your running Dazzi from a phone or another computer over your Wi-Fi or an internet tunnel, paired with a 6-digit code or QR. 
A real Finder. Tabs, split panes, light and dark mode, and Korean, English, Japanese, and Simplified Chinese. 
Important 
Looking for the original AutoRAG (RAG AutoML / pipeline optimization tool)? This repository now hosts AutoRAG 2.0 , a complete reimagining of AutoRAG as a personal librarian agent and agentic RAG harness. The original Python-based AutoRAG — the RAG AutoML tool for automatically finding an optimal RAG pipeline for your data — now lives in the legacy/ directory of this repository. 
The legacy AutoRAG is NOT abandoned. It continues to be maintained (bug fixes, dependency updates, and PyPI releases via pip install AutoRAG ) in maintenance mode. Existing users can keep using it exactly as before — see the legacy README for its documentation, and file issues in this repository as usual. New feature development is focused on AutoRAG Agent (2.0). 

What you can do in the app 

| 🔎 Just ask Ask the way you'd ask a teammate. The librarian reads the files and writes back, every claim linked to the passage behind it. Drag files, folders, or links into a question to ask about just those. | |
|---|---|
| | 🗂️ Spot the twins proposal-final , proposal-v3 , proposal (1) : stacked into one row, newest on top, tagged Latest , Similar , or Exact , with a Version History timeline and predecessor diff summaries in the inspector. Powered by dupey , the same scan as autorag duplicates . |
| ⌨️ Space to see anything Markdown, code, PDF, video, audio, Office, and HWP/HWPX previewed instantly in Quick Look. HWP pages are drawn locally by rhwp ; Hancom Office is not required. | |
| | 🪟 A real file manager Tabs and split panes: drag a tab to an edge to split, and every pane keeps its own tabs, so a folder and a conversation sit side by side. Folders update live as other apps change them. | 
And more: hybrid keyword + meaning search with a reranker · scheduled re-indexing that runs even while the app is closed · an Ask entry in the Finder and Explorer right-click menu · light and dark mode · Korean, English, Japanese, and Simplified Chinese. Download Dazzi → 
Every place, one search 

Cloud drives (Google Drive, iCloud Drive, OneDrive, Dropbox, and others) are searched through their synced folders. Plus local documents, GitHub Gists, coding-agent sessions (via wombat : cargo install wombat-sessions , then add a wombat datasource), and photos. Data stays in each tool's own store. Full list and setup . 
Private by design 
Embedded on your machine. Semantic indexing runs locally via im-not-llm ( EmbeddingGemma 2 , 768 dimensions), which MinSync provisions and runs; AutoRAG owns no embedding model. File contents are never sent to a remote embedder unless you explicitly configure a remote minSync.embedder . 
Keys stay encrypted. Sign-in tokens and API keys live in the system's encrypted store, never in a config file. 
Bring your own model. Use the hosted Dazzi Models plan , or connect your own provider key and pay the provider directly. 
Use the open-source engine (CLI · MCP · SDK) 
Everything behind Dazzi's search and curation is Apache-2.0 in @autorag/librarian — runnable standalone on macOS, Linux, and Windows ( >= 8 GB RAM ) with zero desktop app required: 
Hybrid local retrieval + instant file-name search: Incremental CDC chunking, SPLADE sparse search, and local EmbeddingGemma 2 vectors via MinSync , paired with cross-platform lightfind . 
Two-phase verified answers & evidence ledger: Streams a fast first answer, then verifies claims in place ( revise_answer ) against retrieved chunks in EvidenceLedger . 
Retrieval memory & Learning-to-Rank (LTR): Logs candidate pools, channel ranks, and exposure positions ( ranking.db ) to export and serve LightGBM / XGBoost rankers. 
Model-free Lite & MCP server: Drive hybrid search, parsed-mirror grep/read, duplicate detection ( dupey ), and offline conversion ( filee-cli ) from Claude Code, Codex, Cursor, Hermes, or your own TypeScript app. 
# Install globally
bun install -g @autorag/librarian # or: npm install -g @autorag/librarian

# Model-free indexing and retrieval (Lite)
autorag lite init --search-paths "$HOME/Documents" --workspace "$HOME/.autorag/workspace"
autorag refresh --json
autorag lite retrieve "refund approval policy" --top-k 5 --json

# Or launch the interactive TUI / MCP server
autorag tui
autorag-mcp Install it with your agent 
Skip the manual steps: paste a prompt into your coding agent (Claude Code, Codex, Cursor, Pi, ...). The agent reads the matching skill and does the setup, asking before it touches anything. 
Set up the AutoRAG librarian ( autorag-setup ): 
Install and configure AutoRAG Agent on this computer by following
https://raw.githubusercontent.com/Marker-Inc-Korea/AutoRAG/main/skills/autorag-setup/SKILL.md
Ask me which folders to index and how to sign in to a model before you change anything.
When it is set up, run a health check and a test search, and show me the result.
Never move, rename, edit, or delete my documents while setting up. Give your coding agent model-free search over your files ( autorag-lite-setup ): 
Install and register the AutoRAG Lite MCP server for this agent by following
https://raw.githubusercontent.com/Marker-Inc-Korea/AutoRAG/main/skills/autorag-lite-setup/SKILL.md
Ask me which folders to index, build the index, then verify with a real search.
Never move, rename, edit, or delete my documents. Something broken? ( autorag-doctor ): 
Check AutoRAG by following https://raw.githubusercontent.com/Marker-Inc-Korea/AutoRAG/main/skills/autorag-doctor/SKILL.md
and finish with the per-datasource status table. Prefer to do it yourself? See Installation and Agent setup . 
Finder tags on macOS 
Ask AutoRAG Agent to list existing Finder tags, find files or folders by tag, or add tags to selected paths. For requests such as “Tag documents related to the office move,” the agent looks for candidates with several searches, reviews them against your goal, and reports what it tagged and what is still undecided. It checks existing tags first and asks for confirmation when it proposes a new name. A new name you explicitly request needs no additional confirmation. 
The macOS-only finder_tags_list and finder_tags_search tools are read-only. The finder_tags_assign tool is blocked in readonly mode and across an entire Discord, Telegram, or WhatsApp bridge session, even from its local terminal. A defined SDK piExtensionPaths setting also blocks assignment, including when set to an empty array. Other remote paths remain unverified. 
Spotlight indexing delays and unindexed paths can hide matches, even when a search returns zero results. Reported colors ( colorSource: "file-suffix" ) come from the file's tag suffix and can differ from the color shown in Finder. The optional color argument (0–7) applies only to newly added tags. Existing tags and their suffixes are preserved. The assignment tool preserves file permissions and flags, and rejects a symbolic link at the final path component. Concurrent changes by Finder or another process can overwrite tag updates. In full mode, the tool's checks apply only to calls through the Finder tag tool. Bash can bypass those checks. 
One engine, every surface 
The app is one way in. The same librarian runs on macOS, Linux, and Windows across every surface. Minimum system memory is 8 GB RAM — machines with less than 8 GB of RAM are not officially supported. 

| Surface | Use it for | Start here |
|---|---|---|
| Desktop app (Dazzi) | Browsing and asking in one window | dazziapp.com (official Mac & Windows app) |
| Terminal UI | Interactive, steerable search sessions | autorag tui |
| Messenger | Asking the librarian from a chat app | Telegram, Discord |
| CLI | Scripts, indexing, health checks, LTR export | CLI Command Reference |
| MCP server | Feeding retrieval to Claude Code, Codex, Cursor, and Hermes | AutoRAG Lite MCP Server |
| TypeScript API | Embedding the librarian or custom RetrievalMethod s in your own app | Programmatic usage |
| Agent skills | Letting a coding agent install and drive AutoRAG | For AI Agents | 
MCP directory & inspector 

Visit the AutoRAG MCP server listing on Glama to browse the server's tools, check its quality score, and test it online using MCP Inspector before installing. 
More 
Architecture: how it works · indexing options · retrieval methods · Jev decisions · retrieval memory · learning to rank · permissions · sending messages 
Reference: CLI commands · configuration · TypeScript API · MCP and Lite · datasources · hosted Dazzi Models · troubleshooting 
Connect: Telegram · WhatsApp · Discord · all messengers 
Why in-place federation: competitive landscape · Supply chain: SBOM and audits · Legacy AutoML: legacy/ 
Community 
CONTRIBUTING.md · MAINTAINERS · AI_POLICY.md 
Questions and ideas: GitHub Discussions . Bugs: issues. 
Security: SECURITY.md . Enterprise: jeffrey@markr.ai . 
Built on Pi , MinSync , im-not-llm , lightfind , dupey , kordoc , and more; see licenses and acknowledgements . 
License 
AutoRAG Agent is Apache-2.0 ; legacy legacy/ is Apache-2.0 . Third-party notices: NOTICE , details .
