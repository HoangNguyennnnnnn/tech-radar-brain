---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/ashhart/HKV
published: "2026-12-26T01:12:21Z"
signal: stars 320
---

# ashhart/HKV

> Nguồn: https://github.com/ashhart/HKV · 📅 2026-12-26T01:12:21Z

⭐ 320 (repo tạo 2026-12-26) · Python — HorizonKV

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
| horizonkv | horizonkv | horizonkv | | |
| palimpsest | palimpsest | palimpsest | | |
| reports | reports | reports | | |
| scripts | scripts | scripts | | |
| tests | tests | tests | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| constraints-apple-silicon.txt | constraints-apple-silicon.txt | constraints-apple-silicon.txt | | |
| pyproject.toml | pyproject.toml | pyproject.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

HorizonKV (HKV) 

Tiered NVMe KV cache offloading for frozen Transformers, Sparse MoEs, Hybrid QSA models, and Multi-Head Latent Attention (MLA): bounded O(1) active GPU KV working set and bounded Host RAM staging, backed by O(T) cold int8 blocks on NVMe SSD and O(T/B) box-index scanning on refresh. 
HorizonKV ( v0.2.1 , MIT) attaches to frozen pretrained models with zero weight retraining. It keeps GPU KV memory flat (for example 51.01 MiB active full-attention GPU KV at 1,048,576 tokens on Qwen4-35B-A3B vs 25.00 GiB stock), spills evicted int8 blocks to NVMe with OS page-cache bypass ( F_NOCACHE on macOS, page-aligned fdatasync + POSIX_FADV_DONTNEED on Linux), and retrieves cold blocks via Dual-Channel Box-Midpoint pruning ( DC-Box , extending Quest ICML 2024 and ArkVale NeurIPS 2024) on GQA/MLA or Qwen4's native 4-token QSAIndexer paired with a Level-2 B=64 Super-Box ( idx.sbox ) for single-token decode refreshes. Persistent cold Host RAM stays 0 B on chronological NVMe streams ( <16 KiB/layer live tail off block boundaries; unordered GQA L2->L4 eviction allocates an 8 B/tok O(T) position map). 
Backends and adapters: 
Apple Silicon MLX ( horizonkv.attach , hkv CLI): Dense GQA ( Llama , Qwen2 , Qwen3 , Mistral , Phi3 ), pure full-attention Sparse MoE ( Qwen3-MoE ), hybrid linear + QSAIndexer MoE ( Qwen4-35B-A3B ), and Multi-Head Latent Attention ( DeepSeek-V2 , DeepSeek-V3 , Kimi-K2 ). Sliding-window/local-attention layers and Gemma2 softcapping layers are skipped automatically. Note: attach() and hkv run streaming mode on GQA/MLA; zero-drift long-document ingestion uses prefill_layerwise_l4 / prefill_mla_layerwise_l4 . 
PyTorch / CUDA MLA ( horizonkv/torch_mla.py , scripts/bench_cuda_mla.py ): Absorbed-space (c_KV, k_pe) persistent NVMe L4 cache for DeepSeek-V2 / V3 / R1 / Kimi-K2 ( 19 unit tests passing, 1-layer synthetic 610K CPU lookup receipt saved at reports/phase9_torch_mla_610k_cpu_receipt.json ; ready for NVIDIA GPUs via --device cuda , with no in-repo CUDA wall-clock receipt yet). 
Experimental vLLM v1 KVConnector ( horizonkv/vllm_connector.py ): KVConnectorBase_V1 adapter prototype with SHA-256 SessionRegistry , full_restore paged-KV scatter (default), and opt-in dc_box_demand pruning ( 23 CPU unit/contract tests passing; not yet benchmarked on a live multi-GPU vLLM cluster). 
Optional TensorFold CLI wrapper ( hkv tf ): Passes --horizon-kv <dir> to external optional Zig/Metal TensorFold binaries. 
Install and quickstart 

PyTorch is optional on Apple Silicon and only required for the PyTorch/CUDA MLA and vLLM adapters. Tested Apple Silicon dependency versions (including the mlx-lm commit with Qwen4 support) are pinned in constraints-apple-silicon.txt . 
# Install directly from GitHub pip install git+https://github.com/ashhart/HKV.git # Editable local install with test suite (recommended on Apple Silicon with constraints) pip install -c constraints-apple-silicon.txt -e " .[dev] " # Optional PyTorch / CUDA MLA backend pip install -e " .[cuda] " 
Python API 

import horizonkv from mlx_lm import load , generate model , tokenizer = load ( "mlx-community/Qwen4-35B-A3B-4bit-text" ) horizonkv . attach ( model , nvme_dir = "/tmp/hkv_l4" ) # zero weight copies cache = model . make_cache () text = generate ( model , tokenizer , prompt = "..." , prompt_cache = cache , max_tokens = 256 ) print ( horizonkv . cache_stats ( cache )) # Save a self-contained immutable NVMe session (copies + fsyncs cold files) horizonkv . save_session ( cache , "/tmp/my_agent_session" ) horizonkv . close_cache ( cache ) # Re-open saved session without re-prefilling (GQA session persistence is not yet implemented) reloaded = horizonkv . load_session ( "/tmp/my_agent_session" ) 
hkv CLI 

