---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
published: "2026-12-31T09:49:16.000Z"
signal: likes 174
---

# Agnes-AI/Agnes-3.1-Flash — model image-text-to-text đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash · 📅 2026-12-31T09:49:16.000Z

❤ 174 · 0 lượt tải · điểm trending 167 (Hugging Face) · loại: image-text-to-text · thẻ: transformers, safetensors, agnes_moe, text-generation, agnes-ai, conversational, reasoning, coding

English | 简体中文 
Agnes 3.1 Flash 
Agentic coding · Frontier reasoning · Visual understanding · 1M-token context 
Benchmarks · Model information · Quickstart · License 

Agnes 3.1 Flash is a fast sparse mixture-of-experts vision-language model distributed with its model implementation, tokenizer, chat encoder, and image/video processors. The language model has ~42B parameters with ~4.4B activated per token ; the package adds a 20B n-gram embedding table that lives in host memory at inference time, a 0.9B multi-token-prediction (MTP) module and a 0.45B vision encoder. It supports a 1,048,576-token context , image and video input, thinking with selectable reasoning effort, and native tool calling. 
The supplied evaluation snapshot covers eleven benchmarks, with 73.5 on DeepSWE 1.1 , 23.8 on HLE-Diamond and 85.9 on GPQA-Diamond . 

Benchmarks 

Scores are percentages, except the AA-Omniscience net score, which is a signed score (accuracy − hallucination rate); higher is better. The figure shows one decimal place, the table keeps the precision of each source. Bold marks the highest reported value in each row; "Rank" is the position of Agnes 3.1 Flash among the models with a reported score. 

| Benchmark | Agnes 3.1 Flash | GPT-6 Luna | Claude Opus 4.8 | Qwen4-35B-A3B | GLM-5.3 Flash | Rank |
|---|---|---|---|---|---|---|
| DeepSWE 1.1 | 73.45 | 66.6 | 59.0 | 61.8 | 63.4 | 1 / 5 |
| AA-Omniscience v1.1 (Public 300) · Non-hallucination rate | 28.02 | 19.02 | — | 80.00 | 61.79 | 3 / 4 |
| AA-Omniscience v1.1 (Public 300) · Accuracy | 39.33 | 38.67 | — | 18.33 | 29.33 | 1 / 4 |
| AA-Omniscience v1.1 (Public 300) · Net score | −4.33 | −11.00 | — | 2.00 | 2.33 | 3 / 4 |
| Terminal-Bench 4.1 | 27.87 | 12.6 | 21.7 | 21.7 | 32.8 | 2 / 5 |
| τ³-Banking | 28.90 | 40.2 | 34.2 | — | 47.2 | 4 / 4 |
| HLE-Diamond | 23.80 | 22.2 | — | 11.1 | 18.2 | 1 / 4 |
| GPQA-Diamond | 85.86 | — | 92.0 | 86.9 | 91.2 | 4 / 4 |
| OfficeQA Pro v2 | 34.40 | — | 32.2 (Claude Code) / 34.4 (Genie) | — | — | 1 / 2 |
| MMMU-Pro (Standard) | 74.05 | 80 | 78.9 | 76 | — | 4 / 4 |
| Terminal-Bench-Science v0.1.0 | 14.90 | 8.6 | — | 5.2 | 4.8 | 1 / 4 | 

Evaluation settings. Comparator scores for GPT-6 Luna, Claude Opus 4.8 and GLM-5.3 Flash are the Artificial Analysis measurements at the Max reasoning tier; Qwen4-35B-A3B is at Xhigh . The τ³-Banking score of GPT-6 Luna comes from Mercor; every other comparator score comes from Artificial Analysis. Tooling and evaluation environments differ between vendors, so cross-model comparisons are indicative. 
AA-Omniscience v1.1: the public 300-question split; non-hallucination rate is 1 − hallucination rate , net score is accuracy − hallucination rate . 
OfficeQA Pro v2: two public Claude Opus 4.8 results exist (Claude Code harness 32.2, Genie harness 34.4); the figure plots the Genie result. 
"—" means no result is reported for that model. 
Agnes 3.1 Flash was run with our own harness (temperature 1.0, top_p 0.95, top_k 20, reasoning effort xhigh, thinking on). Comparator scores are public leaderboard and model-card figures and may use different prompts, budgets or agent scaffolds. Snapshot 2026-12-31. 
Download scores as JSON · Download scores as CSV 

