---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
published: "2026-12-28T16:49:27.000Z"
signal: likes 198
---

# Alissonerdx/MAGI-2-ComfyUI — model text-to-video đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI · 📅 2026-12-28T16:49:27.000Z

❤ 198 · 0 lượt tải · điểm trending 120 (Hugging Face) · loại: text-to-video · thẻ: safetensors, magi-2, comfyui, qtip, entropack, quantization, latentflow, audio-video

MAGI-2 for ComfyUI: model files 
Sand.ai's 482B MAGI-2 makes video with sound . These smaller versions run on a home PC with an NVIDIA card of 12 GB or more. 
1280×720 with sound, 6 steps, RTX 5090 
Download 
MAGI-2 Refiner for ComfyUI · Setup and one-step LoRA download 
1. Install the nodes 
cd ComfyUI/custom_nodes
git clone https://github.com/alisson-anjos/MAGI-2-ComfyUI.git cd MAGI-2-ComfyUI
pip install -r requirements.txt 2. Find your PC and run its command in the same folder: 

| Your PC | Version | Command |
|---|---|---|
| RTX 4090 or 5090, 64 GB of RAM or more. Also if you are not sure | QTIP 2-bit, 128 GiB | python download_models.py |
| 12 to 16 GB card, or 32 to 48 GB of RAM | QTIP-1.5-Mix, 105 GiB. A little softer | python download_models.py --quant qtip15 |
| Low-end PC or a slow SSD | Ternary, 115 GiB. The low-end PC version | python download_models.py --quant lf-ternary |
| RTX 5090 with 256 GB of RAM and a fast SSD | W4A8, 256 GiB. Closest to the original | python download_models.py --quant w4a8 | 

Other cards and 32, 64, 128 or 256 GB of RAM, with our times: Your PC . More RAM makes every version faster. Each also needs about 20 GB for the text encoder and the decoders; everything goes into the right folders. 
One single file instead of a folder with many parts? Add --format single to the command (not for Ternary). 
3. Follow the guide on GitHub to make your first video. 
In every workflow, MAGI-2 · Hardware Advisor fills in the settings for your PC, and the sampler shows a moving preview after every step. There is also a workflow that makes a video for your own voice or music . 
EntroPack Models (Optional Extra Setup) 
What is EntroPack? A smarter GPU-native compression ( E8 8-weight grid + tile-rANS ): common weights use fewer bits, rare spikes keep more bits, and everything unpacks in parallel right on your GPU — giving more quality per GB on MAGI-2's 482B MoE experts (e.g. 3.4b + LDLQ slightly beats W4A8 in 48 GB less space ). 

To use any entropack_* folder, entropack_*_unified.safetensors , or a mixed model built with MAGI-2 · EntroPack Builder , you must install the optional EntroPack runtime once (not needed for QTIP, W4A8, or Ternary): 
cd ComfyUI/custom_nodes/MAGI-2-ComfyUI
python install_entropack.py This auto-detects your PyTorch CUDA version and never modifies torch . Manual equivalent: 
CUDA 12.x ( torch+cu128 , etc.): pip install "numpy>=1.23" "dahuffman>=0.4" "cupy-cuda12x<14" then pip install --no-deps entropack 
CUDA 13.x ( torch+cu130 , etc.): pip install "numpy>=1.23" "dahuffman>=0.4" "cupy-cuda13x>=14" then pip install --no-deps entropack 
Full guide, benchmarks, and mixed-BPP builder docs: docs/ENTROPACK.md · BENCHMARKS.md . 
Verified consumer GPU highlights (latest main , 74b43f5 O_DIRECT + slab_plan.py ): 
Real 64 GB & 96 GB PCs (RTX 4090, 2b_unified , O_DIRECT zero page cache, NVMe 4.2 GB/s , 896×512 × 5s , 8 steps , Grow 3 + Spark 20% ): 64 GB PC ( ram=44G / vram=8G ): 55.2 GiB RAM, 16.72 GiB VRAM, 3.62 min /video ( 69 GB read/step) 
96 GB PC ( ram=76G / vram=8G ): 87.2 GiB RAM, 16.72 GiB VRAM, 2.96 min /video ( 37 GB read/step) 

RTX 3090 (24G, 640×352 4s , 6 st): 1.7b_unified 23.3–23.5 s/step ( 13.3 GiB VRAM, 115 GiB RAM) vs qtip_15_mix 26.9–29.1 s/step ( 8.85 GiB VRAM, 100 GiB RAM). 
RTX 4090 (24G, 2b_unified , 1280×720 5s , Spark 30% ): 53.0–53.4 s/step , 14.05–14.59 GiB peak VRAM . 
RTX 5090 (32G, 2.3b_unified ): 896×512 5s (8 st, Grow Off ) in 2.53 min ( 18.8 s/step , 16.73 GiB VRAM); 1280×720 30s ( chain3x10 , Spark 30% ) in 28.61 min ( 23.48 GiB VRAM). 
Notes: Linux uses O_DIRECT (Windows still uses buffered reads, untested on 74b43f5 ). When using Grow , keep Wan2.2_VAE.pth in models/vae/ to avoid bicubic latent ghosting. 
Faster: the 6-step LoRA 
Download the LoRA (109 MB) into ComfyUI/models/loras . It makes a video in 6 to 8 steps instead of 16. How to use it 
There is also an experimental v4 . We still have to test whether it is better. 
What is in this repository 

| File or folder | What it is |
|---|---|
| qtip_2bit_sharded/ | QTIP 2-bit, the recommended version |
| qtip_15_mix_sharded/ | QTIP-1.5-Mix |
| w4a8_sharded/ | W4A8 |
| lf_progressive/ | Ternary, and two larger versions for experiments |
| entropack_1.7b_sharded/ .. entropack_3.4b_sharded/ | EntroPack E8 + tile-rANS ( 113.9 to 213.0 GB , requires install_entropack.py ) |
| entropack_*_unified.safetensors | Single-file unified EntroPack checkpoints ( 1.7b , 2b , 2.3b , 3b , 3.4b ; 113.9 to 213.0 GB ) |
| magi2_*.safetensors | The QTIP/W4A8 versions, each in one file. You need the folder or the file, not both |
| qwen3.5_27b_w4a8_int.safetensors | Text encoder, needed by all versions |
| audio_latent_stats.safetensors | Small file for the sound, needed by all versions |
| loras/ | The fast LoRA: v3 is the recommended one, v4 is experimental | 

More 
Setup guide · Samples · Benchmarks · How the model was quantized · EntroPack guide · Nodes and workflows 
License 
Non-commercial use only, under the MAGI Model Community License: LICENSE , NOTICE . Copyright © 2026 SANDAI PTE. LIMITED. Quantized with LatentFlow . 

Downloads last month - 

Downloads are not tracked for this model. How to track 

Model tree for Alissonerdx/MAGI-2-ComfyUI 
Base model 

sand-ai/MAGI-2 

Finetuned 
( 8 ) 
this model 

Spaces using Alissonerdx/MAGI-2-ComfyUI 7
