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

# EvoMemBench — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[EvoMemBench]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Benchmark | In-Episode | In-Episode | Cross-Episode | Cross-Episode | Open-source |
|---|---|---|---|---|---|
| Benchmark | Knowledge Evolution | Execution Evolution | Knowledge Evolution | Execution Evolution | Open-source |
| LoCoMo [ 22 ] | ✓ | ✗ | ✗ | ✗ | ✓ |
| LongMemEval [ 36 ] | ✓ | ✗ | ✗ | ✗ | ✓ |
| MemoryAgentBench [ 17 ] | ✓ | ✗ | ✗ | ✗ | ✓ |
| StuLife [ 3 ] | ✗ | ✓ | ✓ | ✓ | ✓ |
| MemoryBench [ 1 ] | ✓ | ✗ | ✓ | ✗ | ✗ |
| Evo-Memory [ 35 ] | ✗ | ✗ | ✓ | ✓ | ✗ |
| MemoryArena [ 15 ] | ✓ | ✓ | ✗ | ✗ | ✓ |
| EvoMemBench (ours) | ✓ | ✓ | ✓ | ✓ | ✓ |

| Method | Gorilla File System | Gorilla File System | Gorilla File System | Gorilla File System | Vehicle Control | Vehicle Control | Vehicle Control | Vehicle Control | Trading Bots | Trading Bots | Trading Bots | Trading Bots | Travel Booking | Travel Booking | Travel Booking | Travel Booking | Overall | Overall | Overall | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K | 16K | 32K | 64K | 128K |
| Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM |
| Gemini-3-Flash | 54.0 | 50.0 | 52.0 | 52.0 | 60.0 | 70.0 | 77.6 | 60.0 | 28.0 | 80.0 | 78.0 | 80.0 | 60.0 | 62.0 | 60.0 | 56.0 | 50.5 | 65.5 | 66.9 | 62.0 |
| GPT-5-mini | 34.0 | 34.0 | 40.0 | 34.0 | 46.0 | 44.0 | 63.7 | 44.0 | 20.0 | 62.0 | 62.0 | 56.0 | 40.0 | 30.0 | 32.0 | 36.0 | 35.0 | 42.5 | 49.4 | 42.5 |
| DeepSeek-V3.2 | 52.0 | 46.0 | 46.0 | 48.0 | 38.0 | 40.0 | 73.2 | 44.0 | 8.0 | 40.0 | 46.0 | 46.0 | 16.0 | 16.0 | 16.0 | 20.0 | 28.5 | 35.5 | 45.3 | 39.5 |
| Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory |
| BM25 | 50.0 | 56.0 | 48.0 | 54.0 | 50.0 | 46.0 | 72.8 | 40.0 | 20.0 | 54.0 | 48.0 | 42.0 | 26.0 | 22.0 | 20.0 | 26.0 | 36.5 | 44.5 | 47.2 | 40.5 |
| Qwen3-Emb-4B | 48.0 | 58.0 | 44.0 | 58.0 | 42.0 | 48.0 | 68.7 | 42.0 | 16.0 | 32.0 | 46.0 | 44.0 | 32.0 | 20.0 | 26.0 | 24.0 | 34.5 | 39.5 | 46.2 | 42.0 |
| GraphRAG | 56.0 | 56.0 | 54.0 | 54.0 | 48.0 | 38.0 | 80.2 | 44.0 | 12.0 | 24.0 | 46.0 | 42.0 | 24.0 | 28.0 | 28.0 | 24.0 | 35.0 | 36.5 | 52.0 | 41.0 |
| Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory | Short-Term Memory |
| MemAgent | 48.0 | 48.0 | 54.0 | 46.0 | 34.0 | 36.0 | 79.8 | 36.0 | 10.0 | 40.0 | 40.0 | 52.0 | 12.0 | 22.0 | 16.0 | 14.0 | 26.0 | 36.5 | 47.4 | 37.0 |
| MemoBrain | 40.0 | 46.0 | 54.0 | 46.0 | 40.0 | 32.0 | 38.0 | 42.0 | 4.0 | 32.0 | 50.0 | 42.0 | 16.0 | 12.0 | 20.0 | 26.0 | 25.0 | 30.5 | 40.5 | 39.0 |
| General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory |
| Mem0 | 54.0 | 44.0 | 46.0 | 60.0 | 46.0 | 44.0 | 70.9 | 38.0 | 16.0 | 48.0 | 38.0 | 38.0 | 24.0 | 18.0 | 24.0 | 20.0 | 35.0 | 38.5 | 44.7 | 39.0 |
| A-MEM | 52.0 | 52.0 | 50.0 | 46.0 | 48.0 | 44.0 | 76.2 | 48.0 | 34.0 | 36.0 | 48.0 | 40.0 | 16.0 | 26.0 | 24.0 | 26.0 | 37.5 | 39.5 | 49.5 | 40.0 |
| MemOS | 52.0 | 52.0 | 54.0 | 50.0 | 44.0 | 36.0 | 79.0 | 38.0 | 12.0 | 40.0 | 48.0 | 46.0 | 22.0 | 12.0 | 14.0 | 16.0 | 32.5 | 35.0 | 48.8 | 37.5 |
| MemoryOS | 48.0 | 58.0 | 42.0 | 44.0 | 36.0 | 36.0 | 72.5 | 40.0 | 10.0 | 38.0 | 42.0 | 20.0 | 20.0 | 20.0 | 22.0 | 26.0 | 28.5 | 38.0 | 44.6 | 32.5 |
| Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory |
| AWM | 50.0 | 46.0 | 48.0 | 48.0 | 46.0 | 46.0 | 78.3 | 32.0 | 10.0 | 58.0 | 72.0 | 42.0 | 20.0 | 22.0 | 14.0 | 18.0 | 31.5 | 43.0 | 53.1 | 35.0 |
| SkillWeaver | 48.0 | 50.0 | 48.0 | 54.0 | 44.0 | 42.0 | 73.8 | 46.0 | 14.0 | 42.0 | 58.0 | 46.0 | 30.0 | 28.0 | 26.0 | 32.0 | 34.0 | 40.5 | 51.5 | 44.5 |
| AgentKB | 46.0 | 50.0 | 54.0 | 50.0 | 8.0 | 40.0 | 77.2 | 56.0 | 18.0 | 26.0 | 56.0 | 50.0 | 18.0 | 8.0 | 10.0 | 14.0 | 22.5 | 31.0 | 49.3 | 42.5 |
| ACE | 52.0 | 42.0 | 56.0 | 54.0 | 42.0 | 34.0 | 78.4 | 44.0 | 8.0 | 42.0 | 44.0 | 48.0 | 26.0 | 22.0 | 24.0 | 20.0 | 32.0 | 35.0 | 50.6 | 41.5 |
| ReasoningBank | 62.0 | 52.0 | 50.0 | 54.0 | 60.0 | 52.0 | 74.6 | 54.0 | 16.0 | 44.0 | 36.0 | 48.0 | 34.0 | 50.0 | 28.0 | 36.0 | 43.0 | 49.5 | 47.1 | 48.0 |
| Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory |
| MemEvolve | 52.0 | 48.0 | 46.0 | 54.0 | 42.0 | 44.0 | 74.8 | 50.0 | 20.0 | 50.0 | 62.0 | 46.0 | 30.0 | 22.0 | 20.0 | 22.0 | 36.0 | 41.0 | 50.7 | 43.0 |

