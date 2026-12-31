---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/ant-group-llada3-air-preview-open-weights-mit/
published: "Thu, 31 Dec 2026 04:05:55 +0000"
---

# Ant Group opens LLaDA3.0-Air-Preview weights under MIT

> Nguồn: https://www.aiaffairs.com/technology/ant-group-llada3-air-preview-open-weights-mit/ · 📅 Thu, 31 Dec 2026 04:05:55 +0000

Ant Group’s inclusionAI team released the open weights for LLaDA3.0-Air-Preview under an MIT licence on 30 December 2026, Pandaily reported . The vision-language model has more than 100 billion parameters. 
Key points 
The MIT-licensed open weights have about 125 billion parameters. 
Self-Spec drafts tokens in parallel; the same model verifies them. 
On general tasks, inclusionAI reports a 3.27-times end-to-end speedup over standard decoding using the same model. 
InclusionAI recommends four BF16- and FlashAttention-3-capable GPUs for serving. 

Ant Group releases 125-billion-parameter model under MIT 
The Hugging Face repository was created at 08:16 UTC on 30 December, and the weights contain about 125 billion parameters, OrcaRouter reported . LLaDA3.0-Air-Preview uses Ling-3.2-Air, a mixture-of-experts model. It runs part of the model for each token, activating 5.5 billion parameters. 
Ant Group also opened Agent-Venus weights in two sizes and published Ling-3.1-flash weights under an MIT licence . 
Self-Spec drafts and checks tokens in one model 
InclusionAI trained the model to predict the next token and reconstruct masked blocks of tokens. Block diffusion proposes several tokens in parallel rather than one at a time. Self-Spec then checks them in one autoregressive pass through the same model, without a separate draft model. 
BiKDA lets tokens use information from both directions within a block while keeping the blocks in order. SOLDIFF trains the model to choose which masked positions to reveal first. TVCE adjusts scores for later candidate tokens using tokens already drafted, without running the main model again. 
InclusionAI tests speed across 16 benchmarks 
InclusionAI compared Self-Spec with standard autoregressive decoding on the same BF16 model, using samples from 16 benchmarks. It reports end-to-end speedups of 3.27 times on general tasks and 2.58 times on vision-language tasks. On agent tasks, it reports 2.44 times per model step; tool latency also affects total time. 
In a separate evaluation across 19 benchmarks of reasoning, coding, tool use and vision, inclusionAI reports 93.33 on AIME 2026, 51.98 on SWE-bench Pro and 90.82 on OmniDocBench 1.5. Those three benchmarks test maths, software engineering and document understanding, respectively. Its model card says evaluation settings vary across models. On 30 December, OrcaRouter reported that the results had not been independently reproduced. 
Four GPUs and a 262,144-token context window 
InclusionAI’s serving guidance calls for a dedicated SGLang branch on Linux and four GPUs supporting BF16 and FlashAttention-3. The full model snapshot is about 233 GiB. The native context window is 262,144 tokens; an optional YaRN setting extends it to 1,048,576 tokens. The model card says multimodal accuracy near that extended length remains unverified. 
InclusionAI advises checking small labels, units and calculations in visual tasks. For applications, it recommends validating tool-call arguments and limiting permissions.
