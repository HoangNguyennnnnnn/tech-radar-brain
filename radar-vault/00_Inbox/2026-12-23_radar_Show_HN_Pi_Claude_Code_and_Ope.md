---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/day50-dev/unrefuse
published: "Tue, 22 Dec 2026 03:39:25 +0000"
---

# Show HN: Pi, Claude Code and OpenCode plugin that switches when you hit refusals

> Nguồn: https://github.com/day50-dev/unrefuse · 📅 Tue, 22 Dec 2026 03:39:25 +0000

Branches Tags 

Open more actions menu 

Latest commit 

History 
28 Commits 
28 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| core | core | core | | |
| docs | docs | docs | | |
| hooks | hooks | hooks | | |
| opencode | opencode | opencode | | |
| pi | pi | pi | | |
| test | test | test | | |
| .gitignore | .gitignore | .gitignore | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| package.json | package.json | package.json | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Your model said no. Ask another one. Automatically. 

unrefuse spots refusals, asks where to retry, and reruns the turn there. It works in pi , opencode , and Claude Code . 
Install 

pi 
pi install git:github.com/day50-dev/unrefuse 
opencode (2.6+) 
opencode plugin add github:day50-dev/unrefuse 
Claude Code 
claude plugin install unrefuse --marketplace day50-dev/unrefuse 
Claude Code only talks to Anthropic, and already offers its own Opus 5.6 → 5.5 fallback. When that's declined or refused too, you get a toast and /elsewhere , which sends the request to OpenRouter, DeepSeek, OpenAI, or any OpenAI-compatible URL ( OPENROUTER_API_KEY , DEEPSEEK_API_KEY , OPENAI_API_KEY , or UNREFUSE_BASE_URL + UNREFUSE_MODEL ). The other model answers without tools. /elsewhere openrouter/qwen/qwen3-coder picks a model. 
pi and opencode need no config. They offer every model you already have. 
Autopilot 

Set UNREFUSE_AUTO=1 , or pick Don't ask again in the picker ( /elsewhere auto in Claude Code). Refusals then switch on their own, down the list, until something answers. 
Note: your request goes to another company. Use it for over-refusals, not for things every provider bans; that's how accounts get flagged. 
Switching costs one uncached resend of your context, and the estimate is shown before you choose. You stay on the new model afterward. 
How 

A provider safety stop (Anthropic's refusal , OpenAI's content_filter , Gemini's SAFETY) counts right away, even mid-answer. 
Otherwise a free regex flags replies that look like refusals, and a cheap model reads only the reply to confirm. 
You pick a model. The refusal is dropped from context and the turn reruns there. 
Refused again? You're asked again, with the next model up. It keeps going until one answers or every model has had a turn, and it never retries a model. 
Notes 

npm test (Node 24+, no deps). Found a misclassified reply? Add it to test/fixtures/replies.ts . See CONTRIBUTING . 
Please check out my free tool for learning complex ideas at https://saseo.app . Free tokens, free access, no telemetry and no signup needed. Thanks. Happy Holidays! 
MITNC-1.0 

About 
Pi, Claude Code and OpenCode plugin that automates switching when you hit refusals, with an optional confirmation. 
Resources 
Readme 
License 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Activity 
Custom properties 

Stars 
62 stars 
Watchers 
1 watching 
Forks 
1 fork 

Report repository 

Releases 

Packages 

Contributors 

Languages