| Category | Method | Domain Knowledge / Reasoning | Domain Knowledge / Reasoning | Domain Knowledge / Reasoning | Empirical Discovery / & Simulation | Empirical Discovery / & Simulation | Empirical Discovery / & Simulation | Procedural Task / Execution | Procedural Task / Execution | Procedural Task / Execution | Rule System / Application | Rule System / Application | Rule System / Application | Overall | Overall | Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Category | Method | Easy | Medium | Hard | Easy | Medium | Hard | Easy | Medium | Hard | Easy | Medium | Hard | Easy | Medium | Hard |
| Long-Context LLM | Gemini-3-Flash | 44.4 | 17.9 | 9.1 | 0.0 | 0.0 | 11.1 | 42.9 | 12.6 | 5.0 | 61.8 | 21.2 | 6.0 | 37.3 | 13.0 | 7.8 |
| Long-Context LLM | GPT-5-mini | 61.7 | 37.6 | 16.5 | 50.0 | 0.0 | 22.2 | 54.7 | 22.3 | 8.8 | 76.7 | 26.6 | 9.9 | 60.8 | 21.6 | 14.4 |
| Long-Context LLM | DeepSeek-V3.2 | 64.6 | 21.4 | 0.0 | 10.0 | 0.0 | 0.0 | 57.9 | 10.0 | 0.0 | 75.7 | 18.8 | 0.0 | 52.1 | 12.6 | 0.0 |
| Retrieval-Augmented Memory | BM25 | 60.9 | 23.5 | 4.8 | 0.0 | 0.0 | 22.2 | 54.5 | 13.2 | 12.1 | 73.5 | 18.4 | 1.4 | 47.2 | 13.8 | 10.1 |
| Retrieval-Augmented Memory | Qwen3-Emb-4B | 63.5 | 23.7 | 6.7 | 10.0 | 0.0 | 11.1 | 56.3 | 13.0 | 8.1 | 70.3 | 18.3 | 5.9 | 50.0 | 13.7 | 7.9 |
| Retrieval-Augmented Memory | GraphRAG | 60.4 | 25.4 | 7.6 | 0.0 | 0.0 | 11.1 | 59.2 | 13.4 | 9.2 | 72.4 | 15.9 | 2.8 | 48.0 | 13.7 | 7.7 |
| General Long-Term Memory | Mem0 | 55.3 | 15.9 | 5.1 | 0.0 | 0.0 | 0.0 | 50.5 | 12.5 | 4.4 | 72.6 | 18.4 | 5.8 | 44.6 | 11.7 | 3.8 |
| General Long-Term Memory | A-MEM | 49.4 | 13.8 | 2.9 | 10.0 | 0.0 | 11.1 | 50.4 | 16.1 | 7.4 | 65.3 | 10.1 | 5.5 | 43.8 | 10.0 | 6.7 |
| General Long-Term Memory | MemOS | 55.7 | 25.4 | 4.8 | 10.0 | 0.0 | 11.1 | 57.5 | 16.3 | 7.4 | 63.9 | 17.3 | 4.0 | 46.8 | 14.8 | 6.8 |
| General Long-Term Memory | MemoryOS | 51.5 | 19.0 | 1.9 | 10.0 | 0.0 | 22.2 | 52.7 | 12.4 | 6.6 | 62.7 | 12.7 | 5.4 | 44.2 | 11.0 | 9.0 |
| Procedural Long-Term Memory | AWM | 54.2 | 22.7 | 9.0 | 0.0 | 0.0 | 0.0 | 60.9 | 12.8 | 6.9 | 68.8 | 14.4 | 3.3 | 46.0 | 12.5 | 4.8 |
| Procedural Long-Term Memory | SkillWeaver | 64.4 | 23.5 | 4.8 | 10.0 | 0.0 | 11.1 | 58.8 | 7.1 | 2.2 | 60.5 | 14.8 | 4.5 | 48.4 | 11.3 | 5.6 |
| Procedural Long-Term Memory | AgentKB | 56.9 | 22.1 | 5.1 | 10.0 | 0.0 | 0.0 | 51.2 | 10.3 | 5.5 | 64.5 | 12.7 | 3.7 | 45.6 | 11.3 | 3.6 |
| Procedural Long-Term Memory | ACE | 58.0 | 24.6 | 2.9 | 0.0 | 0.0 | 33.3 | 46.2 | 17.2 | 8.1 | 74.9 | 24.0 | 7.8 | 44.8 | 16.5 | 13.0 |
| Procedural Long-Term Memory | ReasoningBank | 60.9 | 27.5 | 6.1 | 0.0 | 0.0 | 0.0 | 48.0 | 18.9 | 11.0 | 62.1 | 16.5 | 7.4 | 42.7 | 15.7 | 6.1 |
| Meta-Evolution / Memory | MemEvolve | 54.3 | 16.7 | 3.8 | 10.0 | 0.0 | 11.1 | 47.3 | 12.4 | 11.4 | 72.5 | 18.9 | 3.1 | 46.0 | 12.0 | 7.4 |

