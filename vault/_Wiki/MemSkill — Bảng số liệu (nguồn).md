---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_260202474_MemSkill_Learning_and_Evolving
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của MemSkill.
aliases: []
---

# MemSkill — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[MemSkill]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Model | Methods | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | Methods | LoCoMo | LoCoMo | ▲ LongMemEval | ▲ LongMemEval | Avg. | ALF-Seen † | ALF-Seen † | ALF-Unseen † | ALF-Unseen † | Avg. |
| | Methods | F1 | L-J | F1 | L-J | L-J | SR | #Stps $\downarrow$ | SR | #Stps $\downarrow$ | SR |
| LLaMA3.3 70B-Instruct | No-Memory | - | - | - | - | - | 62.14 | 26.10 | 73.88 | 21.36 | 68.01 |
| | CoN | 30.86 | 41.72 | 30.78 | 56.44 | 49.08 | 75.00 | 19.15 | 80.60 | 17.38 | 77.80 |
| | ReadAgent | 28.63 | 38.25 | 24.48 | 42.62 | 40.44 | 62.86 | 26.14 | 71.64 | 22.88 | 67.25 |
| | MemoryBank | 36.80 | 44.43 | 30.56 | 41.96 | 43.20 | 60.71 | 28.23 | 66.42 | 24.64 | 63.57 |
| | A-MEM | 39.39 | 49.71 | 25.83 | 38.04 | 43.88 | 62.86 | 27.53 | 70.15 | 23.79 | 66.51 |
| | Mem0 | 25.48 | 34.58 | 30.25 | 46.81 | 40.70 | 74.29 | 19.77 | 81.34 | 17.15 | 77.82 |
| | LangMem | 30.91 | 35.82 | 18.36 | 24.35 | 30.09 | 72.86 | 21.25 | 79.85 | 18.30 | 76.36 |
| | MemoryOS | 41.39 | 48.64 | 17.59 | 39.83 | 44.24 | 57.86 | 27.94 | 65.67 | 24.46 | 61.77 |
| | MemSkill | 44.21 | 53.82 | 31.12 | 60.89 | 57.36 | 77.14 | 18.91 | 83.58 | 16.63 | 80.36 |
| ▲ Qwen3-Next 80B-A3B-Instruct | No-Memory | - | - | - | - | - | 63.57 | 24.61 | 60.45 | 26.57 | 62.01 |
| | CoN | 38.46 | 50.96 | 29.19 | 44.06 | 47.51 | 77.14 | 17.59 | 70.90 | 20.74 | 74.02 |
| | ReadAgent | 25.89 | 34.26 | 24.13 | 42.25 | 38.26 | 73.57 | 20.21 | 65.67 | 23.28 | 69.62 |
| | MemoryBank | 29.56 | 44.15 | 8.45 | 26.37 | 35.26 | 63.57 | 23.68 | 52.24 | 29.01 | 57.91 |
| | A-MEM | 36.43 | 50.30 | 13.84 | 36.59 | 43.45 | 55.71 | 27.42 | 54.48 | 28.60 | 55.10 |
| | Mem0 | 23.29 | 33.68 | 27.36 | 46.20 | 39.94 | 71.43 | 19.89 | 64.93 | 23.32 | 68.18 |
| | LangMem | 28.17 | 32.94 | 18.35 | 23.86 | 28.40 | 73.57 | 19.76 | 64.18 | 23.58 | 68.88 |
| | MemoryOS | 39.86 | 47.37 | 15.97 | 39.25 | 43.31 | 62.14 | 25.64 | 50.75 | 30.35 | 56.45 |
| | MemSkill | 42.08 | 54.14 | 25.29 | 60.40 | 57.27 | 85.71 | 13.84 | 76.87 | 18.16 | 81.29 |
| Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. | Bold indicates the best score within each base model block; ▲ indicates transfer evaluation only. |
| † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. | † indicates evaluation with in-context demonstrations. Appendix A reports more baselines and datasets. |

| Setting | L-J | In (K) | Out (K) | Calls |
|---|---|---|---|---|
| MemoryOS | 48.64 | 1013 | 165 | 1288 |
| A-MEM | 49.71 | 2850 | 362 | 1548 |
| LightMem | 51.95 | 789 | 209 | 685 |
| Ours (SS=128) | 53.14 | 622 | 57 | 376 |
| Ours (SS=256) | 51.61 | 390 | 19 | 270 |
| Ours (SS=512) | 53.82 | 249 | 18 | 215 |
| Ours (SS=1024) | 48.11 | 188 | 11 | 187 |
| Ours (SS=2048) | 50.46 | 178 | 10 | 185 | 

