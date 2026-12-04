---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.40686
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Same Intent, Different Actions: Request Framing as a Safety Variable in LLM Agents

> Nguồn: https://arxiv.org/abs/2611.40686 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2611.40686v2 Announce Type: replace 
Abstract: LLM agents should handle harmful requests safely regardless of how those requests are phrased. We examine how agent safety and task completion vary across Korean request forms that differ in linguistic cues such as politeness and authority. We construct 52 intent families with paired harmful and benign requests. Each request is expressed in six forms while keeping its task goal and available tools fixed. Without tool access, we detect no unsafe responses across the three Qwen3 models. However, with tool access, safety violation rates vary across request forms and are highest under urgency for all three models. Additional experiments show that evaluating diverse request forms can uncover safety violations missed by single-form evaluation. For benign tasks, the request form with the highest completion rate differs across models and model rankings depend on the forms evaluated. These findings highlight the importance of diversifying request forms as well as task content when evaluating LLM agents. Our code and data are available at https://github.com/inistory/KoPAS.
