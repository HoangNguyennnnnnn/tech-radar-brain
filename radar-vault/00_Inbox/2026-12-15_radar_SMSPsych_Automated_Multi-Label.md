---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17579
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# SMSPsych: Automated Multi-Label Mapping of Psychological Techniques and Factors in SMS Texts

> Nguồn: https://arxiv.org/abs/2612.17579 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17579v1 Announce Type: new 
Abstract: Smishing (SMS phishing) is a growing fraudulent threat that relies more on exploiting users' cognitive vulnerabilities rather than technical vulnerabilities. However, most existing defenses tackle this problem as binary classifiers (benign or malicious) that act on message textual and technical features, which lack cognitive or psychological context. In this paper, we frame smishing analysis as a problem of understanding attackers' psychological techniques (PTs) employed within the message to exploit certain user cognitive or psychological factors (PFs). Another major challenge in reliable PF/PT mapping is the absence of ground-truth dataset. To address these challenges, we propose SMSPsych, an automated method that takes in any raw SMS text message as input and maps it to corresponding PT and PF labels. We use three proprietary frontier LLMs (Claude, GPT, and Grok) only to propose candidate labels that are finalized through human review. We then evaluate eleven configurations of substantially smaller mapping models on a corpus of 2,110 labeled (smishing and benign) SMS messages, including five generative models (with 3.8B-9B parameters) under zero-shot prompting and low-rank fine-tuning, and a fine-tuned 110M-parameter encoder. It is important to note that smishing detection and evaluating their accuracy are outside the scope of this paper. Overall, our results show that compact models can support multi-label mapping of SMSes to PT and PF labels.
