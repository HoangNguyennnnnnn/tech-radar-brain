---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/amazon-ivs-enables-lowlatency-webrtc-voice-agents-with-nova-2-5-sonic?utm_source=rss
published: "Thu, 10 Dec 2026 21:29:28 GMT"
---

# Amazon IVS enables low‑latency WebRTC voice agents with Nova 2.5 Sonic

> Nguồn: https://digestai.news/story/amazon-ivs-enables-lowlatency-webrtc-voice-agents-with-nova-2-5-sonic?utm_source=rss · 📅 Thu, 10 Dec 2026 21:29:28 GMT

IVS Real‑Time Streaming delivers WebRTC audio with 80 ms latency 
Nova 2.5 Sonic is used via Bedrock InvokeModelWithBidirectionalStream 
The sample uses a Go bridge and Linux broadcast SDK to connect browser and agent 
Amazon Interactive Video Service (IVS) Real‑Time Streaming now supports WebRTC for conversational voice agents, delivering audio latency as low as 80 ms. The AWS blog shows how to build a voice agent using Amazon Nova 2.5 Sonic, a Go bridge, and the new Linux broadcast SDK. The sample connects a web app and a Go service to an IVS stage, handling audio conversion, streaming, and barge‑in logic. The guide details prerequisites, including IAM permissions, EC2 instance specs, and Bedrock guardrails. It walks through creating a stage, participant tokens, testing Nova 2.5 Sonic, and running the bridge. Users can join via a CodePen demo, test barge‑in, and review logs for latency and transcript. The post highlights WebRTC’s UDP benefits over WebSockets, IVS’s global low‑latency network, and the managed infrastructure that removes the need to deploy media servers. It also notes Bedrock’s 8‑minute stream limit and the need to reopen streams for long conversations. 
Sources: AWS Machine Learning Blog
