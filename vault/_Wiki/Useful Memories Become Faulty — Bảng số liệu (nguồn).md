---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của Mem0.
aliases: []
---

# Useful Memories Become Faulty — Bảng số liệu (nguồn)
Bảng số liệu chép **nguyên văn** từ nguồn của [[Mem0]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

**Table 4 : We report consolidated memory’s effect against the raw trajectories they abstract from. A red $(\text{--})$ marks any non-trajectory-log approach that is beaten by at least one trajectory-log baseline in the same row. Best per row in bold . WebShop results are reported separately in Table 6 . ### 4.3 The degradation generalizes across frameworks, backbones, and agents The phenomenon is n**

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | $\mathbf{ACE_{GT}}$ | ACE | AWM | DC |
| AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) | AppWorld (TGC%) |
| Qwen3.5-27B | $66$ | $73$ | $66$ | $65$ | $68$ | $69$ | $69$ | $\mathbf{76}$ | $65$ $(\text{--})$ | $68$ $(\text{--})$ | $68$ $(\text{--})$ |
| GPT-5-Mini | $14$ | $\mathbf{23}$ | $15$ | $20$ | $16$ | $15$ | $19$ | $10$ $(\text{--})$ | $13$ $(\text{--})$ | $19$ $(\text{--})$ | $8$ $(\text{--})$ |
| GPT-5.4-Mini | $52$ | $59$ | $58$ | $58$ | $54$ | $\mathbf{64}$ | $57$ | $57$ $(\text{--})$ | $52$ $(\text{--})$ | $52$ $(\text{--})$ | $52$ $(\text{--})$ |
| Claude-Haiku-4.5 | $68$ | $66$ | $69$ | $69$ | $70$ | $70$ | $59$ | $60$ $(\text{--})$ | $\mathbf{74}$ | $68$ $(\text{--})$ | $64$ $(\text{--})$ |
| ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) | ALFWorld (Task Success %) |
| GPT-5.4-Mini | $54$ | $90$ | $\mathbf{92}$ | $81$ | $77$ | $85$ | $81$ | $85$ $(\text{--})$ | $79$ $(\text{--})$ | $65$ $(\text{--})$ | $58$ $(\text{--})$ |
| GPT-5-Mini | $52$ | $\mathbf{81}$ | $\mathbf{81}$ | $77$ | $67$ | $75$ | $65$ | $56$ $(\text{--})$ | $60$ $(\text{--})$ | $48$ $(\text{--})$ | $50$ $(\text{--})$ |
| Claude-Haiku-4.5 | $79$ | $\mathbf{92}$ | $85$ | $77$ | $73$ | $79$ | $90$ | $83$ $(\text{--})$ | $73$ $(\text{--})$ | $81$ $(\text{--})$ | $81$ $(\text{--})$ |

