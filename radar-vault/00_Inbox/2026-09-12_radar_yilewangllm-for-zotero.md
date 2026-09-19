---
type: rss-capture
created: 2026-09-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/yilewang/llm-for-zotero
---

# yilewang/llm-for-zotero

> Nguồn: https://github.com/yilewang/llm-for-zotero

An open-source research agent system for your Zotero library. 
 https://yilewang.github.io/llm-for-zotero 
 llm-for-zotero: A Research Agent System for your Zotero Library 
 
 
 llm-for-zotero brings Large Language Models into the Zotero reader, so you can ask questions, summarize papers, inspect figures, compare sources, and save notes without leaving your library. It works with standard API providers, local OpenAI-compatible models, WebChat, Codex App-Server, and Claude Code. 
 Documentation: 
 English 
 Chinese 
 
 
 Table of Contents 
 At a Glance 
 Quick Start 
 What's New 
 Configuration 
 Demos 
 File-Based Notes 
 Agent Mode 
 Skills 
 General Web Search 
 WebChat Setup 
 Codex Setup 
 Claude Code Setup 
 MinerU PDF Parsing 
 Privacy and Data Flow 
 Roadmap 
 FAQ 
 Contributing 
 At a Glance 
 Chat with the current PDF, selected text, figures, screenshots, and uploaded documents directly inside Zotero. 
 Get grounded answers with citations that jump back to the source passage. 
 Compare multiple open papers or add external files as extra context. 
 Save answers, full conversations, and research notes to Zotero notes or local Markdown folders such as Obsidian and Logseq. 
 Enable Agent Mode for library-wide read, search, tagging, metadata, import, note-editing, and organization workflows. 
 Search the current public web and read relevant pages with Tavily, with source links attached to the answer. 
 Use your preferred backend: API keys, local models, ChatGPT WebChat, Codex App Server, or Claude Code. 
 
 What's New 
 Codex App Server is the recommended Codex path for ChatGPT Plus users. It runs through the local codex app-server runtime and is configured from the Agent tab. 
 Claude Code Mode runs Claude Code as a separate conversation system inside Zotero through a companion local bridge. It is experimental and does not yet support native Zotero API operations. 
 Skills let you customize how Agent Mode handles research workflows. The plugin ships with 8 built-in skills and a portal for creating your own. 
 General Web Search lets the in-plugin Agent search the current public web with Tavily, read relevant pages, and attach source links to its answers. 
 Standalone Window Mode opens the assistant in a dedicated window with paper chat, library chat, and conversation history. 
 File-Based Notes save Markdown notes to local folders, including Obsidian, Logseq, or any plain Markdown directory. 
 Cache-aware Agent Mode preserves stable paper context, prior read evidence, and coverage state across longer research turns, then compacts old transcript history automatically when the context window gets crowded. 
 Citation navigation now keeps citation labels conservative until page locations are verified, while quote-based citations can jump back to the matching Zotero passage. 
 MinerU PDF parsing provides higher-fidelity extraction for tables, equations, figures, and local mineru-api servers, with a richer file manager for bulk parsing, cache repair, sync packages, tags, and parsing filters. 
 Thanks to @jianghao-zhang and @boltma for major contributions to the Codex App Server, Claude Code, and file upload workflows. 
 Quick Start 
 Download the latest .xpi file from the Releases page . 
 In Zotero, open Tools -> Add-ons -> gear icon -> Install Add-on From File , then select the .xpi . 
 Restart Zotero. 
 Open Preferences -> llm-for-zotero , choose a provider, enter the base URL, key, and model, then click Test Connection . 
 Open a PDF in Zotero and click the LLM Assistant icon in the right-hand toolbar. 
 If you do not want to use a provider API key, start with WebChat or Codex App Server . 
 Configuration 
 Open Preferences -> llm-for-zotero . 
 Select your Provider . 
 Paste your API Base URL , secret key , and model name . 
 Click Test Connection . 
 
 The plugin supports multiple provider protocols, including responses_api , openai_chat_compat , anthropic_messages , and gemini_native . 
 You can configure multiple providers and models for different tasks, such as a multimodal model for figures and a text model for summaries. The conversation panel also supports model-specific reasoning levels and hyperparameters such as temperature and max_tokens_output . 
 
 Demos 
 Grounded Paper Chat 
 On the first message, the model loads the current paper as context. Follow-up questions use focused retrieval from the same paper, keeping conversations fast and grounded. 
 
 Click any generated citation to jump straight to the source passage in Zotero. 
 Summaries and Selected Text 
 Summarize a full paper, focus on methodology or results, or select any paragraph and ask the model to explain it. 
 
 
 The selected-text pop-up can add highlighted text to chat with one click. It can also be disabled in settings. 
 Figures and External Files 
 Take screenshots of figures, attach up to 10 screenshots, or upload local files as additional context. Supported uploads include PDF, DOCX, PPTX, TXT, and Markdown. 
 
 
 Multi-Paper Comparison 
 Open multiple papers in Zotero tabs and type / to cite another paper as additional context. 
 
 Notes, History, and Presets 
 Save answers or selected text to Zotero notes, export full conversations in Markdown, and customize quick-action presets for repeated research tasks. 
 
 
 
 File-Based Notes 
 Beyond Zotero's built-in notes, the agent can save Markdown research notes to any local directory you choose. Point it at an Obsidian vault, a Logseq graph, or a plain folder of .md files. 
 Open Preferences -> llm-for-zotero and scroll to the Notes Directory section. 
 
 Setting Description Example 
 Nickname How you refer to this directory in chat Obsidian , Logseq 
 Notes Directory Path Absolute path to the root directory where notes are saved /Users/me/MyVault 
 Default Folder Default subfolder for new notes Logs 
 Attachments Folder Folder for copied figures and images, relative to the directory root Logs/imgs 
 Ask the agent to write a note using the configured nickname, for example: "Summarize this paper and save it to Obsidian." The agent gathers paper metadata, writes a Markdown note, adds YAML frontmatter, optionally copies figures from MinerU-parsed PDFs, and saves the note under the configured folder. 
 Or if you want to keep notes inside Zotero, the agent can also write to internal item notes with the write-note skill. Just ask it to "save a note for this paper" without mentioning an external directory. 
 Zotero Notes vs. File-Based Notes (both generated by the plugin) 
 
 
 Notes use Pandoc citation syntax such as [@citekey] , which works with Obsidian Zotero Integration, Pandoc plugins, and many Markdown readers. 
 Note templates and figure-embedding rules live in the write-note skill. Open the Standalone Window -> Skills portal to edit them. 
 Agent Mode (beta) 
 Agent Mode is disabled by default. Enable it in Preferences , then toggle Agent (beta) in the context bar. 
 It can read and search your library, draft notes, update metadata or tags with confirmation, and undo recent write actions in the same session. 
 When enabled, the LLM can act on your Zotero library with read tools, write tools, confirmation cards, and session undo. 
 Long agent runs are cache-aware. The plugin keeps stable Zotero context and previously read evidence separate from the changing chat transcript, tracks which papers and passages have already been inspected, and automatically compacts old turns when the model context fills up. This lets follow-up questions reuse grounded evidence when it is still relevant, while still asking the agent to read again when the needed source or coverage layer is missing. 
 Tool area Examples 
 Library and PDF reading Search items and collections, read metadata, read papers, search paper passages, render PDF pages, inspect attachments 
 Scholarly discovery Search CrossRef and Semantic Scholar for metadata, recommendations, references, and citations 
 General web research Search the current public web with Tavily, read relevant pages, and show source links with the answer 
 Library writes Apply tags, update metadata, move items, manage collections, manage attachments, merge duplicates, trash items, import identifiers or local files 
 Notes Edit the active Zotero note or create a new note in plain text, Markdown, or HTML 
 Filesystem and scripting Read/write allowed local files, run analysis commands, or execute Zotero JavaScript with write confirmations 
 Safety Undo the most recent write action in the conversation, with the last 10 entries kept per session 
 The design philosophy is simple: read tools are unrestricted; write tools stay reviewable and undoable. 
 Agent Mode Demos 
 Multi-step workflow 
 
 Find related papers 
 Use /discover_related while viewing a paper to run the direct OpenAlex action. It opens Recommendations, References, and Citations tabs with up to 20 papers per mode by default. Use /discover_related 30 to change the initial retrieval limit, Load more to retrieve 20 more per mode while preserving your selections, and Import selected to save the papers you choose. This shortcut does not require a model. 
 Ask “find relevant papers” in chat to start model-assisted discovery. The agent assesses retrieved candidates and presents a ranked card with relevance reasons. An explicit count, such as “find 15 relevant papers,” sets the batch size; otherwise it starts with five. Use Find more to add another batch of the same size while preserving your selections, then Import selected to save the papers you choose. Requests for references, citing papers, or a specific search source constrain discovery to that request. If fewer relevant matches are available, the card explains the shortfall instead of padding the list. A configured model is required for model-assisted discovery; literature search used to answer a question remains a separate flow that can finish with a cited answer without an import card. 
 
 Apply tags 
 
 Write a note 
 
 Skills 
 Skills customize Agent Mode behavior for recurring research workflows such as paper QA, evidence retrieval, figure analysis, paper comparison, literature reviews, note writing, and cited-reference import. 
 Built-in skills and custom skill setup 
 Skills are customizable guidance files that shape how Agent Mode approaches different types of requests. When your message matches a skill's trigger patterns, the skill's instructions are injected into the agent prompt. 
 Skills require Agent Mode . They have no effect in standard chat mode. 
 Built-in skills: 
 Skill What it guides the agent to do 
 simple-paper-qa Answer general questions about a paper efficiently 
 evidence-based-qa Find specific methods, results, or evidence with targeted retrieval 
 analyze-figures Interpret figures and tables using MinerU-extracted images 
 compare-papers Compare multiple papers using batched reads and focused retrieval 
 library-analysis Summarize or analyze your entire library without context overflow 
 literature-review Conduct a structured literature review 
 write-note Write Zotero notes or Markdown notes in configured local folders 
 import-cited-reference Import papers cited in the current PDF into Zotero 
 To create a custom skill, open the Standalone Window , click the Skills icon, choose "+ New skill" , edit the skill file, and save. Skills are stored as Markdown files in {ZoteroDataDir}/llm-for-zotero/skills/ . 
 General Web Search 
 Agent Mode can search the current public web with Tavily and read the most relevant returned pages when search-result snippets are not enough. Use it for current facts, official documentation, news, finance, product information, and other general-web evidence. Scholarly discovery remains separate: the agent uses CrossRef and Semantic Scholar for research literature, and it can combine both kinds of search when a question needs academic and general-web sources. 
 To enable general web search: 
 Get a Tavily API key from app.tavily.com . 
 Open Preferences -> llm-for-zotero -> Agent . 
 In Tavily Web Search , paste the API key and click Test connection . 
 Enable Agent Mode and ask it to search or verify something online. 
 There is no separate enable switch. The web_search and web_read tools become available to compatible in-plugin Agent conversations when a Tavily key is configured. They are not added to WebChat, Codex App Server, or Claude Code conversations, which use their own runtimes and tool sets. 
 The agent chooses basic or advanced search and page-reading depth from the request, or follows an explicit request such as "use advanced web search." It can narrow searches by topic, date, or domain, and answers include clickable source indicators for the pages actually used. 
 Basic search costs 1 Tavily credit and advanced search costs 2. Page extraction also consumes Tavily credits, and Tavily currently offers a free monthly allowance. The API key stays in local Zotero preferences, but search queries and requested URLs are sent to Tavily, so do not include credentials or sensitive private text in web queries. 
 Codex Setup (ChatGPT Plus Subscribers) 
 If you have a ChatGPT Plus subscription, you can use Codex models in the plugin without a separate API key by signing in through the Codex CLI. 
 New users should choose Codex App Server from the Agent tab. The older Codex Auth (Legacy) path remains available for existing users, but is planned for future deprecation after app-server validation. 
 Codex App Server setup and legacy Codex Auth 
 Codex App Server setup 
 Install the Codex CLI: 
 npm install -g @openai/codex On macOS, you can also use brew install --cask codex . On Windows, you can also use winget install OpenAI.Codex ; install Codex from PowerShell or Command Prompt rather than WSL, so Zotero MCP can use the Windows-local loopback connection. 
 
 Log in: 
 codex login Credentials are saved to ~/.codex/auth.json . 
 
 In Zotero, open Preferences -> llm-for-zotero -> Agent tab. 
 
 Turn on Enable Codex App Server integration . 
 
 Choose the default model and reasoning level. 
 
 Click Test connection . 
 
 In the chat header, click Codex to switch into the Codex conversation system. 
 
 Codex App Server and Claude Code are mutually exclusive runtime modes in the Agent tab. Disable one before enabling the other. 
 Codex Auth (Legacy) 
 Existing users can keep the legacy direct backend configuration: 
 Open the AI Providers tab. 
 Choose Auth Mode -> Codex Auth (Legacy) . 
 Keep API URL https://chatgpt.com/backend-api/codex/responses . 
 Keep your Codex model name, for example gpt-5.5 . 
 Legacy notes: 
 Reads credentials from ~/.codex/auth.json or $CODEX_HOME/auth.json . 
 Automatically attempts token refresh on 401 responses. 
 Embeddings are not supported in this legacy direct mode yet. 
 Local PDF/reference text grounding and screenshot/image inputs are supported. 
 The Responses /files upload plus file_id attachment flow is not supported yet. 
 Claude Code Setup (Experimental) 
 Claude Code mode runs Claude Code as a separate conversation system inside Zotero. It reuses the sidebar and standalone-window UI, but has separate conversation history, scope state, model settings, permission semantics, slash commands, and project skills. 
 Claude Code mode currently does not support native Zotero API operations. Use built-in Agent Mode for native library tools such as reading item state, editing notes, tagging papers, updating metadata, or importing items. 
 Claude Code prerequisites, bridge setup, and project assets Prerequisites: 
 A working Claude Code CLI installation. Follow Anthropic's official Claude Code installation , quickstart , and authentication docs. 
 The claude command must be on PATH and authenticated. 
 Node.js and npm for the companion bridge adapter. 
 1. Install and verify Claude Code 
 Run: 
 claude Complete any login or authentication prompts before continuing. 
 2. Start the Zotero Claude bridge 
 Claude Code mode depends on the companion bridge repo cc-llm4zotero-adapter . 
 git clone https://github.com/jianghao-zhang/cc-llm4zotero-adapter.git
