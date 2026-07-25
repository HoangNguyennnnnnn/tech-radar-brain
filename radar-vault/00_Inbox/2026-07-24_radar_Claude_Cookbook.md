---
confidence: low
created: 2026-07-24
published: Fri, 24 Jul 2026 05:09:15 +0000
source: https://platform.claude.com/cookbook/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Claude Cookbook

> Nguồn: https://platform.claude.com/cookbook/ · 📅 Fri, 24 Jul 2026 05:09:15 +0000

Programmatic tool calling (PTC) 
 Reduce latency and token consumption by letting Claude write code that calls tools programmatically in the code execution environment. 
 
 
 
 
 Tool search with embeddings 
 Scale Claude applications to thousands of tools using semantic embeddings for dynamic tool discovery. 
 
 
 
 
 Automatic context compaction 
 Manage context limits in long-running agentic workflows by automatically compressing conversation history. 
 
 
 
 
 Giving Claude a crop tool for better image analysis 
 Give Claude a crop tool to zoom into image regions for detailed analysis of charts, documents, and diagrams. 
 
 
 
 
 Prompting for frontend aesthetics 
 Guide to prompting Claude for distinctive, polished frontend designs avoiding generic aesthetics. 
 
 
 
 
 Introduction to Claude Skills 
 Create documents, analyze data, automate workflows with Claude's Excel, PowerPoint, PDF skills. 
 
 
 
 
 All Cookbooks 
 
 
 
 
 
 
 
 
 Title Categories Author(s) Date 
 Reproduce Claude's agentic search benchmark scores in the Messages API Jun 2026 • Evals Tools 
 
 Build a Messages API harness that reproduces published DeepSearchQA and BrowseComp scores, using programmatic tool calling, server-side compaction, and task budgets. 
 Evals Tools 
 Mengting Li 
 
 Jun 2026 
 Classifier fallback and billing for Claude Fable 5 Jun 2026 • Responses Safeguards Billing 
 
 Detect safety classifier blocks on Fable 5 and fall back to Opus 4.8 with server-side or SDK-based client-side fallback, including streaming behavior and the new billing changes. 
 Responses Safeguards Billing 
 Alexander Bricken 
 Mahesh Murag 
 Mikaela Grace 
 
 Jun 2026 
 Async multi-agent orchestration Jun 2026 • Agent Patterns 
 
 Two async multi-agent patterns — a fixed N-agent team with peer messaging through a shared hub, and dynamically spawned async subagents — reduced to their bare messaging and lifecycle mechanics. 
 Agent Patterns 
 Paul Chen 
 
 Jun 2026 
 Hosting your agent May 2026 • Claude Agent SDK 
 
 Deploy the research agent from notebook 00 through three tiers of operational maturity (Docker, Modal, Kubernetes) with the same container image and HTTP interface at every tier. 
 Claude Agent SDK 
 Kevin Tang 
 Anav Sharma 
 
 May 2026 
 Multiagent: coordinate a specialist team May 2026 • Claude Managed Agents Tools 
 
 Heterogeneous team via the multiagent coordinator config — a coordinator runs three specialists (web-search researcher, file-reading librarian, rules-based pricer) with scoped toolsets to assemble a sales proposal. Covers the multiagent field, the thread_created / thread_message_received event types, and per-role tool scoping. 
 Claude Managed Agents Tools 
 Mark Nowicki 
 
 May 2026 
 Outcomes: agents that verify their own work May 2026 • Claude Managed Agents Evals 
 
 Build a grade-and-revise loop with Outcomes: a writer drafts a cited research brief, a stateless grader fetches every URL and checks every quote against a rubric, and feedback drives revisions until the brief passes. Covers user.define_outcome, the span.outcome_evaluation_* events, and how to write a rubric the grader can act on. 
 Claude Managed Agents Evals 
 Mark Nowicki 
 Gagan Bhat 
 
 May 2026 
 Build agents that remember your users Apr 2026 • Claude Managed Agents Tools 
 
 Give your Claude Managed Agents a Memory store so they learn and remember your users' preferences across multiple interactions. 
 Claude Managed Agents Tools 
 Gagan Bhat 
 
 Apr 2026 
 The vulnerability detection agent Apr 2026 • Claude Agent SDK Cybersecurity 
 
 Build a vulnerability-discovery agent with the Claude Agent SDK that threat-models a C target, hunts memory-safety bugs with built-in file tools, and triages findings into a structured report. 
 Claude Agent SDK Cybersecurity 
 Eugene Yan 
 
 Apr 2026 
 Build an SRE incident response agent with Claude Managed Agents Apr 2026 • Claude Managed Agents Observability 
 
 Wire Claude into your on-call flow: when an alert fires, the agent reads logs and runbooks, pinpoints the root cause, opens a fix PR, and waits for your approval before merging. 
 Claude Managed Agents Observability 
 Gagan Bhat 
 
 Apr 2026 
 Build a data analyst agent with Claude Managed Agents Apr 2026 • Claude Managed Agents Tools 
 
 Build an analyst that turns a CSV into a narrative HTML report with interactive charts, using a sandboxed environment and file mounting. 
 Claude Managed Agents Tools 
 Charmaine Lee 
 Jess Yan 
 
 Apr 2026 
 Build a Slack data analyst bot with Claude Managed Agents Apr 2026 • Claude Managed Agents Integrations 
 
 Mention the bot with a CSV to get an analysis report in-thread, with multi-turn follow-ups on the same session. 
 Claude Managed Agents Integrations 
 Charmaine Lee 
 
 Apr 2026 
 Managed Agents tutorial: iterate on a failing test suite Apr 2026 • Claude Managed Agents Tools 
 
 Entry-point tutorial for the Claude Managed Agents API. Walks through agent / environment / session creation, file mounts, and the streaming event loop by getting an agent to fix three planted bugs in a calc.py package. 
 Claude Managed Agents Tools 
 Paul Yang 
 
 Apr 2026 
 Managed Agents tutorial: production setup Apr 2026 • Claude Managed Agents Integrations 
 
 End-to-end production story for Managed Agents — vault-backed MCP credentials, the session.status_idled webhook pattern for human-in-the-loop without long-lived connections, and the resource lifecycle CRUD verbs. 
 Claude Managed Agents Integrations 
 Paul Yang 
 
 Apr 2026 
 Managed Agents tutorial: prompt versioning and rollback Apr 2026 • Claude Managed Agents Evals 
 
 Server-side prompt versioning — create v1, evaluate against a labelled test set, ship v2, detect a regression, roll back by pinning sessions to version 1. Covers agents.update, version pinning on sessions.create, and where the review gate moves when prompts are not code. 
 Claude Managed Agents Evals 
 Mark Nowicki 
 
 Apr 2026 
 Threat intelligence enrichment agent Apr 2026 • Tools Agent Patterns Cybersecurity 
 
 Build an agent that autonomously investigates IOCs by querying multiple threat intel sources, cross-referencing findings, mapping to MITRE ATT&CK, and producing structured reports for SIEM and SOAR integration. 
 Tools Agent Patterns Cybersecurity 
 Jannet Park 
 
 Apr 2026 
 Building a session browser Mar 2026 • Claude Agent SDK Agent Patterns 
 
 List, read, rename, tag, and fork Agent SDK sessions on disk to build a conversation history sidebar without writing a transcript parser. 
 Claude Agent SDK Agent Patterns 
 Qing Wang 
 
 Mar 2026 
 Knowledge graph construction with Claude Mar 2026 • RAG & Retrieval Tools 
 
 Build knowledge graphs from unstructured text using Claude for entity extraction, relation mining, deduplication, and multi-hop graph querying. 
 RAG & Retrieval Tools 
 Anthropic 
 
 Mar 2026 
 Context engineering: memory, compaction, and tool clearing Mar 2026 • Tools Agent Patterns 
 
 Compare context engineering strategies for long-running agents and learn when each applies, what it costs, and how they compose. 
 Tools Agent Patterns 
 Isabella He 
 
 Mar 2026 
 Migrating from the OpenAI Agents SDK Mar 2026 • Claude Agent SDK Agent Patterns 
 
 Port an OpenAI Agents SDK app to the Claude Agent SDK, mapping each primitive (tools, guardrails, sessions, handoffs) through a single expense-approval agent example. 
 Claude Agent SDK Agent Patterns 
 Preston Tuggle 
 
 Mar 2026 
 The site reliability agent Feb 2026 • Claude Agent SDK Agent Patterns 
 
 Build an incident response agent with read-write MCP tools for autonomous diagnosis, remediation, and post-mortem documentation. 
 Claude Agent SDK Agent Patterns 
 Ben Lehrburger 
 Isabella He 
 
 Feb 2026 
 Session memory compaction Jan 2026 • Agent Patterns Responses 
 
 Manage long-running Claude conversations with instant session memory compaction using background threading and prompt caching. 
 Agent Patterns Responses 
 Joe Shamon 
 
 Jan 2026 
 Programmatic tool calling (PTC) Nov 2025 • Tools 
 
 Reduce latency and token consumption by letting Claude write code that calls tools programmatically in the code execution environment. 
 Tools 
 Pedram Navid 
 
 Nov 2025 
 Tool search with embeddings Nov 2025 • Tools RAG & Retrieval 
 
 Scale Claude applications to thousands of tools using semantic embeddings for dynamic tool discovery. 
 Tools RAG & Retrieval 
 Henry Keetay 
 
 Nov 2025 
 Automatic context compaction Nov 2025 • Tools Agent Patterns 
 
 Manage context limits in long-running agentic workflows by automatically compressing conversation history. 
 Tools Agent Patterns 
 Pedram Navid 
 
 Nov 2025 
 Low latency voice assistant with ElevenLabs Nov 2025 • Integrations 
 
 Build a low-latency voice assistant using ElevenLabs for speech-to-text and text-to-speech combined with Claude. 
 Integrations 
 Adriaan Engelbrecht 
 
 Nov 2025 
 Giving Claude a crop tool for better image analysis Nov 2025 • Multimodal Tools 
 
 Give Claude a crop tool to zoom into image regions for detailed analysis of charts, documents, and diagrams. 
 Multimodal Tools 
 Nadine Yasser 
 
 Nov 2025 
 Prompting for frontend aesthetics Oct 2025 • Responses Skills 
 
 Guide to prompting Claude for distinctive, polished frontend designs avoiding generic aesthetics. 
 Responses Skills 
 Prithvi Rajasekaran 
 
 Oct 2025 
 Claude Skills for financial applications Oct 2025 • Skills 
 
 Build financial dashboards and portfolio analytics using Claude's Excel, PowerPoint, PDF skills. 
 Skills 
 Alex Notov 
 
 Oct 2025 
 Building custom Skills for Claude Oct 2025 • Skills 
 
 Create, deploy, and manage custom skills extending Claude with specialized organizational workflows. 
 Skills 
 Alex Notov 
 
 Oct 2025 
 Introduction to Claude Skills Oct 2025 • Skills 
 
 Create documents, analyze data, automate workflows with Claude's Excel, PowerPoint, PDF skills. 
 Skills 
 Alex Notov 
 
 Oct 2025 
 The one-liner research agent Sep 2025 • Claude Agent SDK Agent Patterns 
 
 Build a research agent using Claude Code SDK with WebSearch for autonomous research. 
 Claude Agent SDK Agent Patterns 
 Rodrigo Olivares 
 Jiri De Jonghe 
 
 Sep 2025 
 The chief of staff agent Sep 2025 • Claude Agent SDK Agent Patterns 
 
 Build multi-agent systems with subagents, hooks, output styles, and plan mode features. 
 Claude Agent SDK Agent Patterns 
 Rodrigo Olivares 
 Jiri De Jonghe 
 
 Sep 2025 
 The observability agent Sep 2025 • Claude Agent SDK Agent Patterns 
 
 Connect agents to external systems via MCP servers for GitHub monitoring and CI workflows. 
 Claude Agent SDK Agent Patterns 
 Rodrigo Olivares 
 Jiri De Jonghe 
 
 Sep 2025 
 Tool evaluation Sep 2025 • Evals 
 
 Run parallel agent evaluations on tools independently from evaluation task files. 
 Evals 
 Anthropic 
 
 Sep 2025 
 Usage & cost Admin API cookbook Aug 2025 • Observability 
 
 Programmatically access and analyze your Claude API usage and cost data via Admin API. 
 Observability 
 Anthropic 
 
 Aug 2025 
 Memory & context management with Claude Sonnet 4.6 May 2025 • Tools Agent Patterns 
 
 Build AI agents with persistent memory using Claude's memory tool and context editing. 
 Tools Agent Patterns 
 Alex Notov 
 
 May 2025 
 Speculative prompt caching May 2025 • Responses 
 
 Reduce time-to-first-token by warming cache speculatively while users formulate their queries. 
 Responses 
 Anthropic 
 
 May 2025 
 Parallel tool calls on Claude 3.7 Sonnet Mar 2025 • Tools 
 
 Enable parallel tool calls on Claude 3.7 Sonnet using batch tool meta-pattern workaround. 
 Tools 
 Anthropic 
 
 Mar 2025 
 Extended thinking Feb 2025 • Thinking 
 
 Use Claude's extended thinking for transparent step-by-step reasoning with budget management. 
 Thinking 
 Alex Albert 
 
 Feb 2025 
 Extended thinking with tool use Feb 2025 • Thinking Tools 
 
 Combine extended thinking with tools for transparent reasoning during multi-step workflows. 
 Thinking Tools 
 Alex Albert 
 
 Feb 2025 
 Basic workflows Dec 2024 • Agent Patterns 
 
 Three simple multi-LLM workflow patterns trading cost or latency for improved performance. 
 Agent Patterns 
 Anthropic 
 
 Dec 2024 
 Evaluator optimizer Dec 2024 • Agent Patterns Evals 
 
 Workflow pattern using one LLM for generation and another for evaluation feedback loop. 
 Agent Patterns Evals 
 Anthropic 
 
 Dec 2024 
 Orchestrator workers Dec 2024 • Agent Patterns 
 
 Central LLM dynamically delegates tasks to worker LLMs and synthesizes their combined results. 
 Agent Patterns 
 Anthropic 
 
 Dec 2024 
 Batch processing with Message Batches API Oct 2024 • Responses 
 
 Process large volumes of Claude requests asynchronously with 50% cost reduction using batches. 
 Responses 
 Alex Albert 
 
 Oct 2024 
 Text to SQL with Claude Sep 2024 • RAG & Retrieval 
 
 Convert natural language queries to SQL using RAG, chain-of-thought, and self-improvement techniques. 
 RAG & Retrieval 
 Mahesh Murag 
 
 Sep 2024 
 Enhancing RAG with contextual retrieval Sep 2024 • RAG & Retrieval 
 
 Improve RAG accuracy by adding context to chunks before embedding with prompt caching. 
 RAG & Retrieval 
 Anthropic 
 
 Sep 2024 
 Finetuning Claude 3 Haiku on Bedrock Aug 2024 • Fine-Tuning 
 
 Step-by-step guide to finetuning Claude 3 Haiku on Amazon Bedrock for custom tasks. 
 Fine-Tuning 
 David Hershey 
 
 Aug 2024 
 Generate synthetic test data for your prompt template Aug 2024 • Evals 
 
 Generate synthetic test cases to evaluate and improve your Claude prompt templates effectively. 
 Evals 
 Anthropic 
 
 Aug 2024 
 Prompt caching through the Claude API Aug 2024 • Responses 
 
 Cache and reuse prompt context for cost savings and faster responses with detailed instructions. 
 Responses 
 Alex Albert 
 
 Aug 2024 
 Summarization with Claude Aug 2024 • RAG & Retrieval Responses 
 
 Comprehensive guide to summarizing legal documents with evaluation and advanced techniques. 
 RAG & Retrieval Responses 
 Alexander Bricken 
 
 Aug 2024 
 Retrieval augmented generation Jul 2024 • RAG & Retrieval 
 
 Build and optimize RAG systems with Claude using summary indexing and reranking techniques. 
 RAG & Retrieval 
 Anthropic 
 
 Jul 2024 
 Classification with Claude May 2024 • RAG & Retrieval 
 
 Build classification systems with Claude using RAG and chain-of-thought for insurance tickets. 
 RAG & Retrieval 
 Garvan Doyle 
 
 May 2024 
 Tool choice May 2024 • Tools 
 
 Control how Claude selects tools using tool_choice parameter for forced or auto selection. 
 Tools 
 Alex Albert 
 
 May 2024 
 Using vision with tools May 2024 • Multimodal Tools 
 
 Combine Claude's vision with tools to extract structured data from images like nutrition labels. 
 Multimodal Tools 
 Alex Albert 
 
 May 2024 
 Sampling responses from Claude beyond the max tokens limit May 2024 • Responses 
 
 Generate longer responses beyond max_tokens limit using prefill technique with message continuation. 
 Responses 
 Anthropic 
 
 May 2024 
 Best practices for us