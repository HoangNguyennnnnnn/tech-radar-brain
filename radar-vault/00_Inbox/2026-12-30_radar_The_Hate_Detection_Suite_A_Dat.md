---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45229
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# The Hate Detection Suite: A Dataset, Classifiers, Prompts, and API for Antisemitism Detection Online

> Nguồn: https://arxiv.org/abs/2612.45229 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.45229v1 Announce Type: new 
Abstract: Detecting hate speech is necessary for understanding social attitudes and extremification, countering misinformation and terrorist content, and informing policy and model construction. Proper detection requires both datasets and classifiers. Datasets are needed to study observed subcategories and stereotypes online, as well as to train and benchmark tools that classify hate. Classifiers, which can produce labels related to hate speech based on input samples, are needed for large-scale analysis, science, and moderation. As hate speech is highly contextual, political, constantly evolving, and nuanced, both datasets and classifiers can quickly get outdated and face performance challenges. In this report, we introduce the classifier and dataset we've constructed to fill these gaps, starting with antisemitism. We found the largest limitations across antisemitism datasets to be limited context, missing modalities, limited platforms, and inconsistent definitions of antisemitism. To rectify this, we developed and released an annotation tool that allowed our social science team to build a diverse dataset addressing these problems. We release this dataset, spanning 7,892 posts across 19 platforms, including contextual and multimodal data. We then optimized prompts for generators and decision models and trained multiple classifiers, with our best classifier performing 20% better than frontier models at antisemitism classification at under 5% of the cost and 10% of the latency. We release all the optimized prompts and classifiers at https://hateapi.com, hosting the best-performing lightweight model as well for ease of use. By introducing the Hate Detection Suite, we hope to further work towards treating hate as a robust and nuanced category of harm, improving the speed and scale of studies around it.
