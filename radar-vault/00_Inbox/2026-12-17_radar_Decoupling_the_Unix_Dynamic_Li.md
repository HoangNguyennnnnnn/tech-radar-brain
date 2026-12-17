---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23815
published: "Wed, 16 Dec 2026 14:01:47 +0000"
---

# Decoupling the Unix Dynamic Linker from the C Library

> Nguồn: https://arxiv.org/abs/2612.23815 · 📅 Wed, 16 Dec 2026 14:01:47 +0000

Computer Science > Operating Systems 

arXiv:2612.23815 (cs) 
[Submitted on 15 Dec 2026] 
Title: Decoupling the Unix Dynamic Linker from the C Library 
Authors: Rui Ueyama , Takahiro Shinagawa 
View a PDF of the paper titled Decoupling the Unix Dynamic Linker from the C Library, by Rui Ueyama and 1 other authors 
View PDF HTML (experimental) Abstract: The loader, or dynamic linker, builds a process's memory image before the program runs. Its work includes mapping shared libraries into memory, resolving symbols and applying relocations. On Unix-like systems, the loader is tightly coupled with the C library. A program that uses a loader of its own must therefore also bring its own libc in place of the system's, which is too great a maintenance burden for most developers. This holds back innovation in the loader. This paper shows that the loader and libc can be separated. We define a small public interface between them. In it, the loader owns loading, linking and thread-local storage, and libc owns everything else. We reorganize glibc, musl and FreeBSD's libc around the interface without changing their ABIs and validate them with their own test suites. To demonstrate what the separation enables, we write a loader from scratch that works with all three C libraries. We add three features to it, such as performing a whole-program analysis at load time to strengthen control-flow protection. Each needs only a small change to the loader and none to libc. With this separation, loader ideas that required changing libc for everyone can now be explored by anyone in their own programs. 
| Comments: | 14 pages |
|---|---|
| Subjects: | Operating Systems (cs.OS) ; Software Engineering (cs.SE) |
| Cite as: | arXiv:2612.23815 [cs.OS] |
| | (or arXiv:2612.23815v1 [cs.OS] for this version) |
| | https://doi.org/10.48550/arXiv.2612.23815 Focus to learn more arXiv-issued DOI via DataCite (pending registration) | 

Submission history 
From: Rui Ueyama [ view email ] 
[v1] Tue, 15 Dec 2026 06:05:52 UTC (32 KB) 

Full-text links: Access Paper: 
View a PDF of the paper titled Decoupling the Unix Dynamic Linker from the C Library, by Rui Ueyama and 1 other authors 
View PDF 
HTML (experimental) 
TeX Source 
view license 

Additional Features 
Audio Summary 

Current browse context: 
cs.OS 
< prev | next > 

new | recent | 2026-12 
Change to browse by: cs cs.SE 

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
