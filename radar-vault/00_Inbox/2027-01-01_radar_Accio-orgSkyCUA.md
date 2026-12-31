---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Accio-org/SkyCUA
published: "2026-12-30T15:14:54Z"
signal: stars 151
---

# Accio-org/SkyCUA

> Nguồn: https://github.com/Accio-org/SkyCUA · 📅 2026-12-30T15:14:54Z

⭐ 151 (repo tạo 2026-12-30) · Python — ⚡ SkyCUA | Real-time computer use — act fast, think when needed.

Branches Tags 

Open more actions menu 

Latest commit 

History 
3 Commits 
3 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| assets | assets | assets | | |
| configs | configs | configs | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| scripts | scripts | scripts | | |
| src/ skycua | src/ skycua | src/ skycua | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| constraints.txt | constraints.txt | constraints.txt | | |
| pyproject.toml | pyproject.toml | pyproject.toml | | |
| requirements-vllm.txt | requirements-vllm.txt | requirements-vllm.txt | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Real-Time Demos 

All clips play at 1× real-time speed . Watch all 35 HD demos on the Project Page . 
Reflexes & Games 

| Click Grid · 3.65× the click rate of Skydive | Marsh Shot · 8.7× faster than Skydive |
|---|---|
| Fruit Blitz · 68 vs. 0 points | Whac-A-Mole · 99 vs. 3 points | 
SkyCUA on Desktop & Web & Mobile & Games 

| Desktop · Writer Spacing | Web · Handshake |
|---|---|
| Mobile · Uber & Best Buy | Games · Neon Breakout | 
More 1× HD Demos: SkyCUA vs. Skydive, Mobile & Games 
| Marsh Shot · Clear 5 waves in 1.84s | Reef Keeper · 1.00 vs. 0.533 |
|---|---|
| Neon Breakout · 95 vs. 12 points | Bilibili · Complete checkout in 7.1s | 
News 

[2026-12-31] SkyCUA-27B and SkyCUA-Data are now available on Hugging Face! 
[2026-12-31] Our GitHub repository is now live with training, inference, and evaluation code! 
[2026-12-30] Our paper SkyCUA: Towards Real-Time Computer-Use Agents is now released on arXiv ( arXiv:2612.48821 )! 
Key Numbers 

SkyCUA-27B ( Qwen3.8-27B ) 

| Benchmark | Native / Reference | SkyCUA-27B | Speedup / Model Time |
|---|---|---|---|
| OSWorld-50 | 57.62% | 65.62% ( +8.00 pp ) | 4.04× ( 307.1s → 75.9s ) |
| WebArena-282 | 54.26% | 62.77% ( +8.51 pp ) | 4.09× ( 134.0s → 32.8s ) |
| ScaleWoB-162 | 77.78% | 84.57% ( +6.79 pp ) | 4.34× ( 35.74s → 8.23s ) |
| WebGames-22 | 63.64% | 54.55% ( -9.09 pp ) | 4.53× ( 687.4s → 151.8s ) |
| Click Grid ( 16×16 ) | 153 CPM (Skydive) | 262 CPM | 1.71× vs. Skydive |
| Aim Trainer | 504 ms (Skydive) | 315.3 ms | 1.60× vs. Skydive |
| Marsh Shot ( 24 FPS ) | 10.88 s (Skydive) | 1.84 s | 5.91× vs. Skydive | 
SkyCUA-9B ( UI-Venus-2-9B ) 

| Benchmark | Native / Reference | SkyCUA-9B | Speedup / Model Time |
|---|---|---|---|
| OSWorld-50 | 51.62% | 53.62% ( +2.00 pp ) | 3.93× ( 138.1s → 35.1s ) |
| WebArena-282 | 55.32% | 58.16% ( +2.84 pp ) | 1.83× ( 38.77s → 21.2s ) |
| ScaleWoB-162 | 74.07% | 77.78% ( +3.71 pp ) | 6.74× ( 18.73s → 2.78s ) |
| WebGames-22 | 45.45% | 40.91% ( -4.54 pp ) | 6.92× ( 217.2s → 31.4s ) |
| Click Grid ( 16×16 ) | 153 CPM (Skydive) | 558 CPM | 3.65× vs. Skydive |
| Aim Trainer | 504 ms (Skydive) | 208.3 ms | 2.42× vs. Skydive |
| Marsh Shot ( 24 FPS ) | 10.88 s (Skydive) | 1.25 s | 8.70× vs. Skydive | 
Quick Start with the SkyCUA vLLM Engine 

