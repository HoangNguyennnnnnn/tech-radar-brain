---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/simon-willison-demos-llm-cli-reasoning-and-openai-endpoint-features?utm_source=rss
published: "Mon, 07 Dec 2026 23:57:32 GMT"
---

# Simon Willison demos LLM CLI reasoning and OpenAI endpoint features

> Nguồn: https://digestai.news/story/simon-willison-demos-llm-cli-reasoning-and-openai-endpoint-features?utm_source=rss · 📅 Mon, 07 Dec 2026 23:57:32 GMT

LLM 0.32 added reasoning support, displaying tokens as grey text on standard error 
New `llm openai endpoint` command runs prompts against any OpenAI-compatible API via uvx 
datasette-llm plugin gained an interface to manage available models and their purposes 
Simon Willison published a video for his Datasette Advent calendar series on 7th December 2026, focusing on the LLM command-line tool. He highlights two major features introduced in LLM 0.32 in August: reasoning support and the llm openai endpoint command. The reasoning feature allows the tool to display reasoning tokens from models as grey text on standard error, which are also logged and accessible via the Python API. The endpoint command lets users run prompts against any OpenAI-compatible API in a single line, using uvx to avoid installing LLM first. Willison demonstrates this by running a local Qwen 4 35B-A3B model via llama-server to describe a photograph of pelicans. The video also showcases a new interface in the datasette-llm plugin, which he added to manage which models are available within LLM for specific purposes. This update expands the utility of the Datasette ecosystem for managing local and remote AI models. 
Sources: Simon Willison