| Method | Tool Using | Tool Using | Tool Using | Tool Using | Tool Using | Web Search | Web Search | Web Search | Embodied AI | Embodied AI | Embodied AI | Embodied AI | Embodied AI | Embodied AI | Embodied AI | Overall Rank |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | Gorilla File System | Vehicle Control | Trading Bots | Travel Booking | Avg. Rank | xbench -DS | WebWalker QA | Avg. Rank | Examine in Light | Pick &Place | Clean &Place | Cool &Place | Heat &Place | Pick Two &Place | Avg. Rank | Overall Rank |
| Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM | Long-Context LLM |
| Gemini-3-Flash | 74.0 | 62.0 | 88.0 | 54.0 | 3.0 | 76.0 | 72.4 | 5.0 | 68.4 | 76.1 | 43.2 | 64.3 | 60.0 | 26.7 | 12.0 | 7.8 |
| GPT-5-mini | 50.0 | 50.0 | 72.0 | 44.0 | 9.5 | 72.0 | 71.8 | 10.0 | 36.8 | 69.6 | 21.6 | 25.0 | 40.0 | 40.0 | 15.5 | 12.7 |
| DeepSeek-V3.2 | 64.0 | 36.0 | 54.0 | 26.0 | 13.5 | 74.0 | 61.2 | 14.0 | 73.7 | 93.5 | 56.8 | 60.7 | 56.0 | 57.8 | 10.0 | 11.8 |
| Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory | Retrieval-Augmented Memory |
| BM25 | 68.0 | 88.0 | 66.0 | 32.0 | 5.8 | 79.0 | 65.9 | 6.5 | 68.4 | 97.8 | 62.2 | 60.7 | 64.0 | 71.1 | 7.8 | 6.9 |
| Qwen3-Emb-4B | 68.0 | 82.0 | 78.0 | 34.0 | 4.0 | 78.0 | 65.3 | 8.0 | 79.0 | 97.8 | 70.3 | 60.7 | 64.0 | 71.1 | 6.0 | 5.7 |
| GraphRAG | 66.0 | 68.0 | 72.0 | 40.0 | 6.5 | 73.0 | 70.0 | 11.0 | 63.2 | 97.8 | 75.7 | 60.7 | 72.0 | 77.8 | 5.8 | 6.9 |
| General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory | General Long-Term Memory |
| Mem0 | 76.0 | 58.0 | 48.0 | 30.0 | 8.5 | 82.0 | 70.6 | 4.0 | 79.0 | 89.1 | 67.6 | 57.1 | 68.0 | 53.3 | 8.2 | 7.9 |
| A-MEM | 68.0 | 62.0 | 70.0 | 26.0 | 8.8 | 76.0 | 71.8 | 6.0 | 84.2 | 91.9 | 81.1 | 64.3 | 80.0 | 84.4 | 1.8 | 5.2 |
| MemOS | 72.0 | 60.0 | 36.0 | 28.0 | 9.8 | 78.0 | 71.2 | 5.0 | 63.2 | 91.3 | 67.6 | 64.3 | 68.0 | 53.3 | 7.8 | 8.4 |
| MemoryOS | 72.0 | 72.0 | 56.0 | 36.0 | 5.8 | 78.0 | 69.4 | 6.5 | 73.7 | 95.7 | 75.7 | 64.3 | 60.0 | 57.8 | 6.5 | 6.5 |
| Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory | Procedural Long-Term Memory |
| AWM | 64.0 | 56.0 | 74.0 | 24.0 | 11.0 | 76.0 | 72.4 | 5.0 | 73.7 | 91.3 | 78.4 | 71.4 | 76.0 | 64.4 | 4.3 | 7.2 |
| SkillWeaver | 66.0 | 48.0 | 44.0 | 28.0 | 12.3 | 74.0 | 64.7 | 13.5 | 63.2 | 84.8 | 59.5 | 53.6 | 64.0 | 66.7 | 10.2 | 12.2 |
| AgentKB | 62.0 | 71.4 | 74.0 | 30.0 | 8.3 | 79.0 | 68.8 | 6.0 | 68.4 | 89.1 | 67.6 | 85.7 | 80.0 | 73.3 | 4.2 | 6.5 |
| ACE | 68.0 | 56.0 | 14.0 | 34.0 | 9.8 | 77.0 | 65.3 | 9.5 | 84.2 | 78.3 | 75.7 | 21.4 | 76.0 | 82.2 | 4.8 | 8.2 |
| ReasoningBank | 64.0 | 82.0 | 86.0 | 42.0 | 4.8 | 76.0 | 75.3 | 4.5 | 79.0 | 87.0 | 81.1 | 67.9 | 60.0 | 73.3 | 4.5 | 5.4 |
| Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory | Meta-Evolution Memory |
| MemEvolve | 66.0 | 70.0 | 66.0 | 28.0 | 8.8 | 73.0 | 65.3 | 13.0 | 57.9 | 89.1 | 64.9 | 78.6 | 76.0 | 75.6 | 6.0 | 8.8 |

