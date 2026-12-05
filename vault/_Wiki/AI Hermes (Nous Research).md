---
type: entity
aliases:
- Hermes
- AI Hermes
- Nous Research
source_count: 3
sources:
- 2026-06-21_httpsrawgithubusercontentcomnousresearch
- 2026-06-21_SOTA_RAG_Variants_Overview
- 2026-07-12_tekniumOpenHermes-25_Datasets_at_Hugging
status: review
summary: Hệ sinh thái mô hình + công cụ AI mã nguồn mở, không kiểm duyệt của Nous
  Research.
tags:
- type/entity
updated: '2026-12-06'
---

**AI Hermes** là hệ sinh thái mô hình và công cụ trí tuệ nhân tạo mã nguồn mở được phát triển bởi **Nous Research**, với sứ mệnh mang các giải pháp AI tiên tiến, không bị kiểm duyệt và có khả năng tự cải thiện đến với cộng đồng.

Hệ sinh thái AI Hermes được xây dựng vững chắc dựa trên **3 trụ cột chính**:

1. **Dữ liệu nền tảng**: [[OpenHermes (Dataset)]] — Tập [[Synthetic Data|dữ liệu tổng hợp]] (synthetic dataset) quy mô lớn (ví dụ OpenHermes-2.5 với 1 triệu dòng mẫu) được sử dụng để huấn luyện các mô hình ngôn ngữ đạt hiệu năng vượt trội.
2. **Dòng mô hình ngôn ngữ**: [[Hermes 3 (LLM)]] — Dòng [[Large Language Model]] tinh chỉnh hiệu năng cao, hỗ trợ khả năng suy luận phức tạp.
3. **Hệ thống tác nhân tự trị**: [[Hermes Agent]] — [[AI Agent|Tác nhân AI]] có khả năng tự học hỏi, tích lũy kỹ năng và vận hành linh hoạt trên nhiều hạ tầng khác nhau.

## Liên kết hệ sinh thái
* [[Awesome LLM Knowledge Bases]]
* [[Agentic RAG]]
* [[Hugging Face]]
* [[A-MEM (Agentic Memory)]]

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

