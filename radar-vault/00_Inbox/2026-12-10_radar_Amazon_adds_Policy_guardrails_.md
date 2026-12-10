---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/aws-releases-amazon-bedrock-agentcore-memory-for-cross-agent-knowledge?utm_source=rss
published: "Mon, 07 Dec 2026 16:01:53 GMT"
---

# Amazon adds Policy guardrails to Bedrock AgentCore for content safety

> Nguồn: https://digestai.news/story/aws-releases-amazon-bedrock-agentcore-memory-for-cross-agent-knowledge?utm_source=rss · 📅 Mon, 07 Dec 2026 16:01:53 GMT

Policy in AgentCore evaluates requests and tool outputs against content‑safety filters before they reach the agent. 
Guardrails can block or allow input, block output, and detect sensitive data using configurable confidence thresholds. 
The feature is deployed via AWS CDK and logs decisions in CloudWatch, but denied HTTP requests are not logged. 
Amazon Bedrock AgentCore now includes a Policy feature that lets developers enforce content‑safety guardrails at the gateway level, without modifying agent code. The policy engine evaluates both inbound requests and tool outputs against configurable thresholds for filters such as violence, hate, prompt injection, and sensitive‑information detection, blocking or allowing actions based on the results. The walkthrough shows how to deploy a CDK stack that creates an AgentCore runtime, a gateway with an HTTP‑based agent and an MCP tool, and seven sample policies. Sample scenarios demonstrate input denial, output suppression, and the logging behavior for both HTTP and MCP targets. The guide notes that guardrails are not available in all AWS regions and that denied requests may not appear in gateway logs for HTTP targets. 
Sources: AWS Machine Learning Blog , AWS Machine Learning Blog , AWS Machine Learning Blog , AWS Machine Learning Blog
