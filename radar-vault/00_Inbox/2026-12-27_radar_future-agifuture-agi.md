---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/future-agi/future-agi
---

# future-agi/future-agi

> Nguồn: https://github.com/future-agi/future-agi

Open-source, end-to-end platform for evaluating, observing, and improving LLM and AI agent applications. Tracing · Evals · Simulations · Datasets · Gateway · Guardrails. Self-hostable. Apache 2.0. 
https://futureagi.com 
The infrastructure for self-improving AI agents 
Future AGI turns an agent's traces, evaluations and simulations into improvements to the agent, and is open source and self-hostable. 

Start on Cloud (free) · Self-host · Docs · Discord 
SDKs: Python · TypeScript · Java · Go · C# · Platform SDK · Gateway SDK 
English · 简体中文 · 日本語 · 한국어 · Español · Português · Français · Deutsch 

How it works 
A better model helps every agent. But a model alone doesn't know which of last week's answers were wrong, can't test a fix before your users see it, and can't tell whether the fix broke something else. Future AGI does that work for you, in a loop around your agent. 
Trace every run of your agent, step by step. 
Tracing · Sessions and users · Live evals · Instant eval · Dashboards · Alerts · Error Feed · Insights 
Evaluate each run and see why it passed or failed. 
Agent, LLM and code evals · Jev · Composite evals · Datasets · Experiments · Annotations · Evals in CI 
Simulate realistic users against your agent in a test world built around it. 
Environments · Scenarios and personas · Text and voice · Scenarios from real traffic · Debug failures 
Improve the agent: find a change that fixes the failures and prove it before it ships. 
Epoch · Prompt optimization 
Protect live traffic with a gateway and guardrails. New runs are traced, and the loop starts again. 
One API for every model · Routing and fallbacks · Guardrails · Caching · Keys and budgets · Logs and analytics · Shadow experiments · MCP and A2A 
Around the loop, Build gives you Prompts, Agent Playground, Knowledge bases, Falcon AI, an MCP server and team workspaces. Start with any one part. They all work on the same traces, datasets and evals, so you can add the next one when you need it. 

