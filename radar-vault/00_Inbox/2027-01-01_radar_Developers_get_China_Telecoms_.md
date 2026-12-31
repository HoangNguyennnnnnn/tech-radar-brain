---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/china-telecom-xing4-1-flash-285b-ascend-open-weights/
published: "Thu, 31 Dec 2026 09:20:59 +0000"
---

# Developers get China Telecom’s 285B Ascend-trained model

> Nguồn: https://www.aiaffairs.com/technology/china-telecom-xing4-1-flash-285b-ascend-open-weights/ · 📅 Thu, 31 Dec 2026 09:20:59 +0000

China Telecom released the weights of its 285-billion-parameter Xing4.1-Flash model on 30 December 2026. Developers can download and deploy it under Apache 2.0, Pandaily reported . The company says it trained the model on 8,192 Huawei Ascend 910C chips. 
Key points 
Xing4.1-Flash is on Hugging Face under Apache 2.0. 
China Telecom says it trained Xing4.1-Flash on 8,192 Ascend 910C chips using MindSpore. 
Xing4.1-Flash has 285 billion parameters and activates 17 billion per token. 
China Telecom says Xing4.1-Flash outscored DeepSeek-V4.1-Flash-1017 and GLM-5.3 in its Terminal-Bench 4.1 and SWE-Bench ProMax comparisons. 

Ascend 910C shaped the model’s design 
China Telecom Artificial Intelligence Technology’s XingChen AGI Lab released Xing4.1-Flash, an upgrade to Xing 4 aimed at agents and coding. It follows a November checkpoint that AI Affairs reported was trained on Huawei chips . 
Xing4.1-Flash uses a mixture-of-experts design: it activates 17 billion of its 285 billion parameters for each token. The lab says it used 45 relatively wide layers to make more use of the Ascend 910C’s Cube units, which handle matrix calculations. China Telecom says it trained the model using Huawei’s MindSpore framework and that it supports a context window of 1 million tokens. 
China Telecom’s agent and coding scores 
In its own evaluation, China Telecom scores Xing4.1-Flash at 50 on Terminal-Bench 4.1, against 32.3 for DeepSeek-V4.1-Flash-1017 and 40.9 for GLM-5.3. On SWE-Bench ProMax, it reports 65.6, against 45 and 61.8 respectively. The model card’s table mixes internal evaluations with scores from the Artificial Analysis leaderboard, Pandaily reported. 
China Telecom also reports that Xing4.1-Flash trails DeepSeek-V4.1-Flash-1017 on DeepSWE v1.1, at 73.5 against 74.3, and on MMLU-Pro, at 86.8 against 87.8. 
MindSpore and PyTorch weights under Apache 2.0 
The native weights are in MindSpore format. The repository also has converted PyTorch weights in safetensors files, which the lab says can be loaded with Transformers, vLLM and SGLang. At BF16 precision, the weights alone need about eight 80 GB GPUs.