hkv info # check adapters & Metal device hkv run mlx-community/Qwen4-35B-A3B-4bit-text --nvme-dir /tmp/hkv_l4 -p " ... " # run with NVMe L4 + KV stats hkv chat mlx-community/Qwen4-35B-A3B-4bit-text --nvme-dir /tmp/hkv_l4 # incremental multi-turn chat hkv serve mlx-community/Qwen4-35B-A3B-4bit-text --nvme-dir /tmp/hkv_l4 --port 8080
hkv wrap --nvme-dir /tmp/hkv_l4 -- python your_existing_mlx_app.py # lazy import hook for mlx_lm hkv tf --nvme-dir /tmp/hkv_l4 --bin mlx_tf -- --model ... # optional external TensorFold wrapper 
Experimental vLLM v1 KVConnector 

from horizonkv . vllm_connector import HorizonKVConnector , HorizonKVConnectorConfig , KVConnectorRole cfg = HorizonKVConnectorConfig ( nvme_dir = "/nvme/hkv_sessions" , kv_lora_rank = 512 , qk_rope_head_dim = 64 , num_layers = 60 , mode = "full_restore" , # safe default for standard vLLM attention; dc_box_demand requires allow_external_demand_attention=True ) connector = HorizonKVConnector ( config = cfg , role = KVConnectorRole . WORKER ) 
Receipted hardware results 

All benchmark tables below resolve to JSON receipts in reports/ , checked mechanically by scripts/verify_receipts.py . All Apple Silicon MLX receipts were measured on an Apple M5 Max (128 GiB unified memory). Legacy pre-v0.2.1 receipts are tagged explicitly. 
1. Qwen4-35B-A3B (256 experts, 1M native): 1,048,576 -token evaluation 

Stock Qwen4-35B-A3B has 30 linear-attention layers ( 61.55 MiB SSM state) and 10 full_attention layers using QSAIndexer . At 1,048,576 tokens, stock Qwen4-35B-A3B allocates 25.00 GiB of GPU KV across those 10 full-attention layers. HorizonKV ( palimpsest/mlx_x0/qwen4_hkv.py ) aligns int8 KV and fp16 compressed indexer blocks to Qwen4's 4-token QSAIndexer layout on NVMe, keeping all S > 1 prefill chunks and prompts exact per query (strictly causal, zero cross-token block cap) while using a Level-2 B=64 Super-Box ( idx.sbox , approximate fixed-budget top_sboxes=256 ) for S == 1 live decode refreshes past ~102K tokens. 
Stock Apple MLX vs HorizonKV at 1,048,576 tokens (paired 8-needle document) 

Receipts: reports/phase8_qwen4_35b_stock_1m_receipt.json vs reports/phase8_qwen4_35b_1m_receipt.json (v0.2.1 post-fix, exact un-capped causal prefill). 

| Metric ( Qwen4-35B-A3B-4bit-text , 1,048,576 tokens) | Stock Apple MLX | HorizonKV NVMe L4 | Notes / tradeoff |
|---|---|---|---|
| 1M 8-needle recall ( 5%..95% depths) | 8/8 (100.0%) | 8/8 (100.0%) | Same document & 8 needles; WikiText-2 loops ~3.5x |
| 1M 2-fact multi-hop ( 17.9% + 82.1% ) | (not run) | True ( 674K apart) | Both passkeys returned in order |
| 1M absent-fact guard ( copper-whale-999 ) | (not run) | True ( NOT PRESENT ) | No invented passkey digits |
| 1M long follow-up ( S=108 tokens, 56.4% ) | (not run) | True | Exact S > 1 indexer path |
| Active full-attention GPU KV | 25.00 GiB | 51.01 MiB ( 501.9× ) | 10.07 MiB hot ring + 40.95 MiB decode working set |
| Total GPU cache state (incl. 30 SSM layers) | 25.06 GiB | 112.56 MiB | 51.01 MiB full-attn KV + 61.55 MiB linear SSM |
| Peak MLX GPU memory (weights + state) | 57.59 GiB | 30.97 GiB | -26.62 GiB ( -46.2% ) , flat 131K..1,048K |
| macOS phys_footprint (prefill / post-probes) | (not recorded) | 34.67 GiB / 35.38 GiB | ps -o rss : 33.31 / 34.18 GiB (see note below) |
| Permanent L4 Host RAM / L4 NVMe SSD | 0 GiB / 0 GiB | 0.0000 GiB / 10.71 GiB | 0 B at block boundary; O(T) int8 blocks on NVMe |
| Exact causal prefill ( chunk=1024 ) | 554.3 tok/s | 276.1 tok/s ( 63m 17s ) | 0.50× speed tradeoff for un-capped NVMe paging |
| Sustained 256-tok decode ( ri=32 , 8 refreshes) | 36.4 tok/s (ri=1) | 56.5 tok/s | p50=14.9ms , p95=20.0ms , p99=81.9ms , max=83.9ms |
| Sustained 256-tok decode ( ri=16 , 16 refreshes) | 36.4 tok/s (ri=1) | 51.1 tok/s | p50=14.9ms , p95=77.1ms , p99=80.9ms , max=83.5ms |
| Sustained 64-tok decode ( ri=1 , matched cadence) | 36.4 tok/s | 12.7 tok/s | p50=75.2ms , p95=104.2ms , p99=112.0ms , max=114.1ms |
| Self-contained 1M session save / open / TTFT | 31m 45s re-prefill | 5,805.8 ms / 17.0 ms / 623.4 ms | 640.5 ms open+token ( hit=True , 30.7% depth); see note | 
Notes on the 1M table: 
macOS memory accounting: Stock MLX's ps -o rss ( 2.86 GiB ) omits Metal GPU-wired allocations on unified memory and is not comparable to phys_footprint . HorizonKV logs true phys_footprint ( RUSAGE_INFO_V4 ), which stayed flat at 33.32..34.67 GiB across the entire 131K -> 1,048,576 prefill sweep ( 35.38 GiB after all probes) with mx.set_cache_limit(2 GiB) . 
Decode cadence: short 15-token probe decode ( 60.5 tok/s ) triggers zero NVMe refreshes under ri=32 and is not used as a headline speed. The sustained 256-token rows above include 8, 16, and 64 live NVMe refreshes per layer. At matched every-step cadence ( ri=1 ), NVMe refresh is 2.87× slower than stock GPU-resident QSAIndexer ( 12.7 vs 36.4 tok/s ); trading refresh cadence to ri=16..32 recovers 51.1..56.5 tok/s . 
Session resume: The 5.81 s save copies and fsync s all 10.71 GiB into a self-contained directory. The 17.0 ms open / 623.4 ms TTFT ran in the same process with model weights already resident (not compared against stock save_prompt_cache , which must read 25.00 GiB of KV back into RAM/VRAM). 
Strict autoregressive KL divergence and perplexity ( Qwen4-35B-A3B , post-fix) 

Receipt: reports/phase9_groundbreaking_receipt.json ( eval_n=256 strict chunk=1 tokens on 1 held-out WikiText-2 stream, Stock Apple MLX vs HorizonKV NVMe L4 at refresh_interval=16 ). Negative ΔPPL on 256 tokens is small-sample variance; KL and top-1 agreement show int8 + refresh approximation noise, not superiority over exact attention. 

| Context | Stock PPL | HorizonKV PPL | ΔPPL | KL ( nats ) | Top-1 agreement | Active full-attn KV | Total GPU state (incl. SSM) | Off-boundary tail |
|---|---|---|---|---|---|---|---|---|
| 32,768 | 5.696 | 5.570 | -2.21% | 0.0307 | 91.80% | 50.10 MiB | 111.65 MiB | 0.15 MiB |
| 65,536 | 5.357 | 5.278 | -1.47% | 0.0446 | 90.23% | 50.07 MiB | 111.61 MiB | 0.15 MiB | 
Multi-file repository lookup ( Qwen4-35B-A3B , 65,536 tokens, post-fix) 

Receipt: reports/phase9_coding_agent_qwen4_64k_receipt.json . Evaluates 12 single-turn constant and cross-file symbol lookup questions (6 single-file + 6 multi-hop across 13 real source files separated by 46K to 58K tokens; this is a multi-file recall eval, not SWE-bench patch execution). 

| Mode ( Qwen4-35B-A3B-4bit , 65,536 tok) | Exact pass | Single / Multi-hop | Subscore | Full-attn GPU KV | Total GPU state (incl. SSM) | L4 NVMe | Peak GPU | Prefill ( tok/s ) | Decode ( tok/s ) |
|---|---|---|---|---|---|---|---|---|---|
| Stock full-KV | 10/12 | 6/6 / 4/6 | 94.4% | 1,606.25 MiB | 1,667.80 MiB | 0.0 MiB | 32.0 GiB | 2,254.9 | 65.9 |
| HorizonKV NVMe L4 | 9/12 | 6/6 / 3/6 | 90.3% | 50.08 MiB ( 32.1× ) | 111.62 MiB | 686.3 MiB | 30.3 GiB | 880.9 | 56.8 |
| Bounded eviction ( RotatingKVCache ) | 0/12 | 0/6 / 0/6 | 6.8% | 44.18 MiB | 105.73 MiB | 0.0 MiB | 30.3 GiB | 2,519.9 | 73.0 | 
2. DeepSeek MLA on MLX and PyTorch/CUDA 

Stock mlx-lm expands DeepSeek-V2's kv_b_proj into 16 full heads ( 33.75 GiB GPU KV at 128K on a 16B model). HorizonKV stores compressed (c_KV: 512, k_pe: 64) latents in bounded GPU VRAM plus O(T) NVMe B=16 DC-Box blocks, scoring cold latents in standard DeepSeek absorbed query space ( q_nope @ W_UK @ c_KV^T + q_pe @ k_pe^T , supporting 4-bit quantized kv_b_proj ). 
Apple Silicon MLX: DeepSeek-Coder-V2-Lite-Instruct (16B / 27L MLA, pre-v0.2.1 receipt) 

Receipt: reports/phase9_deepseek_mla_receipt.json (pre-v0.2.1 mla.py : streaming rows skipped L4 on L > 64 chunks and sampled 15.71 MiB hot-only KV before decode; active decode adds up to ~60.8 MiB working set) . Streaming throughput and layerwise-recall throughput are listed separately below: 

| Mode ( DeepSeek-Coder-V2-Lite-4bit ) | Context / Mode | Peak GPU RAM | Hot GPU KV | L4 NVMe | Prefill ( tok/s ) | Decode ( tok/s ) | Recall |
|---|---|---|---|---|---|---|---|
| Stock MLX MLA | 64K, B=1 | 29.70 GiB | 17,280.0 MiB | 0.0 MiB | 755.3 | 25.9 | 3/8 ( 6/8 @ 16K) |
| HorizonKV MLA (streaming O(1) prefill, drifts) | 64K, B=1 | 8.49 GiB | 15.71 MiB (hot) | 1,098.5 MiB | 3,707.0 | 28.3 | (drifts; 2/8 @ 16K) |
| HorizonKV MLA (layerwise Flash L4 recall) | 64K, B=1 | 14.90 GiB | 15.71 MiB (hot) | 1,098.5 MiB | 486.7 ( 0.64× ) | n/a | 3/8 ( 7/8 @ 16K) |
| Stock MLX MLA | 128K, B=1 | 50.73 GiB | 34,560.0 MiB | 0.0 MiB | 367.3 | 14.3 | n/a |
| HorizonKV MLA (streaming O(1) prefill) | 128K, B=1 | 8.49 GiB | 15.71 MiB (hot) | 2,205.9 MiB | 3,383.4 | 26.0 | n/a |
| HorizonKV MLA (streaming O(1) prefill) | 128K, B=4 | 8.54 GiB | 62.86 MiB (hot) | 8,823.7 MiB | 3,293.9 | 26.7 | n/a | 
At 16K , layerwise Flash MLA NVMe scored 7/8 vs Stock 6/8 ( n=8 , small-sample variance) with 1,725.1 tok/s prefill and 10.05 GiB peak GPU. At 64K , both matched at 3/8 (2.4B-active base model drops off past 16K) with 486.7 tok/s layerwise prefill ( 1.55× slower than Stock) and 14.90 GiB peak GPU. 
PyTorch / CUDA DeepSeek-V2 / V3 / R1 / Kimi-K2 MLA backend ( horizonkv/torch_mla.py ) 

Receipt: reports/phase9_torch_mla_610k_cpu_receipt.json (v0.2.1 post-fix). 
Methodology caveat: This receipt is a 1-layer synthetic absorbed-MLA CPU lookup microbenchmark ( 610,000 tokens, isotropic N(0, 1) background latents, 1.4× RMSNorm planted needles at ~33.6σ SNR, zero Transformer layer compute, PCIe H2D = 0 B on CPU). It validates indexing, storage layout, cold open, and retrieval plumbing, not real LLM accuracy or NVIDIA GPU wall-clock latency. 
Measured 1-layer CPU numbers ( --tokens 610000 --layers 1 --device cpu --refresh-interval 16 ): Active KV 0.837 MiB ( 800.9× vs 670.17 MiB fp16), 0 B persistent Host RAM, 381.44 MiB NVMe ( .blk=339.44 MiB , .box=41.99 MiB ; ~40 GB per 61-layer 1M session -> ~25 sessions per 1 TB NVMe), 0.76 ms cold open, 32.06 ms cold first-query TTFT, 131.41 KiB/layer selected int8 KV payload ( 99.83% of B=16 blocks skipped; excludes .box scan I/O), 8/8 synthetic needles and [-1..+4] spans ( cos = 0.99997 ). 
Run on NVIDIA CUDA GPUs with: python scripts/bench_cuda_mla.py --device cuda --tokens 610000 --layers 60 . 
3. Single-group real-tensor offload simulation ( FlexGen vs ShadowKV vs HorizonKV DC-Box ) 

Receipt: reports/phase9_groundbreaking_receipt.json (v0.2.1 post-fix, equal 256 -group linear extrapolation and equal 256 tokens/head budget). 
Methodology caveat: Measures 1 KV group ( Meta-Llama-3.1-8B-Instruct Layer 15, Group 0, 65,536 tokens, 64 queries across 4 GQA heads) and linearly extrapolates bytes ×256 to a 32-layer model. Layers 0..14 ran with a 1,024-token prefix window, queries ran through layers 0..14 with cache=None shifted to offset=65536 , and the ShadowKV baseline is a simplified rank-32 full-scan SVD fit on [:4096] rather than ShadowKV's full runtime. 
Sound int8 block upper bound: Across 262,144 real (query, B=16 block) pairs, outward-rounded fp16 scales + int8 bounds ( [floor(min), ceil(max)] , extending Quest ICML 2024 / ArkVale NeurIPS 2024) recorded 0 / 262,144 violations against int8 -quantized keys. Note that default fixed-budget top_k block selection is approximate ( 85.99% top-32 exact recall = 14.01% miss rate); optional exact branch-and-bound over int8 keys is available via certified=True in GroupL4Archive . 

| Offload method ( 64K , single-group L15 G0 sim ×256) | GPU KV | Host RAM | NVMe disk | Bytes read / query | I/O ratio | Top-32 recall | Softmax mass | Output cosine |
|---|---|---|---|---|---|---|---|---|
| FlexGen-style full offload | 0.0 MiB | 8,192.0 MiB | 0 MiB | 8,192.0 MiB | 1.0× | 100.0% | 100.0% | 1.0000 |
| ShadowKV-style post-RoPE SVD-32 | 56.6 MiB | 3,072.0 MiB | 0 MiB | 1,024.0 MiB | 8.0× | 28.56% | 23.78% | 0.8000 |
| ShadowKV-style pre-RoPE SVD-32 | 56.6 MiB | 3,072.0 MiB | 0 MiB | 1,024.0 MiB | 8.0× | 94.09% | 36.06% | 0.8939 |
| HorizonKV DC-Box NVMe L4 | 56.6 MiB | 0.0 MiB ( 1.03 MiB staging) | 4,484.0 MiB | 578.5 MiB ( 4.11 ms/group ) | 14.2× ( 1.8× vs ShadowKV) | 85.99% ( 92.9% pruned) | 34.33% | 0.8556 | 
Pre-RoPE SVD-32 ShadowKV beats DC-Box on all three attention-quality metrics ( 94.09% vs 85.99% recall, 36.06% vs 34.33% mass, 0.8939 vs 0.8556 cosine) while spending 3,072 MiB Host RAM and 1.8× more query I/O. DC-Box requires no pre-RoPE SVD fit, works post-RoPE and on MLA latents, and uses 0 B persistent cold Host RAM at the cost of 4,484 MiB NVMe disk. 
4. Pure 48/48 full-attention Sparse MoE: Qwen3-30B-A3B-Instruct-2507 (legacy pre-v0.2.1 receipts) 

Receipts: reports/phase8_qwen3_30b_moe_receipt.json and reports/phase9_groundbreaking_receipt.json . Uses precomputed per-group tomography ( reports/head_profiles_qwen3_30b_moe.json ). Both GPU-only ( use_l4=False ) and Layerwise Flash NVMe L4 ( use_l4=True ) regimes are shown side-by-side: 

| Mode ( Qwen3-30B-A3B-2507-4bit , 48L/4KV ) | Context / Sessions | Peak GPU RAM | Pre-probe GPU KV | Prefill ( tok/s ) | Decode GPU-only ( use_l4=False ) | Decode L4 15-tok burst (0 refreshes) | Live L4 recall |
|---|---|---|---|---|---|---|---|
| Teacher full-KV | 64K, B=1 | 23,653.2 MiB | 6,150.0 MiB | 1,193.3 | 41.9 | 41.9 (full KV) | n/a |
| HorizonKV | 64K, B=1 | 16,942.7 MiB ( 18.01 GiB L4) | 42.38 MiB | 1,822.3 GPU / 1,009.5 L4 | 62.0 | 27.8 | 9/10 ( N=50 ) |
| Teacher full-KV | 128K, B=1 | 29,747.6 MiB | 12,294.0 MiB | 603.9 | 22.2 | 22.2 (full KV) | n/a |
| HorizonKV | 128K, B=1 | 16,943.0 MiB ( 18.71 GiB L4) | 42.38 MiB | 1,630.6 GPU / 638.8 L4 | 56.6 | 27.9 | 10/10 (100%) |
| Teacher full-KV | 256K, B=1 | 42,036.1 MiB ( 41.05 GiB ) | 24,582.0 MiB | 260.8 | 11.5 | 11.5 (full KV) | n/a |
| HorizonKV | 256K, B=1 | 18.91 GiB L4 ( 16.55 GiB GPU-only) | 42.38 MiB | 1,597.6 GPU / 298.4 L4 | 58.6 | 24.1 | 8/8 (100%) |
| Teacher full-KV | 128K, B=4 | 66,629.6 MiB ( 65.07 GiB ) | 49,176.0 MiB | 544.2 | 21.2 | 21.2 (full KV) | n/a |
| HorizonKV ( use_l4=False ) | 128K, B=4 | 17,451.3 MiB ( 17.04 GiB ) | 169.52 MiB | 1,581.5 | 57.4 | n/a | n/a | 
Caveats on Qwen3-30B-A3B: 
Strict prose perplexity degrades in GPU-only mode ( use_l4=False ): prose_strict_chunk1 records +7.02% ΔPPL at 2,304 tokens ( 6.921 -> 7.407 ) and +6.41% ΔPPL at 8,192 tokens ( 5.880 -> 6.257 ). 
Streaming prefill with L4 scored 0/8 at 256K due to 48-layer eviction drift; 8/8 (100.0%) required Layerwise Flash NVMe L4 prefill ( 298.4 tok/s , 18.91 GiB peak GPU, 6.56 GiB NVMe, 0.000 MiB Host RAM). The 27.8 / 27.9 / 24.1 tok/s numbers ran 15-token probes with refresh_interval=32 (zero mid-decode NVMe refreshes), and 42.38 MiB was measured pre-probe (omitting _l4_cache ). 
5. Dense GQA ( Llama-3.1-8B and Qwen2.5-7B , legacy Phase-7/8 receipts) 

These receipts used precomputed tomography ( reports/head_profiles_llama31_8b.json ) and a learned admission-gate checkpoint. Zero-calibration GQA defaults ( horizonkv.attach ) are unit-tested but have not yet been re-benchmarked across these full Phase-7/8 suites. 
Peak GPU RAM and Metal FlashDecode ( use_l4=False , cloned multi-session prefill) 

Receipts: reports/phase7_llama31_8b_receipt.json , reports/phase7_qwen7b_receipt.json . Iso-weight ( bf16 vs bf16 ) and composed ( int4 weights + HKV KV vs bf16 Teacher) rows are separated explicitly: 

| Model and mode | Comparison type | Context / Sessions | Peak GPU RAM | GPU KV | Prefill ( tok/s ) | Decode ( tok/s ) |
|---|---|---|---|---|---|---|
| Llama-3.1-8B Teacher ( bf16 ) | Baseline | 128K, B=1 | 32,846.0 MiB | 16,388.0 MiB | 506.6 | 11.4 |
| Llama-3.1-8B HKV bf16 | Iso-weight ( bf16 ) | 128K, B=1 | 15,812.9 MiB ( 2.08× ) | 56.61 MiB | 1,280.0 ( 2.53× ) | 26.4 ( 2.32× ) |
| Llama-3.1-8B HKV int4 | Composed ( int4 wts + HKV) | 128K, B=1 | 5,288.6 MiB ( 6.21× ) | 56.61 MiB | 1,124.3 | 51.4 |
| Llama-3.1-8B Teacher ( bf16 ) | Baseline | 128K, B=3 | 64,994.0 MiB | 49,155.0 MiB | 488.4 | 14.1 |
| Llama-3.1-8B HKV int4 | Composed ( int4 wts + HKV) | 128K, B=3 | 5,288.0 MiB ( 12.29× ) | 169.84 MiB | 1,131.3 | 44.4 |
| Qwen2.5-7B Teacher ( bf16 ) | Baseline | 128K, B=5 | 50,977.6 MiB | 35,842.2 MiB | 517.8 | 2.9 |
| Qwen2.5-7B HKV int4 | Composed ( int4 wts + HKV) | 128K, B=5 | 4,915.3 MiB ( 10.37× ) | 141.15 MiB | 1,567.8 | 55.9 | 
Anti-saturation stress test: 500 random facts at 64K ( Meta-Llama-3.1-8B-Instruct ) 

Receipts: reports/phase7_anti_saturation_receipt.json and reports/phase8_nvme_l4_500_receipt.json . Query latency across the 20 probes is reported alongside prefill throughput: 

| Method ( T=65,536 , 20 probed depths) | GPU KV | L4 Host RAM | L4 NVMe | Prefill ( N=500 ) | 20-probe query time ( N=500 ) | N=50 | N=200 | N=500 |
|---|---|---|---|---|---|---|---|---|
| Teacher full-KV ( bf16 ) | 8,192.0 MiB | 0 MiB | 0 MiB | 1,024.6 tok/s | 19.37 s ( 0.97 s/q ) | 100.0% | 100.0% | 95.0% ( 19/20 ) |
| HKV+L4-NVMe ( F_NOCACHE , B=16 ) | 56.6 MiB | 0.000 MiB | 2,231.1 MiB | 1,226.1 tok/s ( 1.20× ) | 139.84 s ( 6.99 s/q , 7.2× slower) | n/a | n/a | 95.0% ( 19/20 ) |
| HKV+L4-RAM (50% groups) | 56.6 MiB | 2,101.7 MiB | 0 MiB | 1,031.0 tok/s ( 1.01× ) | 27.98 s ( 1.40 s/q ) | 95.0% | 90.0% | 95.0% ( 19/20 ) |
| HKV bf16 (GPU-only, no L4 ) | 56.6 MiB | 0 MiB | 0 MiB | 1,476..1,708 tok/s | 14.5..15.2 s | 0.0% | 5.0% | 0.0% |
| H2O-int8 / Stream-PyramidKV-int8 | 56.3 MiB | 0 MiB | 0 MiB | 1,638..1,813 tok/s | 13.9..14.1 s | 0.0% | 0.0% | 0.0% | 
(The NVMe N=500 run preceded v0.2.1's QD=16 parallel l4_archive.py reader and recorded a +2.88 GiB RSS jump across the 20 probes: 16.18 -> 19.06 GiB .) 
THUDM/LongBench ( Meta-Llama-3.1-8B-Instruct , 6 tasks, n=20 /task, Host RAM L4 ) 

Ran in Host RAM L4 mode ( 282 MiB mean, not NVMe) with learned admission gate + tomography ( reports/phase7_llama31_8b_receipt.json ). All streaming methods are matched at ~56 MiB GPU KV: 

| Method | GPU KV | L4 Host (mean) | HotpotQA | 2WikiMQA | Qasper | MultiFieldQA | PassageRetr | RepoBench-P | 5-Task Avg (ex-2Wiki) | 6-Task Avg |
|---|---|---|---|---|---|---|---|---|---|---|
| Teacher full-KV ( bf16 ) | O(T) | 0 MiB | 54.50 | 42.33 | 38.49 | 59.53 | 100.00 | 39.67 | 58.44% | 55.75% |
| HKV+L4 bf16 | 56.6 MiB | 282 MiB | 52.83 | 59.83 | 37.88 | 57.19 | 100.00 | 40.98 | 57.78% ( 98.9% ) | 58.12% |
| HKV+L4 int4 | 56.6 MiB | 282 MiB | 43.33 | 48.17 | 34.16 | 50.55 | 100.00 | 46.59 | 54.93% | 53.80% |
| HKV bf16 (GPU-only) | 56.6 MiB | 0 MiB | 48.72 | 36.54 | 31.59 | 38.91 | 35.00 | 42.78 | 39.40% | 38.92% |
| H2O-int8 ( K=706 ) | 56.4 MiB | 0 MiB | 40.33 | 39.17 | 33.62 | 38.49 | 10.00 | 41.99 | 32.89% | 33.93% |
| Stream-SnapKV-int8 | 56.4 MiB | 0 MiB | 28.68 | 28.38 | 23.73 | 44.68 | 10.00 | 32.19 | 27.86% | 27.94% |
| Stream-PyramidKV-int8 | 56.4 MiB | 0 MiB | 33.68 | 25.33 | 23.63 | 34.51 | 5.00 | 35.74 | 26.51% | 26.32% |
| StreamingLLM ( W=432 ) | 56.0 MiB | 0 MiB | 13.14 | 11.56 | 12.48 | 22.34 | 0.00 | 46.75 | 18.94% | 17.71% | 
Custom RULER-style subset, strict chunk=1 prose %ΔNLL , and Llama 1M stress run 

Custom synthetic RULER-style subset ( Llama-3.1-8B , 16K / 32K / 64K / 128K , 14 / 14 / 9 / 6 cases; Teacher 4 cases at 128K , Host RAM L4 ): Teacher 91.7 / 94.5 / 100.0 / 100.0% vs HKV+L4 bf16 91.7 / 91.7 / 100.0 / 100.0% and HKV+L4 int4 100.0 / 91.7 / 100.0 / 100.0% vs Stream-PyramidKV-int8 0.0% at all 4 lengths ( H2O-int8 scored 0.0% at 16K / 32K and was skipped at 64K / 128K ). Note: this is a small custom subset ( palimpsest/mlx_x0/ruler.py ), not the official NVIDIA RULER suite. 
Llama-3.1-8B strict chunk=1 prose %ΔNLL and KL ( 2.3K / 8K / 32K , GPU-only 56.6 MiB , reports/phase7_llama31_8b_receipt.json ): Note that this script computed %ΔNLL ( 100 * (hkv_nll / teacher_nll - 1) ), not exp(NLL) ΔPPL . HKV bf16 : +0.17% ( KL 0.0185 ) / +3.55% ( KL 0.0685 ) / +4.29% ( KL 0.0882 ) 
HKV int4 : +3.03% / +7.18% / +8.07% ( KL 0.1539 ) 
Stream-PyramidKV-int8 (32K): +2.27% ( KL 0.0771 ) , beating HKV bf16 on 32K GPU-only prose 
H2O-int8 : +2.65% ( KL 0.0595 ) / +8.51% ( KL 0.1717 ) / +7.44% ( KL 0.1679 ) 

Llama-3.1-8B 1,048,576 -token GPU-memory scaling stress test ( reports/phase7_1m_proof_receipt.json ): Ran in Host RAM L4 mode ( 16.48 GiB Host RAM, not NVMe) with int4 weights, holding 5.49 GiB peak GPU ( 56.61 MiB GPU KV, 1,068.2 tok/s prefill, 48.2 tok/s decode) and 0/8 ( 0.0% ) recall because frozen Llama-3.1-8B RoPE breaks past 128K . 
Architecture 

Page-cache-bypassed NVMe L4 with Dual-Channel Box-Midpoint pruning ( DC-Box , palimpsest/mlx_x0/l4_archive.py , horizonkv/mla.py , horizonkv/torch_mla.py ): Spills quantized int8 K/V (or MLA (c_KV, k_pe) ) in B=16 packed blocks to NVMe via F_NOCACHE (macOS) or page-aligned fdatasync + POSIX_FADV_DONTNEED (Linux), keeping persistent cold Host RAM at 0 B on chronological streams ( 8 B/tok O(T) position index on unordered GQA eviction). 
Extends Quest (Tang et al., ICML 2024) 's coordinate-wise [min, max] page upper bound and ArkVale (Chen et al., NeurIPS 2024) 's recallable bounding-box offloading with: IEEE-754 outward-rounded fp16 ceiling scales + Higham float32 rounding margins so scalar block upper bounds $\text{UB}(q, b) = s_b (\max(q, 0) \cdot b_{\max} + \min(q, 0) \cdot b_{\min}) + \varepsilon_{\text{fp32}}$ never underestimate int8 -quantized keys. 
Zero-extra-byte Dual-Channel union ( UB ∪ Midpoint ) : combines upper-bound selection (catches sharp isolated tokens) with midpoint centroid scoring $s_b \langle q, (b_{\min} + b_{\max}) / 2 \rangle$ (reduces high-variance noise-block bias) from the same [bmin, bmax] bytes, followed by coalesced parallel pread and [-1..+4] document-position span expansion. 
Default fixed-budget top_k block selection is approximate candidate pruning; optional certified branch-and-bound over int8 keys is implemented in GroupL4Archive ( certified=True ). 

Experimental double-sided Query-Box × Key-Box primitive ( horizonkv/qbox.py ): Standalone 4-GEMM interval upper bound with Higham rounding margins for chunked query-box × key-box scoring ( v0.2.1 standalone primitive, unit-tested in tests/test_qbox.py , not yet wired into live runtime prefill). 
Layer-by-layer Flash Prefill to NVMe ( prefill_layerwise_l4 / prefill_mla_layerwise_l4 ) evaluates exact causal attention one layer at a time ( 1/L transient GPU KV peak), spilling cold int8 blocks to NVMe and freeing each layer buffer immediately to avoid deep multi-layer streaming eviction drift. 
Fused Metal int8 FlashDecoding ( palimpsest/mlx_x0/flash_decode.py ) provides a single-dispatch 8-warp Metal kernel for heterogeneous L0 (StreamingLLM sinks) + L1 + L2 + L4 GQA decode caches. 
Reproduction commands 

# Run full unit & parity test suite (112 tests: MLX, Metal, PyTorch MLA, vLLM connector, QBox) pytest -q # Verify all published README numbers against saved JSON receipts python scripts/verify_receipts.py # 1. Qwen4-35B-A3B: Stock vs HorizonKV at 1,048,576 tokens + Cold 1M Resume python scripts/42_eval_qwen4_35b_1m.py --stock-1m --tokens 1048576 --chunk-size 1024 --out reports/phase8_qwen4_35b_stock_1m_receipt.json
python scripts/42_eval_qwen4_35b_1m.py --benchmark-1m --tokens 1048576 --chunk-size 1024 --out reports/phase8_qwen4_35b_1m_receipt.json # 2. Qwen4 64K multi-file repository lookup & Phase-9 KL / offload simulation python scripts/45_eval_coding_agent.py --model mlx-community/Qwen4-35B-A3B-4bit-text --context-tokens 65536 --modes stock,horizonkv,streamingllm --out reports/phase9_coding_agent_qwen4_64k_receipt.json
python scripts/44_eval_groundbreaking_proofs.py --offload-h2h --qwen4-kl --qwen3-256k --out reports/phase9_groundbreaking_receipt.json # 3. DeepSeek-Coder-V2-Lite MLA hardware benchmark & synthetic PyTorch/CUDA MLA lookup python scripts/43_eval_deepseek_mla.py --out reports/phase9_deepseek_mla_receipt.json
python scripts/bench_cuda_mla.py --device cpu --tokens 610000 --layers 1 --refresh-interval 16 --cleanup --out reports/phase9_torch_mla_610k_cpu_receipt.json # 4. Pure 48/48 Sparse MoE Qwen3-30B-A3B & Llama-3.1-8B N=500 anti-saturation python scripts/41_eval_qwen3_30b_moe.py --out reports/phase8_qwen3_30b_moe_receipt.json
python scripts/40_anti_saturation_benchmark.py --nvme-l4-only --densities 500 --out reports/phase8_nvme_l4_500_receipt.json 
Prior art and citations 

HorizonKV is an open-source systems integration building directly on prior KV eviction, quantization, bounding-box retrieval, and tiered offloading work: 
Bounding-box sparse KV indexing and recallable offloading: Quest (Tang et al., ICML 2024) for coordinate-wise [min, max] page upper bounds; ArkVale (Chen et al., NeurIPS 2024) for bounding-box recallable KV offloading. 
Fixed-VRAM working set and host/NVMe KV offloading: FlexGen (Sheng et al., ICML 2023), InfiniGen (Lee et al., OSDI 2024), ShadowKV (Sun et al., ICML 2025), OasisKV (Xiao et al., Microsoft Research / Imperial / KAIST / Edinburgh, arXiv:2608.08097, Aug 2026), and BasinKV (Zellige AI, Nov 2026). 
Persistent NVMe prefix caching and serving connectors: LMCache (Cheng et al.), vLLM KVConnectorBase_V1 , SGLang RadixAttention (Zheng et al., NeurIPS 2024), and oMLX (two-tier Apple Silicon MLX hot/cold NVMe prefix cache). 
Fixed-budget eviction, sinks, quantization, and backbones: StreamingLLM (Xiao et al., ICLR 2024), H2O (Zhang et al., NeurIPS 2023), SnapKV (Li et al., NeurIPS 2024), PyramidKV (Cai et al., 2024), KIVI (Liu et al., ICML 2024), Apple MLX / mlx-lm , DeepSeek-V2/V3 absorbed MLA, and Qwen4 QSAIndexer . 
Origin note: HorizonKV is a clean MIT export extracted from our private PALIMPSEST-LM R&D workspace (started July 2026); public git history begins at v0.1.0 . 
Scope and tradeoffs 

Storage and compute complexity: Active GPU KV ( ~50–57 MiB ) stays O(1) in context length, while cold int8 blocks grow O(T) on NVMe ( 1.07 GiB at 64K MLA; 2.18 GiB at 64K Llama-3.1-8B; 6.56 GiB at 256K Qwen3-30B; 10.71 GiB at 1M Qwen4-35B) and refresh index scans grow O(T/B) . On systems with abundant discrete Host RAM and small per-token KV, keeping L4 in RAM ( nvme_dir=None ) is faster than SSD paging; NVMe Direct-I/O targets unified-memory Apple Silicon machines and multi-session servers exceeding RAM capacity. 
Latency tradeoffs: Exact un-capped causal prefill on Qwen4 at 1M ran at 276.1 tok/s ( 0.50× of Stock 554.3 tok/s ) and 880.9 tok/s at 64K ( 0.39× of Stock 2,254.9 tok/s ). At 1M decode, ri=32 sustains 56.5 tok/s ( p99 = 81.9 ms ) while matched every-step refresh ( ri=1 ) runs at 12.7 tok/s ( p99 = 112.0 ms ). Layerwise MLA recall at 64K ran at 486.7 tok/s ( 0.64× of Stock). On Llama-3.1-8B N=500 , 20 NVMe queries took 139.84 s vs 19.37 s for Teacher. 
Working-set cap and approximation: Each decode step attends to a bounded active window ( ~512–2,048 paged + hot tokens), quantized to int8 in cold storage. Single-step dense synthesis across tens of thousands of simultaneous symbols benefits from multi-step generation. 
Backbone limits and unbenchmarked backends: HorizonKV preserves exact RoPE positions; recall beyond a backbone's trained horizon reflects the frozen weights. All MLX hardware receipts were measured on Apple Silicon (M5 Max 128 GiB); horizonkv/torch_mla.py and horizonkv/vllm_connector.py are unit-tested on CPU and await in-repo multi-GPU CUDA/vLLM wall-clock receipts. 

About 
HorizonKV 
Resources 
Readme 
MIT license 
Activity 

Stars 
320 stars 
Watchers 
2 watching 
Forks 
30 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
