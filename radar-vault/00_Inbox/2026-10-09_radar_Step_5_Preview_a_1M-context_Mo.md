---
type: rss-capture
created: 2026-10-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://openrouter.ai/stepfun/step-5-preview
published: "Thu, 08 Oct 2026 16:20:20 +0000"
---

# Step 5 Preview, a 1M-context MoE from StepFun, shows up on OpenRouter

> Nguồn: https://openrouter.ai/stepfun/step-5-preview · 📅 Thu, 08 Oct 2026 16:20:20 +0000

StepFun: Step 5 Preview 
 
 stepfun / step-5-preview 
 
 
 Compare 
 
 Step 5 Preview is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture (27B active / 600B total parameters). It performs strongly in software engineering and professional knowledge work, with particular strength in finance. 
 It is designed for extended tasks that span large codebases and documents, using tools and refining results over multiple steps. 
 
 
 
 Modalities 
 
 
 
 
 
 
 In / Out Price 
 
 $1 / $2.70 per 1M 
 
 Context 
 
 1.0M 
 
 Released 
 
 Oct 8, 2026 
 
 
 
 
 
 
 
 Compare 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Providers 
 
 
 This model is hosted by one provider. OpenRouter forwards every request to it directly — no routing decisions to make. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Pricing 
 
 
 The average price customers actually pay for this model, next to the prices providers post. Caching and discounts mean the price actually paid is often well below the listed one. 
 
 
 Performance 
 
 
 Throughput is how fast the model writes (tokens per second — higher is better). Latency is total round-trip time (lower is better). TTFT is time-to-first-token — how long before you see anything appear (lower is better). 
 
 
 Uptime 
 
 
 Uptime is the percentage of the past 3 days that at least one provider was responding to requests. Availability is the percentage of time that inference was successfully served. OpenRouter continuously monitors and uses the next-best provider when one returns an error. 
 
 
 Apps 
 
 
 Public apps that send the most traffic to this model. Good signal for what real production workloads look like — and a hint at which use cases this model is best suited for. 
 
 
 Activity 
 
 
 Token volume and request traffic to this model over time. 
 
 
 API 
 
 
 Drop-in code to call this model. OpenRouter's API is OpenAI-compatible — most SDKs work by just swapping the base URL. The only thing that changes between models is the model slug below. 
 
 
 Explore more models 
 AI Models with Vision: Multimodal LLMs for Image Understanding Collection AI Model Rankings Ranking 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Reasoning effort Latency / throughput 
 
 
 
 
 
 
 
 
 $1.00 $2.70 $0.05 3.50 s 77 tps 
 
 
 
 
 100.00% 
 
 
 
 
 
 
 Throughput 
 
 77 tok/s 
 P50 , best across providers 
 
 Latency 
 
 3.50 s 
 P50 , best provider 
 
 
 Reasoning effort 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Uptime (3d) The model was reachable. Request routed to a provider. 
 
 99.99% 
 
 Availability (3d) The model returned inference from any provider. Errors and empty responses count against it. 
 
 99.73% 
 
 
 Availability over the last 3 days 
 Last 72 hours 
 Availability 99.73% 
 3 Days Ago 2 Days Ago Yesterday Now 
 
 
 
 Availability over the last 24 hours 
 
 
 
 
 
 
 
 OpenRouter Availability 
 
 99.76% 
 
 
 
 
 
 When an error occurs in an upstream provider, we can recover by routing to another healthy provider, if your request filters allow it. You can access per-provider uptime data programmatically through the Endpoints API . Learn more about our load balancing and customization options. 
 
 
 
 1 . 
 
 
 
 
 OpenClaw OpenClaw is an open-source AI agent that connects to your messaging apps and takes real actions on your behalf, from running commands and browsing the web to managing files and sending emails. 
 
 
 313B tokens 
 
 
 2 . 
 
 
 
 
 Hermes Agent Hermes Agent is an open-source, self-improving AI agent by Nous Research that runs persistently with memory across sessions, and builds reusable skills from experience. It comes with 40+ built-in tools, including web search, browser automation, and vision, plus scheduled automations and subagents. 
 
 
 43.7B tokens 
 
 
 3 . 
 
 
 
 
 Cline Cline is an open-source AI coding agent that lives inside your IDE, autonomously exploring your codebase, editing files, running terminal commands, and using browser automation. 
 
 
 31.5B tokens 
 
 
 4 . 
 
 
 
 
 Nous Research API Nous Research is an AI research team focused on advancing open-source AI. 
 
 
 10.9B tokens 
 
 
 5 . 
 
 
 
 
 Kilo Code Kilo Code is an open-source AI coding agent that works across VS Code, JetBrains, and CLI to help developers ship code faster with agentic workflows. 
 
 
 4B tokens 
 
 
 
 
 
 
 
 
 
 Frequently asked questions 
 
 
 
 Step 5 Preview is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture (27B active / 600B total parameters). It performs strongly in software engineering and professional knowledge work, with particular strength in finance. It is designed for extended tasks that span large codebases and documents, using tools and refining results over multiple steps. 
 
 
 
 
 Step 5 Preview costs $1.00/M input tokens and $2.70/M output tokens, with separate rates for Cache Read at $0.05/M tokens. 
 
 
 
 
 Step 5 Preview has a 1,000,000 token context window. It supports up to 64,000 completion tokens. 
 
 
 
 
 Yes. Step 5 Preview accepts tools for function calling. It also supports structured outputs via a JSON schema in response_format . 
 
 
 
 
 Step 5 Preview accepts text, images, and video as input and returns text. 
 
 
 
 
 Step 3.7 Flash and Step 3.5 Flash are other text models from StepFun. 
 
 
 
 
 Step 5 Preview was released on October 8, 2026. 
 
 
 
 
 
 
 
 More models from stepfun 
 Step 3.7 Flash 
 Step 3.7 Flash is StepFun's latest high-efficiency multimodal Mixture-of-Experts model. It pairs a 196B-parameter language backbone with a vision encoder for native image and video understanding, activating roughly 11B parameters per token. The model supports a 256K context window and exposes selectable reasoning levels (high/medium/low), letting callers trade off speed, cost, and depth of reasoning. 
 Designed for coding, agentic workflows, structured outputs, and long-context productivity tasks. 
 
 Text 262K context $0.20 / $1.15 
 
 Step 3.5 Flash 
 Step 3.5 Flash is StepFun's most capable open-source foundation model. Built on a sparse Mixture of Experts (MoE) architecture, it selectively activates only 11B of its 196B parameters per token. It is a reasoning model that is incredibly speed efficient even at long contexts. 
 
 Text 262K context $0.10 / $0.30
