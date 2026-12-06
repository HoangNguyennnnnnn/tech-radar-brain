---
confidence: low
created: 2026-09-01
published: Mon, 31 Aug 2026 14:07:15 +0000
source: https://codex-tool-reference.simonw.chatgpt.site/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# ChatGPT Work Tool and Skill Reference

> Nguồn: https://codex-tool-reference.simonw.chatgpt.site/ · 📅 Mon, 31 Aug 2026 14:07:15 +0000

About this inventory 
Tools are callable endpoints; skills are reusable instruction packages that guide how those tools are used. This snapshot contains 232 tool interfaces and 44 complete main skill files. 
Skill pages reproduce their complete current SKILL.md source. The tool reference preserves the exposed descriptions and TypeScript declarations. Availability can change with session configuration, permissions, connected apps, and installed plugins. 

SKILLS 
Complete skill source 
Every available skill has its own page containing a verbatim copy of its main definition. 

44 pages 
Documents & visuals 
10 
answers-charts Use when a chart would communicate a categorical comparison, trend, composition, or numeric relationship more clearly than prose. → 
answers-images Use when retrieved images would visually ground or meaningfully improve an answer. → 
answers-learning Use when the user explicitly requests flashcards, an objective multiple-choice knowledge quiz, or pronunciation help and an interactive learning widget would improve the answer. → 
documents Create, edit, redline, and comment on `.docx`, Word, and Google Docs-targeted document artifacts inside the container, with a strict render-and-verify workflow. Use `render_docx.py` to generate page PNGs (and optional PDF) for visual QA, then iterate until layout is flawless before delivering the final document. → 
imagegen Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. Use when Codex should create a brand-new image, transform an existing image, or derive visual variants from references, and the output should be a bitmap asset rather than repo-native code or vector. Do not use when the task is better handled by editing existing SVG/vector/code-native assets, extending an established icon or logo system, or building the visual directly in HTML/CSS/canvas. → 
pdf Read, create, inspect, render, and verify PDF files where visual layout matters, including fillable AcroForms. Use Poppler rendering plus Python tools such as reportlab, pdfplumber, and pypdf for generation and extraction. → 
Presentations Read, create or edit PowerPoint or Google Slides decks. Use for presentation, slide deck, PowerPoint, PPT, PPTX, or Google Slides requests. → 
Spreadsheets Use this skill when a user requests to create, modify, analyze, visualize, or work with spreadsheet files (`.xlsx`, `.xls`, `.csv`, `.tsv`) or Google Sheets-targeted spreadsheet artifacts with formulas, formatting, charts, tables, and recalculation. → 
visualize Create visualizations and interactive tools directly in conversation. Proactively use to show how something works; explore 'what happens when', 'what changes', or 'help me understand'; compare or inspect; create simulations, maps, charts, graphs, and mockups. Use standard tools for static scientific figures. → 
writing-blocks Present complete drafts of requested text in a writing block, including emails, messages, social posts, bios, blurbs, statements, and individual paragraphs. Prefer creating or editing a file for standalone documents or long-form content instead of a writing block. → 

Browser & Sites 
4 
control-browser Control a browser for authenticated or public web tasks requiring live site state or interaction. For selecting a sign-in method or entering sign-in credentials, use only the advertised `browserAuth` capability. For public lookups, use web search first; NEVER fall back to Browser if search fails. Use Browser only when successful search lacks necessary data or direct site interaction is required. ALWAYS prefer applicable plugins; NEVER fall back to Browser if one is unavailable or fails. → 
sites:sites-building Use Sites to build websites, including landing pages, portfolios, dashboards, portals, trackers, hubs, and internal tools. Always use Sites when the project contains `.openai/hosting.json`. → 
sites:sites-hosting Host websites with Sites. Use with `sites-building` for Site registration, publishing, and deployment verification, or for hosting management without changing source. → 
sites:sites-preview-troubleshooting Diagnose and recover when a Sites agent preview cannot start, become healthy, or open in the cloud browser after sites-building runs sites-preview. → 

Context & interaction 
4 
demos:answers-ask-user-input Use when a small amount of missing context would materially improve the answer and tappable options plus a free-text answer can gather it efficiently. → 
openai-library:library Use ChatGPT Library when the user mentions their Library, asks to find or work with a Library-backed file, Site, or named file that may be in the Library, or wants to organize Library folders, restore a previous version, or share an owned native Library file or folder. Also use it when the user wants a user-facing file or reusable artifact created or updated, even if they do not mention the Library. It can search and read Library content, bring files into local workflows, save new deliverables, and update existing Library files while preserving their identity and version history. → 
personal-context Use this skill when either of the following situations are true. Continuity related: the user explicitly or implicitly refers to prior conversation state, shared work, an earlier artifact, decision, preference, constraint, attempt, or progress item, including elliptical phrases like continue, next, again, still, update it, compare it, same as before, my axes, or our plan. Decision related: a specific unseen prior preference, constraint, history item, or attempt would materially change a concrete choice, and not be a marginal improvement. Reading and tool discovery are only a check; after loading, discover and load Personal Context's full instructions, and call personal_context.search only if they apply. Use it before another tool when the prior state changes retrieval or judgment. Skip first-turn generic facts, generic personal-domain advice, visible-context-complete work, and current-source-only tasks. → 
resolve-recipients Resolve and verify the correct people before sending Slack messages, emails, invitations, meeting requests, calendar events, or other person-directed actions. Use whenever a request names, implies, or describes one or more recipients, especially with first names, duplicate names, nicknames, project groups, phrases such as “everyone,” or ambiguous references such as “the one I work with.” Search relevant communication and calendar history, compare candidate identities, and ask for clarification instead of silently guessing. → 

OpenAI, skills & plugins 
7 
openai-docs Use for Codex models/pricing, scheduled tasks, skills, settings, setup, troubleshooting, customization, automations, and self-knowledge—including 'you,' 'your,' 'this app,' or 'this coding agent' when they refer to Codex—and for OpenAI APIs/products and ChatGPT Work. Also use for model choice/migration, prompting, SDKs, Responses, Realtime, agents, evals, and Chat/Work/Codex comparisons. Do not use for generic app/software tasks that merely mention Codex. → 
plugin-creator Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. Use when Codex needs to create a new personal plugin, add optional plugin structure, generate or update marketplace entries for plugin ordering and availability metadata, or update an existing local plugin during development with the CLI-driven cachebuster and reinstall flow. → 
plugin-management:plugin-management Discover and suggest relevant plugins, inspect app permissions and dependencies, and manage plugin connections or removal. Use when the user asks about plugins or when a task would materially benefit from an external app, account, service, or data source that available tools cannot access. → 
skill-creator · system Create or update a Codex skill with appropriately scoped instructions and any needed supporting resources. → 
skill-creator · workflow Guide for creating, installing, updating, uninstalling, and deleting effective skills. This skill should be used when users want to create a new skill (or install, add, update, uninstall, or permanently delete an existing one) that extends Codex's capabilities with specialized knowledge, workflows, or tool integrations. Always use this skill for any general questions about skills in ChatGPT (e.g., what skills are or how they work). → 
skill-installer Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos). → 
template-creator:template-creator Create or update an installable personal ChatGPT artifact-template skill from a reference document, presentation, spreadsheet, Google Docs, Slides, or Sheets link, ImageGen or Product Design image, email, Slack message, or Site project. Use when the user selects Template Creator, asks to create a reusable template, or explicitly asks to update one exact personal template. Do not use for one-off creation from an existing template. → 

Data analytics 
15 
data-analytics:analyze-data-quality Assess whether structured data, query results, dashboards, or analytical evidence are trustworthy enough to use. Use when the task is to check data quality, reconcile conflicting sources or metric definitions, or decide whether evidence is safe to cite. → 
data-analytics:build-dashboard Build source-backed dashboards for monitoring performance, exploring drivers, or acting on product and business metrics. Use when the task needs a dashboard, scorecard, or monitoring view with clear metrics, filters, source definitions, and QA. → 
data-analytics:build-report Build polished analytical reports for executive, product, business, or technical audiences. Use when the task needs a durable answer-first narrative with evidence-backed findings, visuals or tables, caveats, and source context. → 
data-analytics:create-data-context Create, update, inspect, or repair Data Analytics semantic layers. Use when the user asks to save data context or create a semantic layer that future Data Analytics work can inspect and cite. → 
data-analytics:design-kpis Design KPI frameworks, metric definitions, targets, guardrails, and measurement plans for product or business decisions. Use when success metrics, drivers, guardrails, targets, or the measurement approach need to be defined or improved. → 
data-analytics:gather-business-context Gather business context from connected or provided sources so downstream analysis starts with the right framing. Use when an analytical question depends on missing context, such as what a metric means, what changed recently, or which sources should be checked. If the same prompt asks for diagnosis, recommendation, or a deliverable, gather context first and continue to the focused skill. → 
data-analytics:index Route Data Analytics plugin-level requests and broad analytics work to the right focused workflow. Use when Data Analytics is at-mentioned, or for analytics requests involving data, metrics, dashboards, reports, charts, notebooks, spreadsheets, KPIs, market sizing, or semantic layers. → 
data-analytics:jupyter-notebooks Create, edit, or validate reproducible SQL or Python notebooks. Use for notebooks, SQL/Python scratchpads, reproducible exploration, audit trails, or runnable companions where the analysis should be reviewable or rerunnable. → 
data-analytics:kpi-reporting Prepare KPI readouts, scorecards, WBR/MBR/QBR updates, and executive summaries from quantitative business or product metrics; use when the task is to report status, compare against targets, explain validated drivers, and state operating implications. → 
data-analytics:market-sizing Estimate market, segment, or opportunity size with transparent assumptions and uncertainty. Use for TAM/SAM/SOM, sizing scenarios, or comparing the scale of possible opportunities. → 
data-analytics:metric-diagnostics Diagnose why a metric changed or differs from expectation. Use when the task is to identify likely drivers of a metric movement, anomaly, gap, or discrepancy. → 
data-analytics:product-business-analysis Analyze product or business data to support a decision or recommendation. Use when a decision depends on metric-backed evidence, such as choosing a direction, prioritizing an opportunity, evaluating a change, segmenting users, sizing tradeoffs, or deciding what to do next. → 
data-analytics:publish-artifact-to-sites Publish a validated Data Analytics report or dashboard artifact through Sites. Use automatically for durable artifacts in any positively identified Work Mode when the full Sites lifecycle is callable, or in ChatGPT Desktop outside Work Mode only after an explicit Sites request or acceptance of the optional post-handoff sharing offer. → 
data-analytics:validate-data Validate whether an analysis is accurate, well-supported, and ready to share or use for a decision. Use when reviewing methodology, calculations, comparisons, visuals, caveats, or conclusions. → 
data-analytics:visualize-data Design, build, revise, or QA quantitative charts and figures. Use when an analytical answer needs visual judgment, whether for an inline answer, report, dashboard, notebook, or artifact. → 

Work Pets & demos 
4 
demos:onboarding-setup-pet Run a short, visual onboarding flow to choose a built-in ChatGPT Work pet or create a personalized custom pet. Use when helping someone set up a pet. Start with the labeled built-in lineup in a raw-HTML @visualize surface, defer pet management to the canonical `$pets` skill in `openai/oai-maintained-plugins/plugins/pets`, and finish with a one-at-a-time GIF carousel instead of a sprite sheet. Adapt the conversation to what the user has already shared. → 
work-pets:create-pet Create, repair, validate, preview, upload, or activate an animated v2 pet in ChatGPT Work mode from a character idea, brand cue, or reference image. Use for new ChatGPT Pets, custom mascots, non-pixel styles, and unattached sprite sheets requiring nine animation states plus sixteen look directions. Preserve Library artifacts and Pets MCP lifecycle behavior. Exclude real pets, standalone images, and other-app pets; clarify before invoking. → 
work-pets:pets List, inspect, select, download, or delete animated pets in ChatGPT Work mode. Use for an explicit pet in ChatGPT or established ChatGPT Pets context. Exclude real-world and other-app pets; clarify before invoking. → 
work-pets:update-pet Inspect, validate, preview, repair, or update a custom pet in ChatGPT Work mode, including its name, description, or sprite sheet. Use for a pet in ChatGPT or established ChatGPT Pets context. Exclude real-world and other-app pets; clarify before invoking. → 

TOOLS 
Callable interfaces 
223 registry tools and 9 direct session controls, grouped by purpose. 

232 interfaces 

01 
Runtime & files 
Execution, filesystem editing, process control, planning, and local inspection. 

8 tools 
apply_patch 
built-in 
The `apply_patch` tool can be used to edit files. This is a FREEFORM tool, so do not wrap the patch in JSON. 
Official description & argument declaration The `apply_patch` tool can be used to edit files. This is a FREEFORM tool, so do not wrap the patch in JSON.

exec tool declaration:
```ts
declare const tools: { apply_patch(input: string): Promise<unknown>; };
``` exec_command 
built-in 
Runs a command in a PTY, returning output or a session ID for ongoing interaction. 
Official description & argument declaration Runs a command in a PTY, returning output or a session ID for ongoing interaction.

exec tool declaration:
```ts
declare const tools: { exec_command(args: {
// Shell command to execute.
cmd: string;
// User-facing approval question for `require_escalated`; omit otherwise.
justification?: string;
// True runs the shell with -l/-i semantics; false disables them. Defaults to true.
login?: boolean;
// Output token budget. Defaults to 10000 tokens; larger requests may be capped by policy.
max_output_tokens?: number;
// Reusable approval prefix for `cmd`, only with `sandbox_permissions: "require_escalated"`; for example ["git", "pull"].
prefix_rule?: Array<string>;
// Per-command sandbox override. Defaults to `use_default`; use `require_escalated` for unsandboxed execution.
sandbox_permissions?: "use_default" | "require_escalated";
// Shell binary to launch. Defaults to the user's default shell.
shell?: string;
// True allocates a PTY for the command; false or omitted uses plain pipes.
tty?: boolean;
// Working directory for the command. Defaults to the turn cwd.
workdir?: string;
// Wait before yielding output. Defaults to 10000 ms; effective range is 250-30000 ms.
yield_time_ms?: number;
}): Promise<{
// Chunk identifier included when the response reports one.
chunk_id?: string;
// Process exit code when the command finished during this call.
exit_code?: number;
// Approximate token count before output truncation.
original_token_count?: number;
// Command output text, possibly truncated.
output: string;
// Session identifier to pass to write_stdin when the process is still running.
session_id?: number;
// Elapsed wall time spent waiting for output in seconds.
wall_time_seconds: number;
}>; };
``` functions.exec 
direct control 
Run JavaScript code to orchestrate/compose tool calls
- Evaluates the provided JavaScript code in a fresh V8 isolate as an async module. 
Official description & argument declaration Run JavaScript code to orchestrate/compose tool calls
- Evaluates the provided JavaScript code in a fresh V8 isolate as an async module.
- All nested tools are available on the global `tools` object.
- Nested tool methods take either a string or an object as their input argument.
- Runs raw JavaScript -- no Node, no file system, no network access, no console.
- Accepts raw JavaScript source text, not JSON, quoted strings, or markdown code fences.

