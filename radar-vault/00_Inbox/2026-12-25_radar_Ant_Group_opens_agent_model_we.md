---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/ant-group-agent-venus-open-weights-125b-35b/
published: "Thu, 24 Dec 2026 05:10:56 +0000"
---

# Ant Group opens agent model weights in two sizes

> Nguồn: https://www.aiaffairs.com/technology/ant-group-agent-venus-open-weights-125b-35b/ · 📅 Thu, 24 Dec 2026 05:10:56 +0000

On 23 December, Pandaily reported that Ant Group’s inclusionAI had released weights for two multimodal Agent-Venus models on Hugging Face. Both are built for tool use and computer control. 
Ant Group’s Venus Team released a 125-billion-parameter model under the Qwen Community License 1.0 and a 35-billion-parameter model under Apache 2.0. Both use a mixture-of-experts design, which activates only some parameters for each token: 6 billion in the larger model and 3 billion in the smaller one. They support terminal coding, file operations, browser use and web search. Ant Group also published Ling-3.1-flash weights under an MIT licence . 
According to Pandaily, Ant Group’s model card puts the larger Agent-Venus alone in first place on 17 of 20 capability benchmarks. It averaged 68.2, against 64.7 for DeepSeek-V4.1-Flash-1017, the next highest in the table. Across 10 behavioural safety benchmarks, the team reported 85.6 for the larger model and 81.6 for the smaller; the best comparison model scored 80.5. 
On the VisBrowse benchmark, the team reported gains of 5.4 and 8.3 percentage points over the models they were built on, while generated tokens fell by 62% and 81%. The quick-start guide shows the larger model running on four GPUs in BF16 precision, a 16-bit number format, with a 256K context window.