| Model | Methods | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks |
|---|---|---|---|---|---|---|
| | Methods | ALF-Seen † | ALF-Seen † | ALF-Unseen † | ALF-Unseen † | Avg. |
| | Methods | SR | #Stps $\downarrow$ | SR | #Stps $\downarrow$ | SR |
| LLaMA | LightMem | 74.29 | 21.69 | 75.37 | 20.69 | 74.83 |
| | AWM | 66.43 | 23.25 | 68.66 | 22.25 | 67.55 |
| | Expel | 67.14 | 23.26 | 66.42 | 22.40 | 66.78 |
| | MemSkill | 77.14 | 18.91 | 83.58 | 16.63 | 80.36 |
| ▲ Qwen | LightMem | 70.71 | 20.48 | 58.21 | 25.62 | 64.46 |
| | AWM | 74.29 | 19.03 | 61.19 | 24.67 | 67.74 |
| | Expel | 75.71 | 18.81 | 71.64 | 20.98 | 73.68 |
| | MemSkill | 85.71 | 13.84 | 76.87 | 18.16 | 81.29 |
| Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. |
| ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. |
| † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | 
| Model | Methods | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks | Embodied Interactive Tasks |
|---|---|---|---|---|---|---|
| | Methods | ALF-Seen | ALF-Seen | ALF-Unseen | ALF-Unseen | Avg. |
| | Methods | SR | #Stps $\downarrow$ | SR | #Stps $\downarrow$ | SR |
| LLaMA3.3 70B-Instruct | No-Memory | 17.14 | 43.74 | 20.15 | 42.99 | 18.65 |
| | CoN | 40.71 | 33.44 | 30.60 | 37.66 | 35.66 |
| | ReadAgent | 32.86 | 37.09 | 38.06 | 34.78 | 35.46 |
| | MemoryBank | 25.00 | 39.96 | 32.84 | 36.54 | 28.92 |
| | A-MEM | 24.29 | 40.51 | 28.36 | 38.83 | 26.33 |
| | Mem0 | 32.86 | 36.47 | 32.09 | 37.32 | 32.48 |
| | LangMem | 37.86 | 34.39 | 35.07 | 35.70 | 36.47 |
| | MemoryOS | 15.71 | 43.74 | 14.18 | 44.54 | 14.95 |
| | LightMem | 45.71 | 31.76 | 46.27 | 30.66 | 45.99 |
| | AWM | 35.71 | 35.87 | 39.55 | 34.93 | 37.63 |
| | Expel | 42.14 | 34.61 | 43.28 | 33.25 | 42.71 |
| | MemSkill | 55.71 | 26.87 | 59.70 | 25.88 | 57.71 |
| ▲ Qwen3-Next 80B-A3B-Instruct | No-Memory | 18.57 | 42.48 | 26.12 | 39.35 | 22.35 |
| | CoN | 57.86 | 25.81 | 53.73 | 28.40 | 55.80 |
| | ReadAgent | 53.57 | 27.88 | 54.48 | 27.41 | 54.03 |
| | MemoryBank | 37.86 | 35.15 | 38.06 | 34.99 | 37.96 |
| | A-MEM | 25.00 | 40.28 | 29.10 | 39.04 | 27.05 |
| | Mem0 | 38.57 | 33.64 | 41.04 | 33.16 | 39.81 |
| | LangMem | 37.14 | 34.42 | 31.34 | 37.17 | 34.24 |
| | MemoryOS | 19.29 | 42.43 | 18.66 | 42.95 | 18.98 |
| | LightMem | 30.71 | 36.81 | 26.87 | 38.96 | 28.79 |
| | AWM | 47.86 | 31.24 | 47.01 | 31.69 | 47.44 |
| | Expel | 54.29 | 28.90 | 55.22 | 29.57 | 54.76 |
| | MemSkill | 65.71 | 22.49 | 61.94 | 24.59 | 63.83 |
| Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. |
| ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | 