| Validation statistic | Value |
|---|---|
| Unique reconstructed samples | 800 |
| Number of annotators | 4 |
| First-round samples per annotator | 200 |
| Independent reviews per sample | 2 |
| Sample-level reviews across both rounds | 1,600 |
| Accepted without revision | 780 (97.5%) |
| Accepted after manual correction | 20 (2.5%) |
| Pre-adjudication exact agreement on the overall decision | 775/800 (96.9%) |

**Table 9: Efficiency comparison on CrossEp-Emb tasks measured by average steps. Lower is better. The best result in each column is bolded and the runner-up is underlined. | Method | Examine in Light | Pick & Place | Clean & Place | Cool & Place | Heat & Place | Pick Two & Place | Avg. (Weighted) | |---|---|---|---|---|---|---|---| | Gemini-3-Flash | 15.00 | 13.20 | 16.55 | 15.43 | 15.60 | 18.76 | 1**

| Method | Domain Knowledge | Empirical Discovery | Procedural Task | Rule System Application |
|---|---|---|---|---|
| Gemini-3-Flash | 15465 | 18546 | 14701 | 14942 |
| GPT-5-mini | 17188 | 20278 | 16636 | 15295 |
| DeepSeek-V3.2 | 6416 | 8145 | 6021 | 5613 |
| BM25 | 14610 | 16224 | 14351 | 14113 |
| Qwen3-Emb-4B | 14576 | 16655 | 14609 | 14056 |
| GraphRAG | 15850 | 17993 | 15773 | 15386 |
| Mem0 | 22852 | 26336 | 21932 | 21320 |
| A-MEM | 31939 | 35668 | 31854 | 31207 |
| MemOS | 7640 | 9456 | 7180 | 6910 |
| MemoryOS | 18506 | 23676 | 20074 | 19409 |
| AWM | 14604 | 18092 | 13776 | 13054 |
| SkillWeaver | 14407 | 18028 | 13708 | 12683 |
| AgentKB | 10002 | 11793 | 9532 | 9241 |
| ACE | 20802 | 23612 | 20436 | 19495 |
| ReasoningBank | 13632 | 15440 | 13329 | 13278 |
| MemEvolve | 9876 | 11734 | 9381 | 9080 |