Model Information 

| Property | Value |
|---|---|
| Publisher | Agnes AI |
| Model name | Agnes 3.1 Flash |
| Model class | Multimodal sparse mixture-of-experts model |
| Parameters | Language model ~42B total, ~4.4B activated per token; plus a 20B n-gram embedding table (host memory), a 0.9B MTP module and a 0.45B vision encoder |
| Text decoder layers | 48 |
| Experts | 256 routed experts per MoE block; top-8 routing; one always-on shared expert |
| Configured context limit | 1,048,576 tokens |
| Input pathways | Text, images and video frames via the supplied processors |
| Output | Text (thinking with selectable effort, native tool calls) |
| Languages highlighted | English, Chinese |
| Weight precision | BF16 |
| Weight packaging | 37 Safetensors shards with an index |
| Weight tensor payload | 127.2 GB (~118.5 GiB), excluding file headers |
| Implementation | Custom Transformers code ( trust_remote_code=True ) and a vLLM general plugin shipped in vllm_plugin/ |
| License | Apache License 2.0 | 

The context value is a configuration limit, not a claim that every context length or modality combination has been benchmarked. Available sequence length also depends on runtime memory and workload. 
Architecture 
Agnes 3.1 Flash is a decoder-only transformer with the following components: 
Hybrid attention. Every group of four layers is 3 × (Gated DeltaNet → MoE) → 1 × (Sparse Attention → MoE) . The linear-attention layers keep a constant-size recurrent state; the sparse-attention layers use an indexer (MQA, 4 query heads, 1 shared key head) that selects a 2,048-token budget per query, so the KV cache and the attention cost stay small at very long context. 
Sparse MoE feed-forward. Each layer routes every token to 8 of 256 experts plus one always-on shared expert (expert intermediate size 512). 
Per-layer n-gram embeddings. A 10,000,000-entry bigram/trigram table ( split_ngram_parts = 128 shards in the checkpoint) feeds layer 2 through a small convolutional branch; it improves quality at no extra compute and is kept in CPU memory by the serving stack. 
Hyper-connections. The residual stream is 4 streams wide ( hc_count = 4 ) with learned input mixing and block injection weights in place of a single residual path. 
Weight-shared recurrent block. Layers 16–27 share one set of weights: a 4-layer block is applied three times in a row (layers 16–19, 20–23 and 24–27), and the block output of each pass is scaled by 1/3, i.e. the damped recurrence h ← h + (1/3)·(F(h) − h). The recurrence is a plain checkpoint-level construction, so any runtime that loads the 48-layer model runs it unchanged; each pass keeps its own KV cache and recurrent state. 
Multi-token prediction. One MTP layer ( mtp_num_hidden_layers = 1 ) for speculative decoding. 
Vision encoder. A 27-layer ViT (patch 16, spatial merge 2) whose features are merged into the language model's hidden size. 

| Hyper-parameter | Value |
|---|---|
| hidden_size | 2048 |
| num_hidden_layers | 48 = 12 × [3 × agnes_delta_attention , 1 × agnes_global_attention ] |
| Gated DeltaNet | 32 value heads, 16 key heads, head dim 128, conv kernel 4 |
| Sparse attention | 16 query heads, 2 KV heads, head dim 256, rotary dim 64 ( partial_rotary_factor 0.25) |
| Indexer | 4 heads × dim 128, 1 shared key head, budget 2048 tokens, compress ratio 4 |
| Experts | 256 routed, top-8, + 1 shared; moe_intermediate_size 512 |
| Hyper-connections | hc_count 4, low-rank 256 |
| n-gram embedding | 10,000,000 entries, 8 heads, at layer 2 |
| MTP | 1 layer |
| vocab_size | 248,320 (248,044 BPE + 276 special slots) |
| max_position_embeddings | 1,048,576 |
| Vision encoder | 27 layers, hidden 1152, patch 16, merge 2 | 

