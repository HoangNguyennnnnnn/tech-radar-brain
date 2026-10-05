---
type: rss-capture
created: 2026-10-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/agno-agi/agno
---

# agno-agi/agno

> Nguồn: https://github.com/agno-agi/agno

Build, run, and manage agent platforms. 
 https://docs.agno.com 
 
 Build, run, and manage agent platforms. 
 
 Introduction 
 Agno is a framework and runtime for agent platforms. Build agents, run them as a service, manage your platform using a web UI. 
 Build your agent platform using the Agno SDK. 
 Run your agent platform using the AgentOS runtime. 
 Manage everything using the AgentOS UI. 
 Agno allows you to own your agent stack. Maintain control of your data, memory, and security posture (JWT-based RBAC), and turn your agent platform into a learning loop with simulations and usage data. 
 Get started 
 Hand this prompt to your coding agent (Claude Code, Cursor, Codex): 
 Help me set up my agent platform.

Clone https://github.com/agno-agi/agentos-railway into a folder called
agent-platform, cd in, read the README, and follow the get started guide. Your coding agent will set up your agent platform and run it locally using Docker, giving you a REST API for serving your agents, a Postgres database for storing your data and traces, an MCP server, and a control plane. 
 Deploying somewhere else? Use the same prompt but point it to a different repo. The starter templates are identical except for the deploy scripts: swap agentos-railway for agentos-docker , agentos-aws , agentos-gcp , agentos-azure , agentos-fly , agentos-render , agentos-modal , or agentos-helm . 
 Prefer to code by hand? 
 Build your first agent in 20 lines of code. 
 Build your own agent platform. 
 Read the docs. 
 Features 
 Production API . 50+ endpoints with SSE and websockets to build a product on top. 
 Storage . Store sessions, memory, knowledge, and traces in your own database. 
 100+ integrations . Connect to GitHub, Slack, Postgres, and more using pre-built toolkits. 
 Context Providers . Access live data from Slack, Drive, wikis, MCP, and custom sources. 
 Human approval . Pause runs for user confirmation. Block tools that require admin approval. 
 Observability . Monitor with OpenTelemetry tracing, run history, and audit logs. 
 Security . Get JWT-based RBAC and multi-user, multi-tenant isolation out of the box. 
 Interfaces . Expose your agents via Slack, Telegram, WhatsApp, Discord, AG-UI, A2A. 
 Scheduling . Cron-based scheduling and background jobs with no external infrastructure. 
 Deploy anywhere . Run on any cloud platform that runs containers. Docker, Railway, AWS, GCP. 
 Use Agno with your coding agent 
 Two options: 
 Recommended: Add Agno docs as an MCP server. Add docs.agno.com/mcp to your favourite coding agent. 
 Add Agno docs as an indexed source. In Cursor: Settings → Indexing & Docs → Add https://docs.agno.com/llms-full.txt . Also works in VSCode, Windsurf, and similar tools. 
 Read the full guide here . 
 Community 
 X : follow for releases and demos 
 Newsletter : monthly updates on what's shipping 
 Contributing 
 See the contributing guide . 
 License 
 Agno is distributed under the Apache-2.0 license . 
 Telemetry 
 Agno sends a telemetry event per agent run so we know which model providers to prioritize. Prompts, messages, and outputs are never sent. Disable by setting AGNO_TELEMETRY=false . 
 ↑ Back to top
