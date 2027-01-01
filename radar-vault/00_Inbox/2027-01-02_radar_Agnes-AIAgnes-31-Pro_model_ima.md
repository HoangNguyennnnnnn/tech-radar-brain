---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
published: "2026-12-31T09:50:00.000Z"
signal: likes 226
---

# Agnes-AI/Agnes-3.1-Pro — model image-text-to-text đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro · 📅 2026-12-31T09:50:00.000Z

❤ 226 · 65 lượt tải · điểm trending 196 (Hugging Face) · loại: image-text-to-text · thẻ: transformers, safetensors, agnes_pro, text-generation, agnes-ai, conversational, reasoning, coding

English | 简体中文 
Agnes 3.1 Pro 
Agentic coding · Office and document work · Scientific reasoning · 3D generation · Visual understanding 
Benchmarks · Highlights · Model information · Quickstart · License 

Agnes 3.1 Pro (shown as Agnes 3.1 Pro in the figure below) is a multimodal mixture-of-experts model distributed with its model implementation, tokenizer, chat template, and image/video processors. The language model has ~147B parameters with ~8.3B activated per token , a 51B-parameter n-gram embedding table that lives in host memory at inference time and a 0.45B vision encoder (~198B parameters in all). It supports a 1,000,000-token context , image and video input, thinking with selectable effort, and native tool calling. This release provides BF16 weights. 
Benchmarks 

Scores are percentages; higher is better; every axis starts at zero and models without a published result do not take part in a row. Bold marks the highest reported value in each row; "Rank" is the position of Agnes 3.1 Pro among the models with a reported score. 

| Benchmark | Agnes 3.1 Pro | Kimi K3.1 Pro | MiniMax M4 | DeepSeek V4.1 Flash | GPT-6.3 Astra | Claude Opus 5.5 | Rank |
|---|---|---|---|---|---|---|---|
| DeepSWE 1.1 | 79.6 | 75.5 | — | — | — | 74.2 | 1 / 3 |
| OfficeQA Pro v2 | 64.44 | 64.4 | 50 | 48 | — | 62.2 | 1 / 5 |
| GPQA-Diamond | 94.42 | 94.2 | 91 | 92.2 | 96.6 | 94.1 | 2 / 6 |
| τ³-Banking | 54.2 | 59.8 | — | 47.1 | 52.6 | 55.0 | 3 / 5 |
| AA-Omniscience v1.1 · Non-hallucination rate | 50.4 | 58.2 | 57.4 | 37.7 | 33.3 | 48.5 | 3 / 6 |
| AA-Omniscience v1.1 · Accuracy | 52.3 | 47.3 | 41.3 | 41.7 | 66.0 | 66.3 | 3 / 6 |
| HLE-Diamond | 40.7 | 39.4 | 43.7 | 33.1 | 73.9 | 67.9 | 4 / 6 |
| Terminal-Bench 4.1 | 50.8 | 68.2 | 56.6 | 61.1 | 66.2 | 66.4 | 6 / 6 | 

Data sources. Agnes 3.1 Pro scores are our own internal evaluation; the other models' scores are taken from their official releases and public leaderboards. AA-Omniscience v1.1 is computed on the Public 300 split (non-hallucination rate = 100% − hallucination rate). 
Evaluation settings. τ³-Banking uses Mercor's official Pass@1. The 53.8% of MiniMax M4 in the original table could not be verified on that leaderboard and is not counted here. SWE-Atlas-QnA-AA uses the Max tier; Kimi, DeepSeek, GPT and Claude ran with Kimi Code CLI, DSH, Codex and Claude Code respectively. Tooling and grading settings differ between vendors, so the ranks are a score comparison only. 
"—" means no result is reported for that model. 
Download scores as JSON · Download scores as CSV 
Highlights 
Looped depth. Agnes 3.1 Pro uses a looped-depth design: a group of its middle layers is applied more than once per token with a damped residual update, which deepens the computation without adding parameters. The loop is folded into the checkpoint itself, so any runtime that loads the 56-layer model runs it unchanged and every pass keeps its own cache state. 
3D generation. After dedicated 3D training, Agnes 3.1 Pro has a stronger grasp of geometric structure, proportion and spatial layout, and builds finely modelled objects and complex three-dimensional scenes. A single natural-language description is enough to produce a 3D piece that runs in real time in the browser. To raise the completion quality of demanding modelling tasks, the training included complete task trajectories covering visual understanding, code generation, tool execution, render verification and self-correction, so the model keeps refining its 3D work from the actual rendered result. Combined with a harness, Agnes 3.1 Pro can also drive professional modelling tools, check renders against real reference photos, and adjust object structure, proportions and surface details step by step to bring a scene closer to the reference. 
Agentic work. Native tool calling, thinking with selectable effort ( xhigh , medium , low ), a 1M-token context and image/video input in one model. 
Model Information 
This package registers 56 text decoder layers . 

