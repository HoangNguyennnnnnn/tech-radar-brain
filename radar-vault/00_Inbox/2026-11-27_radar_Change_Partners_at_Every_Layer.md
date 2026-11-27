---
confidence: low
created: 2026-11-27
published: Thu, 26 Nov 2026 00:00:00 -0500
source: https://arxiv.org/abs/2611.33308
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Change Partners at Every Layer: Balanced Random Regrouping for Model Merging

> Nguồn: https://arxiv.org/abs/2611.33308 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

Computer Science > Machine Learning 
 
 arXiv:2611.33308 (cs) 
 [Submitted on 24 Nov 2026] 
 Title: Change Partners at Every Layer: Balanced Random Regrouping for Model Merging 
 Authors: Kaiyang Li , Shaobo Han , Shihao Ji 
 View a PDF of the paper titled Change Partners at Every Layer: Balanced Random Regrouping for Model Merging, by Kaiyang Li and 2 other authors 
 View PDF HTML (experimental) Abstract: Model merging combines fine-tuned experts into one model that serves many tasks without retraining, but merging many experts this way substantially reduces accuracy. Grouping offers a middle ground: at every layer or weight matrix, the $N$ experts are divided into $K<N$ groups, the experts in a group are merged into one shared module, and a task uses the module merged from its expert's group. Natural choices are to keep the same partners across layers or to group similar experts. Surprisingly, we find that randomly changing partners at every layer outperforms both. We call this Balanced Random Regrouping (BRR): it independently partitions the experts into $K$ equal-sized random groups at each layer (BRR-layer) or weight matrix (BRR-matrix) and merges each group with an existing method. With validation-selected merge scales, both BRR variants outperform reusing one grouping across layers in all 24 CLIP settings, by 1.0-6.8 points, and BRR-matrix also outperforms the similarity-based FlexMerge in every setting. A first-order analysis explains this gain. At each layer, merging a task's expert with its partners shifts the task's output features; when the partners are the same at every layer, these shifts tend to point in similar directions and add up, whereas with new partners at every layer they vary independently and add up less on average. A series of experiments supports this analysis, which further guides a grouping search that can outperform BRR. Comments: 26 pages, including appendix 
 Subjects: Machine Learning (cs.LG) ; Computer Vision and Pattern Recognition (cs.CV) 
 Cite as: arXiv:2611.33308 [cs.LG] 
 (or arXiv:2611.33308v1 [cs.LG] for this version) 
 https://doi.org/10.48550/arXiv.2611.33308 arXiv-issued DOI via DataCite (pending registration) 
 
 
 
 
 
 Submission history 
 From: Kaiyang Li [ view email ] 
 [v1] Tue, 24 Nov 2026 19:01:57 UTC (152 KB) 
 
 
 Full-text links: Access Paper: 
 View a PDF of the paper titled Change Partners at Every Layer: Balanced Random Regrouping for Model Merging, by Kaiyang Li and 2 other authors 
 View PDF 
 HTML (experimental) 
 TeX Source 
 view license 
 
 Additional Features 
 Audio Summary 
 
 Current browse context: 
 cs.LG 
 < prev | next > 
 
 new | recent | 2026-11 
 Change to browse by: cs cs.CV 
 
 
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
 
 IArxiv recommender toggle 
 IArxiv Recommender ( What is IArxiv? ) 
 
 
 
 Author 
 Venue 
 Institution 
 Topic 
 
 
 
 
 
 
 
 
 
 About arXivLabs arXivLabs: experimental projects with community collaborators 
 arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website. 
 Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them. 
 Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs . 
 
 
 
 
 
 
 
 Which authors of this paper are endorsers? | Disable MathJax ( What is MathJax? )