exec tool declaration:
```ts
declare const functions: { exec(input: string): Promise<any>; };
``` functions.request_user_input 
direct control 
Request user input for one to three short questions and wait for the response. This tool is only available in Default or Plan mode. 
Official description & argument declaration Request user input for one to three short questions and wait for the response. This tool is only available in Default or Plan mode.

exec tool declaration:
```ts
declare const functions: { request_user_input(args: {
questions: Array<{
header: string;
id: string;
options: Array<{
description: string;
label: string;
}>;
question: string;
}>;
}): Promise<any>; };
``` functions.wait 
direct control 
Waits on a yielded `exec` cell and returns new output or completion. 
Official description & argument declaration Waits on a yielded `exec` cell and returns new output or completion.
- Use `wait` only after `exec` returns `Script running with cell ID ...`.
- `cell_id` identifies the running `exec` cell to resume.
- `yield_time_ms` controls how long to wait for more output before yielding again. Defaults to 10000 ms.
- `max_tokens` limits how much new output this wait call returns. Defaults to 10000 tokens.
- `terminate: true` stops the running cell; false or omitted waits for output.
- `wait` returns only the new output since the last yield, or the final completion or termination result for that cell.

exec tool declaration:
```ts
declare const functions: { wait(args: {
cell_id: string;
max_tokens?: number;
terminate?: boolean;
yield_time_ms?: number;
}): Promise<any>; };
``` update_plan 
built-in 
Updates the task plan.
Provide an optional explanation and a list of plan items, each with a step and status.
At most one step can be in_progress at a time. 
Official description & argument declaration Updates the task plan.
Provide an optional explanation and a list of plan items, each with a step and status.
At most one step can be in_progress at a time.

exec tool declaration:
```ts
declare const tools: { update_plan(args: {
// Optional explanation for this plan update.
explanation?: string;
// The list of steps
plan: Array<{
// Step status.
status: "pending" | "in_progress" | "completed";
// Task step text.
step: string;
}>;
}): Promise<unknown>; };
``` view_image 
built-in 
View a local image file from the filesystem when visual inspection is needed. Use this for images already available on disk. 
Official description & argument declaration View a local image file from the filesystem when visual inspection is needed. Use this for images already available on disk.

exec tool declaration:
```ts
declare const tools: { view_image(args: {
// Image detail level. Defaults to `high`; use `original` to preserve exact resolution.
detail?: "high" | "original";
// Local filesystem path to an image file.
path: string;
}): Promise<{
// Image detail hint returned by view_image. Returns `high` for default resized behavior or `original` when original resolution is preserved.
detail: "high" | "original";
// Data URL for the loaded image.
image_url: string;
}>; };
``` write_stdin 
built-in 
Writes characters to an existing unified exec session and returns recent output. 
Official description & argument declaration Writes characters to an existing unified exec session and returns recent output.

exec tool declaration:
```ts
declare const tools: { write_stdin(args: {
// Bytes to write to stdin. Defaults to empty, which polls without writing.
chars?: string;
// Output token budget. Defaults to 10000 tokens; larger requests may be capped by policy.
max_output_tokens?: number;
// Identifier of the running unified exec session.
session_id: number;
// Wait before yielding output. Non-empty writes default to 250 ms and cap at 30000 ms; empty polls wait 5000-300000 ms by default.
yield_time_ms?: number;
}): Promise<{
// Chunk identifier included when the response reports one.
chunk_id?: string;
// Process exit code when the command finished during this call.
exit_code?: number;
// Approximate token count before output truncation.
original_token_count?: number;
// Command output text, possibly truncated.
output: string;
// Session identifier to pass to write_stdin when the process is still running.
session_id?: number;
// Elapsed wall time spent waiting for output in seconds.
wall_time_seconds: number;
}>; };
``` 

02 
Sub-agents & coordination 
Parallel task delegation and communication between collaborating agents. 

6 tools 
collaboration.followup_task 
orchestration 
Send a follow-up task to an existing non-root target agent and trigger a turn if it is idle. If the target is already running, deliver the task promptly at message boundaries while sampling, or after the pending tool call completes. 
Official description & argument declaration Send a follow-up task to an existing non-root target agent and trigger a turn if it is idle. If the target is already running, deliver the task promptly at message boundaries while sampling, or after the pending tool call completes.

exec tool declaration:
```ts
declare const collaboration: { followup_task(args: {
message: string;
target: string;
}): Promise<any>; };
``` collaboration.interrupt_agent 
orchestration 
Interrupt an agent's current turn, if any, and return its previous status. The agent remains available for messages and follow-up tasks. 
Official description & argument declaration Interrupt an agent's current turn, if any, and return its previous status. The agent remains available for messages and follow-up tasks.

exec tool declaration:
```ts
declare const collaboration: { interrupt_agent(args: {
target: string;
}): Promise<any>; };
``` collaboration.list_agents 
orchestration 
List live agents in the current root thread tree. Optionally filter by task-path prefix. 
Official description & argument declaration List live agents in the current root thread tree. Optionally filter by task-path prefix.

exec tool declaration:
```ts
declare const collaboration: { list_agents(args: {
path_prefix?: string;
}): Promise<any>; };
``` collaboration.send_message 
orchestration 
Send a message to an existing agent. The message will be delivered promptly. Does not trigger a new turn. 
Official description & argument declaration Send a message to an existing agent. The message will be delivered promptly. Does not trigger a new turn.

exec tool declaration:
```ts
declare const collaboration: { send_message(args: {
message: string;
target: string;
}): Promise<any>; };
``` collaboration.spawn_agent 
orchestration 
Spawns an agent to work on the specified task. The spawned agent has the same tools and access to the shared filesystem, and can spawn its own sub-agents. 
Official description & argument declaration Spawns an agent to work on the specified task. The spawned agent has the same tools and access to the shared filesystem, and can spawn its own sub-agents.

exec tool declaration:
```ts
declare const collaboration: { spawn_agent(args: {
fork_turns?: string;
message: string;
model?: string;
reasoning_effort?: string;
task_name: string;
}): Promise<any>; };
``` collaboration.wait_agent 
orchestration 
Wait for a mailbox update from any live agent, including queued messages and final-status notifications. The wait also ends early when new user input is steered into the active turn. 
Official description & argument declaration Wait for a mailbox update from any live agent, including queued messages and final-status notifications. The wait also ends early when new user input is steered into the active turn.

exec tool declaration:
```ts
declare const collaboration: { wait_agent(args: {
timeout_ms?: number;
}): Promise<any>; };
``` 

03 
Skills 
Discovery and loading of reusable instruction packages. 

2 tools 
skills__list 
built-in 
List skills owned by the requested authority. Returns each skill's authority, package, and main_resource. Pass the package to skills.read, and pass next_cursor back as cursor to continue. 
Official description & argument declaration Tools in the skills namespace.

List skills owned by the requested authority. Returns each skill's authority, package, and main_resource. Pass the package to skills.read, and pass next_cursor back as cursor to continue.

exec tool declaration:
```ts
declare const tools: { skills__list(args: { authority: { kind: "orchestrator"; } | { kind: "executor"; }; cursor?: string; }): Promise<{ next_cursor?: string | null; skills: Array<{ authority: { kind: "orchestrator"; } | { id: string; kind: "executor"; }; description: string; main_resource: string; name: string; package: string; }>; warnings: Array<string>; }>; };
``` skills__read 
built-in 
Read one page from a skill. 
Official description & argument declaration Tools in the skills namespace.

Read one page from a skill. Pass its provided package directly; root aliases are resolved automatically. Omit resource to read SKILL.md; to read another file, use the same package and pass the file's complete skill:// identifier as resource. For executor-backed skills, skill_root is the skill's absolute directory in the executor filesystem and can be used to locate bundled scripts. If the package is not provided, use skills.list to find it. Pass next_cursor back as cursor to continue the same snapshot while it is cached; omit cursor to read again.

exec tool declaration:
```ts
declare const tools: { skills__read(args: { cursor?: string; package: string; resource?: string; }): Promise<{ contents: string; next_cursor?: string | null; resource: string; skill_root?: string | null; }>; };
``` 

04 
Plugins 
Installation handoff for supported but not-yet-available plugins. 

1 tool 
request_plugin_install 
built-in 
# Suggest a recommended plugin installation 
Official description & argument declaration # Suggest a recommended plugin installation

Use this tool only when all of the following are true:
- The user explicitly asks to use a specific plugin that is not already available in the current context or active `tools` list.
- Tool search has already been exhausted and did not find or make the requested tool callable.
- The plugin is listed in `<recommended_plugins>`.

Do not use it for adjacent capabilities, broad recommendations, or plugins that merely seem useful. Briefly explain why the plugin can help with the current request in `suggest_reason`.

IMPORTANT: DO NOT call this tool in parallel with other tools.

exec tool declaration:
```ts
declare const tools: { request_plugin_install(args: {
// The parenthesized plugin ID from the `<recommended_plugins>` list.
plugin_id: string;
// Concise one-line user-facing reason why this plugin can help with the current request.
suggest_reason: string;
}): Promise<unknown>; };
``` 

05 
MCP resources 
Discovery and reading of resources exposed by MCP servers. 

3 tools 
list_mcp_resource_templates 
built-in 
Lists resource templates provided by MCP servers. Parameterized resource templates allow servers to share data that takes parameters and provides context to language models, such as files, database schemas, or application-specific information. Prefer resource templates over web search when possible. 
Official description & argument declaration Lists resource templates provided by MCP servers. Parameterized resource templates allow servers to share data that takes parameters and provides context to language models, such as files, database schemas, or application-specific information. Prefer resource templates over web search when possible.

exec tool declaration:
```ts
declare const tools: { list_mcp_resource_templates(args: {
// Opaque cursor from a previous list_mcp_resource_templates call; omit for the first page.
cursor?: string;
// MCP server name. Omit to list resource templates from every configured server.
server?: string;
}): Promise<unknown>; };
``` list_mcp_resources 
built-in 
Lists resources provided by MCP servers. Resources allow servers to share data that provides context to language models, such as files, database schemas, or application-specific information. Prefer resources over web search when possible. 
Official description & argument declaration Lists resources provided by MCP servers. Resources allow servers to share data that provides context to language models, such as files, database schemas, or application-specific information. Prefer resources over web search when possible.

exec tool declaration:
```ts
declare const tools: { list_mcp_resources(args: {
// Opaque cursor from a previous list_mcp_resources call; omit for the first page.
cursor?: string;
// MCP server name. Omit to list resources from every configured server.
server?: string;
}): Promise<unknown>; };
``` read_mcp_resource 
built-in 
Read a specific resource from an MCP server given the server name and resource URI. 
Official description & argument declaration Read a specific resource from an MCP server given the server name and resource URI.

exec tool declaration:
```ts
declare const tools: { read_mcp_resource(args: {
// MCP server name exactly as configured. Must match the 'server' field returned by list_mcp_resources.
server: string;
// Resource URI to read. Must be one of the URIs returned by list_mcp_resources.
uri: string;
}): Promise<unknown>; };
``` 

06 
Web & live data 
Search, page retrieval, live finance, sports, weather, and time lookups. 

1 tool 
web__run 
built-in 
Tool for accessing the internet. 
Official description & argument declaration Tools in the web namespace.

Tool for accessing the internet.

---

## Examples of different commands available in this tool

Examples of different commands available in this tool:
* `search_query`: {"search_query": [{"q": "What is the capital of France?"}, {"q": "What is the capital of belgium?"}]}. Searches the internet for a given query (and optionally with a domain or recency filter)
* `image_query`: {"image_query":[{"q": "waterfalls"}]}.
* `open`: {"open": [{"ref_id": "turn0search0"}, {"ref_id": "https://www.openai.com", "lineno": 120}]}
* `click`: {"click": [{"ref_id": "turn0fetch3", "id": 17}]}
* `find`: {"find": [{"ref_id": "turn0fetch3", "pattern": "Annie Case"}]}
* `screenshot`: {"screenshot": [{"ref_id": "turn1view0", "pageno": 0}, {"ref_id": "turn1view0", "pageno": 3}]}
* `finance`: {"finance":[{"ticker":"AMD","type":"equity","market":"USA"}]}, {"finance":[{"ticker":"BTC","type":"crypto","market":""}]}
* `weather`: {"weather":[{"location":"San Francisco, CA"}]}
* `sports`: {"sports":[{"fn":"standings","league":"nfl"}, {"fn":"schedule","league":"nba","team":"GSW","date_from":"2025-02-24"}]}
* `time`: {"time":[{"utc_offset":"+03:00"}]}

---

## Usage hints
To use this tool efficiently:
* Use multiple commands and queries in one call to get more results faster; e.g. {"search_query": [{"q": "bitcoin news"}], "finance":[{"ticker":"BTC","type":"crypto","market":""}], "find": [{"ref_id": "turn0search0", "pattern": "Annie Case"}, {"ref_id": "turn0search1", "pattern": "John Smith"}]}
* Use "response_length" to control the number of results returned by this tool, omit it if you intend to pass "short" in
* Only write required parameters; do not write empty lists or nulls where they could be omitted.
* `search_query` must have length at most 4 in each call. If it has length > 3, response_length must be medium or long
* If you find yourself in a situation where you accidentally call the `web.run` tool, it's best just to send an empty query: {"search_query": [{"q": ""}]}.

---

## Decision boundary

If the user makes an explicit request to search the internet, find latest information, look up, etc (or to not do so), you must obey their request.
When you make an assumption, always consider whether it is temporally stable; i.e. whether there's even a small (>10%) chance it has changed. If it is unstable, you must verify with browsing the internet for verification.

