---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/amazon-uses-bedrock-and-redshift-to-automate-audit-document-linkage?utm_source=rss
published: "Mon, 21 Dec 2026 19:00:09 GMT"
---

# Amazon uses bedrock and Redshift to automate audit document linkage

> Nguồn: https://digestai.news/story/amazon-uses-bedrock-and-redshift-to-automate-audit-document-linkage?utm_source=rss · 📅 Mon, 21 Dec 2026 19:00:09 GMT

Claude Opus 5 on Bedrock discovers linkage rules from sample audit packets, then rules are encoded as SQL in Redshift. 
Hybrid pipeline (Textract + Claude Sonnet 5.5) achieved 99.4% field accuracy on digital PDFs, outperforming a VLM baseline. 
Scheduled MWAA workflow runs the SQL rules, producing reproducible audit packets and QuickSight dashboards. 
Amazon describes a workflow that uses generative AI once to discover document‑linkage rules and then applies deterministic SQL in Redshift for every transaction. The process starts with Amazon Textract extracting text, Claude Opus 5 classifying the document, and Claude Sonnet 5.5 returning structured fields. Audit‑readiness experts validate the rules, which are encoded as versioned SQL and run on a schedule via Amazon MWAA. The hybrid pipeline was benchmarked on more than 12,000 documents from the prior year and a targeted set of 110 documents. It achieved 99.4% field accuracy on digital PDFs versus 95.8% for a vision‑language model baseline, while both methods stayed above 97.9% on join‑key fields. Classification and extraction of a six‑page scanned document took about 8 seconds, allowing a single worker to process roughly 11,000 documents per day. 
Sources: AWS Machine Learning Blog , AWS Machine Learning Blog
