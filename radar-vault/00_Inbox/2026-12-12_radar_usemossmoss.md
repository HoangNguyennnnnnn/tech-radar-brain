---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/usemoss/moss
---

# usemoss/moss

> Nguồn: https://github.com/usemoss/moss

Low-latency LLM inference with built-in retrieval for voice, web, and long-running agents. Python, TypeScript, and an OpenAI-compatible API. 
https://moss.dev 

Website · Docs · Discord · Blog 

Moss Inference 
Low-latency LLM inference with built-in retrieval for real-time and long-running agents. 
Get project credentials · Run the quickstart · Benchmarks · Use an existing OpenAI client · Pricing 
First response 
Sign up , then copy the project id and key from the API keys page . Calls are billed against the project's credits; see pricing . 
export MOSS_PROJECT_ID="your-project-id"
export MOSS_PROJECT_KEY="your-project-key"

curl --fail-with-body -sS https://inference.moss.dev/v1/responses \
-H "Authorization: Bearer ${MOSS_PROJECT_ID}:${MOSS_PROJECT_KEY}" \
-H "Content-Type: application/json" \
-d '{"model":"moss/fastlane-1","input":"Reply with the word ready."}' The response, trimmed. The token counts differ when the reply comes from the reply cache: 
{"id":"resp_6cfe...","object":"response","status":"completed","model":"moss/fastlane-1","output":[{"type":"message","role":"assistant","content":[{"type":"output_text","text":"ready"}]}],"usage":{"total_tokens":94,"input_tokens":92,"output_tokens":2}} The same request with the Moss SDK, which reads the two variables above. 
Python ( pip install moss ): 
import asyncio
from moss import inference

response = asyncio.run(inference.responses.create(
model="moss/fastlane-1",
input="Reply with the word ready.",
))
print(response.output_text) Node ( npm install @moss-js/moss ): 
import { inference } from '@moss-js/moss'

const response = await inference.responses.create({
model: 'moss/fastlane-1',
input: 'Reply with the word ready.',
})
console.log(response.output_text) Runnable versions, with streaming, are in examples/inference/quickstart/ . Already using the OpenAI SDK? Keep it and change the base URL and key . 
Benchmarks 
moss/fastlane-1 ranks first of 31 models on CALLM , the Conversational AI LLM Bench from Bluejay Labs, and has the highest score on both of its pass rates. Each model runs every agent of a phone front desk in healthcare, legal and customer support. A simulated caller pursues a task over a simulated phone line, and a deterministic verifier checks the tool calls, the handoffs and the final database state. 
The top three of the cross-industry leaderboard, from runs made on December 1, 2026: 

| Rank | Model | pass^5 | pass@1 | Latency |
|---|---|---|---|---|
| 1 | fastlane-1 (Moss) | 64.5% | 78.1% | 242 ms |
| 2 | Tell-1 (Retell AI) | 53.9% | 70.4% | 358 ms |
| 3 | Claude Haiku 5.5 (Anthropic) | 53.3% | 73.5% | 1.06 s | 
pass^5 is the share of tasks a model passes on all five attempts. The leaderboard ranks by it, and moss/fastlane-1 leads the next model by 10.6 points. 
pass@1 is the share of calls that pass, over five attempts at each of 180 tasks. 
Latency is the median time to the first token of each model request. Tell-1's is the full round trip, because it does not stream through the API that CALLM called. 
The methodology has the setup and its limits. To measure on your own questions, run the eval recipe . 
Ground it in your data 
Name a Moss index in indexes and the gateway searches it before the model answers. First create the demo index, a small shipping FAQ (needs uv ): 
cd examples/inference/grounded-answer
uv run seed.py Then ask: 
import asyncio
from moss import inference

response = asyncio.run(inference.responses.create(
model="moss/fastlane-1",
instructions="You are the support agent for Acme. Answer only from the facts provided. "
"If they do not contain the answer, say you don't have that information.",
input="How long does delivery to Canada take?",
indexes=["moss-inference-demo-faq"],
))
print(response.output_text) Standard delivery to Canada takes 5–7 business days. A question the FAQ does not cover, such as "Do you offer gift wrapping?", gets "I don’t have that information." The grounded-answer recipe runs both, then changes a fact in the index and shows the answer change. 
Recipes 
Each recipe in examples/inference/ has its own instructions. The ones with code show the run command and the expected output. 
Start here: quickstart , grounded-answer , openai-migration 
Agent frameworks: Vercel AI SDK , LangChain , OpenAI Agents SDK 
Voice agents: LiveKit , Pipecat , Vapi , ElevenLabs , Retell 
Browser tasks: browser-task runs an agent in a cloud browser through POST /v1/tasks 
Evaluation: eval reports answer quality, latency and cost on your own questions 
Architecture 
Moss Inference is a hosted API. This repo has the clients, examples and integrations, not the gateway or models. 

Send a request with a Moss SDK or an OpenAI client. 
Moss searches your indexes , if you name any, and adds what it finds to the prompt. 
The model answers or calls your tools. moss/fastlane-1 runs on the same machines as the search, which keeps latency low. 
More in this repository 
sdks/ has the SDK sources. The Python, JavaScript, Elixir and Swift SDKs include the Inference client. 
The SDKs can also search your indexes inside your own process, without Inference. That has its own page , with benchmarks, framework integrations and example apps. 
Contributing 

Here's where the community can have the most impact: 
Inference recipes - a framework, voice platform or agent runtime that the catalog doesn't cover yet 
Examples and tutorials - if you build something with Moss, we'd love to feature it 
Search SDK bindings, integrations and connectors - listed in the roadmap 
See our Contributing Guide for setup instructions and our Roadmap for what's planned. 
Check out issues labeled good first issue to get started. 
Contributors 

Community 
Discord — ask questions, share what you're building 
GitHub Issues — bug reports and feature requests 
Twitter — announcements and updates 
License 
The SDKs that Moss releases sync into sdks/ , Swift, JavaScript, Python and Elixir, are licensed under the PolyForm Shield License 1.0.0 , as each folder's LICENSE.txt states. The Go SDK in sdks/go , and code already contributed under the BSD 2-Clause License, stay under it. Everything else in this repository is under the BSD 2-Clause License , unless a folder's own LICENSE says otherwise. 
The binaries attached to this repository's releases are not covered by its BSD license: Moss.xcframework.zip , which the MossC target of Package.swift downloads, the libmoss C SDK archives, which the Go SDK links, and the Android AAR. They are licensed under the PolyForm Shield License 1.0.0. Releases after v0.15.0 (iOS), c-sdk-v0.31.0 and android-sdk-v0.31.0 carry the terms in each binary as LICENSE.txt , beside LICENSE-THIRD-PARTY.txt , the licenses of the third-party code it links. Earlier binaries have no LICENSE.txt . 
The licensing page of the documentation lists the terms of every Moss package and release binary. 
Built by the team at Moss · Backed by Y Combinator
