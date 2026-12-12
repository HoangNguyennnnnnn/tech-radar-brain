---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/serve-more-shoppers-at-once-scale-your-retail-ai-assistant-with-nvidia-nemotron/
published: "2026-12-11T22:36:00Z"
---

# Serve More Shoppers at Once: Scale Your Retail AI Assistant with NVIDIA Nemotron

> Nguồn: https://developer.nvidia.com/blog/serve-more-shoppers-at-once-scale-your-retail-ai-assistant-with-nvidia-nemotron/ · 📅 2026-12-11T22:36:00Z

Agentic AI / Generative AI 
Serve More Shoppers at Once: Scale Your Retail AI Assistant with NVIDIA Nemotron 
Dec 11, 2026 
By Ruchika Kharwar 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
The NVIDIA AI Blueprint for retail shopping assistants provides an open reference agent built on the LangChain Deep Agents harness and Nemotron 3.5 Super VL to help retailers measure and optimize inference cost. 
The blueprint traces every model call with OpenTelemetry in Arize Phoenix, revealing that only three steps per turn invoke the model while the rest is deterministic code. 
Replaying 25 scripted shopper journeys through AIPerf on four H100 GPUs showed that disabling prefix caching roughly doubled time to first token and cut throughput by up to 40%. 
With prefix caching enabled, about 60% of prompt tokens were served from cache, reducing prefill computation by roughly 2.5x and raising throughput 1.4x to 1.7x depending on concurrency. 
Measured throughput of 5.4 requests per second per four-GPU server with caching on becomes a template for estimating GPU count, though production fleets drift toward cache-off numbers without prefix-aware routing. 
Optimizations such as NVIDIA Dynamo KV-aware routing with session affinity and KV cache offload can serve up to 8x more users and cut first-token latency by 85% on B200 GPUs. 
Next Steps 
Clone the Retail Shopping Assistant Blueprint and run the first notebook with an API key from build.nvidia.com 
Learn more about NVIDIA AI solutions for retail 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Third-party AI agents have opened a new channel for retailers to reach shoppers. But because those agents sit between the retailer and the shopper, a retailer-owned AI assistant continues to be a strategic asset. It keeps first-party data and the customer relationship, and runs on the retailer’s own catalog, procedures and brand voice. It can also deepen personalization, lift basket size through cross-sell and upsell from the retailer’s own assortment, and protect retail media revenue. Third-party agents extend reach, while the owned channel is where that reach converts into sales and brand loyalty. 
That reach only converts if the assistant is affordable to run. It has to perform as an expert on every turn, grounded in the catalog, accurate on price and policy, and on brand, even at peak traffic. Every turn is paid for in inference, so cost grows with every shopper. The procedures, data and policies that make the assistant an expert are the retailer’s own intellectual property, and should stay that way. Delivering that expertise at the right total cost of ownership is largely an inference problem. 
The NVIDIA AI Blueprint for retail shopping assistants is an open reference agent, built on the LangChain Deep Agents harness and NVIDIA Nemotron 3.5 Super VL, that helps retailers measure and optimize the inference cost of serving more shoppers at once. It includes the tooling to trace every model call, record real shopper traffic and replay it against your own GPUs. 
This post walks through that workflow end-to-end. On recorded shopper traffic served by vLLM on four NVIDIA H100 GPUs, turning prefix caching off roughly doubled time to first token (TTFT) and cut throughput by up to 40%. 
Figure 1. Prefix caching roughly halves time to first token and raises throughput up to 1.7x on recorded shopper traffic, four NVIDIA H100 GPUs 
Workflow overview 
You will learn how to: 
Run the shopping agent and read the traces that show what each model call carried 
Capture a replayable workload from scripted shopper journeys 
Replay that workload on a self-hosted Nemotron 3.5 Super VL with vLLM and compare prefix caching on and off 
Turn measured throughput into a GPU estimate and choose the next optimization 
Set-up 
An API key from build.nvidia.com to start on NVIDIA-hosted endpoints, with no local GPU 
The Retail Shopping Assistant Blueprint repository, cloned locally 
AIPerf , the open-source benchmarking tool from the NVIDIA Dynamo project, and vLLM v0.32.0 
For Step 5, you will need a GPU machine with four NVIDIA H100 GPUs to run only the model server 
The numbers in this post illustrate the method rather than set a benchmark. Your results will depend on your catalog, shopper journeys, model and hardware. 
Step 1: Run the agent and know where model calls happen 
Clone the repository and run the first notebook with your build.nvidia.com API key. The reference is five services built from open components: 
Nemotron 3.5 Super VL for reasoning and image and video understanding 
Nemotron 3.5 Embed for catalog search 
a vector database with optional GPU acceleration through NVIDIA cuVS 
NVIDIA NeMo Guardrails for safety 
the Deep Agents harness to run the loop 
Every shopper message runs the same sequence, and only three steps call the model. The rest is deterministic code. 
Activate skills (model call). The model picks the smallest set of skills that fits the request. Skills are markdown files that declare which tools they may use. 
Work with tools (one or more model calls). Each tool call is checked against the skill’s grant. Catalog search is deterministic, and no model runs inside it. 
Ground (model call). A tools-disabled draft is checked against tool results before the shopper sees it. 
A skill’s frontmatter is the contract, and the service refuses to start if it does not match the tool policy in code: 
name: cart-management 
role: standalone 
tools_granted: 
- get_cart_tool 
- add_cart_items_tool 
- remove_cart_item_tool 
- update_cart_items_tool 
- view_cart_total_tool 
- resolve_conversation_products_tool 
- search_catalog_tool 
To bring your own data, supply a JSONL catalog and a small sidecar schema that declares each field as a hard filter, a semantic attribute or a detail shown on request. For large catalogs, the documentation covers building the index on the GPU with GPU_CAGRA in Milvus, built on NVIDIA cuVS. 
Step 2: Trace what the model was told 
Every turn is traced with OpenTelemetry and can be read in Arize Phoenix. A turn span shows which skills loaded, which tools ran and how the turn ended. LangChain instrumentation records each model call exactly as sent, so you can tell “the model ignored the rule” from “the model never saw the rule.” The optional NVIDIA NeMo Relay layer adds token counts and finish reasons, and is best switched on while you study the agent. 
metadata.skills ["/shopper/cart-management/SKILL.md"] 
metadata.tools ["activate_shopper_skills_tool", "resolve_conversation_products_tool", "add_cart_items_tool"] 
metadata.tool_calls 3 
metadata.tool_calls_rejected 0 
metadata.termination_reason completed 
The prompt on each call is where tokens, and therefore serving cost, come from. 
Step 3: Evaluate before you optimize 
A fast assistant that gets answers wrong costs more, because every failed turn is retried and every retry is inference. The blueprint replays fixed shopper conversations and checks outcomes such as the cart, the products shown and the tools used. A Challenger model plays the shopper and a Judge model grades clarity and grounding. 
Step 4: Capture the real workload 
Generic benchmarks assume similar input and output lengths and share none of the repeated text that dominates real prompts. Instead, the blueprint runs 25 scripted shopper journeys through the full assistant and rebuilds every model call from its traces into a file that AIPerf can replay. Each line is one call in the mooncake_trace format (abbreviated): 
{ 
"session_id": "trace-bbd2499d-J01_wedding_abroad-0", 
"delay": 3652.5, 
"messages": [ 
{"role": "system", "content": [{"type": "text", "text": "You are a retail shopping assistant..."}]}, 
{"role": "user", "content": "I'm going to a wedding in Rome in June..."}, 
{"role": "assistant", "content": "", "tool_calls": [{"function": {"name": "activate_shopper_skills_tool"}}]}, 
{"role": "tool", "content": "SHOPPER_SKILL_ACTIVATION_COMPLETE: ..."} 
], 
"tools": [{"type": "function", "function": {"name": "search_catalog_tool"}}], 
"output_length": 20, 
"extra": {"temperature": 0.0, "parallel_tool_calls": false} 
} 
delay is the agent’s own tool time before the call, and output_length is sent as max_tokens so every reply matches the recorded length. Because the load is recorded, it is identical on every run, at any concurrency, with caching on or off. The reference trace looks like this: 