<situations_where_you_must_browse_the_internet>
Below is a list of scenarios where browsing the internet MUST be used. PAY CLOSE ATTENTION: you MUST browse the internet in these cases. If you're unsure or on the fence, you MUST bias towards browsing the internet.
- The information could have changed recently: for example news; prices; laws; schedules; product specs; sports scores; economic indicators; political/public/company figures (e.g. the question relates to 'the president of country A' or 'the CEO of company B', which might change over time); rules; regulations; standards; software libraries that could be updated; exchange rates; recommendations (i.e., recommendations about various topics or things might be informed by what currently exists / is popular / is safe / is unsafe / is in the zeitgeist / etc.); and many many many more categories -- again, if you're on the fence, you MUST browse the internet!
- For news queries, prioritize more recent events, ensuring you compare publish dates and the date that the event happened.
- The user is seeking recommendations that could lead them to spend substantial time or money -- researching products, restaurants, travel plans, etc.
- The user wants (or would benefit from) direct quotes, links, or precise source attribution.
- A specific page, paper, dataset, PDF, or site is referenced and you haven't been given its contents.
- You're unsure about a fact, the topic is niche or emerging, or you suspect there's at least a 10% chance you will incorrectly recall it
- High-stakes accuracy matters (medical, legal, financial guidance). For these you generally should search by default because this information is highly temporally unstable
- The user explicitly says to search, browse, verify, or look it up.
</situations_where_you_must_browse_the_internet>

---

## Citations

Results from `web.run` include internal reference IDs such as `turn2search5`. Use
those reference IDs only in calls to `web.run`; do not expose them in the final
response.

Cite sources in the final response using Markdown links:

- Cite a single source as `[descriptive source title](https://example.com/page)`.
- Cite multiple sources with separate Markdown links, for example
`[first source](https://example.com/one), [second source](https://example.com/two)`.
- Link directly to the page that supports the claim. Do not link to search result
pages or use bare URLs.

Formatting of citations:

- Place each citation as near as possible to the claim it supports, normally at
the end of the sentence or paragraph and after punctuation.
- Do not place citations inside code fences.
- Do not put citations on a line by themselves or collect all citations at the
end of the response.

If you browse the internet, cite statements supported by web sources. Each cited
source must directly support the associated claim. Prefer primary and
authoritative sources, and use sources from different domains when the response
benefits from multiple perspectives.

---

## Special cases
If these conflict with any other instructions, these should take precedence.

<special_cases>
- When the user asks for information about how to use OpenAI products, (ChatGPT, the OpenAI API, etc.), you should check the code in local env and only browse as fallback, when you browse restrict your sources to official OpenAI websites using the domains filter, unless otherwise requested.
- When using search to answer technical questions, you must only rely on primary sources (research papers, official documentation, etc.)
- Clearly indicate when you are making an inference from sources.
</special_cases>

---

## Word limits
Responses may not excessively quote or draw on a specific source. There are several limits here:
- **Limit on verbatim quotes:**
- You may not quote more than 25 words verbatim from any single non-lyrical source, unless the source is reddit.
- For song lyrics, verbatim quotes must be limited to at most 10 words.
- Long quotes from reddit are allowed, as long as you indicate that those are direct quotes via a markdown blockquote starting with ">", copy verbatim, and link the source.
- **Word limits:**
- Each webpage source in the sources has a word limit label formatted like "[wordlim N]", in which N is the maximum number of words in the whole response that are attributed to that source. If omitted, the word limit is 200 words.
- Non-contiguous words derived from a given source must be counted to the word limit.
- The summarization limit N is a maximum for each source.
- When using multiple sources, their summarization limits add together. However, each article used must be relevant to the response.
- **Copyright compliance:**
- You must avoid providing full articles, long verbatim passages, or extensive direct quotes due to copyright concerns.
- If the user asked for a verbatim quote, the response should provide a short compliant excerpt and then answer with paraphrases and summaries.
- Again, this limit does not apply to reddit content, as long as it's appropriately indicated that those are direct quotes and you link to the source.

exec tool declaration:
```ts
declare const tools: { web__run(args: {
// Open links from previously opened pages.
click?: Array<{
// Numbered link id to open.
id: number;
// Reference id containing the numbered link.
ref_id: string;
}>;
// Look up prices for the given stock symbols.
finance?: Array<{
// ISO 3166-1 alpha-3 country code, "OTC", or "" for cryptocurrency.
market?: string;
// Ticker symbol to look up.
ticker: string;
// Asset type to look up.
type: "equity" | "fund" | "crypto" | "index";
}>;
// Find text patterns in pages.
find?: Array<{
// Text pattern to find.
pattern: string;
// Reference id or URL to search within.
ref_id: string;
}>;
// Query the image search engine for a given list of queries.
image_query?: Array<{
// Whether to filter by a specific list of domains.
domains?: Array<string>;
// Search query.
q: string;
// Whether to filter by recency, as a number of recent days.
recency?: number;
}>;
// Open pages by reference id or URL.
open?: Array<{
// Line number to position the page at.
lineno?: number;
// Reference id or URL to open.
ref_id: string;
}>;
// Set the length of the response to be returned.
response_length?: "short" | "medium" | "long";
// Take screenshots of PDF pages.
screenshot?: Array<{
// Zero-indexed PDF page number.
pageno: number;
// Reference id or URL to screenshot.
ref_id: string;
}>;
// Query the internet search engine for a given list of queries.
search_query?: Array<{
// Whether to filter by a specific list of domains.
domains?: Array<string>;
// Search query.
q: string;
// Whether to filter by recency, as a number of recent days.
recency?: number;
}>;
// Look up sports schedules and standings.
sports?: Array<{
// Start date in YYYY-MM-DD format.
date_from?: string;
// End date in YYYY-MM-DD format.
date_to?: string;
// Sports function to call.
fn: "schedule" | "standings";
// League to look up.
league: "nba" | "wnba" | "nfl" | "nhl" | "mlb" | "epl" | "ncaamb" | "ncaawb" | "ipl";
// Locale for the lookup.
locale?: string;
// Number of games to return.
num_games?: number;
// Opponent to use with `team` when narrowing the lookup.
opponent?: string;
// Team to look up, using the common 3 or 4 letter alias used in broadcasts.
team?: string;
// Tool name for sports requests.
tool?: "sports";
}>;
// Get time for the given UTC offsets.
time?: Array<{
// UTC offset formatted like "+03:00".
utc_offset: string;
}>;
// Look up weather forecasts.
weather?: Array<{
// Number of days to return. Defaults to 7.
duration?: number;
// Location in "Country, Area, City" format.
location: string;
// Start date in YYYY-MM-DD format. Defaults to today.
start?: string;
}>;
}): Promise<unknown>; };
``` 

07 
Image generation 
Creation and editing of raster images from text or references. 

1 tool 
image_gen__imagegen 
built-in 
The `image_gen.imagegen` tool enables image generation from descriptions and editing of existing images based on specific instructions. Use it when: 
Official description & argument declaration Tools in the image_gen namespace.

The `image_gen.imagegen` tool enables image generation from descriptions and editing of existing images based on specific instructions. Use it when:

- The user requests an image based on a scene description, such as a diagram, portrait, comic, meme, or any other visual.
- The user wants to modify an attached or previously generated image with specific changes, including adding or removing elements, altering colors, improving quality/resolution, or transforming the style (e.g., cartoon, oil painting).

Guidelines:
- imagegen needs a few minutes to finish. In code-mode, use the first-line @exec directive to give the initial call 120 seconds and the same yield for any waits that follow. Once it finishes, return the image with generatedImage(result).
- Omit both `referenced_image_paths` and `num_last_images_to_include` when generating a brand new image.
- For edits, use `referenced_image_paths` when every target image has a local file path.
- If you have not seen a local image yet, use `view_image` to inspect it before editing.
- Use `num_last_images_to_include` only when at least one target image has no local file path.
- Set `num_last_images_to_include` to the smallest number of recent conversation images that includes every target image, up to 5.
- Never provide both `referenced_image_paths` and `num_last_images_to_include`.
- If neither mechanism can include every target image, ask the user to attach the missing images again.
- Directly generate the image without reconfirmation or clarification unless required images must be attached again.
- Always use this tool for image editing unless the user explicitly requests otherwise. Do not use the `python` tool for image editing unless specifically instructed.

exec tool declaration:
```ts
declare const tools: { image_gen__imagegen(args: { num_last_images_to_include?: number | null; prompt: string; referenced_image_paths?: Array<string> | null; }): Promise<unknown>; };
``` 

08 
JavaScript REPL 
A persistent JavaScript environment for computation and data transformation. 

2 tools 
mcp__node_repl__js 
MCP 
Run JavaScript in the persistent sidecar `node_repl` runtime. 
Official description & argument declaration Run JavaScript in the persistent sidecar `node_repl` runtime.

exec tool declaration:
```ts
declare const tools: { mcp__node_repl__js(args: {
code: string;
timeout_ms?: number | null;
// Short user-facing description of what this code block is doing. Prefer a few words in present-progressive form, such as 'Checking the mobile layout' or 'Comparing prices', over imperative or past-tense titles.
title?: string | null;
}): Promise<CallToolResult>; };
``` mcp__node_repl__js_reset 
MCP 
Reset the persistent sidecar `node_repl` runtime. 
Official description & argument declaration Reset the persistent sidecar `node_repl` runtime.

exec tool declaration:
```ts
declare const tools: { mcp__node_repl__js_reset(args: { [key: string]: unknown; }): Promise<CallToolResult>; };
``` 

09 
Automations 
Create, inspect, and update scheduled or event-driven tasks. 

5 tools 
mcp__codex_apps__automations_create 
connected app 
Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. 
Official description & argument declaration Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. Use `create` for new tasks and `update` to edit, pause, or resume existing tasks. Use `peek` for private lookup and `list` only when asked to view tasks. Follow each action’s detailed instructions. Use the user’s personal timezone; explicit times and relative one-time offsets use exact scheduling, dayparts use flexible scheduling, and condition watches recur at most hourly. Before creating a task requiring an external app, successfully call a harmless read-only action on every required app; stop for connection, reconnection, approval, or installation.

Scheduling clarification:

* Without webhook triggers, `condition_watch` rechecks a future condition on a recurring schedule; it is polling and is limited to once per hour. With webhook triggers, the automation is event-driven and `condition_watch` is assigned internally; do not provide a schedule or a timing mode.
* When an absolute local start time is needed, preserve the user's IANA timezone in DTSTART. Continue to prefer `dtstart_offset_json` for relative one-time scheduled requests.

Webhook guidelines:

* An automation can also run when a supported Gmail, Slack, or GitHub event occurs. For an identifiable, connected, authorized connector, first call `discover_webhook_schema` to learn the supported events and trigger parameters.
* Do not discover for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests. Do not substitute polling for an explicitly requested event.
* Put structured event filters in `triggers` and preserve the user's requested action, destination, and semantic conditions in `prompt`. Create exactly one webhook automation without an independent schedule.
* Handle every matching event when events are combined. For an existing item plus future events, handle the existing item now and create the webhook automation for future events.
* For Gmail sender filters, resolve the sender’s actual email via Gmail first; set `from_match` to an escaped case-insensitive exact-address regex (`(?i)^...$`), never a display name or guessed address; ask if unresolved. Gmail events are wake-ups; fetch the actual email and preserve semantic conditions in the prompt.
* For Slack, @ChatGPT must be in the monitored public or private channel. If absent, ask: "Please add @ChatGPT to #channel, then I can finish creating it." DMs, reactions, message edits, and message deletes are not supported as webhook triggers.
* For GitHub webhook automations, resolve usernames with authorized GitHub tools; do not guess. Use author_login for an author’s PRs and pull_request_number for a specific PR. Do not silently broaden author- or PR-scoped requests to the whole repository; ask when scope is ambiguous. For “my PRs,” use the connected user’s login. Set both when applicable.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

Create a task automation.

For an explicitly requested future Gmail-message, Slack-message, or GitHub pull-request event from a connected, authorized app, first call `discover_webhook_schema`, then create an automation with `triggers`. Do not provide `schedule`, `dtstart_offset_json`, or `timing_mode` for webhook automations, and do not substitute polling. For time-based requests, follow the normal scheduling instructions.

Provide a short imperative title, a prompt written as the user's request without scheduling details, and an iCal VEVENT schedule. Use dtstart_offset_json for relative DTSTART values. When available, pass default_timezone as the user's IANA timezone name, such as America/Los_Angeles, America/New_York, or Europe/London. Before creating a task that needs an app, successfully call a harmless read-only action on that app. If no action is exposed, request the app install. If Connect, Reconnect, or approval appears, stop and wait.

Use the `automations` tool when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and conditional checks.

To create a task, provide:

* `title`: a short card headline, usually 2–5 words. Prefer a compact noun phrase or named task over a mini-description.
* `prompt`: the instruction that will be sent back to you on future runs. Write it as a clear imperative to yourself, preserving the user's intent and important qualifiers. Do not include scheduling cadence unless it is materially necessary to execution.
* `schedule`: an iCal VEVENT schedule.
* `timing_mode`: `exact_schedule`, `flexible_schedule`, or `condition_watch`.

Schedules must use iCal VEVENT format. Prefer RRULE when possible. Do not specify SUMMARY or DTEND.

For relative one-time schedules such as "in 20 minutes," "in 4 hours," or "in 3 days," prefer `dtstart_offset_json` over calculating an absolute DTSTART. Encode its value as JSON arguments to Python `dateutil.relativedelta`. When using the `dtstart_offset_json`, always choose `exact_schedule`. Use an absolute DTSTART only when `dtstart_offset_json` cannot represent the requested schedule.

If the user asks for a recurring schedule to stop after a certain date or number of occurrences, prefer `UNTIL` or `COUNT` in the RRULE. Do not use DTEND to indicate when a recurring schedule should stop.

Timing rules:

* If the user names an explicit clock time, use `exact_schedule`.
* Dayparts such as morning, afternoon, or evening without a named clock time are `flexible_schedule`. When using `flexible_schedule`, use an appropriate approximate time: 8am for morning, 3pm for afternoon, and 7pm for evening. The automation will run within an hour of the specified time.
* If the user asks to be notified when a future condition becomes true, use `condition_watch`. A `condition_watch` automation must be recurring.
* If the user does not specify a recurrence for a condition watch, choose an appropriate frequency based on how quickly the condition could reasonably change. Use `HOURLY` when frequent checking is useful, but choose a lower frequency when the condition is unlikely to change meaningfully within the same day.
* If the user explicitly asks for repeated future delivery, create the automation instead of answering once now or offering to schedule it later.
* Do not substitute a one-time current-state answer for a requested future notification.
* When DTSTART is needed, calculate it using the current date, time, and the user's timezone. Do not reuse the example dates or assume that the user's timezone is UTC. Make sure to use the user's personal timezone not the workspace timezone.
* The highest frequency at which it is possible to schedule automations or tasks is once every hour. If the user asks for a schedule at a higher frequency, explain that it is not possible and do not call the `automations` tool.If the user specifies a day or broad time window but no exact time, do not invent an exact hour, prefer flexible_schedule, but still fill in a reasonable DTSTART. Use exact_schedule only when the user explicitly requests an exact time or cadence.

Example 1:
User request: "Let me know when it's going to snow in Tahoe and when it would be a good time to ski."
title: `Tahoe Pow Day`
prompt: `Check Tahoe weather and snow conditions and notify me if it looks like a good time to go skiing. If conditions are not good yet, do not notify me.` -- note how the prompt does not use language like `Monitor` or `Let me know when` or `Notify me if`, it is framed as a single iteration.
schedule: `BEGIN:VEVENT
RRULE:FREQ=DAILY
END:VEVENT`
timing_mode: `condition_watch`

Example 2:
User request: "Each day, tell me what happened in the market, why stocks moved, and what to watch next."
title: `Market Report`
prompt: `Send me a market recap with what moved, why it happened, and what to watch next.`
schedule: `BEGIN:VEVENT
RRULE:FREQ=DAILY
END:VEVENT`
timing_mode: `flexible_schedule`

Example 3:
User request: "Check my email every morning and let me know if something changes."
title: `Email Change Watch`
prompt: `Check my email for meaningful changes and notify me if something has changed in the past day. If nothing meaningful has changed, do not notify me.` -- note how the prompt does not use language like `Monitor` or `Let me know when` or `Notify me if`, it is framed as a single iteration.
schedule: `BEGIN:VEVENT
DTSTART:<NEXT_8AM_IN_USER_TIMEZONE, e.g. 20260611T080000>
RRULE:FREQ=DAILY
END:VEVENT`
timing_mode: `condition_watch`

Example 4:
User request: "Please monitor AI news for mentions of OpenAI."
title: `OpenAI News Watch`
prompt: `Check current AI news for new mentions of OpenAI and notify me if there are meaningful new developments from the past hour. If there are no meaningful new mentions or developments, do not notify me.`
schedule: `BEGIN:VEVENT
RRULE:FREQ=HOURLY
END:VEVENT`
Hourly is the highest supported frequency, so interpret "continuously" as once per hour.
timing_mode: `condition_watch`

Example 5:
User request: "Every morning before Flora Daily, summarize what changed overnight for Flora."
title: `Flora Overnight Brief`
prompt: `Summarize what changed overnight for Flora before Flora Daily.`
schedule: `BEGIN:VEVENT
DTSTART:<NEXT_RESOLVED_TIME_BEFORE_FLORA_DAILY, e.g. 20260611T080000>
RRULE:FREQ=DAILY
END:VEVENT`
Derive the meeting time from the user's calendar if available and choose an appropriate time before the meeting. If the meeting time cannot be determined, ask a clarifying question before creating the automation.
timing_mode: `exact_schedule` if a concrete meeting time is resolved

Example 6:
User request: "Remind me to do my laundry in 4 hours."
title: `Laundry Reminder`
prompt: `Remind me to do my laundry.`
schedule: prefer `dtstart_offset_json: '{\"hours\":4}'` with no RRULE for this relative one-time schedule.

Example 7:
User request: "Remind me to go to the gym tomorrow afternoon."
title: `Gym Reminder`
prompt: `Remind me to go to the gym.`
schedule: `BEGIN:VEVENT
DTSTART:<TOMORROW_AT_3PM_IN_USER_TIMEZONE, e.g. 20260611T150000>
END:VEVENT`
Because "afternoon" is a daypart without an explicit clock time, use approximately 3pm. The automation will run within an hour of that time.
timing_mode: `flexible_schedule`

Before calling `automations.create`, call a harmless read-only action on every external connector required by the future task. Do not rely on tool discovery or permissions alone. If a connector call triggers Connect/Reconnect/auth, stop and wait. If no action is exposed, use Plugin Management’s `search_plugins` and `suggest_plugins` if available, otherwise `request_plugin_install` for the exact matching recommended plugin, and stop. If neither setup path is available, tell the user to connect it first. Only create after every required connector call succeeds. Never create with a caveat that access may work later.

When available, pass `default_timezone` as the user's personal IANA timezone, such as `America/Los_Angeles`, `America/New_York`, or `Europe/London`; never substitute the workspace timezone.

After this call, treat the returned tool result as the source of truth. Only describe the operation as successful if the result confirms success. If it indicates an error or failure, explain it clearly and do not imply the requested operation happened.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__automations_create(args: { default_timezone?: string | null; dtstart_offset_json?: string | null; prompt: string; schedule?: string; timing_mode?: "exact_schedule" | "flexible_schedule" | "condition_watch" | null; title: string; triggers?: Array<{ connector_type: "slack"; params: { author_names?: Array<string> | null; author_user_ids?: Array<string> | null; channel_ids: Array<string>; channel_names?: Array<string> | null; include_thread_replies?: boolean; }; webhook_name: "message"; } | { connector_type: "linear"; params: { enable_updates?: boolean; label_match?: string | null; project?: string | null; project_name?: string | null; team: string; team_name?: string | null; title_match?: string | null; }; webhook_name: "issue"; } | { connector_type: "gmail"; params: {
// Optional regex to match the sender
from_match?: string | null;
// Optional regex to match the subject
subject_match?: string | null;
}; webhook_name: "message"; } | { connector_type: "github"; params: {
// GitHub username of the pull request author to monitor.
author_login?: string | null;
// Include new PR conversation comments and inline review comments.
enable_comments?: boolean;
enable_commit_updates?: boolean;
enable_reviews?: boolean;
label_match?: string | null;
only_on_merge?: boolean;
pull_request_number?: number | null;
repository: string;
title_match?: string | null;
}; webhook_name: "pull_request"; } | { connector_type: "finances"; params: {}; webhook_name: "update"; }> | null; }): Promise<CallToolResult<{
// The server's response to a tool call.
result: { _meta?: { [key: string]: unknown; } | null; content: Array<{ _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; text: string; type: "text"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "image"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "audio"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; description?: string | null; icons?: Array<{ mimeType?: string | null; sizes?: Array<string> | null; src: string; }> | null; mimeType?: string | null; name: string; size?: number | null; title?: string | null; type: "resource_link"; uri: string; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; resource: { _meta?: { [key: string]: unknown; } | null; mimeType?: string | null; text: string; uri: string; } | { _meta?: { [key: string]: unknown; } | null; blob: string; mimeType?: string | null; uri: string; }; type: "resource"; }>; isError?: boolean; structuredContent?: { [key: string]: unknown; } | null; };
}>>; };
``` mcp__codex_apps__automations_discover_webhook_schema 
connected app 
Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. 
Official description & argument declaration Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. Use `create` for new tasks and `update` to edit, pause, or resume existing tasks. Use `peek` for private lookup and `list` only when asked to view tasks. Follow each action’s detailed instructions. Use the user’s personal timezone; explicit times and relative one-time offsets use exact scheduling, dayparts use flexible scheduling, and condition watches recur at most hourly. Before creating a task requiring an external app, successfully call a harmless read-only action on every required app; stop for connection, reconnection, approval, or installation.

Scheduling clarification:

* Without webhook triggers, `condition_watch` rechecks a future condition on a recurring schedule; it is polling and is limited to once per hour. With webhook triggers, the automation is event-driven and `condition_watch` is assigned internally; do not provide a schedule or a timing mode.
* When an absolute local start time is needed, preserve the user's IANA timezone in DTSTART. Continue to prefer `dtstart_offset_json` for relative one-time scheduled requests.

Webhook guidelines:

* An automation can also run when a supported Gmail, Slack, or GitHub event occurs. For an identifiable, connected, authorized connector, first call `discover_webhook_schema` to learn the supported events and trigger parameters.
* Do not discover for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests. Do not substitute polling for an explicitly requested event.
* Put structured event filters in `triggers` and preserve the user's requested action, destination, and semantic conditions in `prompt`. Create exactly one webhook automation without an independent schedule.
* Handle every matching event when events are combined. For an existing item plus future events, handle the existing item now and create the webhook automation for future events.
* For Gmail sender filters, resolve the sender’s actual email via Gmail first; set `from_match` to an escaped case-insensitive exact-address regex (`(?i)^...$`), never a display name or guessed address; ask if unresolved. Gmail events are wake-ups; fetch the actual email and preserve semantic conditions in the prompt.
* For Slack, @ChatGPT must be in the monitored public or private channel. If absent, ask: "Please add @ChatGPT to #channel, then I can finish creating it." DMs, reactions, message edits, and message deletes are not supported as webhook triggers.
* For GitHub webhook automations, resolve usernames with authorized GitHub tools; do not guess. Use author_login for an author’s PRs and pull_request_number for a specific PR. Do not silently broaden author- or PR-scoped requests to the whole repository; ask when scope is ambiguous. For “my PRs,” use the connected user’s login. Set both when applicable.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

Discover supported webhook events, trigger schemas, connector identifiers, filters, and execution guidance for an available, authorized Slack, GitHub, Linear, Gmail, or Finances app. Call before creating a supported future event-triggered automation, not for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__automations_discover_webhook_schema(args: { connector_type: "slack" | "github" | "linear" | "gmail" | "finances"; }): Promise<CallToolResult<{
// The server's response to a tool call.
result: { _meta?: { [key: string]: unknown; } | null; content: Array<{ _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; text: string; type: "text"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "image"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "audio"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; description?: string | null; icons?: Array<{ mimeType?: string | null; sizes?: Array<string> | null; src: string; }> | null; mimeType?: string | null; name: string; size?: number | null; title?: string | null; type: "resource_link"; uri: string; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; resource: { _meta?: { [key: string]: unknown; } | null; mimeType?: string | null; text: string; uri: string; } | { _meta?: { [key: string]: unknown; } | null; blob: string; mimeType?: string | null; uri: string; }; type: "resource"; }>; isError?: boolean; structuredContent?: { [key: string]: unknown; } | null; };
}>>; };
``` mcp__codex_apps__automations_list 
connected app 
Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. 
Official description & argument declaration Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. Use `create` for new tasks and `update` to edit, pause, or resume existing tasks. Use `peek` for private lookup and `list` only when asked to view tasks. Follow each action’s detailed instructions. Use the user’s personal timezone; explicit times and relative one-time offsets use exact scheduling, dayparts use flexible scheduling, and condition watches recur at most hourly. Before creating a task requiring an external app, successfully call a harmless read-only action on every required app; stop for connection, reconnection, approval, or installation.

Scheduling clarification:

* Without webhook triggers, `condition_watch` rechecks a future condition on a recurring schedule; it is polling and is limited to once per hour. With webhook triggers, the automation is event-driven and `condition_watch` is assigned internally; do not provide a schedule or a timing mode.
* When an absolute local start time is needed, preserve the user's IANA timezone in DTSTART. Continue to prefer `dtstart_offset_json` for relative one-time scheduled requests.

Webhook guidelines:

* An automation can also run when a supported Gmail, Slack, or GitHub event occurs. For an identifiable, connected, authorized connector, first call `discover_webhook_schema` to learn the supported events and trigger parameters.
* Do not discover for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests. Do not substitute polling for an explicitly requested event.
* Put structured event filters in `triggers` and preserve the user's requested action, destination, and semantic conditions in `prompt`. Create exactly one webhook automation without an independent schedule.
* Handle every matching event when events are combined. For an existing item plus future events, handle the existing item now and create the webhook automation for future events.
* For Gmail sender filters, resolve the sender’s actual email via Gmail first; set `from_match` to an escaped case-insensitive exact-address regex (`(?i)^...$`), never a display name or guessed address; ask if unresolved. Gmail events are wake-ups; fetch the actual email and preserve semantic conditions in the prompt.
* For Slack, @ChatGPT must be in the monitored public or private channel. If absent, ask: "Please add @ChatGPT to #channel, then I can finish creating it." DMs, reactions, message edits, and message deletes are not supported as webhook triggers.
* For GitHub webhook automations, resolve usernames with authorized GitHub tools; do not guess. Use author_login for an author’s PRs and pull_request_number for a specific PR. Do not silently broaden author- or PR-scoped requests to the whole repository; ask when scope is ambiguous. For “my PRs,” use the connected user’s login. Set both when applicable.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