Get started 
1. Get your keys. Create a free Cloud account , or run it on your machine with Docker (Compose v2.24+, 2 vCPUs and 4 GB for Docker): 
git clone https://github.com/future-agi/future-agi.git
cd future-agi
./bin/install # Windows (PowerShell): .\bin\install.ps1 The installer writes this install's secrets to .env , prompts for your initial admin account, pulls the images (about 800 MB) and runs first-boot database migrations (typically 10–15 minutes, up to 20 minutes on minimum hardware). When the installer finishes, sign in at http://localhost:3000 . 
In either case, open Keys in the sidebar, select Add API Key , and copy the API key and secret key before you close the dialog. 
2. Install the SDK and set your keys. 
Future AGI Cloud (default endpoint https://api.futureagi.com ): 
pip install -U "fi-instrumentation-otel>=1.5.0" traceai-openai openai
export FI_API_KEY="<your API key>" FI_SECRET_KEY="<your secret key>" FI_PROJECT_NAME="my-agent"
export OPENAI_API_KEY="<your OpenAI key>" Self-hosted (also point the SDK at your install's API and trace collector): 
pip install -U "fi-instrumentation-otel>=1.5.0" traceai-openai openai
export FI_API_KEY="<your API key>" FI_SECRET_KEY="<your secret key>" FI_PROJECT_NAME="my-agent"
export OPENAI_API_KEY="<your OpenAI key>"
export FI_BASE_URL="http://localhost:8000" FI_TRACES_URL="http://localhost:4318" Self-hosted, the SDK snippets in the app show your install's exact FI_BASE_URL and FI_TRACES_URL ; use those if the installer moved a port or you set public URLs. 
3. Run your app with auto-tracing. Your code needs no tracing imports. Start it through fi-instrument , and the libraries it uses are traced when their traceAI package is installed: 
# app.py: plain OpenAI code, nothing added
from openai import OpenAI

response = OpenAI().chat.completions.create(
model="gpt-4o-mini",
messages=[{"role": "user", "content": "Plan a three-step onboarding email."}],
)
print(response.choices[0].message.content) fi-instrument python app.py # also works with uvicorn, celery and other commands Open Tracing in the sidebar and select my-agent to see the call with its input, output, tokens and timing. Next: score it with an eval or build a test environment for your agent. 
Prefer one line in code? import fi_instrumentation

fi_instrumentation.init(project_name="my-agent")
# ...your app code; installed traceAI integrations are traced from here Or keep your exact start command and set FI_AUTO_INSTRUMENT=true . Most integrations switch on by themselves; a few, such as Strands and Temporal, need one setup call. See zero-code tracing for Python for the full list, privacy settings and fi-instrument doctor . 
TypeScript npm install "@traceai/fi-core@^1.4.0" @traceai/openai openai With Node.js 22.23.4 or later, save as trace.mts and run node trace.mts : 
import OpenAI from "openai";
import { register, ProjectType } from "@traceai/fi-core";
import { OpenAIInstrumentation } from "@traceai/openai";

const provider = register({ projectName: "my-agent", projectType: ProjectType.OBSERVE });
const instrumentation = new OpenAIInstrumentation();
instrumentation.setTracerProvider(provider);
instrumentation.manuallyInstrument(OpenAI);

const response = await new OpenAI().chat.completions.create({
model: "gpt-4o-mini",
messages: [{ role: "user", content: "Plan a three-step onboarding email." }],
});
console.log(response.choices[0].message.content);
await provider.shutdown(); // send the trace before the script exits What's inside 

Trace and monitor 
See what your agent did, what it cost, and where it went wrong. 
Tracing : every LLM call, tool call and agent step, with inputs, outputs, tokens, cost and latency, and a graph of the path your agent took. Built on OpenTelemetry, with ready-made instrumentation for 50+ frameworks, and voice calls with their recordings. 
Sessions and users : group traces into conversations, and see every trace and metric for one end user. 
Evals on live traffic : score production traces automatically as they arrive, on every span or a sample. 
Instant eval *: ask Jev a yes/no or category question about the traces, sessions or users in any view, like "did the assistant resolve the request?", without building an eval first. 
Dashboards : build and share charts of error rate, latency, tokens, cost and eval scores. 
Alerts : get an email or Slack message when a metric or eval score crosses a threshold. 
Error Feed *: groups failing traces into issues, explains the likely cause, and suggests a fix. 
Insights *: reports that sort traces, sessions or users into categories, measure how often each happens, and explain the findings with linked examples. 

Evaluate and label 
Know whether each answer was right, and why. An eval can be as cheap as a regex or as thorough as an agent that checks every claim. 

| Eval type | How it decides | Reach for it when |
|---|---|---|
| Agent as a judge | An evaluator agent works through the run in several steps, looks things up, and then gives a verdict and its reason. | The check needs investigation: a long multi-step agent run, or claims that must be looked up. |
| LLM as a judge | A model reads the output against your criteria in one pass and returns a verdict with its reason. | Quality you can describe in words: faithfulness, tone, safety, instruction following, your own rules. |
| Code | Your Python or JavaScript runs in a sandbox. Same input, same result, no model call. | The answer is computable: valid JSON, a regex, BLEU or ROUGE, similarity, your business logic. | 
Agent as a judge is built for agents, so it judges the way a careful reviewer would: 
No variable mapping. Write {{trace}} , {{span}} , {{session}} , {{row}} or {{call}} in your rule, in plain words, and the judge receives that whole object. No columns to wire up. 

It reads the whole run. The judge walks the trace tree span by span to find the step that went wrong, instead of seeing one input and one output. 

It checks facts while it judges. Turn on web search, your knowledge bases, or your own tools over MCP , so a claim is checked against your docs, your database or the web. 

Choose how much context it gets : the mapped fields, the dataset row, the span, the whole trace, the whole session, or a call's transcript and recording. 

Long runs fit. Very long traces and conversations are compacted to fit the judge's context, and images and audio are kept intact. 

Pick the depth. Quick answers in one pass, Agent investigates in several steps, and Auto balances the two. Choose a short, long or custom write-up of the reason. 

Runs on your OpenAI, Anthropic, Bedrock or Vertex AI key, or on Future AGI's managed models. 

130+ built-in evals , including hallucination, groundedness, tool use, task completion, PII, toxicity, tone and JSON validity, or write your own in plain language or code. 

Pick the judge : Jev, TypeSafe's decision model, for typed verdicts (pass/fail, one category, or a score on your rubric) with probabilities, through your TypeSafe or OpenRouter key; Future AGI's Turing models* for text, image and audio; or your own model from OpenAI, Bedrock, Vertex AI, Azure or any endpoint. 

Composite evals : combine several evals, with weights, into one score and one threshold, for example faithful and on-tone and complete. 

Error localization : when an eval fails, it tells you which input caused it. 

Feedback : correct a result and rescore, so evals converge on what your team means by correct. 

Run them anywhere : on datasets, on live traces, on every simulated call, in CI on every pull request , or as guardrails in the gateway. 

Datasets : tables of test cases from files, production traces, Hugging Face, the SDK or generated data. Prompts and evals run on the rows and write their results back as new columns. 

Experiments : run several prompt, agent and model combinations on the same dataset, compare them side by side, and pick the winner. 

Annotations : queues where people review outputs, with labels, assignments, agreement between reviewers, and export back to a dataset. 

Simulate and test 
Try every change against realistic users before your real users meet it. A transcript can read like a pass while the agent got it wrong, so every test call is checked against what actually changed. 
Connect your agent : a code repository, an upload, or an agent running on Vapi, Retell AI, LiveKit or a phone number. 
It reads your agent and writes down what it's for, the tools it calls, the rules it must keep and the jobs it handles. Ask it questions or steer it in plain words. 
It builds a test world around your agent : a test copy of everything its tools touch, seeded with the records each scenario needs, so a tool call in a test really changes something. Never your live data. 
Simulated users play the scenarios , in text or voice, each with a persona: name, age, personality, language and accent. Run each scenario several times to catch answers that only fail sometimes. 
Every call is graded goal by goal against the world, plus any evals you add. An agent that says "your booking is cancelled" while the booking is still active fails. 
Debug failures reads the whole run and explains what went wrong, goal by goal. From there, one click starts Epoch . 
What the test world can hold: 
Every kind of tool. Built-in functions, HTTP APIs and MCP servers all answer from the test world, so the agent behaves exactly as it does in production. 
The apps your agent works in , such as a mailbox, a Slack workspace or a calendar, simulated with realistic content. 
The databases it needs. If your agent's code expects Postgres, MySQL, ClickHouse, MongoDB, Redis, Qdrant, RabbitMQ, NATS or MinIO, the builder provides it. 
More than one participant. Multi-player scenarios put several simulated people or agents in the same conversation. 
Scale. Up to 1,000 scenarios per build, several worlds running in parallel, and up to 20 repeats per scenario. 
Turn production sessions, calls, transcripts or dataset rows into scenarios, so the cases that went wrong last week become tests that run on every change. 

Improve 
Find a change that fixes the failures, and prove it before it ships. 
Epoch *: starts from a failing run and searches for a version of your agent that fixes the failing cases without breaking the passing ones. You decide what it may change (instructions, tools, settings or code) and its limits on cost and reply time. It proves the result on cases it never saw while searching. You read the diff and decide whether to ship it. 
Prompt optimization : improve a prompt on a dataset with GEPA, ProTeGi, PromptWizard, Bayesian search, meta-prompting or random search, and compare every trial with a diff. 

Gateway and guardrails 
Call any model through one endpoint, and check every request on the way. 
One API for every model : an OpenAI-compatible endpoint, written in Go. Native support for OpenAI, Anthropic, Gemini, Bedrock, Azure OpenAI and Cohere, plus any OpenAI-compatible provider, including models you host yourself. 
Routing and fallbacks : round-robin, weighted, lowest-latency, lowest-cost, adaptive or fastest-response routing, with retries, failover and circuit breakers. 
Guardrails : built-in scanners check requests and responses for PII, prompt injection, leaked secrets, unsafe tool use and more. Add Future AGI's Protect models* or plug in 15 vendors such as Lakera, Presidio and Llama Guard. Try rules in a playground first. 
Caching : exact and semantic caching, in memory, Redis or object storage. 
Keys, budgets and rate limits : separate keys for each app or team, with spend budgets and rate limits. 
Logs and analytics : every request logged with its cost, tokens, latency and your own properties, plus analytics, monitoring, sessions and webhooks. 
Shadow experiments : copy a share of live traffic to another model and compare cost, latency and quality before you switch. 
MCP and A2A : send your agents' tool calls and agent-to-agent traffic through the same gateway. 

Build 
Prompts : write prompt templates, version them, run them against real data and models, and watch them in production. 
Agent Playground : build a multi-step agent from prompt and agent nodes on a canvas, run it, and read what each step produced. 
Knowledge bases : upload your documents so prompts and evals can read from them. 
Falcon AI *: an agent inside the dashboard. Ask in plain language, for example "why did this trace fail?" or "build a dataset from these production traces", and it does the work. 
MCP server : use Future AGI from your editor or coding agent, for example to find and fix failing traces without leaving it. 
Workspaces and access : separate workspaces, members and roles for each team, with audit logs and SCIM for larger organizations. 
* Needs Future AGI Cloud, or an Enterprise license key on a self-hosted install. See Open source and your data . 
Works with your stack 
Future AGI uses open interfaces, so you keep the framework and models you already have: OpenTelemetry for traces, an OpenAI-compatible API for the gateway, and SQL on Postgres and ClickHouse for storage. 

| Integration | Languages | How it connects |
|---|---|---|
| OpenTelemetry | Any | Send OTLP traces from your app or collector. |
| Auto-tracing | Python | Start your app with fi-instrument . Most libraries with a traceAI package are traced with no code changes; a few need one setup call. |
| traceAI SDKs | Python, TypeScript, Java, Go, C# | Instrumentors in Python and TypeScript, client wrappers in Java, middleware in Go, and spans in C#. |
| LangChain and LangGraph | Python, TypeScript | traceai-langchain or @traceai/langchain |
| OpenAI and OpenAI Agents SDK | Python, TypeScript | traceai-openai , traceai-openai-agents |
| Anthropic and Claude Agent SDK | Python, TypeScript | traceai-anthropic , traceai-claude-agent-sdk |
| LlamaIndex | Python, TypeScript | traceai-llamaindex or @traceai/llamaindex |
| CrewAI, AutoGen, DSPy, PydanticAI, Google ADK | Python | One traceAI package each |
| Vercel AI SDK, Mastra | TypeScript | @traceai/vercel , @traceai/mastra |
| Agent Command Center | Any OpenAI-compatible client | Point your client's base URL at the gateway. |
| MCP server | Any MCP client | Use Future AGI from your editor or coding agent. |
| Vapi, Retell AI, LiveKit | Voice agents | Test them in Simulate where they run. |
| LiveKit, Pipecat | Python | Trace voice pipelines with traceai-livekit and traceai-pipecat . | 
Also supported: Pinecone, Weaviate, Chroma, LanceDB, Agno, Strands, Semantic Kernel, BeeAI, Cerebras, Vertex AI, SageMaker and more in traceAI . 
SDKs 
| Package | Install | What it is |
|---|---|---|
| traceAI | pip install fi-instrumentation-otel · npm i @traceai/fi-core | OpenTelemetry tracing for AI frameworks, with zero-code auto-tracing for Python |
| futureagi | pip install futureagi | Platform SDK: datasets, prompts, knowledge bases, evals |
| agent-learning-kit | pip install agent-learning-kit | Local testing, simulation and optimization for agents |
| agentcc | pip install agentcc · npm i @agentcc/client | Client SDKs for the gateway | 
All integrations → 
Self-host 

| | Standalone (default) | Distributed | Kubernetes |
|---|---|---|---|
| Install | ./bin/install | ./bin/install --distributed | Helm chart |
| Runs | one app container, Postgres, ClickHouse | one container per service, PeerDB, Kafka | the Distributed setup on Kubernetes 1.27+ |
| Resources | 2 vCPUs, 4 GB | 4+ vCPUs, 12–16 GB | about 4 CPUs and 8 GiB to try it | 
Choose before you add data: there is no supported way to move a Standalone install's data to Distributed or Helm later ( Switching ). If an install is enrolled in automatic updates, complete the safe handoff to manual operations before you stop or uninstall it. 
Every option, upgrades, air-gapped installs and troubleshooting: INSTALLATION.md , deploy/README.md and the self-hosting guide . 

Open source and your data 
The core is Apache 2.0. Code in directories named ee/ is under the Future AGI Enterprise License . On a self-hosted install, Error Feed, Insights, Instant eval, the Turing and Protect models and Epoch need an Enterprise license key that lists them, and Falcon AI needs an Enterprise plan; the Enterprise Edition reference has the details. Jev evals work in every edition with your own TypeSafe or OpenRouter key. See also NOTICE . 

Telemetry 
Self-hosted installs send deployment telemetry, on by default : one registration that includes the email addresses and email domains of the install's owner, admin and staff accounts , then usage counts on a schedule. No traces, prompts, completions, datasets or API keys, ever. To opt out, install with ./bin/install --no-telemetry or set FUTURE_AGI_TELEMETRY_DISABLED=true in .env ( config.telemetry=false on Helm). An opted-out install still sends one registration without email addresses; block api.futureagi.com to send nothing. Telemetry and outbound connections lists the exact payloads and every outbound connection. 
Support 
Finding an answer: 
The documentation covers every feature, with guides and cookbooks. Suggest edits to the docs on GitHub. 
The FAQ answers the most common questions. 
The MCP server lets your editor or coding agent look things up in your workspace. 
Support channels: 
Ask a question in GitHub Discussions or on Discord . Include code, screenshots and versions so we can help faster. 
Report a bug or request a feature with the issue templates . 
Cloud account or billing: email support@futureagi.com . 
Security: report vulnerabilities privately as described in SECURITY.md . 
Service status: status.futureagi.com . 
Contributing 
Contributions are welcome: 
Read CONTRIBUTING.md to set up a development environment, then pick a good first issue . 
Comment on issues , and share ideas in Discussions . 
See what's next on the public roadmap , in releases and in the changelog . 
Follow along on X , LinkedIn , YouTube and the blog . 
Star history 
If Future AGI helps your agent get better, a ⭐ helps other developers find it.