**Table 8: Efficiency comparison on CrossEp-Know , measured by token usage. Lower is better. The best result in each column is bolded and the runner-up is underlined. | Method | Domain Knowledge | Empirical Discovery | Procedural Task | Rule System Application | |---|---|---|---|---| | Gemini-3-Flash | 15465 | 18546 | 14701 | 14942 | | [[GPT-5]]-mini | 17188 | 20278 | 16636 | 15295 | | DeepSeek-V3.2 | 6**

| Method | Examine in Light | Pick & Place | Clean & Place | Cool & Place | Heat & Place | Pick Two & Place | Avg. (Weighted) |
|---|---|---|---|---|---|---|---|
| Gemini-3-Flash | 15.00 | 13.20 | 16.55 | 15.43 | 15.60 | 18.76 | 15.85 |
| GPT-5-mini | 14.74 | 11.85 | 18.70 | 18.11 | 16.16 | 18.36 | 16.27 |
| DeepSeek-V3.2 | 11.16 | 9.22 | 15.30 | 15.71 | 16.32 | 17.16 | 14.11 |
| BM25 | 11.26 | 8.89 | 14.49 | 14.68 | 14.08 | 15.51 | 13.10 |
| Qwen3-Emb-4B | 12.37 | 8.57 | 13.27 | 14.68 | 14.84 | 14.84 | 12.89 |
| GraphRAG | 12.63 | 8.52 | 13.32 | 14.46 | 13.44 | 14.42 | 12.57 |
| AgentKB | 12.21 | 11.37 | 12.05 | 18.64 | 12.16 | 13.76 | 13.23 |
| ACE | 12.79 | 8.98 | 15.76 | 10.68 | 11.40 | 14.56 | 12.39 |
| ReasoningBank | 10.11 | 10.13 | 12.00 | 13.39 | 14.44 | 14.31 | 12.41 |
| Mem0 | 11.05 | 9.41 | 13.50 | 14.23 | 14.33 | 16.78 | 13.27 |
| AWM | 9.58 | 9.98 | 12.19 | 12.32 | 11.92 | 15.82 | 12.23 |
| SkillWeaver | 12.84 | 10.37 | 15.00 | 15.50 | 13.48 | 16.04 | 13.85 |
| MemEvolve | 12.89 | 10.00 | 14.35 | 13.79 | 12.04 | 13.53 | 12.66 |
| MemOS | 12.53 | 9.96 | 13.68 | 14.89 | 15.36 | 17.02 | 13.85 |
| MemoryOS | 11.00 | 8.61 | 13.32 | 14.29 | 14.80 | 16.22 | 12.99 |
| A-MEM | 9.37 | 8.89 | 12.08 | 14.14 | 11.60 | 12.58 | 11.43 |

