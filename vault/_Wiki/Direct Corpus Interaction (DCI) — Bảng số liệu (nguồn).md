---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_260505242_Beyond_Semantic_Similarity_Ret
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của Direct Corpus Interaction (DCI).
aliases: []
---

# Direct Corpus Interaction (DCI) — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[Direct Corpus Interaction (DCI)]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Model | NQ | Trivia | Bam. | Hotpot | 2Wiki | MuSiQue | Avg. | $\Delta$ Avg. |
|---|---|---|---|---|---|---|---|---|
| Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents | Retrieval Agents |
| R1-Searcher-7B | 58 | 50 | 54 | 46 | 40 | 24 | 45.3 | $\downarrow$ 7.0 |
| Search-R1-32B | 56 | 46 | 52 | 44 | 50 | 32 | 46.7 | $\downarrow$ 5.6 |
| ZeroSearch-7B | 26 | 30 | 18 | 10 | 18 | 4 | 17.7 | $\downarrow$ 34.6 |
| Verl-Tool-Search-7B-DAPO | 56 | 44 | 32 | 50 | 32 | 12 | 37.7 | $\downarrow$ 14.6 |
| ASearcher-Local-14B | 56 | 58 | 62 | 58 | 56 | 24 | 52.3 | – |
| DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents |
| DCI-Agent-Lite (GPT-5.4 nano) | 72 | 84 | 72 | 72 | 68 | 40 | 68.0 | $\uparrow$ 15.7 |
| DCI-Agent-CC (Sonnet 4.6) | 78 | 96 | 80 | 88 | 82 | 74 | 83.0 | $\uparrow$ 30.7 | 
| | BRIGHT | BRIGHT | BRIGHT | BRIGHT | BEIR | BEIR | Summary | Summary |
|---|---|---|---|---|---|---|---|---|
| Method | Bio. | Earth. | Econ. | Robotics | ArguAna | SciFact | Avg. | $\Delta$ Avg. |
| Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval | Sparse & Dense Retrieval |
| BM25 | 18.9 | 27.2 | 14.9 | 13.6 | 31.5 | 15.8 | 20.3 | $\downarrow$ 26.7 |
| OpenAI-text-emb-3-large | 23.3 | 26.7 | 19.5 | 12.8 | 58.1 | 58.1 | 33.1 | $\downarrow$ 13.9 |
| GTE-Qwen2-7B-Instruct | 30.6 | 36.4 | 17.8 | 13.2 | 62.7 | 75.3 | 39.3 | $\downarrow$ 7.7 |
| Rank-R1-14B | 31.2 | 38.5 | 21.2 | 22.6 | 31.3 | 72.2 | 36.2 | $\downarrow$ 10.8 |
| Rank1-32B | 49.7 | 35.8 | 22.0 | 22.5 | 57.6 | 74.8 | 43.7 | $\downarrow$ 3.3 |
| ReasonRank-32B | 58.2 | 48.9 | 36.6 | 33.9 | 28.7 | 75.5 | 47.0 | – |
| DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents | DCI Agents |
| DCI-Agent-Lite (GPT-5.4 nano) | 60.0 | 50.8 | 32.3 | 42.4 | 81.9 | 72.7 | 56.7 | $\uparrow$ 9.7 |
| DCI-Agent-CC (Sonnet 4.6) | 77.1 | 69.0 | 46.8 | 56.8 | 85.3 | 75.7 | 68.5 | $\uparrow$ 21.5 |

**Table 7 summarizes the retrieval corpora used across all benchmarks.**

| Corpus | Used by | # Docs | Avg. len. (words) |
|---|---|---|---|
| BrowseComp-Plus | BrowseComp-Plus | 100,195 | 5,179 |
| BRIGHT-Biology | BRIGHT-Biology | 57,359 | 48 |
| BRIGHT-Earth Science | BRIGHT-Earth Science | 121,249 | 28 |
| BRIGHT-Economics | BRIGHT-Economics | 50,220 | 52 |
| BRIGHT-Robotics | BRIGHT-Robotics | 61,961 | 25 |
| Wikipedia-18 | NQ, TriviaQA, Bamboogle, | 21,015,324 | 100 |
| | HotpotQA, 2WikiMHQA, MuSiQue | | |
| BEIR-ArguAna | BEIR-ArguAna | 8,674 | 167 |
| BEIR-SciFact | BEIR-SciFact | 5,183 | 214 |