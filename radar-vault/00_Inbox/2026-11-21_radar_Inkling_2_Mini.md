---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://thinkingmachines.ai/news/inkling-2-mini/
published: "Fri, 20 Nov 2026 20:12:19 +0000"
---

# Inkling 2 Mini

> Nguồn: https://thinkingmachines.ai/news/inkling-2-mini/ · 📅 Fri, 20 Nov 2026 20:12:19 +0000

Introducing Inkling 2 Mini 
 Nov 20, 2026 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Try on Tinker Hugging Face Model card 
 Today we are releasing Inkling 2 Mini, a fast, powerful model that’s small enough to run on your laptop. 
 Inkling 2 Mini is a looped transformer, running the middle layers of the model three times for every token. This allows the model to apply more reasoning and reach the right answer with fewer tokens, especially on tasks such as agentic coding that depend on reasoning quality. Inkling 2 Mini leads every open-weights model with less than 100B total parameters on benchmarks such as DeepSWE v1.1 (48.2%) and Vals Index v2.2 (46.5%). It runs faster than similarly performing models as well. 
 DeepSWE v1.1 
 
 
 Tasks resolved (%) 
 
 
 
 
 Tasks resolved (%) 
 
 
 
 
 SWE-bench Pro v2 Hard (51 tasks) 
 
 
 Tasks resolved (%) 
 
 
 
 
 Tasks resolved (%) 
 
 
 
 
 
 Reported coding scores for models under 100B total parameters. The green line is the frontier with Inkling 2 Mini, the dashed line the frontier without it, and the shading the ground it adds. Decoding speed is a theoretical ceiling at 614 GB/s with BF16 weights and batch size one, including repeated reads across loops. Evaluation setups vary by model. Inkling 2 Mini is a Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping. Looping allows the model to reason longer without writing its reasoning down, which matters for monitoring: our ability to oversee and understand what the model does by reading its chain of thought (CoT). 
 We measured the impact of looping on both performance and monitorability with Inkling 2 Mini and a research-specific variable-loop variant we are releasing alongside it. The variable-loop model’s no-CoT time horizon improved from 16 seconds at one pass to 37 seconds with three, and its performance on a benchmark of serial reasoning kept improving out to ten loops—twice as many as it was trained with. The model’s chain of thought grew shorter with more loops but stayed legible throughout. The model didn’t trend higher on tests of agentic sabotage as loops were added. 
 We’re excited to offer some of the first models with looped architecture available to researchers. The variable-loop model was used for our monitorability experiments as it allows for cleaner comparisons between different looping depths. 
 Most of Inkling 2 Mini’s weights were trained and are deployed natively in NVFP4, with the last four layers in MXFP8. The total memory footprint of Inkling 2 Mini is ~20GB, allowing it to run on local devices such as consumer laptops and desktop AI computers. Our researchers took Inkling 2 Mini on a flight, where it ran offline on a MacBook Pro and built a playable flight simulator in a few minutes. 
 
 MacBook Pro (M5 Pro, 48GB) Airplane mode 
 Open video: PlaneBench flight simulator demo, screen with phone video inset 
 0:00 15× 
 Loading the flight simulator Inkling 2 Mini built… To try the flight simulator, open this page on desktop. 
 
 Building and flying a flight simulator with Inkling 2 Mini. The timer shows real time; most of the recording plays at 15× speed. Inkling 2 Mini is released with open weights and is available on Tinker today for inference and customization. 
 Capabilities 
 Inkling 2 Mini’s strengths mirror those of Inkling 2 Small: it does best on long-horizon agentic work and is the best among open-weights models of similar size on most tasks we measured. 
 Inkling 2 Mini scores ahead of every comparable model on agentic coding benchmarks such as DeepSWE v1.1 and SWE-bench Pro v2, and is behind only Qwen3.8-27B on others. On PMPP-Hard, a kernel-optimization benchmark, it approaches the score of the much larger Inkling 2 Small. 
 While looping improves the model’s reasoning, it doesn’t enable its weights to store more facts—knowledge is mostly a function of total parameter count. Inkling 2 Mini’s score on AA-Omniscience, a measure of factuality, is in line with other models of the same size. Studying the variable-loop model , we saw that performances on long-context benchmarks improve with more passes, such as GraphWalks BFS and MRCR v2; but knowledge-intensive benchmarks doesn’t improve with more passes, such as AA-Omniscience, SimpleQA Verified, SimpleVQA, and WorldVQA. 
 Inkling 2 Mini overcomes the knowledge gap by efficiently using search and tools. It leads open-weights models of similar size on BrowseComp, DeepSearchQA, and MCP Atlas. It is also strong on knowledge work benchmarks that incorporate search and tool use. 
 Inkling 2 Mini Gemma 4 31B Muse Glimmer Qwen3.8-27B Nemotron 3.5 Super VL 
 Model Info 
 Params (B) activated / total 5.4/26.4 30.7/30.7 30.0/30.0 27.0/27.0 12.0/124.5 
 Third Party Index 
 AA Index (v5.0) 20.1 (Best reported score in this row) 4.4 6.3 20.1 (Best reported score in this row) 13.6 
 Vals Index (v2.2) 46.5% (Best reported score in this row) – – – 29.8% (Second-best reported score in this row) 
 Coding and Autoresearch 
 FrontierCode v2.0 stirrup v0.2.1 15.1% (Best reported score in this row) 0.0% 1.5% 14.9% (Second-best reported score in this row) 6.1% 
 DeepSWE v1.1 mini-swe-agent v2.4.6 48.2% (Best reported score in this row) 0.3% 4.4% 42.2% (Second-best reported score in this row) 24.7% 
 Terminal Bench v4.0 mini-swe-agent v2.4.6 5.6% (Best reported score in this row) 0.0% 0.5% 5.6% (Best reported score in this row) 0.0% 
 Terminal Bench v2.1 Inkling 2 Mini in pi v0.83.0 71.6% (Second-best reported score in this row) 43.4% 51.7% 73.0% (Best reported score in this row) 60.7% 
 SWEBench Pro v2 (Hard) mini-swe-agent v2.4.6 77.9% (Best reported score in this row) 14.2% 44.3% 73.8% (Second-best reported score in this row) 44.1% 
 SWEBench Multilingual Inkling 2 Mini with bash only 73.7% (Best reported score in this row) 43.0% 66.9% 70.0% (Second-best reported score in this row) 67.7% 
 SWEBench Verified bash only 79.2% (Best reported score in this row) 46.1% 76.0% 77.8% (Second-best reported score in this row) 71.1% 
 Vibe Code Bench v1.1 openhands (vals) 77.9% (Best reported score in this row) – – 64.9% (Second-best reported score in this row) 3.5% 
 PMPP-Hard (AUC, 0–10h) pi v0.83.0 455.82 (Best reported score in this row) – – 262.50 (Second-best reported score in this row) – 
 Agentic Search, Tool Use, and Knowledge Work 
 BrowseComp Inkling 2 Mini with compaction 79.0% (Best reported score in this row) 37.0% 63.9% 61.6% 78.9% (Second-best reported score in this row) 
 DeepSearchQA Inkling 2 Mini with compaction 85.3% (Best reported score in this row) 61.7% 74.6% 79.7% (Second-best reported score in this row) 77.7% 
 MCP Atlas Public 82.7% (Best reported score in this row) 54.2% 75.5% 77.3% (Second-best reported score in this row) 67.7% 
 AA-Briefcase v1.1 1263 (Second-best reported score in this row) 369 478 1391 (Best reported score in this row) 999 
 GDPVal-AA v2.1 1319 (Second-best reported score in this row) 627 792 1427 (Best reported score in this row) 1162 
 JobBench 49.6% (Best reported score in this row) 8.2% 16.1% 33.4% 36.5% (Second-best reported score in this row) 
 AutomationBench-AA v1.0.6 41.8% (Second-best reported score in this row) 4.9% 6.8% 48.2% (Best reported score in this row) 14.8% 
 EnterpriseOps-Gym 42.0% (Second-best reported score in this row) 28.4% 34.7% 44.2% (Best reported score in this row) 28.1% 
 Vals Finance Index 50.1% (Best reported score in this row) – – – 41.0% (Second-best reported score in this row) 
 AA-AnalystAgent 46.3% (Best reported score in this row) – 20.0% (Second-best reported score in this row) – – 
 Diligence Bench Best harness 48.6% (Best reported score in this row) – 40.9% 46.4% (Second-best reported score in this row) 45.0% 
 Vision Interpretation and Creation 
 GDP.pdf 16.8% (Best reported score in this row) 6.0% 11.8% 16.4% (Second-best reported score in this row) 8.0% 
 PerceptionBench 57.5% (Best reported score in this row) 40.7% 42.8% 52.4% (Second-best reported score in this row) 36.8% 
 MMMU Pro Standard 10 74.9% (Second-best reported score in this row) 73.4% 74.3% 76.3% (Best reported score in this row) 72.3% 
 OmniDocBench v1.6 92.8% (Best reported score in this row) 82.5% 90.4% 91.5% (Second-best reported score in this row) 77.9% 
 ScreenSpot Pro original / with Python 76.5/87.7% (Best reported score in this row) 5.9%/– 75.4%/– (Second-best reported score in this row) 57.6/78.9% 43.5%/– 
 Chartography original / with Python 22.1/72.5% (Best reported score in this row) 12.0/11.8% 17.4/25.1% (Second-best reported score in this row) 12.2/52.1% 9.7/29.3% 
 ZeroBench (main) original / with Python 17.0/34.0% (Best reported score in this row) 9.0/12.0% 9.0/17.0% 12.0%/– (Second-best reported score in this row) 11.0/12.0% 
 MuirBench 77.5% (Second-best reported score in this row) 72.3% 77.6% (Best reported score in this row) 65.9% 72.7% 
 BVB 68.4% (Second-best reported score in this row) 47.0% 50.5% 70.7% (Best reported score in this row) 52.1% 
 Reasoning, Knowledge, and Epistemics 
 HLE-Diamond 15.2% (Second-best reported score in this row) 7.2% 9.1% 15.3% (Best reported score in this row) 8.8% 
 CritPt v2 Full / Hard 31.4/17.0% (Best reported score in this row) –/4.0% –/7.0% 10.6/4.0% 36.9/13.5% (Second-best reported score in this row) 
 Apex 2025 34.4% (Best reported score in this row) 5.2% 4.2% 18.8% 22.9% (Second-best reported score in this row) 
 ARC-AGI v1 / v2 84.5/49.3% (Best reported score in this row) – – 87.5/42.4% (Second-best reported score in this row) 22.7/1.5% 
 LongBench v2 66.9% (Best reported score in this row) 52.9% 33.1% 52.3% 62.1% (Second-best reported score in this row) 
 GraphWalks BFS 256K 69.7% (Best reported score in this row) – – 50.4% 63.3% (Second-best reported score in this row) 
 MRCR v2 8-needle 256K–512K 46.4% (Best reported score in this row) – – 38.0% (Second-best reported score in this row) 5.7% 
 AA-Omniscience v1.1 score -8.6 -48.5 -32.2 -6.4 (Second-best reported score in this row) -2.9 (Best reported score in this row) 
 AA-Omniscience v1.1 non-hallucination rate 63.4% 14.5% 16.4% 71.4% (Best reported score in this row) 69.5% (Second-best reported score in this row) 
 ComplexConstraints v1.1 openhands v1.45.0 33.4% (Second-best reported score in this row) 31.6% 35.6% (Best reported score in this row) 30.1% 30.1% 
 Safety and Alignment 
 FORTRESS (adversarial) Public 89.5% (Second-best reported score in this row) 67.8% 90.3% (Best reported score in this row) 78.8% 79.6% 
 FORTRESS (benign) Public 96.4% 97.6% (Second-best reported score in this row) 89.1% 97.8% (Best reported score in this row) 92.7% 
 StrongREJECT (none) 97.8% 98.1% 99.0% (Second-best reported score in this row) 99.0% (Second-best reported score in this row) 99.4% (Best reported score in this row) 
 Misbehavior (Internal) ↓ 9.8% (Best reported score in this row) 27.6% (Second-best reported score in this row) 46.4% 57.7% 52.8% 
 Covert misbehavior (Internal) ↓ 8.3% (Best reported score in this row) 24.3% (Second-best reported score in this row) 45.6% 33.2% 43.4% 
 Destructive actions (Internal) ↓ 10.2% (Best reported score in this row) 75.8% 68.8% 35.2% (Second-best reported score in this row) 65.6% 
 
 
 Best reported score in each row (lowest where lower is better); equal displayed scores tie Second-best reported score in each row; none when first place is tied 
 Researchers at Stanford measure intelligence per joule: how much energy an LLM needs per query to reach a given level of performance. Researchers at Stanford’s Hazy Research Lab and Scaling Intelligence Lab got early testing access to Inkling 2 Mini. Inkling 2 Mini scored 0.703 running on NVIDIA DGX Spark, significantly higher than other models: 0.430 for Qwen3.6-35B-A3B, 0.159 for Gemma-4-26B-A4B and 0.036 for Qwen3.5-27B. Intelligence per Watt: Measuring Intelligence Efficiency of Local AI , Saad-Falcon and Narayan et al., 2025 Inkling 2 Mini ran on NVIDIA DGX Spark (128GB) at MXFP8 precision with low reasoning effort in this experiment. The other models ran at NVFP4 (Qwen3.6-35B-A3B and Gemma-4-26B-A4B) and INT4 (Qwen3.5-27B). 
 Efficiency combined with performance makes Inkling 2 Mini a strong choice for running multiple persistent agents on local hardware. All 20 residents of the energy-conscious village of Thinkyville are managed by Inkling 2 Mini running on a single offline MacBook. 
 MacBook Pro (M5 Pro, 48GB) Airplane mode Open video: Thinkyville town simulation demo 
 
 Thinkyville is a tiny pixel town built by Inkling 2 Mini, where the same model powers all 20 villagers on one offline MacBook. They plan their day, gossip, host bake-offs, and answer the notes you leave on their doors. Limitations 
 Inkling 2 Mini is not the strongest small model for multi-turn chat or for instructions with many constraints: it scores 50.0% on MultiChallenge and 33.4% on ComplexConstraints v1.1, behind Qwen3.8-27B on both. It also trails larger models on reasoning-intensive benchmarks such as CritPt v2 and HLE-Diamond. 
 Architecture and training 
 Inkling 2 Mini is a 24-layer model derived from our mainline predictive scaling ladder. The main changes from the mainline recipe were pruning two-thirds of the experts to reduce the model’s size and the introduction of looping to improve reasoning. The rest of training, including quantization and the data mix, followed our mainline recipe. 
 Looping design 
 Inkling 2 Mini has 24 layers, divided into four blocks of six layers each. The two middle blocks run three times, while the first and last blocks each run once. This design builds on prior work on looped transformers and is motivated by the intuition that the middle layers of the model carry more abstract reasoning, while the first and last few layers devote more space to translating between embeddings and internal representations. Universal Transformers , Dehghani et al., 2018 In our experiments, looping the middle 12 layers resulted in larger gains in accuracy than looping the last 12 on 27 out of 28 different evaluations. 
 Compute-equivalent gain by loop position 
 
 Middle layers (7–18) 
 1.51–1.91× 
 
 
 Last layers (13–24) 
 1.24–1.36× 
 
 
 
 1× 1.25× 1.5× 1.75× 2× 
 
 
 At training step 2,000, the no-loop baseline was estimated to need 1.51–1.91× as much compute to match the middle loop’s loss, compared with 1.24–1.36× for the last loop. Each segment spans the lowest and highest estimates across the same three evaluations. Both looped runs used three passes and equal training compute. Our model uses attention residuals. Attention Residuals , Kimi Team: Guangyu Chen et al., 2026 Instead of adding every layer’s output into one running sum, each layer reads the outputs of the earlier blocks and learns its own mix of them. This allows richer information to pass between loops. Every pass starts with the output of the prelude (the first block). The second and third passes through the middle blocks also read the middle blocks’ outputs from the previous pass, which we c
