---
confidence: low
created: 2026-10-28
published: '2026-10-26T22:25:17Z'
source: https://developer.nvidia.com/blog/3-ways-to-boost-moe-inference-on-nvidia-dgx-spark/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# 3 Ways to Boost MoE Inference on NVIDIA DGX Spark

> Nguồn: https://developer.nvidia.com/blog/3-ways-to-boost-moe-inference-on-nvidia-dgx-spark/ · 📅 2026-10-26T22:25:17Z

Developer Tools & Techniques 

3 Ways to Boost MoE Inference on NVIDIA DGX Spark 
Oct 27, 2026 
By Yang Liu 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
Ling-3.0-flash is a 124-billion-parameter mixture-of-experts model with 5.1 billion active parameters per token, evaluated on NVIDIA DGX Spark at batch size 1. 
Profiling showed decoding was memory-bound, with the MoE computation and output-layer projection driving execution time. 
Replacing the FlashInfer MXFP4 MoE backend with the Humming kernel library reduced time per output token from 27.71 ms to 25.35 ms, a 9.3% throughput gain. 
Online FP8 quantization of the LM head halved its weight-read volume and, combined with Humming, improved decode throughput 21.7% over the baseline. 
Multi-token prediction speculative decoding using the model's built-in NEXTN layer achieved 3.90 accepted tokens per round on a synthetic workload, raising throughput 185.1% over the baseline. 
On the full GSM8K test set, the three optimizations together increased decode throughput 42.5% and reduced mean latency 24.5% with no statistically detectable accuracy change. 
Next Steps 
Follow the Ling cookbook to deploy the combined optimizations on DGX Spark. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Generating tokens faster starts with identifying what limits inference performance. In the batch-size-1 evaluation of Ling-3.0-flash from Inclusion AI on NVIDIA DGX Spark, profiling showed that decoding was memory-bound: reading model weights drove execution time. Two operations stood out—the mixture-of-experts (MoE) computation and the output-layer projection that produces scores across the model’s vocabulary. 
Those findings pointed to two ways to improve performance: reduce the weight traffic in each decode step and generate more tokens per verification round. This post examines three techniques that address those costs: 
Humming MXFP4 MoE kernels to improve execution of the routed-expert computation. 
Online FP8 quantization of the output layer, or LM head, to reduce its weight-read volume. 
Multi-token prediction (MTP) speculative decoding with NEXTN to draft and verify multiple tokens together. 
This post explains how each optimization works, measures its effect, and examines an integration issue that can make the combined configuration slower than the baseline. Ling-3.0-flash serves as the implementation example, with code and deployment instructions in the Ling cookbook . 
Model and baseline configuration 
The evaluation used Ling-3.0-flash-fp4, a mixture-of-experts model with 124 billion total parameters and 5.1 billion active parameters per token. The model has 42 layers: 35 Kimi Delta Attention (KDA) linear-attention layers and seven multi-head latent attention (MLA) layers. Each MoE layer routes each token to eight of 512 routed experts, alongside one shared expert. 
For agentic workflows, Ling-3.0-flash provides a native 256K-token context window, expandable to 1M tokens. Compared with the previous Ling flash model, it improves long-horizon task stability, tool-calling accuracy, and harness compatibility. Developers can enable reasoning for complex agent tasks or disable it for latency-sensitive interactions. Improved spatial understanding supports constructing physical-scene grids and reasoning about relative positions in coding tasks. 
The baseline followed the official cookbook’s W4A8 configuration: FlashInfer MXFP4 MoE kernels, NVIDIA CUTLASS dense GEMM, and the –enable-fp32-lm-head option. The LM head projects a hidden dimension of 2,560 to a vocabulary of 157,184 tokens. 
For standard MXFP4 deployment instructions, follow the MXFP4 deployment notebook . 
Optimization 1: Humming MXFP4 MoE backend 
The first optimization replaces the flashinfer_mxfp4 MoE execution backend with humming. Humming is an independent kernel library available through the humming-kernels pip package. 
Unlike the FlashInfer CUTLASS path, Humming uses NVIDIA CUDA Runtime Compilation (NVRTC) to generate and compile CUBINs at runtime for the actual M/N/K dimensions, data types, and GPU architecture. It caches compiled binaries in ~/.humming/cache. This specializes kernels for Ling-3.0-flash shapes, including its relatively narrow moe_intermediate_size of 768. It also compiles at a finer granularity: an individual kernel completes in seconds, whereas the FlashInfer CUTLASS path uses ninja to compile 97 targets and takes on the order of tens of minutes. Performance is reported as time per output token (TPOT) and decode throughput in tokens per second. 