cd cc-llm4zotero-adapter
npm install
npm run build
npm run serve:bridge Check that the bridge is alive: 
 curl -fsS http://127.0.0.1:19787/healthz For macOS background use, install the LaunchAgent from the adapter repo: 
 ./scripts/install-macos-daemon.sh Useful bridge daemon commands: 
 npm run daemon:status
npm run daemon:start
npm run daemon:stop
npm run daemon:restart
npm run daemon:uninstall If Claude Code mode stops responding, restart the bridge and re-check /healthz . A passing /healthz check only proves that the adapter is running; it does not prove that the underlying claude CLI is installed, authenticated, or correctly configured. 
 3. Enable Claude Code inside Zotero 
 Open Preferences -> llm-for-zotero -> Agent tab. 
 Setting Recommended value 
 Enable Claude Code integration On 
 Bridge URL http://127.0.0.1:19787 
 Claude Config Source default - user + project + local 
 Permission Mode safe 
 Default Model sonnet 
 Default Reasoning auto 
 Keep Claude Config Source on default unless you already understand Claude Code settings layers. In default , Claude Code can use your normal user settings plus Zotero-managed project and per-conversation local settings. The other options are: 
 user-only : only your machine-wide Claude settings. 
 zotero-only : only Zotero-managed project and local settings. 
 After enabling the integration, click the Claude Code button in the chat header to enter Claude Code mode. 
 4. Prepare Claude project skills and commands 
 Zotero creates a Claude runtime root under your home directory, usually shaped like: 
 ~/Zotero/agent-runtime/profile-.../ Shared Claude project assets live in: 
 CLAUDE.md
