---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/researchers-introduce-code-vad-for-streaming-voice-activity-detection?utm_source=rss
published: "Fri, 01 Jan 2027 20:54:03 GMT"
---

# Researchers introduce code-vad for streaming voice activity detection in 18 KiB of C99

> Nguồn: https://digestai.news/story/researchers-introduce-code-vad-for-streaming-voice-activity-detection?utm_source=rss · 📅 Fri, 01 Jan 2027 20:54:03 GMT

Code-vad is a pure-code streaming voice activity detector written in 1,532 lines of C99. 
The stripped library size is 17.9 KiB (18.3 kB), using no neural network or runtime. 
It uses 857 closed-form Gaussian parameters totaling 1.29 KiB for its learned state. 
Researchers presented code-vad, a pure-code, fully inspectable 16 kHz streaming conversational voice activity detector written in 1,532 lines of standalone C99. The library requires no neural network, runtime, or per-frame heap allocation, taking up 17.9 KiB (18.3 kB) as a stripped library. The authors state that the model achieves state-of-the-art competitive accuracy while using under 1% of the weight size of Silero v5's ONNX weights. All learned state reduces to 857 closed-form Gaussian parameters, consisting of 772 INT8 and 85 FP32 entries with 51 scales, totaling 1.29 KiB. 
Sources: arxiv.org