Hardware Requirements 
GPU memory: the BF16 weights need ~84 GB of GPU memory before the KV cache (the n-gram table stays in host memory). One 180 GB card or two 80 GB cards (tensor parallel 2) is a comfortable fit; plan additional memory for the KV cache, activations and visual inputs. 
Host memory: the n-gram table (20B parameters, ~41 GB in BF16) is held in host memory by vLLM; make sure the serving node has it. 
Storage: allow at least 130 GB for a single local copy. 
Context and images: begin with short inputs and modest generation lengths, then increase within the available memory budget. 

Quickstart 
Serving with vLLM 
Use a vLLM build with native support for this architecture (vLLM ≥ 0.36 nightly). The bundled plugin registers the agnes_moe model type. Adding it to PYTHONPATH for this command makes it available without installing the plugin or changing the model files. 
Download the full repository and open a terminal in the directory containing config.json and vllm_plugin/ . Review the custom tokenizer, chat encoder, and processor code before enabling --trust-remote-code . 
Start a local server on GPUs 0 and 1. This example uses an 8,192-token context for a first test. Adjust --max-model-len to fit your workload and available GPU memory. 
PYTHONPATH="$PWD/vllm_plugin${PYTHONPATH:+:$PYTHONPATH}" CUDA_VISIBLE_DEVICES=0,1 \
vllm serve "$PWD" \
--served-model-name agnes-3.1-flash \
--tensor-parallel-size 2 \
--max-model-len 8192 \
--trust-remote-code \
--host 127.0.0.1 --port 8000 Keep the server running. In a second terminal on the same machine, run the following check. The server is ready when the response lists agnes-3.1-flash . 
curl http://localhost:8000/v1/models Query it with any OpenAI-compatible client: 
from openai import OpenAI

client = OpenAI(base_url= "http://localhost:8000/v1" , api_key= "EMPTY" )
resp = client.chat.completions.create(
model= "agnes-3.1-flash" ,
messages=[{ "role" : "user" , "content" : "用三句话解释什么是人工智能，并举一个日常生活中的例子。" }],
max_tokens= 1024 ,
extra_body={ "chat_template_kwargs" : { "enable_thinking" : True , "reasoning_effort" : "xhigh" }},
) print (resp.choices[ 0 ].message.reasoning_content) print (resp.choices[ 0 ].message.content) Thinking is on by default; pass enable_thinking: false in chat_template_kwargs to turn it off. reasoning_effort accepts xhigh (default), medium and low . Images and videos go in the usual OpenAI image_url / video_url content parts. 
The plugin registers an agnes_moe config class and the AgnesMoeForConditionalGeneration architecture through vLLM's vllm.general_plugins entry point ( vllm_plugin/agnes_moe_vllm_plugin/__init__.py , ~100 lines, pure Python). 
Loading with Transformers 
The repository ships configuration_agnes_moe.py , modeling_agnes_moe.py , the tokenizer ( tokenization_agnes_moe.py , encoding_agnes_moe.py ) and the processor ( processing_agnes_moe.py , image_processing_agnes_moe.py , video_processing_agnes_moe.py ), so the model loads directly with 🤗 Transformers (≥ 5.27) using trust_remote_code=True . The reference PyTorch implementation is intended for inspection, fine-tuning and research rather than high-throughput serving. Inspect the custom Python files before enabling trust_remote_code=True . 
import torch from transformers import AutoModelForCausalLM, AutoProcessor

model_path = "/path/to/Agnes-3.1-Flash" processor = AutoProcessor.from_pretrained(model_path, trust_remote_code= True )
model = AutoModelForCausalLM.from_pretrained(
model_path, trust_remote_code= True , dtype=torch.bfloat16, device_map= "auto" ,
)