| Configuration | TPOT | Decode throughput | Relative to baseline |
|---|---|---|---|
| Baseline | 27.71 ms | 36.09 tok/s | — |
| + Humming MoE backend | 25.35 ms | 39.45 tok/s | +9.3% | 
Table 1. Effect of the Humming MoE backend on Ling-3.0-flash inference on NVIDIA DGX Spark, using a synthetic workload with 32K input tokens, 2K output tokens, and batch size 1 Optimization 2: Online FP8 LM head quantization 
In the checkpoint, the LM head is stored in BF16 and listed in modules_to_not_convert, so it is not quantized during loading. Its vocabulary GEMM is 157,184 × 2,560, and the entire weight block must be read for each generated token. Under a bandwidth bottleneck, it is therefore a high-value target for compression. 
The optimization applies a dynamic FP8 quantization configuration only when constructing the LM head. The rest of the model continues to load with the checkpoint’s FP8/MXFP4 configuration. Moving the LM-head weights from BF16 to FP8 halves the read volume for this layer. The configuration is enabled with SGLANG_ENABLE_FP8_LM_HEAD=1. 
This setting is mutually exclusive with the baseline –enable-fp32-lm-head option, which outputs logits in FP32 and uses a slower vocabulary-GEMM path. 

| Configuration | TPOT | Decode throughput | Relative to baseline |
|---|---|---|---|
| Baseline | 27.71 ms | 36.09 tok/s | — |
| + Humming MoE backend | 25.35 ms | 39.45 tok/s | +9.3% |
| + Online FP8 LM head | 22.76 ms | 43.94 tok/s | +21.7% | 
Table 2. Cumulative effects of Humming and online FP8 LM-head quantization on NVIDIA DGX Spark, using a synthetic workload with 32K input tokens, 2K output tokens, and batch size 1. Adding FP8 increases decode throughput by 11.4% over Humming alone Optimization 3: MTP speculative decoding with NEXTN 
The first two optimizations reduce the cost of each decode step. Speculative decoding follows a different path: it reduces the number of decode steps. 
Ling-3.0-flash includes a NEXTN prediction layer (num_nextn_predict_layers: 1), which can be used directly as a draft model without additional training or downloads. The configuration uses three draft steps and a four-token verification window. In each round, the draft predicts three tokens in sequence, and the target verifies four positions at once, accepting the correct prefix. 
The benefit depends on two quantities: accept length, the average number of accepted tokens per round, and the verification-cost ratio, the cost of one verification step relative to a normal decode step. The measured ratio was approximately 2.26. The principal source of verification cost was not attention computation; at batch size 1, KV reads were small relative to weight reads. Instead, the cost came from MoE expert activation: a normal decode activates eight experts for one token, while verification processes four tokens and can activate up to 32 experts. 
Note: 
When online FP8 LM-head quantization and MTP are enabled together, the draft model must share the entire LM-head module with the target, rather than only its weight tensor. The original Ling NEXTN implementation didn’t expose this interface. Without it, the framework silently falls back: the draft receives FP8 weights but interprets them as BF16, accept length drops to 1.00, and throughput becomes lower than a configuration with no optimizations. Sharing the full LM-head module through this interface restores normal token acceptance. Follow the Ling cookbook to enable FP8 LM-head quantization and MTP together. 