| Property | Value |
|---|---|
| Publisher | Agnes AI |
| Model name | Agnes 3.1 Pro |
| Model class | Multimodal mixture-of-experts model with hybrid linear / sparse attention |
| Language model | ~147B parameters, ~8.3B activated per token |
| Text decoder layers | 56 (looped-depth design, see Highlights) |
| Experts | 512 routed experts per MoE block; top-10 routing; one shared expert |
| Attention | Groups of four layers: three linear-attention layers with a constant-size recurrent state, one sparse-attention layer with an indexer that selects a 2,048-token budget per query |
| Residual stream | 4-stream hyper-connections with learned mixing |
| n-gram embeddings | 20,000,000-entry bigram/trigram table (51B parameters) feeding an early layer; kept in host memory by the serving stack |
| Vision encoder | 27 layers, hidden 1152, patch 16, spatial merge 2 (0.45B parameters) |
| Configured context limit | 1,000,000 tokens (YaRN, factor 4 over a 262,144 base window) |
| Vocabulary | 248,320 (248,044 BPE + special tokens) |
| Input pathways | Text, images, and video frames via the supplied processors |
| Output | Text |
| Languages highlighted | English, Chinese |
| Weight precision | BF16 |
| Weight packaging | 139 Safetensors shards with an index |
| Weight tensor payload | 396 GB |
| Implementation | Custom Transformers code ( trust_remote_code=True ) plus a vLLM general plugin |
| License | See LICENSE | 

The context value is a configuration limit, not a claim that every context length or modality combination has been benchmarked. Available sequence length also depends on runtime memory and workload. The configuration declares one multi-token-prediction layer, but this checkpoint ships no MTP weights; vLLM serves it without speculative decoding. 
Hardware Requirements 
GPU memory: the BF16 weights need about 345 GB of GPU memory before the KV cache. Eight 80 GB+ cards (TP8) is the reference layout; four 180 GB cards (TP4) also work. 
Host memory: the n-gram table (~100 GB in BF16) is held in host memory by vLLM; plan RAM accordingly. 
Storage: allow at least 400 GB for a local copy. 
Quickstart 
Serving with vLLM 
Use vLLM 0.32 or later with built-in support for this architecture. The bundled plugin registers the agnes_pro model type. Adding the plugin directory to PYTHONPATH for this command makes it available without installing the plugin or changing the model files. 
Download the full repository and open a terminal in the directory containing config.json and vllm_plugin/ . Review the custom code before enabling --trust-remote-code . 
Start a local server on eight GPUs. This example keeps the n-gram table in host memory and uses an 8,192-token context for the first test. Adjust --max-model-len to fit your workload and available GPU memory. 
PYTHONPATH="$PWD/vllm_plugin${PYTHONPATH:+:$PYTHONPATH}" CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 \
vllm serve "$PWD" \
--served-model-name agnes-3.1-pro \
--tensor-parallel-size 8 \
--engram-config '{"cpu_offload":true}' \
--max-model-len 8192 \
--trust-remote-code \
--host 127.0.0.1 --port 8000 For four 180 GB GPUs, change the device list to CUDA_VISIBLE_DEVICES=0,1,2,3 and set --tensor-parallel-size 4 . 
Loading the model takes about 10–15 minutes on eight GPUs. Keep the server running and run the following check in a second terminal on the same machine. The server is ready when the response lists agnes-3.1-pro . 
curl http://localhost:8000/v1/models from openai import OpenAI

client = OpenAI(base_url= "http://localhost:8000/v1" , api_key= "EMPTY" )
resp = client.chat.completions.create(
model= "agnes-3.1-pro" ,
messages=[{ "role" : "user" , "content" : "用三句话解释什么是人工智能，并举一个日常生活中的例子。" }],
max_tokens= 1024 ,
extra_body={ "chat_template_kwargs" : { "enable_thinking" : True , "reasoning_effort" : "xhigh" }},
) print (resp.choices[ 0 ].message.reasoning_content) print (resp.choices[ 0 ].message.content) Thinking is on by default; pass enable_thinking: false in chat_template_kwargs to turn it off. reasoning_effort accepts xhigh (default), medium and low . Images and videos go in the usual OpenAI image_url / video_url content parts. 
Loading with Transformers 
The repository ships configuration_agnes_pro.py , modeling_agnes_pro.py and the processor files, so the model loads directly with 🤗 Transformers (≥ 5.19) using trust_remote_code=True . The reference PyTorch implementation is intended for inspection, fine-tuning and research rather than high-throughput serving. Inspect the custom Python files before enabling trust_remote_code=True . 
import torch from transformers import AutoModelForCausalLM, AutoProcessor