**Table 9: Efficiency comparison on CrossEp-Emb tasks measured by average steps. Lower is better. The best result in each column is bolded and the runner-up is underlined. | Method | Examine in Light | Pick & Place | Clean & Place | Cool & Place | Heat & Place | Pick Two & Place | Avg. (Weighted) | |---|---|---|---|---|---|---|---| | Gemini-3-Flash | 15.00 | 13.20 | 16.55 | 15.43 | 15.60 | 18.76 | 1**

| Method | Examine in Light | Pick & Place | Clean & Place | Cool & Place | Heat & Place | Pick Two & Place | Avg. (Weighted) |
|---|---|---|---|---|---|---|---|
| GPT-5-mini | 40382 | 26094 | 63944 | 67886 | 56080 | 43831 | 48043 |
| Gemini-3-Flash | 30384 | 26783 | 61690 | 61724 | 51490 | 40447 | 44637 |
| DeepSeek-V3.2 | 25653 | 16001 | 46105 | 51950 | 53153 | 38274 | 37175 |
| BM25 | 31771 | 65227 | 118241 | 103920 | 80766 | 126938 | 93100 |
| Qwen3-Emb-4B | 32634 | 52669 | 82326 | 86253 | 78910 | 105429 | 76105 |
| GraphRAG | 37746 | 57691 | 100512 | 92602 | 83649 | 108669 | 83320 |
| AgentKB | 37423 | 33358 | 45436 | 75351 | 48484 | 39087 | 45037 |
| ACE | 60520 | 43583 | 82866 | 59019 | 57865 | 58046 | 59660 |
| ReasoningBank | 33244 | 29045 | 45198 | 57985 | 61394 | 42740 | 43609 |
| Mem0 | 40418 | 31188 | 50676 | 59465 | 59930 | 53237 | 48182 |
| AWM | 28796 | 31693 | 51074 | 58498 | 55304 | 50474 | 45933 |
| SkillWeaver | 45981 | 34945 | 62774 | 71643 | 62964 | 49480 | 53052 |
| MemEvolve | 38887 | 26915 | 49619 | 52045 | 41926 | 35635 | 39609 |
| MemOS | 39318 | 26133 | 51165 | 65274 | 60703 | 49216 | 47011 |
| MemoryOS | 77670 | 55638 | 112278 | 134858 | 136843 | 102816 | 100066 |
| A-MEM | 53004 | 37768 | 67852 | 73298 | 60338 | 58932 | 57338 |

## Liên quan
- [[Mem0 — Bảng số liệu (nguồn)]]