**The self-improving [[AI Agent]] built by [Nous Research](https://nousresearch.com).** It's the only agent with a built-in learning loop — it creates skills from experience, improves them during use, nudges itself to persist knowledge, searches its own past conversations, and builds a deepening model of who you are across sessions. Run it on a $5 VPS, a GPU cluster, or serverless infrastructure that costs nearly nothing when idle. It's not tied to your laptop — talk to it from Telegram while it works on a cloud VM.

Use any model you want — [Nous Portal](https://portal.nousresearch.com), [OpenRouter](https://openrouter.ai) (200+ models), [NovitaAI](https://novita.ai) (AI-native cloud for Model API, Agent Sandbox, and GPU Cloud), [[[NVIDIA]] NIM](https://build.[[NVIDIA|nvidia]].com) (Nemotron), [Xiaomi MiMo](https://platform.xiaomimimo.com), [z.ai/GLM](https://z.ai), [Kimi/Moonshot](https://platform.moonshot.ai), [MiniMax](https://www.minimax.io), [Hugging Face](https://huggingface.co), OpenAI, or your own endpoint. Switch with `hermes model` — no code changes, no lock-in. A real terminal interface Full TUI with multiline editing, slash-command autocomplete, conversation history, interrupt-and-redirect, and streaming tool output. Lives where you do Telegram, Discord, Slack, WhatsApp, Signal, and CLI — all from a single gateway process. Voice memo transcription, cross-platform conversation continuity. A closed learning loop Agent-curated memory with periodic nudges. Autonomous skill creation after complex tasks. Skills self-improve during use. FTS5 session search with LLM summarization for cross-session recall. Honcho dialectic user modeling. Compatible with the agentskills.io open standard. Scheduled automations Built-in cron scheduler with delivery to any platform. Daily reports, nightly backups, weekly audits — all in natural language, running unattended. Delegates and parallelizes Spawn isolated subagents for parallel workstreams. Write Python scripts that call tools via RPC, collapsing multi-step pipelines into zero-context-cost turns. Runs anywhere, not just your laptop Six terminal backends — local, Docker, SSH, Singularity, Modal, and Daytona. Daytona and Modal offer serverless persistence — your agent's environment hibernates when idle and wakes on demand, costing nearly nothing between sessions. Run it on a $5 VPS or a GPU cluster. Research-ready Batch trajectory generation, trajectory compression for training the next generation of tool-calling models. ---

# Run verification
$uv = "$env:LOCALAPPDATA\hermes\bin\uv.exe"
$ver = (& $uv --version).Split(' ')[1]
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$zip = "$env:TEMP\uv.zip"
Invoke-WebRequest "https://github.com/astral-sh/uv/releases/download/$ver/uv-x86_64-pc-windows-msvc.zip" -OutFile $zip -UseBasicParsing
gh attestation verify $zip --repo astral-sh/uv
Expand-Archive $zip "$env:TEMP\uv_x" -Force
(Get-FileHash "$env:TEMP\uv_x\uv.exe").Hash -eq (Get-FileHash $uv).Hash
```

**To whitelist Hermes:**
- **Windows Defender:** Run PowerShell as Admin → `Add-MpPreference -ExclusionPath "$env:LOCALAPPDATA\hermes\bin"`
- **Bitdefender:** Add an exception in the Bitdefender console (Protection > Antivirus > Settings > Manage Exceptions)
- Whitelist the **folder**, not the file hash — Hermes updates `uv` and the hash changes every version

For more context, see the upstream Astral reports: [astral-sh/uv#13553](https://github.com/astral-sh/uv/issues/13553), [astral-sh/uv#15011](https://github.com/astral-sh/uv/issues/15011), [astral-sh/uv#10079](https://github.com/astral-sh/uv/issues/10079).

| Action | CLI | Messaging platforms |
| ------------------------------ | --------------------------------------------- | -------------------------------------------------------------------------------- |
| Start chatting | `hermes` | Run `hermes gateway setup` + `hermes gateway start`, then send the bot a message |
| Start fresh conversation | `/new` or `/reset` | `/new` or `/reset` |
| Change model | `/model [provider:model]` | `/model [provider:model]` |
| Set a personality | `/personality [name]` | `/personality [name]` |
| Retry or undo the last turn | `/retry`, `/undo` | `/retry`, `/undo` |
| Compress context / check usage | `/compress`, `/usage`, `/insights [--days N]` | `/compress`, `/usage`, `/insights [days]` |
| Browse skills | `/skills` or `/ ` | `/ ` |
| Interrupt current work | `Ctrl+C` or send a new message | `/stop` or send a new message |
| Platform-specific status | `/platforms` | `/status`, `/sethome` |

| Section | What's Covered |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [Quickstart](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart) | Install → setup → first conversation in 2 minutes |
| [CLI Usage](https://hermes-agent.nousresearch.com/docs/user-guide/cli) | Commands, keybindings, personalities, sessions |
| [Configuration](https://hermes-agent.nousresearch.com/docs/user-guide/configuration) | Config file, providers, models, all options |
| [Messaging Gateway](https://hermes-agent.nousresearch.com/docs/user-guide/messaging) | Telegram, Discord, Slack, WhatsApp, Signal, Home Assistant |
| [Security](https://hermes-a

## Links
- https://alphaxiv.org/abs/2407.21059 (Modular RAG)
- https://alphaxiv.org/abs/2501.09136 ([[Agentic RAG]])
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 ([[Stable-RAG]])
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])

Auto-converted to Parquet Duplicate 
 Subset (1) default · 1M rows 
 Split (1) 
 train · 1M rows

[
 {
 "from": "human",
 "value": "Every day, a tree drops 7 leaves. How many leaves would it drop in a month of February in a non-leap year? Include your logic.",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "Here's the logic behind this:\n\n1. We know that February has 28 days in a non-leap year....

[
 {
 "from": "human",
 "value": "A man claims he can predict the outcome of a dice roll with 90% accuracy. If he predicts correctly on his first attempt, what is the probability that he actually has the ability to predict dice rolls with 90% accuracy? Assume there's a 1% chance that someone can have this abilit...

[
 {
 "from": "human",
 "value": "A jar contains 4 red marbles, 3 blue marbles, and 2 green marbles. What is the probability of not drawing a red marble when picking one out randomly?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "The probability of NOT drawing a red marble is found by subtractin...

[
 {
 "from": "human",
 "value": "In a class of 30 students, 12 play soccer, 14 play basketball, and 16 play volleyball. It is known that 5 students play both soccer and basketball, 6 students play both soccer and volleyball, and 7 students play both basketball and volleyball. If 3 students play all three sports...

[
 {
 "from": "human",
 "value": "A rectangular garden measures 20 meters by 15 meters. What is the area of the garden in square feet? (1 meter = 3.28084 feet)",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "To find the area of the garden in square feet, we first need to convert the measurements f...

[
 {
 "from": "human",
 "value": "A city is planning to construct a new sports complex that includes a stadium, an indoor arena, and multiple outdoor fields. The construction budget is $150 million, with 40% allocated for the stadium, 30% for the indoor arena, and the remaining 30% for the outdoor fields. Calcul...

[
 {
 "from": "human",
 "value": "A company has a budget of $10,000 for employee bonuses. If they want to give each employee an equal bonus, but must first deduct a 5% administrative fee from the budget, how much will each employee receive if there are 20 employees?",
 "weight": null
 },
 {
 "from": "gpt...

[
 {
 "from": "human",
 "value": "A store sells apples for $1.50 per pound. If a customer buys 4 pounds of apples and pays with a $20 bill, how much change will they receive?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "First, let's find out how much the apples cost:\n\nCost of apples = Price p...

[
 {
 "from": "human",
 "value": "Generate a list of 40 words that start with 're'.",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "1. Reveal\n2. Remember\n3. Return\n4. Review\n5. Revise\n6. Reflect\n7. Remove\n8. Renew\n9. Recycle\n10. Regret\n11. Redo\n12. Replace\n13. Repair\n14. Replicate\n15...

[
 {
 "from": "human",
 "value": "Mr. Brown has two sons, Sam and Tim. He gives each of them an envelope containing $50 before leaving for work. While he's away, Sam spends his money on video games, while Tim saves his. Their sister, Lisa, secretly takes $20 from Tim's envelope and uses it to buy a gift for her ...

[
 {
 "from": "human",
 "value": "A rectangular garden has a length of 25 meters and a width of 10 meters. If the owner wants to increase the area by 50% by only increasing the length, what will be the new length?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "First, let's calculate the current a...

[
 {
 "from": "human",
 "value": "Alice can paint a room in 5 hours, while Bob can do it in 7 hours. If they start painting together at 9 AM, what time will they finish painting the room?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "To solve this problem, we need to determine their combined wor...

[
 {
 "from": "human",
 "value": "A store sells two types of products: Product A and Product B. The store has a 60% profit margin on Product A and a 40% profit margin on Product B. If the store sells $10,000 worth of Product A and $15,000 worth of Product B in a month, what is the total profit for that month?",
...

[
 {
 "from": "human",
 "value": "A company has a starting budget of $10,000 and spends $200 per day on expenses. After how many days will the company have spent half of its initial budget?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "First, let's determine what half of the initial budget is:\n...

[
 {
 "from": "human",
 "value": "A company has 500 employees. If the average salary of an employee is $40,000 per year and the company spends an additional 25% on benefits for each employee, what is the total annual cost to the company for salaries and benefits?",
 "weight": null
 },
 {
 "from": "gpt",
...

[
 {
 "from": "human",
 "value": "John can paint a house in 5 hours. Mary can do it in 4 hours. If they work together, how long will it take them to paint the house?",
 "weight": null
 },
 {
 "from": "gpt",
 "value": "To solve this problem, we need to determine their combined painting rate:\n\n1. John...

[
 {
 "from": "human",
 "value": "A train leaves from Station A at 8:00 AM traveling at 60 miles per hour towards Station B. Another train leaves from Station B at 9:00 AM traveling at 90 miles per hour towards Station A. If the distance between the two stations

## Liên quan
- [[Hermes 3 (LLM) — Bảng số liệu (nguồn)]]
- [[Hermes 3 8B]]
- [[OpenHermes-2.5 Dataset và Cấu trúc Dữ liệu Tổng quan]]
- [[Cài đặt và Triển khai Hermes Agent]]
- [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]
- [[Phân tích Bài toán và Dữ liệu Định lượng trong OpenHermes-2.5]]
- [[OpenClaw Migration]]
- [[Hermes Agent Commands]]