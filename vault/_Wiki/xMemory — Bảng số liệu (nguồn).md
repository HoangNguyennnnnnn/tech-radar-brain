---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_260202007_Beyond_RAG_for_Agent_Memory_Re
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của xMemory.
aliases: []
---

# xMemory — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[xMemory]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Model | Method | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Token /query |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | |
| Qwen3-8B | Full Memory F | 24.63 | 31.66 | 10.02 | 12.58 | 12.48 | 17.59 | 33.80 | 44.00 | 25.83 | 33.54 | 18535.90 |
| Qwen3-8B | Naive RAG F | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 8633.28 |
| Qwen3-8B | LightMem F | 19.63 | 26.23 | 22.67 | 27.61 | 9.83 | 14.37 | 31.34 | 40.66 | 26.04 | 33.66 | 5545.35 |
| Qwen3-8B | Nemori S | 24.68 | 36.82 | 25.78 | 33.76 | 12.71 | 18.48 | 38.02 | 47.52 | 31.44 | 40.88 | 7754.66 |
| Qwen3-8B | A-Mem S | 23.32 | 33.26 | 22.29 | 32.53 | 9.08 | 16.72 | 33.61 | 42.52 | 27.84 | 37.13 | 9103.46 |
| Qwen3-8B | MemoryOS S | 17.12 | 21.74 | 26.84 | 32.26 | 14.53 | 16.25 | 35.83 | 40.37 | 29.20 | 33.76 | 7234.66 |
| Qwen3-8B | xMemory (Ours) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 4711.29 |
| Llama-3.1-8B-Ins | Full Memory F | 15.11 | 21.52 | 6.06 | 8.06 | 7.78 | 11.13 | 23.29 | 35.13 | 17.23 | 25.50 | 18524.70 |
| Llama-3.1-8B-Ins | Naive RAG F | 13.77 | 19.40 | 6.20 | 8.61 | 6.99 | 10.22 | 21.90 | 35.37 | 16.21 | 25.30 | 11522.60 |
| Llama-3.1-8B-Ins | LightMem F | 16.43 | 23.76 | 12.44 | 15.61 | 9.83 | 13.70 | 21.68 | 25.08 | 18.05 | 22.15 | 5708.11 |
| Llama-3.1-8B-Ins | Nemori S | 18.18 | 26.30 | 19.23 | 26.09 | 9.24 | 12.06 | 26.19 | 40.18 | 22.21 | 32.95 | 9802.69 |
| Llama-3.1-8B-Ins | A-Mem S | 15.88 | 20.90 | 19.92 | 24.91 | 9.92 | 11.34 | 24.86 | 39.90 | 21.52 | 31.51 | 10268.77 |
| Llama-3.1-8B-Ins | MemoryOS S | 13.26 | 17.83 | 19.88 | 23.95 | 11.48 | 12.92 | 24.76 | 28.67 | 20.81 | 24.72 | 7212.07 |
| Llama-3.1-8B-Ins | xMemory (Ours) | 22.21 | 30.99 | 21.20 | 27.42 | 11.58 | 14.61 | 28.43 | 41.15 | 24.73 | 34.77 | 5539.97 |
| GPT-5 nano | Full Memory F | 22.95 | 34.07 | 20.02 | 23.50 | 21.61 | 26.42 | 32.71 | 46.97 | 27.58 | 38.44 | 18544.25 |
| GPT-5 nano | Naive RAG F | 21.34 | 32.31 | 28.43 | 29.05 | 22.63 | 26.56 | 36.68 | 46.35 | 31.28 | 38.94 | 7531.46 |
| GPT-5 nano | LightMem F | 23.13 | 32.07 | 41.06 | 55.23 | 21.27 | 26.38 | 37.52 | 44.31 | 34.60 | 43.23 | 6850.04 |
| GPT-5 nano | Nemori S | 24.80 | 37.11 | 41.56 | 54.25 | 22.61 | 29.29 | 40.35 | 51.67 | 36.65 | 48.17 | 9154.76 |
| GPT-5 nano | A-Mem S | 24.12 | 35.88 | 40.87 | 54.67 | 20.83 | 27.61 | 38.42 | 46.13 | 35.22 | 44.88 | 9610.94 |
| GPT-5 nano | MemoryOS S | 24.47 | 36.13 | 39.78 | 55.34 | 21.45 | 28.71 | 39.39 | 48.68 | 35.62 | 46.53 | 7029.02 |
| GPT-5 nano | xMemory (Ours) | 27.56 | 39.97 | 46.10 | 57.62 | 25.53 | 30.92 | 41.14 | 52.63 | 38.71 | 50.00 | 6581.20 |

