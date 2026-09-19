---
type: rss-capture
created: 2026-09-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.18842
published: "Thu, 17 Sep 2026 16:55:14 +0000"
---

# Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data

> Nguồn: https://arxiv.org/abs/2609.18842 · 📅 Thu, 17 Sep 2026 16:55:14 +0000

Computer Science > Artificial Intelligence 
 
 arXiv:2609.18842 (cs) 
 [Submitted on 16 Sep 2026] 
 Title: Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data 
 Authors: Jinli Hu , Ross M. Clarke , Yichuan Zhang , José Miguel Hernández-Lobato 
 View a PDF of the paper titled Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data, by Jinli Hu and 2 other authors 
 View PDF HTML (experimental) Abstract: The scaling laws hold that a language model grows more capable with more parameters and more training data, and Mixture-of-Experts (MoE) architectures have ridden these laws to remarkable results, activating only a fraction of an enormous stored parameter bank for each token. That success is built on static pretraining data. A deployed model faces a different world, where much of the data that would make it more useful is not in its training set but in the live interaction it is currently handling, such as the facts a user supplies or the corrections they give. A conventional model cannot learn from this data, because its weights are frozen after training. Instead, the knowledge and behaviour supplied at run time are placed in the prompt, by retrieval or instruction, and re-read on every request only to be discarded once the request ends. We ask how an architecture could learn from live interaction by writing it into its weights. Taking inspiration from MoE, we propose the \textbf{Infinite-Parameter LLM}. A compact hypernetwork turns the data given at run time into a low-rank modulation of a shared base network, so the feed-forward weights are generated from live data rather than stored in a fixed bank. Where prior weight generators read the context once and freeze, we carry a Bayesian belief over the generator's latent code and update it online, so the effective weight is re-derived from that evolving belief as the session proceeds rather than fixed after one read. The stored footprint stays fixed, yet the weights the model can compile are effectively infinite. For the knowledge and behaviour supplied at run time, carrying them in the weights rather than the prompt is amortized in compute, frees the context window, persists across turns, and can generalise better than in-context use. We specify an evaluation protocol that tests exactly this against in-context learning and retrieval. Subjects: Artificial Intelligence (cs.AI) ; Machine Learning (cs.LG) 
 Cite as: arXiv:2609.18842 [cs.AI] 
 (or arXiv:2609.18842v1 [cs.AI] for this version) 
 https://doi.org/10.48550/arXiv.2609.18842 arXiv-issued DOI via DataCite (pending registration) 
 
 
 
 
 
 Submission history 
 From: Jinli Hu Dr [ view email ] 
 [v1] Wed, 16 Sep 2026 15:49:34 UTC (50 KB) 
 
 
 Full-text links: Access Paper: 
 View a PDF of the paper titled Infinite-Parameter LLMs: Generating and Adapting Weights from Live Data, by Jinli Hu and 2 other authors 
 View PDF 
 HTML (experimental) 
 TeX Source 
 view license 
 
 Current browse context: 
 cs.AI 
 < prev | next > 
 
 new | recent | 2026-09 
 Change to browse by: cs cs.LG 
 
 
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
