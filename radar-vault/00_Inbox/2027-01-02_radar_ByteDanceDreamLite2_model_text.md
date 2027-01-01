---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/ByteDance/DreamLite2
published: "2026-12-30T12:01:33.000Z"
signal: likes 187
---

# ByteDance/DreamLite2 — model text-to-image đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/ByteDance/DreamLite2 · 📅 2026-12-30T12:01:33.000Z

❤ 187 · 0 lượt tải · điểm trending 156 (Hugging Face) · loại: text-to-image · thẻ: diffusers, safetensors, Text-to-Image, Diffusers, Safetensors, DreamLite2Pipeline, text-to-image

DreamLite2 
Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer 

DreamLite2 is a compact Diffusion Transformer ( 0.39B ) that unifies text-to-image generation with instruction-guided single- and multi-image editing on mobile devices. 
This repository provides two variants: DreamLite2 Base and DreamLite2 Mobile . 
Requirements 
This pipeline relies on Qwen3_5ForConditionalGeneration. Due to upstream changes in transformers >= 5.16.1, 
python -m pip install "transformers>=5.16.1" DreamLite2 Base 
Inference 
DreamLite2 Base uses standard classifier-free guidance (CFG) for text-to-image generation and three-branch CFG for image editing. 
import torch from diffusers import DreamLite2Pipeline

pipe = DreamLite2Pipeline.from_pretrained( "ByteDance/DreamLite2/DreamLite2-base" , torch_dtype=torch.bfloat16
).to( "cuda" )
image = pipe( "a corgi astronaut" , num_inference_steps= 20 ).images[ 0 ] DreamLite2 Mobile 
DreamLite2 Mobile is the distilled four-step model for text-to-image generation, single-image editing, and ordered multi-reference composition. It uses a single conditional branch and does not use classifier-free guidance. 
Inference 
For both image generation and editing, DreamLite2 Mobile performs inference in 4 denoising steps without classifier-free guidance (CFG). 
import torch from diffusers import DreamLite2MobilePipeline

pipe = DreamLite2MobilePipeline.from_pretrained( "ByteDance/DreamLite2/DreamLite2-mobile" , torch_dtype=torch.bfloat16
).to( "cuda" )
image = pipe( "a corgi astronaut" , num_inference_steps= 4 ).images[ 0 ] License 
The model weights are released under CC BY-NC 4.0. Commercial use is not permitted by this license. 
Citation 
@misc{rao2026dreamlite2efficientondeviceimage,
title={DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer},
author={Haoxiang Rao and Kailai Feng and Yuxiang Wei and Bo Chen and Yang Pan and Wei Zhou and Chun Liu and Xiaoming Li and Fang Zhao and Caifeng Shan and Jagmohan Chauhan and Yuan Gao and Daniel K. Du},
year={2026},
eprint={2612.12225},
archivePrefix={arXiv},
primaryClass={cs.CV},
url={https://arxiv.org/abs/2612.12225},
} 

Downloads last month - 

Model tree for ByteDance/DreamLite2 

Adapters 

2 models 

Finetunes 

10 models 

Quantizations 

4 models 

Spaces using ByteDance/DreamLite2 4 

Paper for ByteDance/DreamLite2 

Paper • 2612.12225 • Published 25 days ago • 31