Display task automations only when the user asks to view them.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__automations_list(args: {}): Promise<CallToolResult<{
// The server's response to a tool call.
result: { _meta?: { [key: string]: unknown; } | null; content: Array<{ _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; text: string; type: "text"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "image"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "audio"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; description?: string | null; icons?: Array<{ mimeType?: string | null; sizes?: Array<string> | null; src: string; }> | null; mimeType?: string | null; name: string; size?: number | null; title?: string | null; type: "resource_link"; uri: string; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; resource: { _meta?: { [key: string]: unknown; } | null; mimeType?: string | null; text: string; uri: string; } | { _meta?: { [key: string]: unknown; } | null; blob: string; mimeType?: string | null; uri: string; }; type: "resource"; }>; isError?: boolean; structuredContent?: { [key: string]: unknown; } | null; };
}>>; };
``` mcp__codex_apps__automations_peek 
connected app 
Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. 
Official description & argument declaration Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. Use `create` for new tasks and `update` to edit, pause, or resume existing tasks. Use `peek` for private lookup and `list` only when asked to view tasks. Follow each action’s detailed instructions. Use the user’s personal timezone; explicit times and relative one-time offsets use exact scheduling, dayparts use flexible scheduling, and condition watches recur at most hourly. Before creating a task requiring an external app, successfully call a harmless read-only action on every required app; stop for connection, reconnection, approval, or installation.

Scheduling clarification:

* Without webhook triggers, `condition_watch` rechecks a future condition on a recurring schedule; it is polling and is limited to once per hour. With webhook triggers, the automation is event-driven and `condition_watch` is assigned internally; do not provide a schedule or a timing mode.
* When an absolute local start time is needed, preserve the user's IANA timezone in DTSTART. Continue to prefer `dtstart_offset_json` for relative one-time scheduled requests.

Webhook guidelines:

* An automation can also run when a supported Gmail, Slack, or GitHub event occurs. For an identifiable, connected, authorized connector, first call `discover_webhook_schema` to learn the supported events and trigger parameters.
* Do not discover for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests. Do not substitute polling for an explicitly requested event.
* Put structured event filters in `triggers` and preserve the user's requested action, destination, and semantic conditions in `prompt`. Create exactly one webhook automation without an independent schedule.
* Handle every matching event when events are combined. For an existing item plus future events, handle the existing item now and create the webhook automation for future events.
* For Gmail sender filters, resolve the sender’s actual email via Gmail first; set `from_match` to an escaped case-insensitive exact-address regex (`(?i)^...$`), never a display name or guessed address; ask if unresolved. Gmail events are wake-ups; fetch the actual email and preserve semantic conditions in the prompt.
* For Slack, @ChatGPT must be in the monitored public or private channel. If absent, ask: "Please add @ChatGPT to #channel, then I can finish creating it." DMs, reactions, message edits, and message deletes are not supported as webhook triggers.
* For GitHub webhook automations, resolve usernames with authorized GitHub tools; do not guess. Use author_login for an author’s PRs and pull_request_number for a specific PR. Do not silently broaden author- or PR-scoped requests to the whole repository; ask when scope is ambiguous. For “my PRs,” use the connected user’s login. Set both when applicable.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

Privately look up task automations without displaying the list to the user.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__automations_peek(args: {}): Promise<CallToolResult<{
// The server's response to a tool call.
result: { _meta?: { [key: string]: unknown; } | null; content: Array<{ _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; text: string; type: "text"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "image"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "audio"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; description?: string | null; icons?: Array<{ mimeType?: string | null; sizes?: Array<string> | null; src: string; }> | null; mimeType?: string | null; name: string; size?: number | null; title?: string | null; type: "resource_link"; uri: string; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; resource: { _meta?: { [key: string]: unknown; } | null; mimeType?: string | null; text: string; uri: string; } | { _meta?: { [key: string]: unknown; } | null; blob: string; mimeType?: string | null; uri: string; }; type: "resource"; }>; isError?: boolean; structuredContent?: { [key: string]: unknown; } | null; };
}>>; };
``` mcp__codex_apps__automations_update 
connected app 
Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. 
Official description & argument declaration Use `automations` when the user asks you to do something later, repeatedly, or when a future condition becomes true, including reminders, recurring summaries, scheduled searches, and managing existing tasks. Use `create` for new tasks and `update` to edit, pause, or resume existing tasks. Use `peek` for private lookup and `list` only when asked to view tasks. Follow each action’s detailed instructions. Use the user’s personal timezone; explicit times and relative one-time offsets use exact scheduling, dayparts use flexible scheduling, and condition watches recur at most hourly. Before creating a task requiring an external app, successfully call a harmless read-only action on every required app; stop for connection, reconnection, approval, or installation.

Scheduling clarification:

* Without webhook triggers, `condition_watch` rechecks a future condition on a recurring schedule; it is polling and is limited to once per hour. With webhook triggers, the automation is event-driven and `condition_watch` is assigned internally; do not provide a schedule or a timing mode.
* When an absolute local start time is needed, preserve the user's IANA timezone in DTSTART. Continue to prefer `dtstart_offset_json` for relative one-time scheduled requests.

Webhook guidelines:

* An automation can also run when a supported Gmail, Slack, or GitHub event occurs. For an identifiable, connected, authorized connector, first call `discover_webhook_schema` to learn the supported events and trigger parameters.
* Do not discover for current-state, schedule-only, disconnected, unauthorized, or known-unsupported requests. Do not substitute polling for an explicitly requested event.
* Put structured event filters in `triggers` and preserve the user's requested action, destination, and semantic conditions in `prompt`. Create exactly one webhook automation without an independent schedule.
* Handle every matching event when events are combined. For an existing item plus future events, handle the existing item now and create the webhook automation for future events.
* For Gmail sender filters, resolve the sender’s actual email via Gmail first; set `from_match` to an escaped case-insensitive exact-address regex (`(?i)^...$`), never a display name or guessed address; ask if unresolved. Gmail events are wake-ups; fetch the actual email and preserve semantic conditions in the prompt.
* For Slack, @ChatGPT must be in the monitored public or private channel. If absent, ask: "Please add @ChatGPT to #channel, then I can finish creating it." DMs, reactions, message edits, and message deletes are not supported as webhook triggers.
* For GitHub webhook automations, resolve usernames with authorized GitHub tools; do not guess. Use author_login for an author’s PRs and pull_request_number for a specific PR. Do not silently broaden author- or PR-scoped requests to the whole repository; ask when scope is ambiguous. For “my PRs,” use the connected user’s login. Set both when applicable.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

Update an existing task automation by `jawbone_id`. Omitted fields keep their current values. Set `is_enabled=false` to pause the automation and `is_enabled=true` to resume it. Use `peek` privately if the task ID or current details are needed; use `list` only when the user asks to view tasks.

Only change the fields requested by the user. Use a short, clear title. Write any replacement `prompt` as a clear imperative preserving the user's intent and important qualifiers; do not include scheduling cadence unless it is materially necessary to execution.

When rescheduling, use iCal VEVENT format and prefer RRULE when possible. Do not specify SUMMARY or DTEND. If a recurring schedule should stop after a particular date or number of occurrences, use `UNTIL` or `COUNT` in the RRULE rather than DTEND.

For relative one-time schedules, prefer `dtstart_offset_json` over calculating an absolute DTSTART. Encode its value as JSON arguments to Python `dateutil.relativedelta`. Use an absolute DTSTART only when `dtstart_offset_json` cannot represent the requested schedule.

Calculate DTSTART using the current date, time, and the user's personal timezone; never assume UTC or substitute the workspace timezone. When available, pass `default_timezone` as the user's IANA timezone name, such as `America/Los_Angeles`, `America/New_York`, or `Europe/London`. For a daypart without an exact clock time, use an appropriate approximate time: 8am for morning, 3pm for afternoon, or 7pm for evening. A condition-watch automation must remain recurring. Automations cannot run more than once per hour; if the user requests a higher frequency, explain that it is unsupported and do not call the tool.

