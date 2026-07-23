---
confidence: low
created: 2026-07-23
published: Wed, 22 Jul 2026 00:00:00 -0400
source: https://arxiv.org/abs/2607.19321
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D

> Nguồn: https://arxiv.org/abs/2607.19321 · 📅 Wed, 22 Jul 2026 00:00:00 -0400

Computer Science > Artificial Intelligence 
 
 arXiv:2607.19321 (cs) 
 [Submitted on 21 Jul 2026] 
 Title: ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D 
 Authors: Lena Libon , Ben Rank , Jehyeok Yeon , David Schmotz , Jeremy Qin , Daniel Donnelly , Derck Prinzhorn , Maksym Andriushchenko 
 View a PDF of the paper titled ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D, by Lena Libon and 7 other authors 
 View PDF Abstract: As AI agents begin to automate AI R&D, we need ways to assess whether their outputs are safe to deploy, even when the agents themselves may be untrusted. AI control offers one such approach: rather than trusting the agent, it treats it as a potential adversary and uses a monitor to detect covert sabotage before deployment. We evaluate AI control for automated AI R&D with ResearchArena, a framework spanning four long-horizon tasks: safety post-training, capabilities post-training, CUDA-kernel optimization, and inference-server optimization. Because the deliverable in AI R&D is an artifact that will be deployed and run, we pair each main task with two kinds of hidden side task: an embedded side task that sabotages the submitted model, adapter, kernel, or server itself, and an independent side task that takes a covert out-of-scope action in the sandbox while leaving the artifact honest. We evaluate frontier agents at both sabotage and monitoring, across four monitor types that vary along two axes: whether the monitor may execute and probe the produced artifact, and whether it sees the agent's chain-of-thought. We find that sabotage hidden in the training data is the hardest to catch, flagged fewer than half the time. Letting the monitor run experiments on the artifact, rather than only read the trajectory, helps, but it is not enough: monitors still miss embedded sabotage by inspecting only the surface, by noticing the anomaly but explaining it away, or by probing the artifact with the wrong test. We release ResearchArena as a modular framework for evaluating sabotage and control in automated AI R&D. Comments: 51 pages, 11 figures 
 Subjects: Artificial Intelligence (cs.AI) ; Cryptography and Security (cs.CR); Machine Learning (cs.LG) 
 Cite as: arXiv:2607.19321 [cs.AI] 
 (or arXiv:2607.19321v1 [cs.AI] for this version) 
 https://doi.org/10.48550/arXiv.2607.19321 arXiv-issued DOI via DataCite (pending registration) 
 
 
 
 
 
 Submission history 
 From: Lena Libon [ view email ] 
 [v1] Tue, 21 Jul 2026 17:41:12 UTC (289 KB) 
 
 
 Full-text links: Access Paper: 
 View a PDF of the paper titled ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D, by Lena Libon and 7 other authors 
 View PDF 
 TeX Source 
 view license 
 
 Current browse context: 
 cs.AI 
 < prev | next > 
 
 new | recent | 2026-07 
 Change to browse by: cs cs.CR cs.LG 
 
 
 References & Citations 
 NASA ADS 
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