.claude/settings.json
.claude/skills/
.claude/commands/ Each Claude conversation also gets its own local .claude folder under the runtime scopes/ tree, so per-conversation overrides do not leak into other chats. 
 The Zotero UI loads the model catalog advertised by the configured Claude Code bridge and preserves each model value exactly, including aliases, explicit model IDs, context-window variants, custom provider values, and future model families. The chat model picker identifies the active conversation so discovery uses the same scoped .claude/settings.local.json stack as the turn. The model preference remains editable when discovery is unavailable. Claude Code is responsible for resolving or rejecting the selected value and for applying provider or proxy configuration. 
 MinerU PDF Parsing 
 MinerU is an advanced PDF parsing engine that extracts high-fidelity Markdown from PDFs, preserving tables, equations, figures, and complex layouts that standard text extraction often mangles. 
 When enabled, the plugin sends newly added PDF attachments to MinerU for parsing and caches the result locally. Later interactions with that paper use the MinerU-parsed content. 
 
 How to enable MinerU 
 Open Preferences -> llm-for-zotero . 
 Find the MinerU section and check Enable MinerU . 
 Keep cloud mode enabled, or check Use local MinerU server for local mode. 
 For cloud mode, optionally enter your own MinerU API key — see below. 
 For local mode, run a self-hosted mineru-api server and keep the default base URL ( http://127.0.0.1:8000 ) unless your server uses a different address. 
 Add or import a PDF into your Zotero library. The plugin will automatically parse newly added PDF attachments with MinerU and cache the result for future conversations. 
 MinerU can start without an API key through the built-in API, but a personal key is strongly recommended. The built-in API may no longer be supported after June 1, 2026. 
 To get a free personal key: 
 Go to mineru.net and create an account. 
 Navigate to account settings and generate an API key. 
 In Zotero, paste the key into the MinerU section. 
 Click Test Connection . 
 When a personal key is provided, the plugin calls https://mineru.net/api/v4 directly. 
 Using a local MinerU server 
 Local MinerU server support was contributed by @renyong18 in PR #152 . 
 Local mode sends PDFs to a self-hosted mineru-api server through POST /file_parse and stores the returned ZIP output in the same local cache format as cloud parsing. The default base URL is http://127.0.0.1:8000 . 
 Prerequisites for local mode : 
 Install MinerU and run mineru-api (see the MinerU docs for installation). 
 Make sure required models are downloaded — mineru-api lazy-loads on first request, so the very first parse (or the first parse after switching backend) can take noticeably longer than steady state. 
 You can pick a Backend in the local section: 
 pipeline (default) — general-purpose, multi-language, CPU-friendly. 
 vlm — VLM-based, high accuracy on Chinese/English documents, requires GPU. 
 hybrid — newer high-accuracy hybrid pipeline, multi-language, requires local compute. 
 The first parse after starting the local server, or after changing backend, can be slow while MinerU loads or downloads models. Test Connection checks that the server process responds at /health ; it does not guarantee that all models are warmed up. 
 With the default 127.0.0.1 address, PDFs stay on your machine. If you change the base URL to a LAN or remote server, PDFs are sent to that server. 
 Pause / cancel limitation : mineru-api exposes no cancel or DELETE endpoint (only POST /file_parse , POST /tasks , GET /tasks/{id} , GET /tasks/{id}/result , GET /health ). When you click Pause, the plugin stops the queue and aborts the HTTP wait, but the parse already running on the server keeps executing until it finishes — the GPU/CPU will not free up sooner. If you need to abort immediately (for example to switch backend without waiting), restart the mineru-api process yourself. 
 Managing MinerU caches 
 The MinerU preferences tab includes a Manage Files panel for maintaining parsed PDF caches: 
 Browse cached and uncached PDFs by collection, tag, title, author, year, and added date. 
 Start parsing all visible files, only filtered files, or selected files. 
 Repair local MinerU caches and synced packages when metadata or files drift. 
 Delete all, filtered, selected, or single-item caches from the manager. 
 Use tag filters, including automatic Zotero tags, to choose which papers are included in bulk actions. 
 Advanced parsing filters can skip files before automatic or bulk parsing: 
 Skip files over N pages controls the maximum page count used by Start All, Start Filtered, Start Selected, and auto-parse. The default is 100 pages. 
 Exclude PDFs by Filename accepts comma-separated substrings, or regex patterns wrapped in /slashes/ , for translated copies, supplements, or other files you do not want parsed automatically. 
 If Sync MinerU cache with Zotero file sync is enabled, the plugin can create companion ZIP attachments containing full.md , manifest.json , content_list.json , and extracted assets. Existing local caches sync only when you request it from the MinerU tab, and synced packages can restore a missing local cache when needed. 
 
 WebChat Setup (ChatGPT & Deepseek Web Sync) 
 WebChat mode sends questions to chatgpt.com and deepseek.com through a browser extension, then streams responses back into Zotero. It is useful when you want ChatGPT/deepseek web access without a provider API key. 
 
 Prerequisites: 
 A ChatGPT account for chatgpt.com WebChat or a Deepseek account for deepseek.com WebChat. 
 A Chromium-based browser such as Chrome. 
 Setup: 
 Download the latest extension.zip from sync-for-zotero releases . 
 Unzip it. 
 Open chrome://extensions , enable Developer Mode , choose Load unpacked , and select the unzipped extension folder. 
 In Zotero, open Preferences -> llm-for-zotero and set Auth Mode -> WebChat . 
 ⚠️: Keep a ChatGPT tab open in your browser. A green dot in Zotero means the extension and ChatGPT tab are connected. Make sure the tab and Zotero stay in the same monitor. No minimization or backgrounding, or the connection may drop. 
 For release validation, keep Chrome signed in with the development extension loaded and run: 
 npm run test:webchat:live This opt-in gate creates a real Zotero PDF fixture and clicks the real Zotero composer send control. It verifies one exact PDF upload and answer, toggles the visible PDF chip both ways, then verifies one prompt-only turn with zero submitted PDFs through the relay and Chrome extension. 
 Privacy and Data Flow 
 Data flow depends on the backend you choose. Local models and local MinerU can keep processing on your machine; cloud providers, WebChat, Claude Code, Codex, and cloud MinerU involve their respective services or companion runtimes. 
 Detailed backend data flow In standard provider mode, paper content and user messages are sent to the model provider you configure. 
 In local-model mode, requests go to the local OpenAI-compatible endpoint you configure. 
 In WebChat mode, requests are relayed through the browser extension to chatgpt.com or chat.deepseek.com . 
 When Tavily Web Search is configured, web queries and requested public URLs are sent to Tavily; the API key remains in local Zotero preferences. 
 In cloud MinerU mode, newly added PDFs are sent to MinerU for parsing when parsing is enabled. 
 In local MinerU mode, newly added PDFs are sent to the local or remote mineru-api server you configure. 
 Conversation history and cached paper context are stored locally by the plugin. 
 Agent Mode write operations are routed through reviewable actions and session undo where supported. 
 Roadmap 
 Agent mode (beta) 
 MinerU PDF parsing 
 GitHub Copilot auth 
 WebChat mode (ChatGPT web sync) 
 Standalone window mode 
 File-based notes (Obsidian, Logseq, any Markdown directory) 
 Claude Code integration 
 Codex App Server integration 
 Local MinerU support 
 Customized skills 
 Cross-device synchronization (MinerU cache) 
 Agent memory system 
 FAQ 
 Q: Does it require an API key to use this plugin? 
 A: It depends on the backend you choose. The plugin supports multiple backends with different requirements: 
 Goal Recommended path API key required? 
 Use OpenAI, Gemini, DeepSeek, Moonshot, or another provider Configure an API provider in Zotero preferences Yes 
 Use a local model Connect any OpenAI-compatible local HTTP API Usually no 
 Use ChatGPT in the browser WebChat with the Sync for Zotero extension No 
 Use Codex models with ChatGPT Plus Codex App Server No separate API key 
 Use Claude Code inside Zotero Claude Code bridge Claude Code auth 
 Search and read the current public web General Web Search with Tavily Tavily API key 
 Improve PDF extraction for tables, equations, and figures MinerU PDF parsing Personal MinerU key recommended 
 Q: Is it free to use? 
 Yes, the plugin is free. You only pay for API calls if you choose a paid provider. With Codex App Server, ChatGPT Plus subscribers can use Codex models without a separate API key. If you find this helpful, consider leaving a star on GitHub or buying me a coffee . 
 
 Q: Is my data used to train models? 
 The plugin does not train models. Data handling depends on the backend you choose: your configured API provider, local model, WebChat, Codex, Claude Code, or MinerU. 
 Q: How do I report a bug or ask a question? 
 Please open an issue on GitHub. 
 Contributing 
 Contributions are welcome. Bug reports, feature requests, documentation improvements, and pull requests are all useful. Please open an issue or submit a PR. 
 Model capability registry 
 Model context limits and provider-defined reasoning options are maintained in registry/model-capabilities.v1.json . The plugin refreshes this schema-validated registry and configured provider catalogs in the background, with a bounded first-use refresh when needed. 
 Auto — provider default leaves reasoning controls to the endpoint. An unfamiliar model offers Auto until capability information is available; missing metadata never means reasoning is off. Explicit levels, including Off, come from the applicable profile or endpoint capabilities. Saved choices are checked again when the model or endpoint changes, and unavailable choices resolve to Auto. Explicit advanced request-body parameters retain their existing precedence. 
 User profile overrides take priority over endpoint metadata, followed by the remote/bundled registry and established model profiles. A catalog's supports_reasoning boolean does not establish an effort list. The standard OpenAI /models API does not publish supported efforts. Custom endpoints may opt into the plugin's structured catalog extension: a model row's reasoning object uses the registry's validated kind , options , and optional defaultOptionId contract. An option can declare a portable effort string for OpenAI-compatible protocols or an existing declarative controls patch for its endpoint. Capability data is cached per endpoint, protocol, authentication mode, and runtime scope. 
 Adding a verified model or effort to the remote registry does not require another plugin release once the client supports its encoding. Increment the registry revision, run npm run validate:model-registry , and publish the JSON change through the normal reviewed update process. This does not infer undocumented future API contracts or automatically publish model settings. 
 External MCP write access 
 Standalone MCP clients can use the existing bearer-authenticated /llm-for-zotero/mcp endpoint while Zotero is running. In Settings → llm-for-zotero → Agent → External MCP clients , enable Allow writes from external MCP clients to authorize write access. This setting is off by default and trusts any client holding the connection credential to use the exposed write tools, including deletion and Zotero scripts. The connected assistant owns approval through its own permission settings; the plugin does not apply Original Agent Safe/Auto/YOLO or display a second permission prompt. Integrated Codex and Claude Code use their existing MCP enablement controls and the same delegated approval rule. 
 Use ordinary tools/call requests; no Zotero chat, private turn token, or additional session handshake is required for standalone clients. Specify libraryID for predictable targeting, or omit it to resolve the currently selected library once for that call. Invalid arguments, unavailable targets, native read-only restrictions, and execution or verification failures remain errors. Writes retain durable recovery records and native Zotero verification; preserve returned action IDs for recovery. Standalone undo_last_action requires actionId , and revert_changes requires actionIds (which cannot be combined with count ). Do not blindly repeat a write after a timeout or uncertain outcome: inspect native state and the returned recovery information first. This interface does not promise exactly-once execution across repeated HTTP requests.