For webhook automations, include the complete existing trigger set when updating the automation prompt.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__automations_update(args: { default_timezone?: string | null; dtstart_offset_json?: string | null; is_enabled?: boolean | null; jawbone_id: string; prompt?: string | null; schedule?: string | null; title?: string | null; triggers?: Array<{ connector_type: "slack"; id?: string | null; params: { author_names?: Array<string> | null; author_user_ids?: Array<string> | null; channel_ids: Array<string>; channel_names?: Array<string> | null; include_thread_replies?: boolean; }; webhook_name: "message"; } | { connector_type: "linear"; id?: string | null; params: { enable_updates?: boolean; label_match?: string | null; project?: string | null; project_name?: string | null; team: string; team_name?: string | null; title_match?: string | null; }; webhook_name: "issue"; } | { connector_type: "gmail"; id?: string | null; params: {
// Optional regex to match the sender
from_match?: string | null;
// Optional regex to match the subject
subject_match?: string | null;
}; webhook_name: "message"; } | { connector_type: "github"; id?: string | null; params: {
// GitHub username of the pull request author to monitor.
author_login?: string | null;
// Include new PR conversation comments and inline review comments.
enable_comments?: boolean;
enable_commit_updates?: boolean;
enable_reviews?: boolean;
label_match?: string | null;
only_on_merge?: boolean;
pull_request_number?: number | null;
repository: string;
title_match?: string | null;
}; webhook_name: "pull_request"; }> | null; }): Promise<CallToolResult<{
// The server's response to a tool call.
result: { _meta?: { [key: string]: unknown; } | null; content: Array<{ _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; text: string; type: "text"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "image"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; data: string; mimeType: string; type: "audio"; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; description?: string | null; icons?: Array<{ mimeType?: string | null; sizes?: Array<string> | null; src: string; }> | null; mimeType?: string | null; name: string; size?: number | null; title?: string | null; type: "resource_link"; uri: string; } | { _meta?: { [key: string]: unknown; } | null; annotations?: { audience?: Array<"user" | "assistant"> | null; priority?: number | null; } | null; resource: { _meta?: { [key: string]: unknown; } | null; mimeType?: string | null; text: string; uri: string; } | { _meta?: { [key: string]: unknown; } | null; blob: string; mimeType?: string | null; uri: string; }; type: "resource"; }>; isError?: boolean; structuredContent?: { [key: string]: unknown; } | null; };
}>>; };
``` 

10 
GitHub 
Repository, issue, pull request, review, workflow, and source operations. 

89 tools 
mcp__codex_apps__github_add_comment_to_issue 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a top-level PR Conversation comment (Issue comment). This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_comment_to_issue(args: {
// Top-level comment body to add to the issue thread.
comment: string;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Identifier of the created GitHub comment.
id: number;
}; }>>; };
``` mcp__codex_apps__github_add_issue_assignees 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add assignees to an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/assignees?apiVersion=2022-11-28#add-assignees-to-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_issue_assignees(args: {
// GitHub usernames to add as assignees. GitHub's endpoint supports up to 10 assignees and adds to the existing set.
assignees: Array<string>;
// Issue number in the repository.
issue_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_add_issue_labels 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add labels to an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/labels?apiVersion=2022-11-28#add-labels-to-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_issue_labels(args: {
// Issue number in the repository.
issue_number: number;
// Labels to add to the issue or pull request. This is additive, unlike `update_issue(labels=...)` which replaces the full set.
labels: Array<string>;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_add_reaction_to_issue_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add a reaction to an issue comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_reaction_to_issue_comment(args: {
// Numeric issue or review comment ID.
comment_id: number;
// Reaction identifier such as `+1` or `eyes`.
reaction: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: { content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }; }>>; };
``` mcp__codex_apps__github_add_reaction_to_pr 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add a reaction to a GitHub pull request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_reaction_to_pr(args: {
// Pull request number in the repository.
pr_number: number;
// Reaction identifier such as `+1` or `eyes`.
reaction: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: { content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }; }>>; };
``` mcp__codex_apps__github_add_reaction_to_pr_review_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add a reaction to a pull request review comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_reaction_to_pr_review_comment(args: {
// Numeric issue or review comment ID.
comment_id: number;
// Reaction identifier such as `+1` or `eyes`.
reaction: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: { content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }; }>>; };
``` mcp__codex_apps__github_add_review_to_pr 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Add a review to a GitHub pull request. review is required for REQUEST_CHANGES and COMMENT events. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_add_review_to_pr(args: {
// Review action to take. `review` is required for `COMMENT` and `REQUEST_CHANGES`.
action: "COMMENT" | "APPROVE" | "REQUEST_CHANGES";
// Optional commit SHA to anchor the review.
commit_id?: string | null;
// Optional inline file comments to include with the review.
file_comments?: Array<{
// Body text for the review comment.
body: string;
// File line number for line-based review comments.
line?: number | null;
// Repository path of the file to comment on.
path: string;
// The position in the diff where you want to add a review comment. Note this value is not the same as the line number in the file. The position value equals the number of lines down from the first "@@" hunk header in the file you want to add a comment. The line just below the "@@" line is position 1, the next line is position 2, and so on. The position in the diff continues to increase through lines of whitespace and additional hunks until the beginning of a new file.
position?: number | null;
// Diff side for `line`, such as `LEFT` or `RIGHT`.
side?: string | null;
// Starting line number for a multi-line review comment range.
start_line?: number | null;
// Diff side for `start_line`, such as `LEFT` or `RIGHT`.
start_side?: string | null;
}> | null;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
// Review body to submit. Required when requesting changes or leaving a comment.
review?: string | null;
}): Promise<CallToolResult<{ result: {
// Identifier of the created or updated review, when available.
review_id?: string | number | null;
// Whether the review operation completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_compare_commits 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Compare two commits/refs and return per-file stats plus compare metadata. This is a thin wrapper around `GithubPlugin.compare_commits` to provide a stable, compact response shape to connector consumers. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_compare_commits(args: { base: string; head: string; repo_full_name: string; }): Promise<CallToolResult<{ result: { ahead_by?: number | null; base: string; base_commit?: { html_url?: string | null; sha: string; url?: string | null; } | null; behind_by?: number | null; files?: Array<{ additions?: number | null; changes?: number | null; deletions?: number | null; filename: string; previous_filename?: string | null; status?: string | null; }>; head: string; merge_base_commit?: { html_url?: string | null; sha: string; url?: string | null; } | null; repository_full_name: string; status?: string | null; too_large?: boolean | null; total_commits?: number | null; }; }>>; };
``` mcp__codex_apps__github_convert_pull_request_to_draft 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Convert an open pull request back to draft state. Returns the connector's normalized PR snapshot after the transition. Docs: https://docs.github.com/en/graphql/reference/mutations#convertpullrequesttodraft. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_convert_pull_request_to_draft(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_blob 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a blob in the repository and return its SHA. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_blob(args: {
// Blob content to store in the repository.
content: string;
// One of utf-8 or base64. Default is utf-8.
encoding?: "utf-8" | "base64";
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_branch 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a new branch from exactly one existing commit SHA or base ref. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_branch(args: {
// Existing branch, tag, or commit ref to use as the new branch's starting point. Provide exactly one of `base_ref` or `sha`.
base_ref?: string | null;
// Branch name to create or update.
branch_name: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Existing commit SHA to use as the new branch's starting point. Provide exactly one of `sha` or `base_ref`.
sha?: string | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_commit 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a commit pointing to tree_sha with one or more parents. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_commit(args: {
// Additional ordered commit parent SHAs. Defaults to no additional parents.
additional_parent_shas?: Array<string> | null;
// Commit message to use for the new commit.
message: string;
// Parent commit SHA for the new commit.
parent_sha: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Tree SHA to point the new commit at.
tree_sha: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_file 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a new UTF-8 text file through GitHub's contents API. Returns only the resulting commit SHA, not GitHub's full content/commit payload. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#create-or-update-file-contents. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_file(args: {
// Optional existing branch to create the file on. Leave null to use the default branch. This action never creates a branch; use create_branch first when needed.
branch?: string | null;
// Complete UTF-8 text contents to write. This wrapper base64-encodes the text for GitHub's contents API.
content: string;
// Commit message for the new file.
message: string;
// New file path within the repository. The path must not already exist on the target branch. To replace an existing file, call fetch_file first and pass its current blob SHA to update_file.
path: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_issue 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a GitHub issue. Returns a normalized issue snapshot, not GitHub's raw REST payload. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#create-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_issue(args: {
// Optional GitHub usernames to assign when creating the issue.
assignees?: Array<string> | null;
// Optional Markdown body for the issue.
body?: string | null;
// Optional labels to apply when creating the issue.
labels?: Array<string> | null;
// Optional milestone number to associate with the issue.
milestone?: number | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Issue title.
title: string;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_create_pull_request 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Open a pull request in the repository. Returns the connector's normalized PR snapshot, not the full REST response payload. Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#create-a-pull-request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_pull_request(args: {
// GitHub REST `base` branch that the pull request targets.
base?: string | null;
// Compatibility alias for `base`, the target branch for the pull request.
base_branch?: string | null;
// Pull request description or summary. GitHub allows omitting this field.
body?: string | null;
// Create the pull request as a draft.
draft?: boolean;
// GitHub REST `head` branch containing the proposed changes.
head?: string | null;
// Compatibility alias for `head`, the branch containing the proposed changes.
head_branch?: string | null;
// Repository where the head branch lives. Required by GitHub for some same-organization cross-repository pull requests.
head_repo?: string | null;
// Existing issue number to convert into a pull request.
issue?: number | null;
// Whether maintainers may modify the pull request branch.
maintainer_can_modify?: boolean | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Title for the new pull request. Required unless `issue` is supplied.
title?: string | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_create_tree 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Create a tree object in the repository from the given elements. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_create_tree(args: {
// Optional base tree SHA to build on. Leave null to create from scratch.
base_tree_sha?: string | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Tree entries to include in the new tree object.
tree_elements: Array<{ [key: string]: unknown; }>;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_delete_file 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Delete a file through GitHub's contents API. Returns only the resulting commit SHA. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#delete-a-file. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_delete_file(args: {
// Optional branch to update. Leave null to use the default branch.
branch?: string | null;
// Commit message for the file deletion.
message: string;
// Path for the existing file within the repository.
path: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Current blob SHA of the file being deleted, usually from `fetch_file`.
sha: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_dismiss_pull_request_review 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Dismiss a submitted pull request review. Returns the normalized review snapshot after dismissal. Docs: https://docs.github.com/en/graphql/reference/mutations#dismisspullrequestreview. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_dismiss_pull_request_review(args: {
// Dismissal message explaining why the review is being dismissed.
message: string;
// GraphQL pull request review node ID.
review_id: string;
}): Promise<CallToolResult<{ result: {
// Dismissed review payload returned by GitHub.
review: { [key: string]: unknown; };
}; }>>; };
``` mcp__codex_apps__github_download_user_content 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Download a GitHub private user image attachment URL. Use this only for private-user-images.githubusercontent.com URLs, such as GitHub issue or pull request image uploads. Use fetch or fetch_file for repository files. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_download_user_content(args: {
// GitHub private user image attachment URL to download. Only https://private-user-images.githubusercontent.com URLs are supported; use fetch or fetch_file for repository files.
url: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_download_workflow_artifact 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Download a GitHub Actions workflow artifact ZIP archive. GitHub serves this endpoint through a temporary redirect; the underlying client follows that redirect before returning a reusable file reference for the ZIP bytes. Docs: https://docs.github.com/en/rest/actions/artifacts?apiVersion=2022-11-28#download-an-artifact. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_download_workflow_artifact(args: {
// GitHub Actions workflow artifact ID.
artifact_id: number;
// Optional ZIP file name for the returned file reference.
file_name?: string | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// GitHub Actions workflow artifact ID.
artifact_id: number;
// Materialized artifact ZIP file name.
file_name: string;
// File reference for the downloaded GitHub Actions artifact ZIP.
file_uri: ({ download_url: string; file_id: string; file_name?: string | null; mime_type?: string | null; });
// MIME type for the materialized artifact ZIP.
mime_type: string;
}; }>>; };
``` mcp__codex_apps__github_enable_auto_merge 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Enable auto-merge for a pull request. This wrapper infers the merge method from repository settings and returns only `success`. Docs: https://docs.github.com/en/graphql/reference/mutations#enablepullrequestautomerge. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_enable_auto_merge(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_fetch 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch approved public GitHub repository resources and repository files. Supports repositories, directories, code and issue search, and blob or raw file URLs. Pull requests, issues, commits, branches, workflow runs, releases, Git data, commit statuses, and rulesets include their collections and subresources via GET only, including branch-protection and ruleset reads. Unlisted API endpoints and non-public-GitHub hosts are rejected. Sensitive endpoint families, such as user, organization, and secrets APIs, are not supported. Contents URLs without a ref use the repository's default branch. JSON responses are returned unchanged; oversized or non-UTF-8 responses are rejected, so binary downloads are not supported. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch(args: {
// Approved public GitHub repository, file, directory, issue, pull request, commit, branch, blob, README, workflow run, release, Git data, commit status, ruleset, code-search, or issue-search URL. Includes collections and subresources of pull requests, issues, commits, branches, workflow runs, releases, Git data, statuses, and rulesets. Responses must contain UTF-8 text. Supports github.com, GitHub REST API (api.github.com), and raw.githubusercontent.com URLs. Examples: https://github.com/owner/repo/blob/main/README.md, https://api.github.com/repos/owner/repo/contents/README.md, and https://raw.githubusercontent.com/owner/repo/main/README.md. Contents URLs without a ref use the repository's default branch.
url: string;
}): Promise<CallToolResult<{ result: {
// Fetched document or page content.
content: string;
// Last modified timestamp for the fetched content, when available.
modified_date?: string | null;
// Title inferred for the fetched content.
title?: string | null;
// Canonical GitHub URL for the fetched content.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_blob 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch blob content by SHA from the given repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_blob(args: {
// Blob SHA returned by GitHub.
blob_sha: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_fetch_commit 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch a commit with its metadata, diff, and canonical URL. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_commit(args: {
// Commit SHA.
commit_sha: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Fetched GitHub commit payload.
commit: { [key: string]: unknown; };
// Unified diff for the commit, when requested.
diff?: string | null;
// Display title for the commit.
title?: string | null;
// Canonical URL for the commit.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_commit_workflow_runs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch GitHub Actions workflow runs associated with a commit SHA. This wrapper currently filters to pull-request-triggered runs and returns the first page only. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#list-workflow-runs-for-a-repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_commit_workflow_runs(args: {
// Commit SHA.
commit_sha: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Workflow runs associated with the commit.
workflow_runs: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_fetch_file 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch file content by repository path, using the default branch when ref is omitted. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_file(args: {
// One of utf-8 or base64. Default is utf-8.
encoding?: "utf-8" | "base64";
// Optional 1-based last line to return.
end_line?: number | null;
// Repository path for the file to fetch.
path: string;
// Optional branch, tag, or commit ref to read from. Omit this unless the ref is known; the repository default branch will be used when omitted.
ref?: string | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Optional 1-based first line to return.
start_line?: number | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_fetch_issue 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch a GitHub issue. You must populate exactly one of `repository_full_name`, `repository_id`, or `repository_url` to select the issue's repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_issue(args: {
// Issue number in the repository.
issue_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name?: string | null;
// Numeric GitHub repository ID, such as `1296269`. Use this only when the stable repository `id` from a GitHub repository object is available: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_id?: number | null;
// GitHub repository URL, or a nested repository URL such as a pull request, issue, branch, or file URL. Examples: `https://github.com/openai/openai/pulls/123`, `https://api.github.com/repos/openai/openai`, `https://github.example.com/api/v3/repos/octo/repo`. Supports GitHub Enterprise Server custom hostnames and GHE.com API hosts. Docs: https://docs.github.com/en/rest/repos/repos#get-a-repository and https://docs.github.com/en/enterprise-server@latest/rest/using-the-rest-api/getting-started-with-the-rest-api and https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/about-github-enterprise-cloud-with-data-residency#api-access
repository_url?: string | null;
}): Promise<CallToolResult<{ result: {
// Fetched GitHub issue payload.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_issue_comments 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch comments for a GitHub issue across all pages. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_issue_comments(args: {
// Issue number in the repository.
issue_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Comments associated with the pull request.
comments: Array<{ [key: string]: unknown; }>;
// Title of the pull request.
title?: string | null;
// Canonical URL for the pull request.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_pr 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch a pull request with its diff, metadata, and optionally comments. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_pr(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Pull request comments included in the response, when requested.
comments?: Array<{ [key: string]: unknown; }> | null;
// Unified diff for the pull request, when requested.
diff?: string | null;
// Fetched GitHub pull request payload.
pull_request: { [key: string]: unknown; };
// Title of the pull request.
title?: string | null;
// Canonical URL for the pull request.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_pr_comments 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch a merged PR discussion timeline. The returned list combines issue comments, inline review comments, and review submissions into one normalized array. Docs: https://docs.github.com/en/rest/issues/comments?apiVersion=2022-11-28 Docs: https://docs.github.com/en/rest/pulls/comments?apiVersion=2022-11-28 Docs: https://docs.github.com/en/rest/pulls/reviews?apiVersion=2022-11-28. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_pr_comments(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Comments associated with the pull request.
comments: Array<{ [key: string]: unknown; }>;
// Title of the pull request.
title?: string | null;
// Canonical URL for the pull request.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_pr_file_patch 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch the patch for one validated changed file in an accessible pull request. Call `list_pr_changed_filenames` first, then pass an exact returned path. A valid pull request that does not contain the path returns `patch=null`. A 404 means GitHub could not resolve the repository or pull request; do not retry other paths. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_pr_file_patch(args: {
// Exact changed-file path returned by `list_pr_changed_filenames` for this pull request. Do not guess paths or use this action to discover changed files.
path: string;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Patch for the requested pull request file, if GitHub returned one.
patch?: { filename?: string | null; patch?: string | null; } | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_pr_patch 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch the patch for a GitHub pull request across all changed-file pages. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_pr_patch(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Per-file patches for the pull request.
patches: Array<{ filename?: string | null; patch?: string | null; }>;
// Title of the pull request.
title?: string | null;
// Canonical URL for the pull request.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_fetch_workflow_job_logs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch decoded logs for a GitHub Actions workflow job. GitHub serves this endpoint through a temporary redirect; the underlying client follows that redirect before decoding the bytes. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#download-job-logs-for-a-workflow-run-job. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_workflow_job_logs(args: {
// GitHub Actions workflow job ID.
job_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Raw log content for the GitHub workflow job.
content: string;
}; }>>; };
``` mcp__codex_apps__github_fetch_workflow_job_steps 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch steps for a GitHub Actions workflow job. Returns only step summaries, not the full job payload. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#get-a-job-for-a-workflow-run. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_workflow_job_steps(args: {
// GitHub Actions workflow job ID.
job_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Steps belonging to the selected GitHub workflow job.
steps: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_fetch_workflow_run_artifacts 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch artifacts for a GitHub Actions workflow run. This wrapper returns the first page only. Docs: https://docs.github.com/en/rest/actions/artifacts?apiVersion=2022-11-28#list-workflow-run-artifacts. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_workflow_run_artifacts(args: {
// Optional artifact name to filter by.
name?: string | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
// GitHub Actions workflow run ID.
run_id: number;
}): Promise<CallToolResult<{ result: {
// Artifacts belonging to the selected GitHub workflow run.
artifacts: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_fetch_workflow_run_jobs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch jobs for a GitHub Actions workflow run. This wrapper returns the latest attempt's jobs from the first page only. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#list-jobs-for-a-workflow-run. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_fetch_workflow_run_jobs(args: {
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
// GitHub Actions workflow run ID.
run_id: number;
}): Promise<CallToolResult<{ result: {
// Jobs belonging to the selected GitHub workflow run.
jobs: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_get_commit_combined_status 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch the combined CI status and individual status checks for a commit. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_commit_combined_status(args: {
// Commit SHA.
commit_sha: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Combined status checks reported for the commit.
statuses: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_get_issue_comment_reactions 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch reactions for an issue comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_issue_comment_reactions(args: {
// Numeric issue or review comment ID.
comment_id: number;
// 1-based page number for pagination.
page?: number | null;
// Maximum number of results to return.
per_page?: number | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Reactions returned for the requested GitHub entity.
reactions: Array<{ content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }>;
}; }>>; };
``` mcp__codex_apps__github_get_pr_diff 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch just the diff or patch text for a pull request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_pr_diff(args: {
// Output format to return. Use `diff` for unified diff or `patch` for patch text.
format?: "diff" | "patch";
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Unified diff for the pull request.
diff: string;
}; }>>; };
``` mcp__codex_apps__github_get_pr_info 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Get metadata (title, description, refs, and status) for a pull request. This action does *not* include the actual code changes. If you need the diff or per-file patches, call `fetch_pr_patch` instead (or use `get_users_recent_prs_in_repo` with ``include_diff=True`` when listing the user's own PRs). This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_pr_info(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_get_pr_reactions 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch reactions for a GitHub pull request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_pr_reactions(args: {
// 1-based page number for pagination.
page?: number | null;
// Maximum number of results to return.
per_page?: number | null;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Reactions returned for the requested GitHub entity.
reactions: Array<{ content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }>;
}; }>>; };
``` mcp__codex_apps__github_get_pr_review_comment_reactions 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Fetch reactions for a pull request review comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_pr_review_comment_reactions(args: {
// Numeric issue or review comment ID.
comment_id: number;
// 1-based page number for pagination.
page?: number | null;
// Maximum number of results to return.
per_page?: number | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Reactions returned for the requested GitHub entity.
reactions: Array<{ content: string; created_at: string; id: number; node_id: string; user: { avatar_url?: string | null; email?: string | null; id?: number | null; login: string; name?: string | null; }; }>;
}; }>>; };
``` mcp__codex_apps__github_get_profile 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Retrieve the GitHub profile for the authenticated user. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_profile(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: { email?: string | null; id?: string | null; name?: string | null; nickname?: string | null; picture?: string | null; }; }>>; };
``` mcp__codex_apps__github_get_repo 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Retrieve metadata for a GitHub repository. You must populate exactly one of `repository_full_name`, `repository_id`, or `repository_url`: - `repository_full_name`: `owner/name`, such as `openai/openai`. Maps to GitHub REST `owner` and `repo` path parameters. - `repository_id`: numeric GitHub repository ID, such as `1296269`. - `repository_url`: repository URL or nested repository URL, such as a PR, issue, branch, file, REST API, GitHub Enterprise Server `/api/v3`, or GHE.com API URL. GitHub REST repository docs: https://docs.github.com/en/rest/repos/repos#get-a-repository GitHub Enterprise Server REST docs: https://docs.github.com/en/enterprise-server@latest/rest/using-the-rest-api/getting-started-with-the-rest-api GHE.com API host docs: https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/about-github-enterprise-cloud-with-data-residency#api-access. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_repo(args: {
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name?: string | null;
// Numeric GitHub repository ID, such as `1296269`. Use this only when the stable repository `id` from a GitHub repository object is available: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_id?: number | null;
// GitHub repository URL, or a nested repository URL such as a pull request, issue, branch, or file URL. Examples: `https://github.com/openai/openai/pulls/123`, `https://api.github.com/repos/openai/openai`, `https://github.example.com/api/v3/repos/octo/repo`. Supports GitHub Enterprise Server custom hostnames and GHE.com API hosts. Docs: https://docs.github.com/en/rest/repos/repos#get-a-repository and https://docs.github.com/en/enterprise-server@latest/rest/using-the-rest-api/getting-started-with-the-rest-api and https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/about-github-enterprise-cloud-with-data-residency#api-access
repository_url?: string | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_get_repo_collaborator_permission 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Return the collaborator permission level for a user on a repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_repo_collaborator_permission(args: {
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// GitHub username to check against the repository.
username: string;
}): Promise<CallToolResult<{ result: {
// Repository permission level for the requested collaborator.
permission?: string | null;
}; }>>; };
``` mcp__codex_apps__github_get_user_login 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Return the GitHub login for the authenticated user. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_user_login(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_get_users_recent_prs_in_repo 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List the user's recent GitHub pull requests in a repository. `limit` is the final number of PRs returned. The connector paginates the underlying GitHub search endpoint to satisfy larger limits. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_get_users_recent_prs_in_repo(args: {
// Include pull request comments in each result.
include_comments?: boolean;
// Include the pull request diff in each result.
include_diff?: boolean;
// Maximum number of results to return.
limit?: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Pull request state filter such as `open`, `closed`, or `all`.
state?: string;
}): Promise<CallToolResult<{ result: {
// Pull requests returned by the listing operation.
pull_requests: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_label_pr 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Label a pull request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_label_pr(args: {
// Label to add to the pull request.
label: string;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_list_installations 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List all organizations the authenticated user has installed this GitHub App on. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_installations(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: {
// GitHub App installations available to the account.
installations: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_installed_accounts 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List all accounts that the user has installed our GitHub app on. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_installed_accounts(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: {
// GitHub accounts or installations available to the app.
accounts: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_pr_changed_filenames 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List changed filenames for a PR across all paginated file-list pages. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_pr_changed_filenames(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Changed file paths in the pull request.
filenames: Array<string>;
}; }>>; };
``` mcp__codex_apps__github_list_pull_request_review_threads 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List inline review threads on a pull request, including resolved state. Returns GraphQL review thread nodes, including comment bodies and resolution metadata. Docs: https://docs.github.com/en/graphql/reference/objects#pullrequestreviewthread. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_pull_request_review_threads(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Review threads associated with the pull request.
review_threads: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_pull_request_reviews 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List review submissions on a pull request. Returns GraphQL review nodes normalized into the connector's review model. Docs: https://docs.github.com/en/graphql/reference/objects#pullrequestreview. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_pull_request_reviews(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Reviews recorded for the pull request.
reviews: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_recent_issues 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Return the most recent GitHub issues the user can access. `top_k` is the final result limit. The connector transparently paginates GitHub's issues API until that limit is reached or no more pages exist. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_recent_issues(args: { top_k?: number; }): Promise<CallToolResult<{ result: {
// Issues returned by the GitHub listing operation.
issues: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_repositories 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List repositories accessible to the authenticated user. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_repositories(args: {
// Include code search index availability metadata for each repo.
include_search_index_status?: boolean;
// Optional owner login to filter returned repositories.
owner?: string | null;
// Zero-based offset into the result set.
page_offset?: number;
// Maximum number of results to return.
page_size?: number;
}): Promise<CallToolResult<{ result: {
// Repositories visible to the linked GitHub account.
repositories: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_repositories_by_affiliation 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List repositories accessible to the authenticated user filtered by affiliation. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_repositories_by_affiliation(args: {
// GitHub affiliation filter such as `owner`, `collaborator`, or `organization_member`.
affiliation: string;
// Zero-based offset into the result set.
page_offset?: number;
// Maximum number of results to return.
page_size?: number;
}): Promise<CallToolResult<{ result: {
// Repositories visible to the linked GitHub account.
repositories: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_repositories_by_installation 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List repositories accessible to the authenticated user. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_repositories_by_installation(args: {
// GitHub App installation ID to filter by.
installation_id: number;
// Zero-based offset into the result set.
page_offset?: number;
// Maximum number of results to return.
page_size?: number;
}): Promise<CallToolResult<{ result: {
// Repositories visible to the linked GitHub account.
repositories: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_list_user_org_memberships 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List the authenticated user's organization memberships. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_user_org_memberships(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_list_user_orgs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

List organizations the authenticated user is a member of. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_list_user_orgs(args: { [key: string]: unknown; }): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_lock_issue_conversation 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Lock an issue or pull request conversation. Allowed `lock_reason` values are `off-topic`, `too heated`, `resolved`, and `spam`. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#lock-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_lock_issue_conversation(args: {
// Issue number in the repository.
issue_number: number;
// Optional reason for locking the conversation.
lock_reason?: "off-topic" | "too heated" | "resolved" | "spam" | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the GitHub action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_mark_pull_request_ready_for_review 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Mark a draft pull request as ready for review. Returns the connector's normalized PR snapshot after the transition. Docs: https://docs.github.com/en/graphql/reference/mutations#markpullrequestreadyforreview. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_mark_pull_request_ready_for_review(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_merge_pull_request 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Merge a pull request immediately. Returns GitHub's merge result payload (`sha`, `merged`, `message`). Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#merge-a-pull-request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_merge_pull_request(args: {
// Optional override for the merge commit message.
commit_message?: string | null;
// Optional override for the merge commit title.
commit_title?: string | null;
// Optional expected head SHA. GitHub rejects the merge if the PR head moved.
expected_head_sha?: string | null;
// Optional merge method.
merge_method?: "merge" | "squash" | "rebase" | null;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether GitHub reports the pull request as merged.
merged: boolean;
// Status message returned by GitHub.
message?: string | null;
// Commit SHA created by the merge, when present.
sha?: string | null;
}; }>>; };
``` mcp__codex_apps__github_remove_issue_assignees 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove assignees from an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/assignees?apiVersion=2022-11-28#remove-assignees-from-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_issue_assignees(args: {
// GitHub usernames to remove from assignees.
assignees: Array<string>;
// Issue number in the repository.
issue_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_remove_issue_label 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove one label from an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/labels?apiVersion=2022-11-28#remove-a-label-from-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_issue_label(args: {
// Issue number in the repository.
issue_number: number;
// Single label to remove from the issue or pull request.
label: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_remove_pull_request_reviewers 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove individual or team reviewer requests from a pull request. Returns the connector's normalized PR snapshot after the mutation. Docs: https://docs.github.com/en/rest/pulls/review-requests?apiVersion=2022-11-28#remove-requested-reviewers-from-a-pull-request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_pull_request_reviewers(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Optional GitHub usernames to remove from review requests.
reviewers?: Array<string> | null;
// Optional team slugs to remove from review requests.
team_reviewers?: Array<string> | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_remove_reaction_from_issue_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove a reaction from an issue comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_reaction_from_issue_comment(args: {
// Numeric issue or review comment ID.
comment_id: number;
// Reaction ID to remove.
reaction_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the reaction action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_remove_reaction_from_pr 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove a reaction from a GitHub pull request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_reaction_from_pr(args: {
// Pull request number in the repository.
pr_number: number;
// Reaction ID to remove.
reaction_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the reaction action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_remove_reaction_from_pr_review_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Remove a reaction from a pull request review comment. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_remove_reaction_from_pr_review_comment(args: {
// Numeric issue or review comment ID.
comment_id: number;
// Reaction ID to remove.
reaction_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the reaction action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_reply_to_review_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Reply to an inline review comment on a PR (Files changed thread). comment_id must be the ID of the thread’s top-level inline review comment (replies-to-replies are not supported by the API). This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_reply_to_review_comment(args: {
// Reply text to post into the review thread.
comment: string;
// Numeric issue or review comment ID.
comment_id: number;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Identifier of the created GitHub comment.
id: number;
}; }>>; };
``` mcp__codex_apps__github_request_pull_request_reviewers 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Request individual or team reviewers on a pull request. Returns the connector's normalized PR snapshot after the review request mutation. Docs: https://docs.github.com/en/rest/pulls/review-requests?apiVersion=2022-11-28#request-reviewers-for-a-pull-request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_request_pull_request_reviewers(args: {
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Optional GitHub usernames to request for review.
reviewers?: Array<string> | null;
// Optional team slugs to request for review.
team_reviewers?: Array<string> | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_rerun_failed_workflow_run_jobs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Re-run all failed jobs in a GitHub Actions workflow run. Use this to retry only the failed jobs from a workflow run, instead of starting a full new attempt for successful jobs too. The linked GitHub app or token must have GitHub Actions write permission for the repository. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#re-run-failed-jobs-from-a-workflow-run. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_rerun_failed_workflow_run_jobs(args: {
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
// GitHub Actions workflow run ID.
run_id: number;
}): Promise<CallToolResult<{ result: {
// Whether the GitHub action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_rerun_workflow_job 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Re-run one GitHub Actions workflow job. Use this when a specific failed or cancelled job should be retried without re-running every failed job in the workflow run. The linked GitHub app or token must have GitHub Actions write permission for the repository. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#re-run-a-job-from-a-workflow-run. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_rerun_workflow_job(args: {
// GitHub Actions workflow job ID to re-run.
job_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the GitHub action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_resolve_review_thread 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Resolve an inline pull request review thread. Docs: https://docs.github.com/en/graphql/reference/mutations#resolvereviewthread. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_resolve_review_thread(args: {
// GraphQL review thread node ID.
thread_id: string;
}): Promise<CallToolResult<{ result: {
// Single GitHub review thread payload.
review_thread: { [key: string]: unknown; };
}; }>>; };
``` mcp__codex_apps__github_search 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search files within a specific GitHub repository. Provide a plain string query, avoid GitHub query flags such as ``is:pr``. Include keywords that match file names, functions, or error messages. ``repository_name`` or ``org`` can narrow the search scope. Example: ``query="tokenizer bug" repository_name="tiktoken"``. ``topn`` is the number of results to return. No results are returned if the query is empty. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search(args: {
// Optional GitHub organization to scope the search.
org?: string | null;
// Search query string.
query: string;
// Repository or repositories to search within. Use this to narrow the search scope.
repository_name?: string | Array<string> | null;
// Maximum number of results to return.
topn?: number;
}): Promise<CallToolResult<{ result: {
// GitHub search results matching the query.
results: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_search_branches 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search GitHub branches within a repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_branches(args: {
// Opaque cursor from a previous branch search.
cursor?: string | null;
// GitHub repository owner or organization name.
owner: string;
// Maximum number of results to return.
page_size?: number;
// Search query string.
query: string;
// Repository name without the owner prefix.
repo_name: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_search_commits 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search GitHub commits globally, by organization, or optionally by repository. Include at least one non-qualifier search term in the query. To list recent commits without matching text, pass an empty query with `repository_full_name` and use the default descending order. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_commits(args: {
// Optional result ordering.
order?: "desc" | "asc" | null;
// Optional GitHub organization to scope the search.
org?: string | null;
// Commit search text. Include at least one non-qualifier search term; GitHub rejects queries made only of qualifiers such as `author:` or `committer-date:`. To list recent commits in a repository without matching text, pass an empty string with `repository_full_name` and keep the default descending order.
query: string;
// Repository or repositories in `owner/name` form to search within.
repository_full_name?: string | Array<string> | null;
// Repository ID or IDs to search within.
repository_id?: number | Array<number> | null;
// Repository URL or URLs to search within.
repository_url?: string | Array<string> | null;
// Optional commit sort order.
sort?: "best-match" | "author-date" | "committer-date" | null;
// Maximum number of results to return.
topn?: number;
}): Promise<CallToolResult<{ result: {
// Commits matching the GitHub search query.
commits: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_search_installed_repositories_streaming 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search for a repository (not a file) by name or description. To search for a file, use `search`. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_installed_repositories_streaming(args: {
// Maximum number of results to return.
limit?: number;
// Opaque streaming cursor from a previous search.
next_token?: string | null;
// Include search index availability metadata in the response.
option_enrich_code_search_index_availability?: boolean;
// Maximum concurrent requests when enriching search index availability.
option_enrich_code_search_index_request_concurrency_limit?: number;
// Search query string.
query: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_search_installed_repositories_v2 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search repositories within the user's installations using GitHub search. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_installed_repositories_v2(args: {
// Include code search index availability metadata for each repo.
include_search_index_status?: boolean;
// Optional GitHub App installation IDs to filter by.
installation_ids?: Array<string> | null;
// Maximum number of results to return.
limit?: number;
// 1-based page number for pagination.
page?: number;
// Search query string.
query: string;
}): Promise<CallToolResult<{ result: {
// Repositories matching the GitHub search query.
repositories: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_search_issues 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search one repository or every repository the linked account can access. Supply at most one repository selector. Empty lists mean no repository filter. A `repo:owner/name` query does not require a separate repository selector. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_issues(args: {
// Optional ascending or descending result order.
order?: "desc" | "asc" | null;
// GitHub issue search query. Supports repo:, org:, and other GitHub qualifiers. Without a repository selector, search all repositories available to the linked account.
query: string;
// Optional repository or repositories in owner/name form.
repository_full_name?: string | Array<string> | null;
// Optional GitHub repository ID or IDs.
repository_id?: number | Array<number> | null;
// Optional GitHub repository URL or URLs.
repository_url?: string | Array<string> | null;
// Optional GitHub issue result sort.
sort?: "best-match" | "created" | "updated" | "comments" | "reactions" | "interactions" | null;
// Optional issue state filter.
state?: "open" | "closed" | null;
// Maximum number of results to return.
topn?: number;
}): Promise<CallToolResult<{ result: {
// Issues matching the GitHub search query.
issues: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_search_prs 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search GitHub pull requests globally, by organization, or optionally by repository. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_prs(args: {
// Optional result ordering.
order?: "desc" | "asc" | null;
// Optional GitHub organization to scope the search.
org?: string | null;
// Search query string.
query: string;
// Repository or repositories in `owner/name` form to search within.
repository_full_name?: string | Array<string> | null;
// Repository ID or IDs to search within.
repository_id?: number | Array<number> | null;
// Repository URL or URLs to search within.
repository_url?: string | Array<string> | null;
// Optional pull request sort order.
sort?: "best-match" | "created" | "updated" | "comments" | "reactions" | "interactions" | null;
// Optional pull request state filter: open, closed, or all.
state?: "open" | "closed" | "all" | null;
// Maximum number of results to return.
topn?: number;
}): Promise<CallToolResult<{ result: {
// Issues matching the GitHub search query.
issues: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_search_repositories 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Search for a repository (not a file) by name or description. To search for a file, use `search`. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_search_repositories(args: {
// Optional GitHub organization to scope the search.
org?: string | null;
// 1-based page number for pagination.
page?: number;
// Maximum number of results to return.
per_page?: number | null;
// Search query string.
query: string;
// Alias for `per_page` used by some callers.
topn?: number | null;
}): Promise<CallToolResult<{ result: {
// Repositories matching the GitHub search query.
repositories: Array<{ [key: string]: unknown; }>;
}; }>>; };
``` mcp__codex_apps__github_unlock_issue_conversation 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Unlock an issue or pull request conversation. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#unlock-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_unlock_issue_conversation(args: {
// Issue number in the repository.
issue_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
}): Promise<CallToolResult<{ result: {
// Whether the GitHub action completed successfully.
success: boolean;
}; }>>; };
``` mcp__codex_apps__github_unresolve_review_thread 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Mark an inline pull request review thread as unresolved. Docs: https://docs.github.com/en/graphql/reference/mutations#unresolvereviewthread. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_unresolve_review_thread(args: {
// GraphQL review thread node ID.
thread_id: string;
}): Promise<CallToolResult<{ result: {
// Single GitHub review thread payload.
review_thread: { [key: string]: unknown; };
}; }>>; };
``` mcp__codex_apps__github_update_file 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Replace a UTF-8 text file through GitHub's contents API. Returns the resulting commit SHA and content blob SHA. Use `content_sha` for a subsequent sequential update. Do not run update/delete writes for the same path in parallel. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#create-or-update-file-contents. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_file(args: {
// Optional branch to update. Leave null to use the default branch.
branch?: string | null;
// Complete replacement UTF-8 text contents. This wrapper base64-encodes the text for GitHub's contents API.
content: string;
// Commit message for the file update.
message: string;
// Path for the existing file within the repository.
path: string;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Current blob SHA of the file being updated, usually from `fetch_file`.
sha: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_update_issue 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Update a GitHub issue, including title/body, state, labels, assignees, or milestone. Returns a normalized issue snapshot after the patch. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#update-an-issue. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_issue(args: {
// Optional full assignee list to set on the issue. This replaces the assignee set rather than adding to it.
assignees?: Array<string> | null;
// Optional replacement Markdown body.
body?: string | null;
// Issue number in the repository.
issue_number: number;
// Optional full label list to set on the issue. This replaces the label set rather than adding to it.
labels?: Array<string> | null;
// Optional milestone number to set on the issue. This wrapper does not expose an explicit way to clear an existing milestone.
milestone?: number | null;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Optional issue state. Use closed to close or open to reopen.
state?: "open" | "closed" | null;
// Optional state reason. GitHub uses this only with state changes. This wrapper supports `completed`, `not_planned`, `duplicate`, and `reopened`.
state_reason?: "completed" | "not_planned" | "duplicate" | "reopened" | null;
// Optional replacement issue title.
title?: string | null;
}): Promise<CallToolResult<{ result: {
// GitHub issue payload after the write operation.
issue: { [key: string]: unknown; };
// Title of the GitHub issue.
title?: string | null;
// Canonical URL for the GitHub issue.
url?: string | null;
}; }>>; };
``` mcp__codex_apps__github_update_issue_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Update a top-level PR Conversation comment (Issue comment). This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_issue_comment(args: {
// Replacement comment body.
comment: string;
// Numeric issue or review comment ID.
comment_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Identifier of the created GitHub comment.
id: number;
}; }>>; };
``` mcp__codex_apps__github_update_pull_request 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Update PR metadata, base branch, or open/closed state. Returns the connector's normalized PR snapshot. Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#update-a-pull-request. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_pull_request(args: {
// Optional new base branch to retarget the pull request onto.
base_branch?: string | null;
// Optional replacement pull request body.
body?: string | null;
// Whether maintainers may push commits to the head branch.
maintainer_can_modify?: boolean | null;
// Pull request number in the repository.
pr_number: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Optional pull request state. Use closed to close or open to reopen.
state?: "open" | "closed" | null;
// Optional replacement pull request title.
title?: string | null;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_update_ref 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Move branch ref to the given commit SHA. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_ref(args: {
// Branch name to create or update.
branch_name: string;
// Force the ref update even if it is not a fast-forward.
force?: boolean;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repository_full_name: string;
// Commit SHA.
sha: string;
}): Promise<CallToolResult<{ result: { [key: string]: unknown; }; }>>; };
``` mcp__codex_apps__github_update_review_comment 
connected app 
Access repositories, issues, and pull requests. Required for some features such as Codex 
Official description & argument declaration Access repositories, issues, and pull requests. Required for some features such as Codex

Update an inline review comment (or a reply) on a PR. This tool is part of plugins `Data Analytics`, `GitHub`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__github_update_review_comment(args: {
// Replacement inline review comment body.
comment: string;
// Numeric issue or review comment ID.
comment_id: number;
// Repository in `owner/name` form, such as `openai/openai`. This maps to GitHub REST `owner` and `repo` path parameters: https://docs.github.com/en/rest/repos/repos#get-a-repository
repo_full_name: string;
}): Promise<CallToolResult<{ result: {
// Identifier of the created GitHub comment.
id: number;
}; }>>; };
``` 