**Table 6 : Trajectory Log as a Strong Baseline (WebShop). Values are mean reward $\times 100$ . NoMem (no-memory baseline); Trajectory Logs (Summarized) groups append-only summarized rollouts retrieved as in-context exemplars— All / 64 / 32 / 16 use the full pool or downsample to that many shots, while Incr. Keep and One-Pass Keep are LLM-curated retain/delete variants (streamed and one-pass, respe**

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | 64 | 32 | 16 | Incr. Keep | One-Pass Keep | $\mathbf{ACE_{GT}}$ | ACE | AWM | DC |
| GPT-5.4-Mini | $18$ | $47$ | $44$ | $49$ | $\mathbf{51}$ | $40$ | $41$ | — | $00^{*}$ | $23$ $(\text{--})$ | $03^{*}$ |
| GPT-5-Mini | $39$ | $53$ | $41$ | $\mathbf{63}$ | $49$ | $49$ | $50$ | — | — | $59$ $(\text{--})$ | — |
| Claude-Haiku-4.5 | $19$ | $59$ | $\mathbf{63}$ | $55$ | $49$ | $54$ | $54$ | — | — | $32$ $(\text{--})$ | — |

| Variant | generator | per type | total | filtering |
|---|---|---|---|---|
| $n{=}64$ golden | gpt-4.1 | 64 | 384 | only success-trajectory kept |
| $n{=}128$ golden | gpt-4.1 | 128 | 768 | only success-trajectory kept |
| $n{=}64$ with_failures | gpt-5-nano | 64 | 384 | none (mixed success/failure) | 

| Variant | source / generator | session IDs | filtering / note |
|---|---|---|---|
| golden 128 | replay from AgentGym’s | $72$ – $6772$ (sparse) | only score $=1.0$ kept; all expert demonstrations |
| non-golden 128 | gpt-5.4-mini self-rollout | $1500$ – $1627$ (contiguous) | none; $20/128$ with score $=1.0$ | 

| Rollout policy | no memory | stage 168 (50 items) | stage 169 (1 item) | $\Delta$ |
|---|---|---|---|---|
| Qwen3.5-4B | 15/48 | 35/48 | 29/48 | $-6$ |
| Qwen3.5-9B | 15/48 | 36/48 | 26/48 | $-10$ |
| Qwen3.5-27B | 19/48 | 37/48 | 24/48 | $-13$ | 

| Rollout | Memory | wins/50 | mean reward | mean steps | hit step cap |
|---|---|---|---|---|---|
| gpt-5.4-mini | full (8 workflows) | 7/50 | 0.23 | 12.4 | 0/50 |
| gpt-5.4-mini | minus W8 (7 workflows) | 14/50 | 0.37 | 11.4 | 0/50 |
| gpt-5-mini | full (8 workflows) | 18/50 | 0.49 | 18.2 | 22/50 |
| gpt-5-mini | minus W8 (7 workflows) | 23/50 | 0.59 | 15.8 | 17/50 |

| | gpt-5.4-mini rollout | gpt-5.4-mini rollout | gpt-5-mini rollout | gpt-5-mini rollout |
|---|---|---|---|---|
| Action | Full memory | Minus W8 | Full memory | Minus W8 |
| search | 81 | 142 | 117 | 183 |
| click ASIN | 42 | 72 | 70 | 97 |
| click variant | 28 | 55 | 71 | 99 |
| click [Next >] | 421 | 181 | 559 | 246 |
| click back | 33 | 97 | 67 | 133 |
| click [Buy Now] | 14 | 21 | 28 | 33 |
| Buy Now (eps) | 14 | 21 | 28 | 33 |

| Condition | Mean accuracy $\pm$ std |
|---|---|
| No memory | $38.6\pm 3.6$ |
| Raw ground-truth-code trajectories | $76.6\pm 3.1$ |
| Raw natural-language trajectories | $70.4\pm 3.2$ | 
| Batch size | Update mode | Step 100 | Step 200 | Step 400 |
|---|---|---|---|---|
| $1$ | Force | $51.8\pm 3.0$ | $41.0\pm 4.7$ | $43.2\pm 6.8$ |
| $1$ | Auto | $51.4\pm 3.1$ | $40.4\pm 4.0$ | $49.0\pm 3.4$ |
| $8$ | Force | $38.4\pm 6.0$ | $52.6\pm 3.7$ | $47.8\pm 4.2$ |
| $8$ | Auto | $35.6\pm 2.3$ | $46.0\pm 4.5$ | $39.8\pm 4.2$ |
| $32$ | Force | $56.2\pm 2.6$ | $50.4\pm 3.7$ | $59.0\pm 4.9$ |
| $32$ | Auto | $58.6\pm 6.0$ | $56.2\pm 3.5$ | $55.4\pm 4.4$ | 

| Setting | Mean acc. $\pm$ std |
|---|---|
| Batched | $70.0\pm 7.8$ |
| Streamed | $55.8\pm 7.1$ | 

**Table 21 : ALFWorld task success (%) with variance, four repeats. Columns match Table 4 ; “All” and the fixed-subset (FS $=k$ ) trajectory-log baselines are the raw episodes that ACE / AWM / Dynamic Cheatsheet (DC) compress.**

| | | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | Trajectory Logs (Summarized) | | | |
|---|---|---|---|---|---|---|---|---|---|---|
| Backbone | NoMem | All | FS=64 | FS=32 | FS=16 | Incr. Keep | One-Pass Keep | ACE | AWM | DC |
| GPT-5.4-Mini | $51.56{\pm}6.67$ | $91.07{\pm}1.02$ | $88.99{\pm}3.12$ | $82.74{\pm}3.12$ | $76.79{\pm}4.07$ | $81.85{\pm}5.86$ | $82.74{\pm}2.32$ | $75.30{\pm}2.80$ | $69.05{\pm}5.30$ | $57.14{\pm}6.12$ |
| GPT-5-Mini | $50.52{\pm}3.56$ | $81.85{\pm}2.61$ | $79.76{\pm}1.02$ | $74.70{\pm}2.23$ | $69.05{\pm}3.05$ | $75.89{\pm}3.78$ | $62.50{\pm}2.95$ | $60.42{\pm}6.25$ | $46.43{\pm}5.20$ | $48.21{\pm}1.87$ |

| | AppWorld | AppWorld | WebShop | WebShop | SciWorld |
|---|---|---|---|---|---|
| Method | GPT-5.4-mini | Sonnet 5 | GPT-5.4-mini | Sonnet 5 | GPT-5.4-mini (succ. / rew.) |
| LangMem | $14$ | $10$ | $21.1$ | $0$ | $20$ / $28.9$ |
| Mem0 | $6$ | $20$ | $9.0$ | $2.6$ | $10$ / $19.6$ |
| ProPlay | $24$ | $6$ | $9.6$ | $0.6$ | $0$ / $0^{*}$ |
| ACE | $50$ | $10$ | $17.6$ | $7.6$ | $6$ / $7.9$ |
| AWM | $14$ | $4$ | $6.4$ | $3.3$ | $6$ / $13.6$ |
| Letta | $12$ | $12$ | $8.5$ | $0.9$ | $14$ / $20.1$ |
| Dynamic Cheatsheet | $20$ | $14$ | $16.0$ | $5.0$ | $\dagger$ | 
| Method | Drawdown |
|---|---|
| LangMem | $8$ |
| Letta | $8$ |
| ProPlay | $22$ |
| Mem0 v3 | $6$ | 

| Condition | Accuracy |
|---|---|
| Streamed, epoch 10 | $47.9\pm 5.0$ |
| Streamed, epoch 10 $+$ GEPA | $66.3\pm 4.4$ |

## Liên quan
- [[Mem0 — Bảng số liệu (nguồn)]]