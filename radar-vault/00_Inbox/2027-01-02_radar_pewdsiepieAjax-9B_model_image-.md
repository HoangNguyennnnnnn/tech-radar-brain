---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/pewdsiepie/Ajax-9B
published: "2026-12-29T20:47:05.000Z"
signal: likes 185
---

# pewdsiepie/Ajax-9B — model image-text-to-text đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/pewdsiepie/Ajax-9B · 📅 2026-12-29T20:47:05.000Z

❤ 185 · 54 lượt tải · điểm trending 148 (Hugging Face) · loại: image-text-to-text · thẻ: transformers, safetensors, qwen3_5, image-text-to-text, agent, tool-use, conversational, endpoints_compatible

Ajax 9B 
A small but strong model. Ajax is a fine-tuned Qwen 3.5 9B, trained to be better at searching the web and agent tasks, specifically for and best run via Odysseus . 
Made for Odysseus. We don't recommend using Ajax in other apps, because it was trained specifically for the tools in Odysseus . 
Recommended version: Ajax-9B-GPTQ-Int4 
Results 

| | Base in OpenClaw | Base in Odysseus | Ajax | Ajax 4-bit |
|---|---|---|---|---|
| GAIA | 26.2 | 39.7 | 54.7 | 52.2 |
| BrowseComp | 8.0 | 13.0 | 31.0 | 35.3 |
| WideSearch (item F1) | 32.3 | 44.3 | 51.3 | 49.3 | 

Base = Qwen 3.5 9B with refusals removed, no training. 
Versions 

| | Size | For |
|---|---|---|
| Ajax-9B | 19.3 GB | full size, 48 GB card |
| Ajax-9B-GPTQ-Int4 | 11.9 GB | NVIDIA cards |
| Ajax-9B-GGUF | 5.8 or 9.8 GB | Macs and smaller cards |
| Ajax-9B-MLX-4bit | 7.5 GB | Macs, with MLX |
| Ajax-9B-MLX-8bit | 10.4 GB | Macs, with MLX | 

Each also needs its 0.35 GB adapter, which is included. 
How it was made 
Base: Qwen 3.5 9B. 
Ablated: refusals removed by editing the weights (KL 0.042 on harmless prompts). 
Tool Router : a 0.8B model offers the 9B the 8 best tools at each step. 
Synth: training tasks built from real sources, with answers derived in code. 
Teacher: DeepSeek V4 Flash solved 98% of the 5,360 training rows. Only correct runs were kept. 
Fine-tune: three LoRA rounds. 
GRPO: 336 tasks, 8 tries each, rewarding right answers. 
Quantize: GPTQ 4-bit, with 74 sensitive layers kept at 16-bit. 
Start 
Run inside the folder, with vLLM 0.36.0 (older versions can lose your prompt with this command): 
VLLM_USE_FLASHINFER_SAMPLER=0 vllm serve . --served-model-name ajax-without-adapter \
--enable-lora --max-lora-rank 32 --max-loras 1 --lora-modules Ajax=ajax-adapter \
--host 127.0.0.1 --port 8000 --dtype bfloat16 --max-model-len 262144 --gpu-memory-utilization 0.80 --max-num-seqs 8 \
--gdn-prefill-backend triton --attention-backend TRITON_ATTN \
--enable-prefix-caching --kv-cache-dtype fp8 \
--speculative-config '{"method":"mtp","num_speculative_tokens":2}' \
--enable-auto-tool-choice --tool-call-parser qwen3_coder In Odysseus , Cookbook does all of this for you, including the router. 
Credits 
Qwen 3.5 9B by the Qwen team: the base model 
Heretic , ARA version: refusal removal 
DeepSeek V4 Flash : solved the training tasks 
LLaMA-Factory and llm-compressor : training and 4-bit compression 
vLLM , llama.cpp and MLX : running the model 
Qwen 3.5 0.8B , in the version tuned by Jeff and run with his open-source code: the base for Ajax Router 

Downloads last month 54 

Safetensors 
Model size 
9B params 

Tensor type 
BF16 · 

Model tree for pewdsiepie/Ajax-9B 
Base model 

Qwen/Qwen3.5-9B-Base 

Finetuned 

Qwen/Qwen3.5-9B 

Finetuned 
( 2,067 ) 
this model 

Adapters 

1 model 

Finetunes 

1 model 

Quantizations 

18 models 

Spaces using pewdsiepie/Ajax-9B 2
