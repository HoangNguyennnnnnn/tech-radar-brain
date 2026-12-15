---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17924
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# FABLoc: Forward Alarm Triggering and Backward Error Localization for Online Auditing of Multi-Agent Systems

> Nguồn: https://arxiv.org/abs/2612.17924 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

Computer Science > Artificial Intelligence 

arXiv:2612.17924 (cs) 
[Submitted on 11 Dec 2026] 
Title: FABLoc: Forward Alarm Triggering and Backward Error Localization for Online Auditing of Multi-Agent Systems 
Authors: Taiyu Zhu , Yifan Wu , Weilin Jin , Ying Li 
View a PDF of the paper titled FABLoc: Forward Alarm Triggering and Backward Error Localization for Online Auditing of Multi-Agent Systems, by Taiyu Zhu and 3 other authors 
View PDF HTML (experimental) Abstract: Multi-agent systems solve complex tasks through sustained interaction, yet local errors can propagate through execution and ultimately cause task failure. Most prior work relies on post-hoc failure attribution using complete trajectories, thereby preventing failures from being detected during execution. Recent studies have begun to audit trajectories online during execution. With only a growing prefix available, evidence revealing a decisive error may not emerge until later steps. Existing online approaches to general task failures either identify the alarmed step as the error or return alarm and localization in a single prediction, leaving their temporal gap implicit. To address this gap, we propose FABLoc, a coupled two-stage framework that decomposes online auditing into forward alarm triggering and backward error localization. Based on step representations from a frozen text encoder, the forward stage compares each observed state with its normal prediction and models the first alarm from the increase in evidence over its preceding maximum. The backward stage matches observed deviations to candidate states in the prefix and selectively aggregates their support to localize the decisive error. Selective gradient coupling allows localization supervision to refine the representations used for alarm triggering. On AFTraj-2K, FABLoc improves Exact-F1 by 7.89 points and reduces ASS by about 51% over AgentForesight-7B, while achieving an auditing latency of 0.0147 s/step. It also achieves the best performance on Who&When. 
| Comments: | 20 pages, 7 figures. Accepted by AAAI-27 |
|---|---|
| Subjects: | Artificial Intelligence (cs.AI) |
| Cite as: | arXiv:2612.17924 [cs.AI] |
| | (or arXiv:2612.17924v1 [cs.AI] for this version) |
| | https://doi.org/10.48550/arXiv.2612.17924 Focus to learn more arXiv-issued DOI via DataCite (pending registration) | 

Submission history 
From: Taiyu Zhu [ view email ] 
[v1] Fri, 11 Dec 2026 03:29:53 UTC (10,101 KB) 

Full-text links: Access Paper: 
View a PDF of the paper titled FABLoc: Forward Alarm Triggering and Backward Error Localization for Online Auditing of Multi-Agent Systems, by Taiyu Zhu and 3 other authors 
View PDF 
HTML (experimental) 
TeX Source 
view license 

Additional Features 
Audio Summary 

Current browse context: 
cs.AI 
< prev | next > 

new | recent | 2026-12 
Change to browse by: cs 

References & Citations 
SciX 
Google Scholar 
Semantic Scholar 

Loading... 
BibTeX formatted citation 

loading... 
Data provided by: 

Bookmark 

Bibliographic Tools Bibliographic and Citation Tools 
Bibliographic Explorer Toggle 
Bibliographic Explorer ( What is the Explorer? ) 

Connected Papers Toggle 
Connected Papers ( What is Connected Papers? ) 

Litmaps Toggle 
Litmaps ( What is Litmaps? ) 

scite.ai Toggle 
scite Smart Citations ( What are Smart Citations? ) 

Code, Data, Media Code, Data and Media Associated with this Article 
alphaXiv Toggle 
alphaXiv ( What is alphaXiv? ) 

Links to Code Toggle 
CatalyzeX Code Finder for Papers ( What is CatalyzeX? ) 

DagsHub Toggle 
DagsHub ( What is DagsHub? ) 

GotitPub Toggle 
Gotit.pub ( What is GotitPub? ) 

Huggingface Toggle 
Hugging Face ( What is Huggingface? ) 

ScienceCast Toggle 
ScienceCast ( What is ScienceCast? ) 

Demos Demos 
Replicate Toggle 
Replicate ( What is Replicate? ) 

Spaces Toggle 
Hugging Face Spaces ( What is Spaces? ) 

Spaces Toggle 
TXYZ.AI ( What is TXYZ.AI? ) 

Related Papers Recommenders and Search Tools 
Link to Influence Flower 
Influence Flower ( What are Influence Flowers? ) 

Core recommender toggle 
CORE Recommender ( What is CORE? ) 

Author 
Venue 
Institution 
Topic 

About arXivLabs arXivLabs: experimental projects with community collaborators 
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website. 
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them. 
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs . 

Which authors of this paper are endorsers? | Disable MathJax ( What is MathJax? )
