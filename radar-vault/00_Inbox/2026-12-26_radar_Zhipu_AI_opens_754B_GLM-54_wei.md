---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/zhipu-ai-glm-5-4-open-weights-download/
published: "Fri, 25 Dec 2026 09:25:55 +0000"
---

# Zhipu AI opens 754B GLM-5.4 weights for download

> Nguồn: https://www.aiaffairs.com/technology/zhipu-ai-glm-5-4-open-weights-download/ · 📅 Fri, 25 Dec 2026 09:25:55 +0000

Zhipu AI, known internationally as Z.ai, put the weights for its 754 billion-parameter GLM-5.4 on Hugging Face and ModelScope on 23 December, Pandaily reported . Developers can download and deploy the model, which was previously available through Zhipu AI’s API. 
Key points 
The main download is about 780 GB. A separate BF16 checkpoint stores weights at 16-bit precision. 
GLM-5.4 runs its central layers twice, using the same weights both times. 
Under GLM-5.4’s custom licence, model-service providers with more than $1 billion in revenue need a security review before commercial use. 

OpenAI sells premium subscriptions and API access. It has also released downloadable gpt-oss models under Apache 2.0, Asia Times reported in November. Apache 2.0 is a standard open-source licence. 
GLM-5.4 runs its central layers twice 
Zhipu AI introduced GLM-5.4 through its GLM Coding Plan on 23 November and opened a pay-as-you-go API on 2 December. Its central 28 layers run twice, AI Affairs reported when the model launched. Zhipu AI says both passes use the same weights, without needing a second copy. 
GLM-5.4 has 26 layers before the loop, 28 in it and 24 after it: 78 distinct layers. Running the central 28 twice gives each token 106 layer passes, according to OrcaRouter , an AI model gateway. Its mixture-of-experts design routes work to selected parts of the model. It uses eight of 256 routed experts and one shared expert. 
Zhipu AI says GLM-5.4 can write programs for video production and game development, use specialist applications and revise its output based on their responses. The company also cites 3D modelling and mechanical design. 
GLM-5.4’s main download is roughly 780 GB 
The main repository holds roughly 780 GB of weights in MXFP8 across 282 safetensors files. MXFP8 stores weights in an eight-bit format; safetensors is a file format for model weights. A separate BF16 checkpoint, stored at 16-bit precision, is available. Zhipu AI lists SGLang, vLLM, TokenSpeed and Transformers as deployment options. 
GLM-5.4’s licence sets a $1 billion threshold 
GLM-5.4 has a custom licence rather than a standard open-source licence. Individuals, smaller teams and companies embedding it in their own end-user products can use it commercially for free, Pandaily reported . Model-service providers offering third parties inference or fine-tuning access, including through an API, need Zhipu AI’s security review before commercial use if their combined revenue with affiliates exceeds $1 billion in any consecutive 12 months. 
GLM-5.3’s revenue threshold was $10 billion. Zhipu AI uploaded GLM-5.4’s licence with the weights on 23 December and updated it about four hours later, Pandaily reported.