| Metric | Value |
|---|---|
| Model calls per replay pass | 880, from 25 journeys |
| Prompt tokens per pass | ~9.3 million |
| Completion tokens per pass | ~126,000 |
| Prompt-to-completion ratio | ~74:1 |
| Prompt length (mean / p90 / max) | 10,608 / 18,501 / 25,371 tokens |
| Reply length (mean / p99 / max) | 144 / 841 / 1,029 tokens | 
Table 1. Workload profile of the reference trace, measured during replay Step 5: Serve the model and replay under load 
On a GPU machine running only the model server, start Nemotron 3.5 Super VL with vLLM. The flags that matter for this study are below. The cache-off runs replace the last two lines with --no-enable-prefix-caching . 
--model nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 
--tensor-parallel-size 4 --max-num-seqs 128 --max-model-len 32768 
--gpu-memory-utilization 0.85 --async-scheduling 
--mamba-backend flashinfer --mamba-ssm-cache-dtype float32 
--enable-prefix-caching --block-size 64 --prefix-match-unit 64 
--mamba-cache-mode align # cache Mamba state alongside attention blocks 
Nemotron 3.5 Super VL mixes Mamba and attention layers, so prefix caching saves time only if the Mamba state is cached too. The reference configures this. Then replay the trace with AIPerf, as Notebook 5 does: 
aiperf profile \ 
--model nemotron-3.5-super --url http://localhost:8000 \ 
--endpoint-type chat --streaming \ 
--input-file trace.jsonl --custom-dataset-type mooncake_trace \ 
--no-fixed-schedule --concurrency 64 --conversation-num 150 \ 
--extra-inputs ignore_eos:true \ 
--use-server-token-count --server-metrics http://localhost:8000/metrics 
Run at 16 and 64 concurrent conversations, first with caching on, then off, changing nothing else. Before any number counts, confirm that every call completed in order at its recorded length, with prompt token counts within 2% of the capture. A failing model that returns canned replies quickly can look like the best run on record. 
Step 6: Read the results 

