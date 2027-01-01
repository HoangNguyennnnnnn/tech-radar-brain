---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/huawei-atlas-650e-deepseek-v4-1-flash-decode-throughput/
published: "Fri, 01 Jan 2027 04:00:56 +0000"
---

# Huawei reports 62% DeepSeek decode gain on Ascend in test

> Nguồn: https://www.aiaffairs.com/technology/huawei-atlas-650e-deepseek-v4-1-flash-decode-throughput/ · 📅 Fri, 01 Jan 2027 04:00:56 +0000

On 31 December, Huawei Computing said its Ascend Atlas 650E generated more than 5,000 tokens per second per card from DeepSeek-V4.1-Flash at 128K context, according to Pandaily . 
Huawei reported 5,078 tokens per second per card with 128K input and 1K output, using a proof-of-concept build of vLLM-Ascend v0.35.0rc. The test used 16 cards across two servers: one processed the input, and the other generated the output. Huawei capped time per output token at 20 milliseconds and used a 100% KV cache hit rate, meaning the test reused stored computations for the input. Compared with v0.34.0rc, pure decode throughput, the speed of output generation, rose 62%; end-to-end performance rose 45%. 
Huawei said it simulated how work was distributed among the model’s experts, subnetworks assigned tokens to process. It also set a speculative-decoding acceptance length, the number of draft tokens accepted after checking. Huawei is providing a dedicated proof-of-concept image for testing and validation.