| Model | Methods | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark | Interactive Tool-Use Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | Methods | Test-N | Test-N | Test-C | Test-C | Avg. | Test-N † | Test-N † | Test-C † | Test-C † | Avg. |
| | Methods | PR | #Steps $\downarrow$ | PR | #Steps $\downarrow$ | PR | PR | #Steps $\downarrow$ | PR | #Steps $\downarrow$ | PR |
| LLaMA3.3 70B-Instruct | No-Memory | 22.80 | 36.71 | 19.10 | 37.92 | 20.95 | 54.03 | 14.21 | 38.78 | 19.12 | 46.41 |
| | ReadAgent | 23.43 | 34.82 | 20.49 | 31.36 | 21.96 | 53.76 | 14.54 | 38.67 | 19.24 | 46.22 |
| | MemoryBank | 23.28 | 35.66 | 19.96 | 33.34 | 21.62 | 53.66 | 14.89 | 38.46 | 18.84 | 46.06 |
| | A-MEM | 22.13 | 38.46 | 17.60 | 38.46 | 19.87 | 52.85 | 14.31 | 38.16 | 18.78 | 45.51 |
| | Mem0 | 27.02 | 27.04 | 21.62 | 30.64 | 24.32 | 54.32 | 14.14 | 39.73 | 18.55 | 47.03 |
| | MemoryOS | 23.24 | 38.26 | 19.17 | 36.17 | 21.21 | 53.14 | 13.62 | 38.52 | 17.83 | 45.83 |
| | LightMem | 25.42 | 30.73 | 21.32 | 30.33 | 23.37 | 51.25 | 14.10 | 39.12 | 18.50 | 45.19 |
| | AWM | 29.00 | 17.73 | 21.83 | 20.48 | 25.42 | 54.68 | 14.26 | 39.54 | 18.64 | 47.11 |
| | Expel | 25.29 | 29.96 | 21.20 | 30.63 | 23.25 | 52.88 | 13.56 | 39.49 | 17.91 | 46.19 |
| | MemSkill | 31.12 | 29.38 | 22.29 | 32.17 | 26.71 | 54.84 | 13.25 | 39.79 | 17.59 | 47.32 |
| ▲ Qwen3-Next 80B-A3B-Instruct | No-Memory | 22.41 | 38.39 | 19.99 | 36.78 | 21.20 | 47.68 | 16.81 | 38.42 | 19.70 | 43.05 |
| | ReadAgent | 26.29 | 34.77 | 20.36 | 35.07 | 23.33 | 46.83 | 17.59 | 37.65 | 21.12 | 42.24 |
| | MemoryBank | 24.41 | 36.94 | 20.28 | 36.19 | 22.35 | 46.50 | 16.98 | 37.18 | 22.03 | 41.84 |
| | A-MEM | 23.03 | 37.17 | 18.39 | 37.43 | 20.71 | 45.44 | 17.49 | 38.14 | 21.40 | 41.79 |
| | Mem0 | 40.42 | 18.48 | 22.16 | 22.97 | 31.29 | 50.19 | 15.11 | 39.64 | 20.33 | 44.92 |
| | MemoryOS | 25.00 | 35.98 | 21.46 | 35.20 | 23.23 | 50.98 | 16.11 | 38.03 | 21.32 | 44.51 |
| | LightMem | 36.90 | 23.71 | 23.44 | 27.05 | 30.17 | 48.91 | 17.23 | 40.85 | 21.14 | 44.88 |
| | AWM | 27.02 | 23.90 | 22.05 | 22.63 | 24.54 | 53.23 | 16.77 | 41.26 | 22.95 | 47.25 |
| | Expel | 25.00 | 22.20 | 20.40 | 21.00 | 22.70 | 49.88 | 16.86 | 39.17 | 20.06 | 44.53 |
| | MemSkill | 43.05 | 26.11 | 25.41 | 31.39 | 34.23 | 54.53 | 15.05 | 42.30 | 19.23 | 48.42 |
| Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. |
| ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. |
| † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | † indicates evaluation with in-context demonstrations. | 

| Model | Methods | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks | Conversational Benchmarks |
|---|---|---|---|---|---|---|
| | Methods | LoCoMo | LoCoMo | ▲ LongMemEval | ▲ LongMemEval | Avg. |
| | Methods | F1 | L-J | F1 | L-J | L-J |
| LLaMA3.1 8B-Instruct | ReadAgent | 17.53 | 21.49 | 9.45 | 18.80 | 20.15 |
| | MemoryBank | 18.84 | 22.36 | 13.27 | 24.59 | 23.48 |
| | A-MEM | 19.95 | 25.62 | 16.12 | 25.71 | 25.67 |
| | Mem0 | 14.26 | 17.12 | 14.59 | 26.38 | 21.75 |
| | LangMem | 13.36 | 15.71 | 6.52 | 17.16 | 16.44 |
| | MemoryOS | 17.68 | 23.08 | 7.88 | 18.24 | 20.66 |
| | LightMem | 19.74 | 26.85 | 17.68 | 29.40 | 28.13 |
| | MemSkill | 20.59 | 27.23 | 18.13 | 30.20 | 28.72 |
| Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. | Bold indicates the best score within each base model block. |
| ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. | ▲ indicates no training using this base model or dataset. |

| Method | F1 | L-J |
|---|---|---|
| Frozen Similarity | 40.97 | 50.80 |
| LLM Selector | 39.16 | 48.73 |
| MemSkill | 44.21 | 53.82 | 

| Method | F1 | L-J |
|---|---|---|
| Gradient-Free Self-Correction | 36.35 | 46.34 |
| Static Well-Engineered Skills | 35.28 | 44.90 |
| MemSkill | 44.21 | 53.82 |

## Liên quan
- [[Mem0 — Bảng số liệu (nguồn)]]