messages = [{ "role" : "user" , "content" : [{ "type" : "text" , "text" : "What is the capital of France?" }]}]
inputs = processor.apply_chat_template(messages, add_generation_prompt= True , tokenize= True ,
return_dict= True , return_tensors= "pt" ).to(model.device)
out = model.generate(**inputs, max_new_tokens= 256 ) print (processor.decode(out[ 0 ][inputs[ "input_ids" ].shape[ 1 ]:], skip_special_tokens= True )) Image understanding uses the same processor with {"type": "image", "image": <PIL image or path>} content parts. 
Tokenizer and chat encoding 
The chat encoding is rendered in Python (not Jinja) so that special-token strings inside user or tool content can never be promoted to control tokens; always pass messages through apply_chat_template(..., tokenize=True) . See README-tokenizer.md . A Jinja template and a tokenizers -format vocabulary are provided under tokenizer-compat/ for tools that need them. 
Identity 
Every conversation starts with two system turns the encoder adds by itself: the reasoning-effort instruction ( Reasoning effort is set to xhigh. ) and a fixed Agnes identity block ( You are Agnes 3.1 Flash, a language model developed by Sapiens AI. ... , AgnesMoeChatEncoder.IDENTITY_SYSTEM ). A caller-supplied system message follows them. The Jinja template under tokenizer-compat/ renders the same turns. Call encode(..., add_identity=False) on the encoder to leave the identity turn out. 
Special tokens 
Ids 248,044–248,319 are special-token slots. Besides the protocol tokens ( <|im_start|> , <|im_end|> , <think> , </think> , <tool_call> , <tool_response> , vision / audio markers), the following are reserved for Agnes: 

| Token | Id |
|---|---|
| ` < | agnes_bos |
| ` < | agnes_assistant |
| ` < | agnes_reserved_0 | 

Generation Settings 
Defaults shipped in generation_config.json : 

| Setting | Value |
|---|---|
| do_sample | true |
| temperature | 1.0 |
| top_p | 0.95 |
| top_k | 20 | 

These are the recommended sampling settings for thinking mode. Set max_new_tokens explicitly for the application; it is a generation budget and must fit within the total context and memory limits. The chat encoder supports reasoning_effort ( xhigh by default, medium , low ) and enable_thinking ( false turns thinking off); pass them as chat_template_kwargs . 
Repository Layout 
Agnes-3.1-Flash/
├── config.json # architecture (model_type agnes_moe) + auto_map
├── generation_config.json
├── configuration_agnes_moe.py # Transformers remote code
├── modeling_agnes_moe.py
├── tokenization_agnes_moe.py # tiktoken-based tokenizer + Python chat encoder
├── encoding_agnes_moe.py
├── processing_agnes_moe.py # multimodal processor
├── image_processing_agnes_moe.py
├── video_processing_agnes_moe.py
├── agnes_moe_detector.py # tool-call parser for SGLang
├── tiktoken.model, tokenizer_config.json, preprocessor_config.json, ...
├── tokenizer-compat/ # tokenizers-format vocabulary + Jinja template
├── model-00001-of-00037.safetensors … model-00037-of-00037.safetensors
├── model.safetensors.index.json
├── assets/ # benchmark figure (svg + png), scores (json, csv), logo, third-party notices
└── vllm_plugin/ # agnes_moe support for vLLM (general plugin) Limitations 
The scores above summarize a single evaluation snapshot; exact prompts, agent scaffolds and raw run logs are not included, and comparator figures come from public sources with their own settings. 
Visual and video processing pathways are present, but the listed scores do not establish comprehensive image/video performance or long-context reliability. 
The vLLM plugin targets the vLLM 0.36 nightly line that contains the built-in implementation of this architecture. 
Generated answers and code can contain errors; validate outputs before consequential use. 

License 
The model weights and the code in this repository are released under the Apache License 2.0 . Brand icons used in the benchmark figure are credited in assets/THIRD_PARTY_NOTICES.txt . 
Citation 
@misc{agnesflash31,
title = {Agnes 3.1 Flash},
author = {{Agnes AI}},
year = {2026},
note = {BF16 model checkpoint with evaluation snapshot}
} 

Downloads last month - 

Safetensors 
Model size 
64B params 

Tensor type 
BF16 · 
I64 · 

Model tree for Agnes-AI/Agnes-3.1-Flash 

Finetunes 

2 models 

Quantizations 

19 models