The SkyCUA engine shares one resident backbone between the fast action path and vLLM generation. It reuses visual features across turns and passes the slow path's plan back to the fast path. 
Use Linux x86-64 with a CUDA build toolchain and uv . Run from the repository root and point MODEL at the complete SkyCUA-27B directory. requirements-vllm.txt installs SkyCUA, the pinned vLLM wheel, and Flash Linear Attention. 
uv venv --python 3.12 source .venv/bin/activate
uv pip install -r requirements-vllm.txt export MODEL=/path/to/SkyCUA-27B
skycua-serve --model " $MODEL " --backend vllm 
The first launch compiles kernels. In a second terminal, wait until /readyz reports "ready":true and "backend":"vllm_unified" , then request an action: 
source .venv/bin/activate
curl -fsS --retry 90 --retry-delay 5 http://127.0.0.1:8000/readyz
python examples/predict.py screen.png " Open the formatting menu " 
The client prints a structured action. Your application executes it and passes back the next screenshot. See the multi-turn client example . 
Deployment 

The service listens on 127.0.0.1:8000 by default. To accept connections on all IPv4 interfaces, add --host 0.0.0.0 and restrict access to trusted clients. Connect using the server’s IP address or hostname. 
Split Fast / Slow Workers 

For concurrent sessions, assign dedicated fast and slow workers ( /readyz reports vllm_split ): 
skycua-serve --model " $MODEL " --backend vllm --fast 0 --slow 1 
Verify all model shards and protocol signatures against configs/checkpoint.json : 
python tools/verify_model.py " $MODEL " 
Transformers Backend 

For a lightweight Transformers-only setup (fresh Python 3.12 environment): 
python -m pip install -c constraints.txt -e ' .[serve] ' skycua-serve --model /path/to/SkyCUA-27B --backend transformers 
For single-image local inference without starting a server: 
python examples/decide.py /path/to/SkyCUA-27B screen.png " Open the formatting menu " 
Evaluation 

Grounding Evaluation 

With skycua-serve running, evaluate on osworld_g , osworld_g_r , screenspot_pro , or screenspot_v2 : 
python tools/evaluate.py osworld_g /path/to/OSWorld-G --limit 3 
Remove --limit for the full split and pass --output predictions.jsonl to save per-sample predictions. 
Interactive Evaluation 

Run OSWorld-50 , WebArena-Infinity-282 , ScaleWoB-162 , or WebGames-22 against the same SkyCUA service via tools/evaluate_dynamic.py . See docs/evaluation.md for environment setup and flags ( --mode dual|fast|native , --steps , --endpoint ): 
python tools/evaluate_dynamic.py webarena " $ARENA " --output browser.jsonl 
Training 

Run all training stages and export a standalone serving bundle via tools/recipe.py and tools/export_model.py : 
python -m pip install -c constraints.txt -e ' .[train] ' python tools/recipe.py all --data " $DATA " --base " $BASE " --output " $OUT " --run
python tools/export_model.py --base " $BASE " --checkpoint " $OUT /collaboration/step-150 " --output " $OUT /SkyCUA-27B " 
Full training runbook · Stage manifests · Model implementation 
Citation 

@article { guo2026skycua , title = { {SkyCUA}: Towards Real-Time Computer-Use Agents } , author = { Guo, Yuhan and Wang, Pengfei and Shi, Qiankun and Ji, Feng and Qi, Wang and He, Yidong and Xie, Sicong and Zhang, Guannan and Jin, Xin and Zeng, Wenjun } , journal = { arXiv preprint arXiv:2612.48821 } , year = { 2026 } , eprint = { 2612.48821 } , archivePrefix = { arXiv } , primaryClass = { cs.CL } , url = { https://arxiv.org/abs/2612.48821 } } 
License 

SkyCUA code is licensed under the Apache License 2.0 . 

About 
⚡ SkyCUA | Real-time computer use — act fast, think when needed. 
accio-org.github.io/SkyCUA/ 
Resources 
Readme 
Apache-2.0 license 
Activity 
Custom properties 

Stars 
151 stars 
Watchers 
0 watching 
Forks 
11 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
