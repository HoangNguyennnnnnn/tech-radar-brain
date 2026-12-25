---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Thysrael/Horizon
---

# Thysrael/Horizon

> Nguồn: https://github.com/Thysrael/Horizon

📡 Your own AI-powered news radar. Generates daily briefings in English & Chinese. | 用 AI 构建你专属的新闻雷达 
https://www.horizon1123.top 
🌅 Horizon 
Enjoy the News itself. Leave others to Horizon 

📡 Your own AI-powered news radar. Generates daily briefings in English & Chinese. | 构建你专属的 AI 新闻雷达 
📖 Live Demo · ✨ What's New · 📋 Configuration Guide · 💬 QQ Group · 简体中文 · 日本語 

Screenshots 

| Ranked Daily Briefing | Context, Summary & Discussion |
|---|---| 
More Screenshots 

| Terminal Output | Feishu Notification |
|---|---|
| Email Delivery | WeChat Delivery | 
What's New 
v2.0.0 — Custom Processing Profiles 
All releases → · Changelog 
Why Horizon? 
Good reads are scattered across feeds, forums, and timelines, while your attention is finite. Horizon collects, filters, and deduplicates them, then brings the worthwhile ones to you with context and community discussion. 
Your taste shapes both what you read and what you want out of it. Breaking news calls for "why it matters"; an engineering deep dive calls for "what I can use." Horizon's Processing Profiles give each kind of content its own scoring rubric and output structure, so your daily briefing reads like it was handpicked for you. 
📡 Bring Your Sources Together — Follow RSS, Hacker News, Reddit, Telegram, X, GitHub, financial news, and more in one place. 
🎯 Decide What's Worth Reading — Define custom 0–10 rubrics with profiles, set individual score cutoffs, and merge repeated coverage per profile. 
🧩 Give Every Read the Right Treatment — Customize summaries, background, solutions, or takeaways with plain Markdown prompts and JSON block definitions. 
💬 Go Beyond the Headline — Pull in past-briefing context ( history_search ), web background, and community discussion where they add clarity. 
⚖️ Make Room for All Your Interests — Cap total digest length and per-category or per-profile quotas so one noisy topic doesn't crowd out the rest. 
📬 Read Where You Already Are — Generate multilingual Markdown briefings, publish to GitHub Pages, or push to email, WeChat, and webhooks. 
One Briefing, Different Ways to Read 
A profile is a reusable set of editorial rules: what belongs, what's worth keeping, and what to write. 

| What you follow | Built-in profile | What you get |
|---|---|---|
| Technology news | tech-news | Concrete events and background, with past coverage, impact, and community discussion when useful |
| Engineering deep dives | tech-blog | Problem background, solution, and transferable takeaways |
| Financial news | finance-news | Market/company summary and background, with direct impact when useful |
| AI creator material | ai-creator | Summary, with timely hooks and content angles when useful |
| Flight simulation | flightsim-news | Releases and background, with what it means for simmers and community discussion | 
Pin a profile to a source, pass a candidate list, or let AI choose automatically. Want your own criteria? Copy a profile folder and edit Markdown—no Python changes required. Customize a profile → 
How It Works 

Profiles define editorial treatment; config.json holds your personal preferences. Each collected item routes to one profile, goes through scoring, threshold filtering, topic deduplication, and quota balancing, and is then enriched into localized blocks grouped by profile. Run the full pipeline via the CLI, or invoke individual stages from an AI assistant via MCP ( client setup ). 
Supported Sources 

| Source | What it fetches | Comments |
|---|---|---|
| Hacker News | Top stories by score | Yes (top N comments) |
| RSS / Atom | Any RSS or Atom feed (with optional full-text extraction) | — |
| Reddit | Subreddits + user posts | Yes (top N comments) |
| Telegram | Public channel messages | — |
| Twitter / X | User timelines + keyword searches (Apify) | Yes (top N replies) |
| GitHub | User events & repo releases | — |
| OpenBB | Financial company news by watchlist/provider | — |
| GDELT | News matching a search query | — |
| Google News | News search via RSS | — | 
Delivery Channels 