| Configuration | TPOT | Decode throughput | Relative to baseline |
|---|---|---|---|
| Baseline | 27.71 ms | 36.09 tok/s | — |
| + Humming MoE backend | 25.35 ms | 39.45 tok/s | +9.3% |
| + Online FP8 LM head | 22.76 ms | 43.94 tok/s | +21.7% |
| + MTP (NEXTN, steps=3 / topk=1 / draft_tokens=4) | 9.72 ms | 102.88 tok/s | +185.1% | 
Table 3. Cumulative effects of all three optimizations on NVIDIA DGX Spark, using a synthetic workload with 32K input tokens, 2K output tokens, and batch size 1. MTP accept length reaches 3.90 tokens per round; these synthetic results do not establish gains on other workloads End-to-end results on GSM8K 
The component-level results above use a synthetic 32K-input/2K-output workload. Synthetic workloads help isolate individual gains, but their repetitive outputs and simple sampling systematically overestimate speculative-decoding benefits. The evaluation also included a strict end-to-end comparison across all 1,319 GSM8K questions. 
The evaluation used five-shot prompting, with demonstrations from the training set and the complete test set for evaluation, temperature 0.6, top_p 0.95, top_k 29, max_tokens 32,768, and chain-of-thought enabled. Apart from the three optimizations, both evaluations aligned all variables: sampling parameters, parser, five-shot protocol, random seed, and memory allocation. Time to first token (TTFT) measures the delay before the first output token. 

| Metric | Baseline | All three optimizations | Difference |
|---|---|---|---|
| MoE backend | flashinfer_mxfp4 | humming | |
| LM head | FP32 | Online FP8 | |
| Speculative decoding | None | MTP3 | |
| TPOT | 26.45 ms | 18.56 ms | −29.8% |
| Decode throughput | 37.81 tok/s | 53.89 tok/s | +42.5% |
| GSM8K accuracy | 96.89% | 96.82% | −0.08 pt |
| MTP accept length | — | 2.68 | |
| Mean latency | 15.21 s | 11.49 s | −24.5% |
| Latency P50 / P95 | 8.36 / 50.20 s | 6.11 / 38.60 s | −27% / −23% |
| Mean TTFT | 0.207 s | 0.214 s | |
| Request errors / truncations | 0 / 0 | 0 / 0 | | 
Table 4. Baseline and optimized Ling-3.0-flash inference on NVIDIA DGX Spark across all 1,319 GSM8K test questions at batch size 1. Mean output lengths are 567 and 607 tokens for the baseline and optimized runs, respectively; median output length is approximately 310 tokens, and P95 output lengths range from approximately 1,900 to 2,060 tokens Why synthetic and real workloads differ 
Synthetic outputs are more repetitive, making draft predictions easier to accept. Accept length was 3.90 for the synthetic workload, compared with 2.68 for GSM8K. 
Sampling parameters differ. The synthetic test used greedy decoding, while the real evaluation used temperature=0.6, top_p=0.95, and top_k=29. 
Output-length distributions differ. The synthetic workload fixes output at 2K tokens, while the GSM8K median output is approximately 310 tokens. This spreads the fixed overhead reductions from the first two optimizations over a shorter output. 
When evaluating these optimizations on DGX Spark, use a workload that reflects your intended deployment. The 185.1% throughput gain measured in the synthetic test does not establish the gain for other workloads. 
Conclusion 
Across the full GSM8K evaluation, the three optimizations increased decode throughput by 42.5%, reduced mean end-to-end latency by 24.5%, and produced no statistically detectable accuracy change. Their mechanisms do not overlap: Humming and the FP8 LM head reduce the cost of each step, while MTP reduces the number of steps, so the techniques can be combined. 
Stacking, however, is not automatic. Each optimization worked independently, but enabling all three required the draft model to share the full LM-head module. Otherwise, the system silently degrades to a configuration slower than the unoptimized baseline. During deployment, validate that every optimization is active at startup; this is more reliable than inferring configuration state from later performance numbers. 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Developer Tools & Techniques | Edge Computing | General | Intermediate Technical | Best practice | AI Inference | DGX Spark | Inference Performance | LLMs | Local AI | Low-Latency Inference | Mixture of Experts (MoE) | Open Source 

About the Authors 

About Yang Liu 
Yang Liu is a senior solutions architect at NVIDIA. He focuses on driving the adoption and implementation of AI acceleration solutions, agentic AI solutions, and related technologies in collaboration with partners and industry customers. View all posts by Yang Liu 

Comments