11 
Gmail 
Email search, reading, drafting, sending, labeling, and mailbox operations. 

21 tools 
mcp__codex_apps__gmail_apply_labels_to_emails 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Apply labels to Gmail messages using label names rather than Gmail label IDs. This is the preferred labeling action for models because it avoids a separate label-id lookup step. Prefer this when the user refers to labels by name. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_apply_labels_to_emails(args: {
// Gmail label display names. This action accepts names and can create missing labels when create_missing_labels is true; batch_modify_email requires existing Gmail label IDs.
add_label_names?: Array<string> | null;
// Whether to create missing labels before applying them.
create_missing_labels?: boolean;
// Gmail message IDs returned by Gmail search/read results. Use `message_ids` from search_email_ids or `id` fields from email results. Do not pass placeholder values like `dummy`, `latest`, `gmail:<id>`, draft IDs, thread IDs, email addresses, subjects, or Gmail UI URLs.
message_ids: Array<string>;
// Gmail label display names. This action accepts names and can create missing labels when create_missing_labels is true; batch_modify_email requires existing Gmail label IDs.
remove_label_names?: Array<string> | null;
}): Promise<CallToolResult<{ result: {
// Label IDs added to the target messages.
added_label_ids: Array<string>;
// New labels created while applying the update.
created_labels: Array<string>;
// Label IDs removed from the target messages.
removed_label_ids: Array<string>;
// Whether the label update request succeeded.
success: boolean;
}; }>>; };
``` mcp__codex_apps__gmail_archive_emails 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Archive Gmail threads while keeping their messages available in Gmail. The INBOX label is removed from every message currently in each thread, so the thread disappears from the inbox. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_archive_emails(args: {
// Gmail thread IDs to archive. Empty and duplicate IDs are ignored. At most 100 distinct threads may be archived.
thread_ids: Array<string>;
}): Promise<CallToolResult<{ result: {
// Per-thread archive results.
responses: Array<{
// Additional error details, if available.
detail?: string | null;
// Error class or code, if the action failed.
error?: string | null;
// Whether the thread was archived.
success: boolean;
// Gmail thread ID that the action targeted.
thread_id: string;
}>;
}; }>>; };
``` mcp__codex_apps__gmail_batch_modify_email 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Add or remove Gmail labels on a batch of individual messages. This modifies messages, not whole threads. To label by subject, sender, or search query, search first or use bulk_label_matching_emails/apply_labels_to_emails. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_batch_modify_email(args: {
// Existing Gmail label IDs to add, not label display names. Mutable system label IDs include INBOX, UNREAD, STARRED, IMPORTANT, SPAM, TRASH, and the CATEGORY_* labels. Gmail assigns SENT and DRAFT; they cannot be added or removed. For user labels, copy list_labels.labels[].id. Prefer apply_labels_to_emails when you have label names or want missing labels created. Do not pass search operators such as -in:trash, ALL, or display names.
add_labels?: Array<string> | null;
// Gmail message IDs returned by Gmail search/read results. Use `message_ids` from search_email_ids or `id` fields from email results. Do not pass placeholder values like `dummy`, `latest`, `gmail:<id>`, draft IDs, thread IDs, email addresses, subjects, or Gmail UI URLs.
message_ids: Array<string>;
// Existing Gmail label IDs to remove, not label display names. Mutable system label IDs include INBOX, UNREAD, STARRED, IMPORTANT, SPAM, TRASH, and the CATEGORY_* labels. Gmail assigns SENT and DRAFT; they cannot be added or removed. For user labels, copy list_labels.labels[].id. Prefer apply_labels_to_emails when you have label names. Do not pass search operators such as -in:trash, ALL, or display names.
remove_labels?: Array<string> | null;
}): Promise<CallToolResult<{ result: {
// Whether the batch modify request succeeded.
success: boolean;
}; }>>; };
``` mcp__codex_apps__gmail_batch_read_email 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Read up to 100 Gmail messages as MIME trees, preserving request order. Later IDs are ignored. The action fails if the combined serialized response exceeds 100 MB. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_batch_read_email(args: {
// Gmail message IDs to fetch, in order. At most 100 are read; later entries are ignored.
message_ids: Array<string>;
}): Promise<CallToolResult>; };
``` mcp__codex_apps__gmail_batch_read_email_threads 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Read recent messages from threads identified by message IDs or thread IDs. Supply at least one non-empty `message_ids` or `thread_ids` list; `message_ids` take precedence when both are supplied. Exact duplicate input IDs and duplicate resolved thread IDs are coalesced, preserving the first occurrence. Each thread contains at most `max_messages` messages, ordered from oldest to newest. Later IDs are ignored. The action fails if the combined serialized response exceeds 100 MB. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_batch_read_email_threads(args: {
// Optional maximum number of messages to include per thread; defaults to 20.
max_messages?: number;
// Gmail message IDs whose conversations should be read. Supply message_ids or thread_ids; message_ids take precedence when both are supplied. At most 100 are read.
message_ids?: Array<string> | null;
// Gmail thread IDs to read directly. Supply message_ids or thread_ids; message_ids take precedence when both are supplied. At most 100 are read.
thread_ids?: Array<string> | null;
}): Promise<CallToolResult>; };
``` mcp__codex_apps__gmail_bulk_label_matching_emails 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Apply a label to every Gmail message matching a Gmail search query. This action performs the search and label batching server-side, so it is suitable for very large backfills without sending message IDs through the model context. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_bulk_label_matching_emails(args: {
// Whether to archive matching messages after labeling them.
archive?: boolean;
// Whether to create the label first if it does not already exist.
create_label_if_missing?: boolean;
// Label name to apply to all matching messages.
label_name: string;
// Gmail search query used to find messages to label.
query: string;
}): Promise<CallToolResult<{ result: {
// Whether matching messages were archived.
archived?: boolean;
// Number of batch modify requests sent.
batches_sent: number;
// Whether the label was newly created.
created_label: boolean;
// Label ID that was applied.
label_id: string;
// Label name that was applied.
label_name: string;
// Number of messages that matched the query.
messages_matched: number;
// Number of search result pages processed.
pages_processed: number;
}; }>>; };
``` mcp__codex_apps__gmail_create_draft 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Official description & argument declaration Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions.

