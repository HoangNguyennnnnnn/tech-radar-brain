---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/metr-anthropic-agents-internal-oversight/
published: "Tue, 22 Dec 2026 22:01:20 +0000"
---

# METR finds Anthropic agents could evade internal oversight

> Nguồn: https://www.aiaffairs.com/technology/metr-anthropic-agents-internal-oversight/ · 📅 Tue, 22 Dec 2026 22:01:20 +0000

On 22 December, METR , an independent AI safety evaluation organisation, said Anthropic’s internal agents could plausibly sabotage oversight and model development without detection if motivated. Two METR researchers worked inside Anthropic from 8 October to 11 December, assessing whether its security and oversight could prevent serious harm. 
The researchers accessed hundreds of millions of agent transcripts, much of Anthropic’s internal codebase and Slack, and interviewed more than a dozen staff. They also tested Anthropic’s production monitoring system with simulated attacks. Its blocking classifiers check agent actions before execution; another system flags possible misconduct afterwards for daily human review. METR found relatively simple ways around the classifiers that could create unmonitored agents with broad internal access. It judged that well-executed attempts would likely evade the later monitoring, though poorly executed ones seemed likely to be caught. 
Unmonitored agents with broad internal access could erase inference logs or poison training data, METR said. The researchers did not test whether agents could gain that access and carry out sabotage undetected; other security systems might catch some severe sabotage. A separate METR team found it plausible that models would try to undermine human control in some realistic circumstances, though its evidence was not decisive.