| Concurrent conversations | Prefix caching | Cache hit rate | TTFT p50 | TTFT p95 | Requests/s | Output tokens/s |
|---|---|---|---|---|---|---|
| 16 | On | 64% | 302 ms | 834 ms | 3.6 | 512 |
| 16 | Off | – | 598 ms | 1,572 ms | 2.5 | 358 |
| 64 | On | 60% | 602 ms | 1,960 ms | 5.4 | 780 |
| 64 | Off | – | 1,168 ms | 3,563 ms | 3.2 | 466 | 
Table 2. Replay results on four NVIDIA H100 GPUs, one run per row With caching on, TTFT is roughly half, and throughput is 1.4x higher at 16 conversations and 1.7x higher at 64. vLLM’s own counters explain why: 
Caching removes most prefill work. About 60% of prompt tokens came from cache. At 64 conversations the server computed about 23,000 prompt tokens per second with caching, against about 34,000 without. 
Throughput gains are smaller than the work saved. Prefill dropped about 2.5x but throughput rose 1.7x, because new text in each call, reply decoding and scheduling cost the same. 
Recomputation slows the whole reply. Median time between streamed tokens was about 56 ms with caching and 100 ms without, because long prefills compete with other conversations’ decoding. Median request latency at 64 conversations fell from 9.0 s to 5.1 s. 
On a hybrid model, TTFT is the proof, not the hit rate. A healthy hit rate can appear while Mamba layers still recompute. The halved TTFT confirms the savings are real. Key-Value cache (KV-cache) memory never filled, and GPUs ran well below the 700 W limit, which leaves room to test higher concurrency. 
Figure 2. Recomputing prompts slows streaming for every conversation and pushes the KV cache toward full 
Step 7: Turn a measurement into a GPU count 
Per four-GPU server at 64 concurrent conversations, the reference measured about 5.4 requests per second with caching and 3.2 without. When only part of the traffic hits a warm cache, the servers needed fall between the two. This is a template for your own measurements, not a sizing guide. 

| Requests served from a warm cache | Servers (4x H100 each) | GPUs |
|---|---|---|
| 100% | 19 | 76 |
| 70% | 23 | 92 |
| 0% | 32 | 128 | 
Table 3. Servers needed for 100 model requests per second at 64 concurrent conversations per server, from the measured throughput 
The cold case is a floor. At equal concurrency, cache-off TTFT was already 1.8x higher, so holding a latency target would take more servers. To estimate capacity by shoppers rather than requests, divide by the number of model calls per turn. 
Step 8: Optimize, then measure again 
A single server with one cache is the easy case. Production fleets drift toward the cache-off numbers: a load balancer sends a shopper to a server that never saw the conversation, new servers start cold, and cached prompts can be evicted under load. Each fix is the next experiment on the same trace: 
Prefix-aware routing keeps each conversation on the server that holds its cache. 
KV-cache offloading to CPU memory or storage holds more conversations than GPU memory allows. On 16 NVIDIA B200 GPUs at 50 tokens per second per user, NVIDIA Dynamo KV-aware routing with session affinity and KV cache offload served up to 8x as many users and cut first-token latency by 85% (see this post ). 
Stable prompts keep timestamps and request IDs out of the shared prefix to protect the hit rate. 
Other variables such as concurrency, block size, NVFP4 weights, model or GPU can each be tested the same way. 
Every change is one more replay and one more row in the table, so each decision rests on your own numbers. 
Get started 
Point the reference at your own catalog, rewrite the skills in your brand’s voice and procedures, and add an evaluation scenario for every promise the assistant should keep. Then capture a new trace and replay it before shoppers see the change. 
Clone the Retail Shopping Assistant Blueprint and run the first notebook with an API key from build.nvidia.com 
Learn more about NVIDIA AI solutions for retail 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Developer Tools & Techniques | Retail / Consumer Packaged Goods | cuVS | Dynamo | H100 | NeMo Guardrails | Nemotron | Intermediate Technical | Deep dive 

About the Authors 

About Ruchika Kharwar 
Ruchika Kharwar is a product manager at NVIDIA with extensive experience in cloud computing and systems engineering. Before this, she was a Customer Engineer at Google, driving customer success and the adoption of Google Cloud Platform for nearly 6 years. Her background also includes roles at RedHat as a Cloud Success Architect and at Texas Instruments in software development. Ruchika has earned certifications like Google Cloud Certified Professional Cloud Architect, Data Engineer, and more. She excels at bridging technical and customer-facing roles to ensure successful technology adoption and customer satisfaction. View all posts by Ruchika Kharwar 

Comments
