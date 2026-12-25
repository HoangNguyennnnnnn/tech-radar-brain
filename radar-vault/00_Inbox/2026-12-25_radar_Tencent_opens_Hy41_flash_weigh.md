---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/tencent-hy4-1-flash-open-weights-api-pricing/
published: "Fri, 25 Dec 2026 04:10:57 +0000"
---

# Tencent opens Hy4.1 flash weights at unchanged API prices

> Nguồn: https://www.aiaffairs.com/technology/tencent-hy4-1-flash-open-weights-api-pricing/ · 📅 Fri, 25 Dec 2026 04:10:57 +0000

Tencent released downloadable Hy4.1 flash weights on 24 December, allowing developers to run its 220-billion-parameter text-and-image model without an API, Pandaily reported . Its context window holds up to one million tokens. 
Key points 
Tencent published Hy4.1 flash weights and a compressed INT4 version on GitHub, Hugging Face, ModelScope and AtomGit. 
Hy4.1 flash has 220 billion parameters, about 12 billion of which are active per token. 
Tencent says Hy4.1 flash completed 75% of tasks on the OSWorld 2.1 computer-use test, 6.8 percentage points more than Hy4 flash. 
The weights carry the Tencent Hy License. API pricing is unchanged from Hy4 flash. 

Hy4.1 flash activates 12 billion parameters 
More than 113,000 models derived from Alibaba’s Qwen were on Hugging Face by spring 2026, AI in Asia reported . Tencent introduced Hy4.1 flash’s predecessor on 16 November for office tasks, with 12 billion active parameters and lower task costs . 
Hy4.1 flash uses a mixture-of-experts design: each token passes through selected parts of the model rather than all of it. Its language backbone has 156 billion parameters; Engram embeddings, which retrieve learned short sequences of tokens, account for another 64 billion, Pandaily reported. A vision encoder, which processes images, and a smaller model that speeds up output account for the rest. The context window supports 1,048,576 tokens. 
The release includes instructions for deployment with vLLM and SGLang, Docker images and a fine-tuning guide. The weights carry the Tencent Hy License, which is not approved as an open-source licence by the Open Source Initiative (OSI). 
WorkBuddy training and Tencent’s 75% OSWorld 2.1 score 
For post-training, Tencent used the execution environment of WorkBuddy, its office agent, during reinforcement learning. The model practised office work, frontend generation and computer use there. 
Tencent says Hy4.1 flash handles PowerPoint slide edits, Word document processing and spreadsheet work better than Hy4 flash, TestingCatalog reported . 
On OSWorld 2.1, a computer-use test with tasks such as navigating websites, filling in forms and organising files, Tencent reports a 75% task success rate, 6.8 percentage points above Hy4 flash. Tencent says the model still needs to improve at working across applications and handling specialised professional tasks. 
Hy4.1 flash matches Hy4 flash API prices 
Hy4.1 flash costs 0.5 yuan per million input tokens and 2 yuan per million output tokens via API, unchanged from Hy4 flash, Pasquale Pillitteri reported . Tencent also offers it through WorkBuddy and Yuanbao, with API access through Tencent Cloud TokenHub and OpenRouter. 
Enterprise customers NIO, Huya and Winning Health have begun testing Hy4.1 flash, TestingCatalog reported. Tencent will keep access to the model in WorkBuddy free through 31 January 2027.