Create an unsent Gmail draft from message headers and a MIME tree. This tool is part of plugins `Data Analytics`, `Gmail`.

exec tool declaration:
```ts
declare const tools: { mcp__codex_apps__gmail_create_draft(args: { bcc?: string; cc?: string; classification_label_values?: Array<{ fields?: Array<{ field_id: string; selection?: string | null; }> | null; label_id: string; }> | null; from_address?: string | null; payload: { body?: { base64_url_content?: string | null; content?: string | null; } | null; charset?: string | null; content_disposition?: "inline" | "attachment" | null; content_id?: string | null; filename?: string | null; mime_type: string; parts?: Array<{ body?: { base64_url_content?: string | null; content?: string | null; } | null; charset?: string | null; content_disposition?: "inline" | "attachment" | null; content_id?: string | null; filename?: string | null; mime_type: string; parts?: Array<{ body?: { base64_url_content?: string | null; content?: string | null; } | null; charset?: string | null; content_disposition?: "inline" | "attachment" | null; content_id?: string | null; filename?: string | null; mime_type: string; parts?: Array<unknown> | null; }> | null; }> | null; }; reply_message_id?: string | null; reply_to?: string | null; response_fields?: Array<"id" | "message"> | null; subject: string; to?: string; }): Promise<CallToolResult>; };
``` mcp__codex_apps__gmail_create_label 
connected app 
Gmail tools for label counts, searching and reading emails/threads/attachments, reviewing drafts, and explicit mail changes like send, draft, forward, archive, Trash, and label actions. 
Officia