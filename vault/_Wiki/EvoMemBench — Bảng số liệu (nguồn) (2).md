---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_260518421_EvoMemBench_Benchmarking_Agent
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của EvoMemBench.
aliases: []
---

# EvoMemBench — Bảng số liệu (nguồn) (2)

Bảng số liệu chép **nguyên văn** từ nguồn của [[EvoMemBench]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

**Table 10: Efficiency comparison on CrossEp-Emb tasks measured by token usage. Lower is better. The best result in each column is bolded and the runner-up is underlined. | Method | Examine in Light | Pick & Place | Clean & Place | Cool & Place | Heat & Place | Pick Two & Place | Avg. (Weighted) | |---|---|---|---|---|---|---|---| | [[GPT-5]]-mini | 40382 | 26094 | 63944 | 67886 | 56080 | 43831 | 48043 **

| Method | Gorilla File / System | Vehicle / Control | Trading / Bots | Travel / Booking | Average |
|---|---|---|---|---|---|
| Gemini-3-Flash | 12.40 | 14.08 | 12.28 | 12.86 | 12.90 |
| GPT-5-mini | 12.18 | 12.70 | 10.40 | 10.68 | 11.49 |
| DeepSeek-V3.2 | 14.82 | 13.44 | 10.40 | 10.90 | 12.39 |
| BM25 | 18.08 | 15.94 | 12.52 | 11.80 | 14.59 |
| Qwen3-Emb-4B | 17.50 | 15.54 | 12.16 | 10.82 | 14.01 |
| GraphRAG | 19.20 | 14.28 | 11.78 | 11.00 | 14.07 |
| ReasoningBank | 18.92 | 15.66 | 12.16 | 12.16 | 14.73 |
| ACE | 18.62 | 16.02 | 7.94 | 10.60 | 13.30 |
| Mem0 | 15.00 | 14.94 | 10.86 | 11.42 | 13.06 |
| AgentKB | 23.44 | 20.16 | 13.26 | 12.50 | 17.33 |
| AWM | 17.70 | 14.48 | 12.00 | 10.42 | 13.65 |
| SkillWeaver | 16.88 | 13.96 | 10.88 | 11.36 | 13.27 |
| MemEvolve | 17.90 | 15.54 | 11.18 | 11.32 | 13.99 |
| MemOS | 15.76 | 14.30 | 10.32 | 11.40 | 12.95 |
| MemoryOS | 19.38 | 15.02 | 15.82 | 12.30 | 15.63 |
| A-MEM | 19.48 | 13.98 | 12.56 | 10.76 | 13.20 | 
| Method | Gorilla File / System | Vehicle / Control | Trading / Bots | Travel / Booking | Average |
|---|---|---|---|---|---|
| Gemini-3-Flash | 46221 | 51252 | 37416 | 57043 | 47983 |
| GPT-5-mini | 36699 | 39325 | 26520 | 37108 | 34913 |
| DeepSeek-V3.2 | 67664 | 60192 | 39266 | 56026 | 55787 |
| BM25 | 254111 | 221727 | 167244 | 168780 | 202966 |
| Qwen3-Emb-4B | 230714 | 203511 | 167175 | 144507 | 186477 |
| GraphRAG | 270176 | 193998 | 158727 | 154069 | 194243 |
| ReasoningBank | 102835 | 83237 | 59223 | 74413 | 79927 |
| ACE | 139608 | 127034 | 67865 | 102581 | 109272 |
| Mem0 | 79390 | 79831 | 54195 | 70791 | 71052 |
| AgentKB | 145361 | 134314 | 78242 | 91854 | 112333 |
| AWM | 92055 | 74334 | 58037 | 60606 | 71258 |
| SkillWeaver | 83388 | 67458 | 47794 | 63644 | 65571 |
| MemEvolve | 97691 | 85105 | 54285 | 71952 | 77258 |
| MemOS | 79324 | 70373 | 44716 | 65292 | 64926 |
| MemoryOS | 125445 | 102908 | 181489 | 102188 | 128033 |
| A-MEM | 217512 | 153201 | 210504 | 143973 | 181298 | 
| Method | xbench | WebWalkerQA | xbench $\rightarrow$ WebWalkerQA | WebWalkerQA $\rightarrow$ xbench |
|---|---|---|---|---|
| Gemini-3-Flash | 11.10 | 9.95 | - | - |
| GPT-5-mini | 12.63 | 10.07 | - | - |
| DeepSeek-V3.2 | 10.01 | 8.12 | - | - |
| BM25 | 10.92 | 10.24 | 10.44 | 12.06 |
| Qwen3-Emb-4B | 12.41 | 9.82 | 9.84 | 11.65 |
| GraphRAG | 11.68 | 8.81 | 10.55 | 11.40 |
| ReasoningBank | 11.92 | 9.59 | 9.29 | 11.39 |
| ACE | 12.92 | 10.09 | 10.48 | 10.59 |
| Mem0 | 12.20 | 9.74 | 10.01 | 12.79 |
| AgentKB | 12.62 | 9.85 | 10.46 | 11.49 |
| AWM | 12.19 | 9.51 | 10.09 | 10.94 |
| SkillWeaver | 12.08 | 9.62 | 9.96 | 11.79 |
| MemEvolve | 12.31 | 9.84 | 9.81 | 11.65 |
| MemOS | 11.17 | 9.84 | 10.17 | 14.49 |
| MemoryOS | 14.24 | 12.08 | 12.55 | 13.89 |
| A-MEM | 14.20 | 11.31 | 12.35 | 12.65 | 
| Method | xbench | WebWalkerQA | xbench $\rightarrow$ WebWalkerQA | WebWalkerQA $\rightarrow$ xbench |
|---|---|---|---|---|
| Gemini-3-Flash | 269911 | 140189 | - | - |
| GPT-5-mini | 306538 | 138425 | - | - |
| DeepSeek-V3.2 | 377624 | 164081 | - | - |
| BM25 | 384243 | 180381 | 302560 | 431878 |
| Qwen3-Emb-4B | 451976 | 262780 | 256687 | 412250 |
| GraphRAG | 432288 | 220649 | 289542 | 402795 |
| ReasoningBank | 287683 | 132898 | 131799 | 281394 |
| ACE | 481140 | 366907 | 409670 | 815386 |
| Mem0 | 316996 | 138051 | 137435 | 317055 |
| AgentKB | 344953 | 136622 | 156246 | 266775 |
| AWM | 301893 | 138651 | 150348 | 259937 |
| SkillWeaver | 293638 | 130577 | 143156 | 286286 |
| MemEvolve | 294272 | 142265 | 145114 | 284052 |
| MemOS | 260389 | 140872 | 156330 | 316401 |
| MemoryOS | 280934 | 161801 | 151790 | 309810 |
| A-MEM | 553566 | 340888 | 396823 | 454250 |

**Table 16: Efficiency comparison on InEp-Exec under the 16K setting, measured by average steps. Lower is better. The best result in each column is bolded and the runner-up is underlined. | Method | Gorilla File / System | Vehicle / Control | Trading / Bots | Travel / Booking | Average | |---|---|---|---|---|---| | Gemini-3-Flash | 12.73 | 13.73 | 17.02 | 13.22 | 14.11 | | GPT-5-mini | 12.56 | 12.72**

| Method | Gorilla File System | Gorilla File System | Gorilla File System | Gorilla File System | Vehicle Control | Vehicle Control | Vehicle Control | Vehicle Control | Trading Bots | Trading Bots | Trading Bots | Trading Bots | Travel Booking | Travel Booking | Travel Booking | Travel Booking | Overall | Overall | Overall | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K |
| Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM |
| Gemini-3-Flash | 77.4 | 74.0 | 77.6 | 75.2 | 76.9 | 80.6 | 77.2 | 71.2 | 52.5 | 91.2 | 85.2 | 88.7 | 76.2 | 78.5 | 75.2 | 70.1 | 70.7 | 81.0 | 78.8 | 76.3 |
| GPT-5-mini | 58.7 | 61.8 | 63.7 | 62.4 | 62.3 | 59.9 | 56.2 | 55.9 | 48.5 | 78.7 | 82.0 | 80.6 | 56.7 | 53.2 | 57.7 | 54.0 | 56.5 | 63.4 | 64.9 | 63.2 |
| DeepSeek-V3.2 | 76.9 | 75.5 | 73.2 | 76.2 | 57.2 | 60.1 | 60.2 | 60.5 | 29.4 | 50.3 | 54.6 | 52.2 | 40.2 | 37.9 | 35.8 | 40.3 | 50.9 | 56.0 | 55.9 | 57.3 |
| Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory |
| BM25 | 77.4 | 80.9 | 72.8 | 76.5 | 68.8 | 63.6 | 58.3 | 65.0 | 34.1 | 63.2 | 54.5 | 48.7 | 47.6 | 47.4 | 38.8 | 45.0 | 57.0 | 63.8 | 56.1 | 58.8 |
| Qwen3-Emb-4B | 58.7 | 81.1 | 68.7 | 80.3 | 65.0 | 64.7 | 60.6 | 58.4 | 37.7 | 47.6 | 55.6 | 50.0 | 54.7 | 45.3 | 49.1 | 46.3 | 54.0 | 59.7 | 58.5 | 58.8 |
| GraphRAG | 76.9 | 80.2 | 80.2 | 79.1 | 61.5 | 58.8 | 64.4 | 60.6 | 33.8 | 43.4 | 56.8 | 47.5 | 45.0 | 48.4 | 50.8 | 45.4 | 54.3 | 57.7 | 63.0 | 58.2 |
| Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory |
| MemAgent | 70.6 | 74.8 | 79.8 | 72.0 | 56.5 | 51.3 | 52.4 | 56.4 | 28.8 | 49.8 | 52.9 | 60.0 | 28.0 | 43.6 | 36.2 | 37.3 | 46.0 | 54.9 | 55.3 | 56.4 |
| MemoBrain | 69.0 | 72.5 | 78.6 | 73.4 | 60.7 | 54.5 | 60.3 | 61.9 | 24.8 | 44.9 | 57.0 | 50.4 | 42.1 | 35.4 | 40.7 | 44.9 | 49.1 | 51.8 | 59.1 | 57.6 |
| General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory |
| Mem0 | 78.7 | 70.4 | 70.9 | 82.5 | 63.9 | 62.0 | 59.8 | 58.5 | 36.8 | 56.6 | 47.0 | 46.4 | 46.2 | 41.0 | 43.1 | 47.2 | 56.4 | 57.5 | 55.2 | 58.6 |
| A-MEM | 76.4 | 75.0 | 76.2 | 72.8 | 67.2 | 62.9 | 54.8 | 65.7 | 37.2 | 43.8 | 56.4 | 47.2 | 41.3 | 48.4 | 44.7 | 43.3 | 55.5 | 57.5 | 58.0 | 57.3 |
| MemOS | 76.9 | 75.2 | 79.0 | 76.0 | 63.6 | 55.4 | 61.0 | 57.2 | 32.8 | 51.9 | 55.2 | 53.9 | 45.7 | 34.4 | 37.0 | 35.3 | 54.8 | 54.2 | 58.0 | 55.6 |
| MemoryOS | 75.4 | 79.9 | 72.5 | 73.6 | 57.8 | 54.9 | 62.6 | 61.2 | 26.4 | 53.6 | 50.0 | 21.5 | 38.7 | 42.1 | 39.5 | 49.8 | 49.6 | 57.6 | 56.1 | 51.5 |
| Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory |
| AWM | 75.2 | 74.9 | 78.3 | 77.9 | 60.0 | 65.8 | 63.8 | 50.2 | 37.0 | 70.7 | 85.0 | 52.3 | 43.9 | 50.3 | 47.0 | 42.4 | 54.0 | 65.4 | 68.5 | 55.7 |
| SkillWeaver | 75.1 | 72.6 | 73.8 | 74.9 | 61.3 | 63.0 | 69.4 | 67.4 | 31.4 | 49.6 | 67.7 | 52.3 | 46.4 | 47.0 | 50.7 | 51.5 | 53.5 | 58.0 | 65.4 | 61.5 |
| AgentKB | 75.0 | 79.9 | 77.2 | 74.0 | 22.6 | 61.6 | 58.1 | 74.7 | 46.2 | 48.3 | 75.6 | 66.6 | 44.7 | 39.1 | 36.1 | 39.9 | 47.1 | 57.2 | 61.7 | 63.8 |
| ACE | 76.6 | 70.8 | 78.4 | 78.1 | 59.3 | 51.8 | 53.7 | 59.9 | 26.8 | 48.0 | 52.9 | 52.6 | 45.3 | 40.9 | 43.7 | 41.6 | 52.0 | 52.8 | 57.2 | 58.0 |
| ReasoningBank | 83.3 | 75.4 | 74.6 | 79.0 | 69.6 | 65.9 | 64.7 | 67.5 | 32.3 | 50.9 | 45.0 | 56.7 | 50.4 | 60.8 | 45.2 | 53.6 | 58.9 | 63.2 | 57.4 | 64.2 |
| Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory |
| MemEvolve | 74.1 | 73.5 | 74.8 | 79.1 | 67.7 | 66.1 | 79.1 | 69.0 | 41.0 | 64.2 | 75.0 | 58.3 | 53.9 | 45.1 | 44.2 | 50.8 | 59.2 | 62.2 | 68.3 | 64.3 |