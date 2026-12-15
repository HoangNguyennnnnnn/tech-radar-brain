---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17797
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# IIT Patna at "ICMI 2026 Grand Challenge on Cross-Cultural Misogynistic Meme Detection (CC-MMD)"

> Nguồn: https://arxiv.org/abs/2612.17797 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17797v1 Announce Type: new 
Abstract: Misogynistic memes convey harm through the interplay of image and text, and whether a meme is perceived as misogynistic depends on the cultural background of the viewer. The ICMI 2026 CC-MMD Grand Challenge evaluates this setting on Tamil, Malayalam, Chinese, and English memes annotated from Indian, Chinese, and Irish cultural perspectives. Task A evaluates single-culture prediction from one selected perspective, while Task B evaluates cross-cultural prediction of all available perspectives; both are ranked by Macro-F1. The challenge had 70 participating teams, of which 29 submitted 60 valid runs. IITP_CV ranked 1st on the Chinese-perspective Task A leaderboards for Tamil, Malayalam, and English, 4th of 6 on Chinese (original culture) with 0.886 Macro-F1, and its Task B entry IITP_CV11 ranked 8th of 17 on English with 0.717 Macro-F1. iitpcvgrp17 ranked 1st on the Chinese partition from the Indian perspective in Task A. This paper presents the methods of IITP_CV and iitpcvgrp17. IITP_CV11 and iitpcvgrp17 pair a CLIP image encoder with XLM-RoBERTa and fuse the two modalities with bidirectional cross-modal attention conditioned on a learned culture embedding, while the IITP_CV Task A model combines EfficientNet-B2 and XLM-RoBERTa through cross-attention and gated fusion. IITP_CV11 predicts all perspectives with three jointly trained heads, while iitpcvgrp17 adds R-Drop, weight averaging, and a cross-lingual proxy training set for the Chinese partition. The results show that culture-conditioned multimodal models with multilingual text encoders are effective for culture-aware misogyny detection.