| Method | Qwen3-8B | Qwen3-8B | Qwen3-8B | Qwen3-8B | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | Llama-3.1-8B-Ins | GPT-5 nano | GPT-5 nano | GPT-5 nano | GPT-5 nano |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | BLEU | F1 | R-L | Tok. | BLEU | F1 | R-L | Tok. | BLEU | F1 | R-L | Tok. |
| Full Memory F | 32.73 | 42.15 | 36.65 | 25045 | 33.00 | 44.40 | 39.43 | 25098 | 24.37 | 34.97 | 29.81 | 25212 |
| Naive RAG F | 32.08 | 41.37 | 35.95 | 6274 | 33.67 | 44.84 | 39.65 | 9531 | 27.35 | 37.76 | 32.35 | 10756 |
| LightMem F | 29.12 | 40.21 | 34.67 | 7692 | 31.83 | 42.33 | 38.37 | 5452 | 24.84 | 34.51 | 29.33 | 7579 |
| Nemori S | 32.55 | 42.80 | 38.05 | 9092 | 41.01 | 49.62 | 44.65 | 11440 | 33.44 | 41.79 | 38.43 | 11883 |
| A-Mem S | 31.36 | 40.92 | 36.45 | 9864 | 35.56 | 45.79 | 41.38 | 7707 | 33.12 | 41.17 | 37.94 | 14718 |
| MemoryOS S | 35.14 | 42.35 | 38.48 | 6499 | 34.79 | 42.03 | 38.22 | 6511 | 27.66 | 33.83 | 31.44 | 12669 |
| xMemory (Ours) | 36.24 | 47.08 | 42.50 | 5087 | 42.68 | 52.37 | 47.84 | 6066 | 36.79 | 46.23 | 41.25 | 7307 |

| Threshold | Value | Multi-hop | Temporal | Open-domain | Single-hop | Average |
|---|---|---|---|---|---|---|
| Attachment | $0.5$ | 25.36 / 37.29 | 28.13 / 35.38 | 14.97 / 19.12 | 39.86 / 49.65 | 33.21 / 42.51 |
| Attachment | $0.6$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Attachment | $0.7$ | 25.69 / 38.02 | 27.56 / 35.71 | 15.27 / 20.02 | 40.09 / 49.81 | 33.29 / 42.85 |
| Attachment | $0.8$ | 24.95 / 36.66 | 27.35 / 35.65 | 14.20 / 18.43 | 39.56 / 49.42 | 32.76 / 42.28 |
| Post-split clustering | $0.55$ | 26.82 / 37.91 | 28.82 / 36.78 | 14.59 / 20.06 | 39.10 / 49.20 | 33.18 / 42.73 |
| Post-split clustering | $0.65$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Post-split clustering | $0.75$ | 26.80 / 38.22 | 28.85 / 36.27 | 14.06 / 19.79 | 39.86 / 50.51 | 33.57 / 43.37 |
| Merge | $0.6$ | 26.34 / 37.21 | 28.65 / 36.51 | 14.88 / 19.40 | 39.70 / 49.21 | 33.40 / 42.51 |
| Merge | $0.65$ | 27.24 / 38.57 | 29.58 / 37.46 | 15.55 / 20.69 | 40.94 / 50.94 | 34.48 / 43.98 |
| Merge | $0.7$ | 26.05 / 37.10 | 28.23 / 35.78 | 15.19 / 19.98 | 39.34 / 48.80 | 33.08 / 42.14 |
| Merge | $0.75$ | 25.43 / 36.16 | 27.83 / 35.37 | 14.59 / 19.68 | 39.19 / 48.21 | 32.77 / 41.55 |

