---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/hyland-and-aws-build-agent-governance-with-bedrock-agentcore?utm_source=rss
published: "Thu, 10 Dec 2026 17:02:23 GMT"
---

# Hyland and AWS build agent governance with Bedrock AgentCore

> Nguồn: https://digestai.news/story/hyland-and-aws-build-agent-governance-with-bedrock-agentcore?utm_source=rss · 📅 Thu, 10 Dec 2026 17:02:23 GMT

Hyland and AWS built a prototype that enforces agent approval via signed passports and two checkpoints. 
The system implements 11 governance checks, including separate approver, pause/resume/revoke, and audit logging. 
Pauses and revokes update signed lists in AWS KMS, causing immediate refusal of new calls. 
Hyland, a content‑intelligence firm, partnered with Amazon Web Services to create a prototype that enforces approval and control over AI agents using Bedrock AgentCore. The system issues a signed passport for each agent version, containing approval details and a list of allowed actions. Two checkpoints—Gateway A before the agent starts and Gateway B before tool use—verify the passport and enforce policies written in Cedar. The prototype implements 11 checks, such as requiring a separate approver, logging every change, and allowing pause, resume, and revoke actions. Pauses and revokes update signed lists in AWS KMS and propagate through the policy engine, causing immediate refusal of new calls. The design keeps governance outside the agent’s code, ensuring that any change is recorded and verifiable. Hyland’s approach demonstrates a practical pattern for organizations that need to govern AI agents at scale, offering a blueprint that can be adapted to other Bedrock‑based deployments. 
Sources: AWS Machine Learning Blog