| Channel | What it does |
|---|---|
| Markdown Archive | Writes localized daily briefings to data/summaries/ |
| GitHub Pages Daily Site | Copies generated Markdown into docs/ so GitHub Pages publishes a daily-updated briefing site |
| Email Subscription | Sends briefings to subscribers and handles subscribe/unsubscribe mail via SMTP/IMAP |
| Webhook Notification | Pushes success or failure cards to Feishu/Lark, DingTalk, Slack, Discord, or custom endpoints |
| WeChat Notification | Delivers briefings through iLink Bot after QR login and an initial message from you (WeChat reply limits apply) | 
Quick Start 
Option A: Set Up with an AI Assistant (Agent Skill) 
With Node.js 22.20+, install the Horizon skill for Claude Code, Codex, OpenCode, or OpenClaw: 
npx skills add Thysrael/Horizon --skill horizon -g Setup and usage · Download Skill ZIP 
Then ask your assistant to install Horizon, configure your sources, or draft a custom profile. 
Option B: CLI in 3 Steps 
1. Install (Python 3.11.5+, uv recommended) 
git clone https://github.com/Thysrael/Horizon.git
cd Horizon
uv sync 2. Configure 
uv run horizon-wizard The interactive wizard asks about your interests (e.g. "LLM inference" , "嵌入式" , "web security" ) and generates data/config.json . Eligible ChatGPT subscribers can choose openai-chatgpt via Sign in with ChatGPT without an OpenAI API key. See Interactive Wizard for options. 
3. Run 
uv run horizon [OPTIONS] 
| Option | Default | Description |
|---|---|---|
| --hours N | 24 | Fetch from last N hours |
| -d , --data-dir PATH | data | State directory (summaries, subscribers, and default /config.json ) |
| -c , --config PATH | /config.json | Config file path (without changing the state directory) |
| -l , --log-level LEVEL | WARNING | Logging level ( DEBUG / INFO / WARNING / ERROR / CRITICAL ) | 
Generated briefings are saved to data/summaries/ (or <data-dir>/summaries/ ). See Configuration Paths for custom path setups. To schedule automated runs with GitHub Actions, configure and rename .github/workflows/daily-summary.yml.disabled to daily-summary.yml . 
Docker & Optional Extras (OpenBB, pip, Dev) Docker 
git clone https://github.com/Thysrael/Horizon.git
cd Horizon

# Optional: build with comma-separated extras before the first run
docker compose build --build-arg EXTRAS=openbb horizon

# Run
docker compose run --rm horizon [OPTIONS] Full-text extraction with trafilatura is included in the base install. The twitter extra requires a Playwright browser and system packages not installed in the default Dockerfile . 
Optional Python Extras & pip 
# OpenBB financial-news source
uv sync --extra openbb

# If openbb pulls packages without prebuilt wheels on your machine:
uv pip install --only-binary=:all: openbb openbb-benzinga

# Test & development dependencies (pytest)
uv sync --extra dev

# Editable install with pip
pip install -e . Manual Configuration & Balanced Digest Example cp .env.example .env # Add your API keys
cp data/config.example.json data/config.json # Customize your sources Minimal data/config.json : 
{
"ai": {
"provider": "openai",
"model": "gpt-5.6-sol",
"api_key_env": "OPENAI_API_KEY"
},
"sources": {
"rss": [
{
"name": "Simon Willison",
"url": "https://simonwillison.net/atom/everything/",
"profile": "tech-news"
}
]
},
"processing": {
"profiles_dir": "profiles",
"default_profile": "tech-news",
"profile_settings": {
"tech-news": {
"threshold": 7.0,
"topic_dedup": true
}
}
}
} api_key_env is the name of an environment variable, not the secret itself. Put the real key in .env (e.g. OPENAI_API_KEY=sk-your-key ). For Gemini, set "provider": "gemini" , "model": "gemini-2.0-flash" , and "api_key_env": "GOOGLE_API_KEY" . 
Any string in data/config.json can reference environment variables via ${VAR_NAME} (useful for ai.base_url , private RSS URLs, webhook endpoints, or custom headers). 
Set "profile" on a source to use it directly, omit it (or set "auto" ) to match against all profiles, or pass an array like ["tech-news", "finance-news"] to match among selected candidates. 
Balanced digest quotas (optional): cap total items and prevent a single high-volume category or profile from dominating the briefing (applied after profile filtering and before enrichment): 
{
"digest": {
"max_items": 20,
"category_groups": {
"ai": {
"limit": 5,
"categories": ["ai-news", "ai-tools", "machine-learning"]
},
"finance": {
"limit": 5,
"categories": ["finance", "business", "equities"]
}
},
"default_group": "other",
"default_group_limit": 3
}
} For the full reference, see the Configuration Guide . 
Documentation 