| Setting | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Token |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | /query |
| Naive RAG | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 8633.28 |
| Memory-only | 24.48 | 35.41 | 27.28 | 34.14 | 13.20 | 17.75 | 38.19 | 47.73 | 31.81 | 40.77 | 7235.56 |
| +Stage I | 26.55 | 38.02 | 28.08 | 35.72 | 14.30 | 19.75 | 38.36 | 45.79 | 32.55 | 40.64 | 6320.72 |
| +Stage II | 26.64 | 37.03 | 28.92 | 37.09 | 14.10 | 20.43 | 39.28 | 49.01 | 33.23 | 42.55 | 6556.58 |
| xMemory (Full) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 4711.29 |

| Upper bound | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | # Com. | # Groups | Avg. com. per group |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | | | |
| 14 | 26.31 | 37.44 | 28.67 | 36.33 | 13.78 | 18.41 | 39.43 | 48.57 | 33.19 | 42.10 | 2861 | 383 | 7.47 |
| 12 | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 2879 | 642 | 4.48 |
| 10 | 26.52 | 37.62 | 28.93 | 36.78 | 14.12 | 18.02 | 39.31 | 49.66 | 33.23 | 42.80 | 2932 | 805 | 3.64 |
| 8 | 25.01 | 36.31 | 27.46 | 35.24 | 12.91 | 17.82 | 38.49 | 47.81 | 32.13 | 41.21 | 2862 | 1111 | 2.58 |

| Framework | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Avg. blocks $\downarrow$ for coverage | Avg. tokens $\downarrow$ for coverage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | | |
| Naive RAG | 22.46 | 34.28 | 17.21 | 21.32 | 12.35 | 17.08 | 35.68 | 45.22 | 27.95 | 36.48 | 10.81 | 1979.26 |
| RAG + Pruning | 23.81 | 33.58 | 16.53 | 23.33 | 12.92 | 16.22 | 32.85 | 41.23 | 26.55 | 34.58 | 13.31 | 1587.99 |
| xMemory (Ours) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 5.66 | 974.56 |

**Table 9: Structure statistics under different construction settings. We report the resulting numbers of group and memory component nodes. | Setting | #Groups | #Components | |---|---|---| | w/o merge&split | 1114 | 2876 | | w/o split | 651 | 2897 | | w/o merge | 1122 | 2928 | | Full | 642 | 2879 |**

| Setting | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Reassign ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | BLEU | F1 | |
| w/o merge&split | 24.01 | 34.35 | 28.24 | 34.90 | 10.97 | 14.04 | 37.24 | 44.23 | 31.30 | 38.59 | 0.00% |
| w/o split | 24.46 | 35.46 | 28.55 | 34.77 | 11.61 | 15.75 | 37.69 | 44.79 | 31.73 | 39.18 | 17.33% |
| w/o merge | 24.81 | 35.46 | 29.68 | 35.99 | 13.09 | 18.09 | 38.45 | 46.16 | 32.54 | 40.33 | 26.23% |
| xMemory (Full) | 27.24 | 38.57 | 29.58 | 37.46 | 15.55 | 20.69 | 40.94 | 50.94 | 34.48 | 43.98 | 44.91 % |

**Table 8: Extended results for retroactive restructuring on [[LoCoMo]] (Qwen3-8B). We report [[BLEU]]/F1 by question category and the average, together with the dynamic reassignment ratio under each construction setting. | Setting | Multi-hop | Multi-hop | Temporal | Temporal | Open-domain | Open-domain | Single-hop | Single-hop | Average | Average | Reassign ratio | |---|---|---|---|---|---|---|---|---|--**

| Setting | #Groups | #Components |
|---|---|---|
| w/o merge&split | 1114 | 2876 |
| w/o split | 651 | 2897 |
| w/o merge | 1122 | 2928 |
| Full | 642 | 2879 |

| Method | Construction Token (k) | Token /query | Avg BLEU | Avg F1 |
|---|---|---|---|---|
| Full Memory F | 0.00 | 18535.90 | 25.83 | 33.54 |
| Naive RAG F | 0.00 | 8633.28 | 27.95 | 36.48 |
| LightMem F | 125.95 | 5545.35 | 26.04 | 33.66 |
| Nemori S | 381.29 | 7754.66 | 31.44 | 40.88 |
| A-Mem S | 1008.55 | 9103.46 | 27.84 | 37.13 |
| MemoryOS S | 481.89 | 7234.66 | 29.20 | 33.76 |
| xMemory (Ours) | 421.91 | 4711.29 | 34.48 | 43.98 |

## Liên quan
- [[Mem0]]