model_id = "Agnes-AI/Agnes-3.1-Pro" processor = AutoProcessor.from_pretrained(model_id, trust_remote_code= True )
model = AutoModelForCausalLM.from_pretrained(
model_id, trust_remote_code= True , dtype=torch.bfloat16, device_map= "auto" ,
)

messages = [{ "role" : "user" , "content" : [{ "type" : "text" , "text" : "What is the capital of France?" }]}]
inputs = processor.apply_chat_template(messages, add_generation_prompt= True , tokenize= True ,
return_dict= True , return_tensors= "pt" ).to(model.device)
out = model.generate(**inputs, max_new_tokens= 256 ) print (processor.decode(out[ 0 ][inputs[ "input_ids" ].shape[ 1 ]:], skip_special_tokens= True )) The tokenizer is a standard tokenizers -format BPE ( tokenizer.json , loaded as PreTrainedTokenizerFast ); the chat template is chat_template.jinja . 
Generation Settings 
Defaults shipped in generation_config.json : 

| Setting | Value |
|---|---|
| do_sample | true |
| temperature | 1.0 |
| top_p | 0.95 |
| top_k | 20 | 

Set max_new_tokens explicitly for the application. The chat template supports reasoning_effort and enable_thinking . 
Identity 
Every conversation opens with a system turn the chat template adds by itself: a fixed Agnes identity block ( You are Agnes 3.1 Pro, a language model developed by Sapiens AI. ... , the forced_system variable at the top of chat_template.jinja ), followed by the reasoning-effort instruction and the caller's own system message in the same turn; with tools, the block follows the tool definitions. Asked who it is, the model answers briefly with its name and developer. 
Special tokens 
Ids 248,044 and above are special tokens. Besides the protocol tokens ( <|im_start|> , <|im_end|> , <think> , </think> , <tool_call> , <tool_response> , vision / audio markers), the following are reserved for Agnes: 

| Token | Id |
|---|---|
| ` < | agnes_bos |
| ` < | agnes_assistant |
| ` < | agnes_reserved_0 | 

Repository Layout 
Agnes-3.1-Pro/
├── README.md, README_zh.md
├── config.json # architecture (model_type agnes_pro) + auto_map
├── generation_config.json
├── configuration_agnes_pro.py # Transformers remote code
├── modeling_agnes_pro.py
├── processing_agnes_pro.py # multimodal processor
├── image_processing_agnes_pro.py
├── video_processing_agnes_pro.py
├── tokenizer.json, tokenizer_config.json, chat_template.jinja
├── preprocessor_config.json, processor_config.json
├── model-00001-of-00139.safetensors … model-00139-of-00139.safetensors
├── model.safetensors.index.json
├── assets/ # logo, benchmark figure, scores (json, csv)
├── vllm_plugin/ # agnes_pro support for vLLM (general plugin)
└── LICENSE Limitations 
The benchmark figure summarises an internal evaluation snapshot against published third-party numbers; prompts, token budgets, agent scaffolds and judges differ between sources. Visual and video processing pathways are present, but the listed scores do not establish comprehensive image/video performance or long-context reliability. Generated answers and code can contain errors; validate outputs before consequential use. The vLLM plugin targets vLLM 0.32 and later releases that contain the built-in implementation of this architecture family. 
License 
The model weights and the code in this repository are released under the terms in LICENSE ; the bundled source files retain their original copyright headers. 
Citation 
@misc{agnespro31,
title = {Agnes 3.1 Pro},
author = {{Agnes AI}},
year = {2026},
note = {BF16 model checkpoint and internal evaluation snapshot}
} 

Downloads last month 65 

Safetensors 
Model size 
198B params 

Tensor type 
BF16 · 
I64 · 

Model tree for Agnes-AI/Agnes-3.1-Pro 

Finetunes 

3 models 

Quantizations 

24 models 

Spaces using Agnes-AI/Agnes-3.1-Pro 2