| Guide | Description |
|---|---|
| Configuration | AI providers, model fallback, sources, profiles, quotas, email, webhook, WeChat, Pages, and MCP setup |
| Processing Profiles | Built-in profiles, custom prompts, routing rules, runtime preferences, blocks, and tools |
| Upgrading to 2.0 | Step-by-step migration guide from pre-profile ( 1.x ) configurations |
| Scoring | How Horizon evaluates and ranks items on a 0–10 scale |
| Scrapers | Source scraper details and extension notes |
| Extractors | Full-text article extraction ( trafilatura , Firecrawl, Outcrawl, SpecStream) |
| MCP Tools | Tool reference for MCP-compatible clients |
| Agent Skill | Use an AI assistant to configure, run, customize, schedule, and extend Horizon | 
Supported By 
Horizon is an open-source project maintained in spare time. If you'd like to support the project or be listed here, feel free to open an issue or email me . 

| Supporter | Details |
|---|---|
| | Thanks to Modelflare for sponsoring this project! Modelflare: Full strength, stable, nothing watered down. Global SOTA models at a lower cost. Operated by US-based Havenbyte LLC, Modelflare supports GPT, Claude, Gemini, Grok, and other leading models through common compatible protocols, plus 40+ image and video models. Cache compensation is a highlight: selected OpenAI groups (price-first, stable, and premium) guarantee daily cache hit rates of 65%, 75%, or 85%, and if eligible requests fall short, Modelflare refunds the difference, visible on the usage dashboard after settlement. Special offers: a single top-up of US$20 unlocks the GPT discount group at a 0.015x price multiplier, and a single top-up of US$50 unlocks the Claude discount group at a 0.03x multiplier. Register via this exclusive link to get started. |
| | Compshare currently supports Horizon. Compshare is UCloud's AI cloud platform, offering cost-effective monthly and pay-as-you-go domestic model agent plans starting from RMB 49/month, as well as stable officially relayed overseas models. It supports Claude Code, Codex, and API usage, with enterprise-grade high concurrency, 24/7 technical support, and self-service invoicing. Register through their link to receive a free RMB 5 trial credit. |
| | OfoxAI is a unified AI API platform bringing together text, image, and video models from multiple providers. With OpenAI-compatible endpoints and native Anthropic and Gemini interfaces, developers can access models for AI applications, agents, and content creation through one platform. Explore OfoxAI models and APIs → |
| | Thanks to AstraFlow for sponsoring Horizon! AstraFlow is UCloud's model platform, bringing together 200+ leading AI models and video generation models for text and video creation in one place. It offers per-key billing and detailed usage records. Exclusive offer for Horizon users: claim RMB 50 in compute credits to try model APIs and content creation. |
| | APIXO AI : All-in-One AI Video Maker & Multimodal Creation Platform Create 4K cinematic videos and high-fidelity visuals easily on the web, or scale via robust enterprise APIs. 🔥 Seedream 5.5 Text-to-Image API: 30% OFF official rate, from $0.014/image! Seamlessly integrated with Seedance 2.5 video generation. 👉 Explore APIXO Black Friday Deals & Free Credits → | 
Community 
Join the Horizon user and developer QQ group to share sources, profiles, and deployment tips. 

QQ group: 1106121909 
Scan with QQ or search the group number to join. 
Community Projects 
Projects built around Horizon by its users, maintained by their own authors: 
MastHead : a local web console for Horizon. Create and edit domains, run the pipeline stage by stage, and see why each story was kept, merged, or dropped. 
Hovq : an Android companion for self-hosted Horizon. Connects to your VPS over SSH, installs Horizon on Ubuntu Server 24.04 LTS or Debian 12, manages sources and schedules, and notifies you when a new digest is ready. 
Share Sources 
Found a high-signal RSS feed, subreddit, GitHub repo, or Telegram channel worth following? Share it with the community at horizon1123.top . 
Contributing 
Contributions—including custom profiles, scrapers, extractors, and bug fixes—are welcome. See CONTRIBUTING.md for guidelines. 
Acknowledgements 
Special thanks to LINUX.DO for providing a promotion platform. 
Special thanks to HelloGitHub for valuable guidance and suggestions. 
Special thanks to AIGC Link for the promotions on XiaoHongShu. 
License 
MIT
