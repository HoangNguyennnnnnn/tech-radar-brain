---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/OpenBMB/MiniCPM-o
---

# OpenBMB/MiniCPM-o

> Nguồn: https://github.com/OpenBMB/MiniCPM-o

See, listen, and speak while thinking and acting. 

MiniCPM-o 5.5 MiniCPM-V 4.7 
Blog · Try It Live · API · SKILL · Desktop APP | 中文 

News 
2026-12-29 🔥🔥🔥 We open source MiniCPM-o 5.5 . The blog, model weights, and deployment guides are now available! See released resources . 
2026-12-23 📢📢📢 We release MiniCPM-o 5.5 API , the world's first native full-duplex omni-modal agent model that can listen, watch and speak while thinking and acting. Try MiniCPM-o 5.5 on the Official Platform or follow the API Guide to integrate it into your application. 
MiniCPM-o 5.5 
MiniCPM-o 5.5 is the world's first native full-duplex omni-modal agent model . Built on a 35B-A3B MoE architecture, it extends full-duplex interaction from conversation to autonomous action. It continuously processes live video and audio while speaking, reasoning, and calling tools. 
Highlights 
🛠️ Native full-duplex omni-modal tool calling: With OmniAgent-Flow , MiniCPM-o 5.5 uses time-division multiplexing (TDM) to interleave live video, audio, speech, reasoning, and tool calls on one timeline. It keeps watching and conversing while tools run , adapting immediately to user barge-in or intent changes. 

🏆 Open-source full-duplex omni-modal SOTA: MiniCPM-o 5.5 achieves SOTA among sub-100B omni-modal models . It scores 76.6 on Omni-StreamingEval , 86.4 on FDB v1.5 , and 60.0 on FDB v3 , surpassing Doubao-Seed-Realtime-1.0 (61.5), GPT-Live-1 (80.1), and Gemini 4 Live (59.0). It also delivers the strongest sub-100B audio and omni-modal understanding while keeping general vision-language and reasoning capabilities intact. 

🧩 Customizable full-duplex interaction: MiniCPM-o 5.5 natively supports DuFlex , enabling flexible customization of full-duplex interactions through lightweight harness adjustments . With simple configurations to multimodal context, prompts, and tools, the model adapts what it monitors, when it speaks or acts silently, and whether it outputs speech or structured UI . 

🖥️ Parallel foreground and background execution: MiniCPM-o 5.5 acts as a real-time full-duplex front-end while delegating computer use (CUA) and long-horizon tasks to background models and agents . Through CPM-o Desktop and AgentBus , it coordinates background models and external agents (e.g., Codex, Claude Code) over shared memory to dispatch, update, or cancel tasks during live conversation. 

⚡ Low-latency on-device inference: MiniCPM-o 5.5 runs in real time locally on M4 iPad , accelerated by Lookahead Expert Scheduling 2.0 (LES 2.0) across both prefill and decoding. Combined with on-device memory and quantization optimizations, it cuts memory use by 82% (42.4 → 7.58 GiB) and P95 decision latency from 2.28 s to 0.88 s . 

🔌 Broad hardware and serving ecosystem: MiniCPM-o 5.5 supports Huawei Ascend, Intel, AMD, MetaX, Houmo AI, and Calculet on Day 0, with wider chip coverage via FlagOS (FlagRelease). It runs out of the box on vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, and llama.cpp-omni . 

Quick start 

| Section | Resources |
|---|---|
| Platform and API | Official Platform ( Global / CN ) |
| Platform and API | API Guide ( Global / CN ) |
| Model Weights | BF16 Hugging Face · ModelScope |
| Model Weights | Quantized GGUF · AWQ · GPTQ |
| Inference | Transformers |
| Inference | llama.cpp-omni · SGLang-Omni · vLLM / vLLM-Omni |
| On-device Deployment | Local demo SKILL |
| Desktop and Computer Use | CPM-o Desktop · Desktop App | 
Note on Computer Use (CUA): MiniCPM-o 5.5 does not yet support end-to-end CUA on its own. For a smooth CUA experience, pair it with a background model or agent in CPM-o Desktop . 
Examples 

Evaluation 
We evaluate MiniCPM-o 5.5 along two dimensions: full-duplex interaction and foundational capabilities across modalities. 
Full-duplex omni-modal interaction and agent capabilities 

Full-duplex audiovisual, speech, and agent benchmarks 
Foundational capabilities across different modalities 

Vision-language understanding 
Language capabilities 
Omni-modal understanding 
Audio understanding and speech generation 
MiniCPM-V 4.7 
MiniCPM-V 4.7 is the latest model in the MiniCPM-V series, available in 35B-A3B and 1B variants . The 35B-A3B variant is the series' first MoE model. Its main features include: 
🚀 A new performance–efficiency Pareto frontier. The 35B-A3B and 1B variants each advance the performance–efficiency Pareto frontier for multimodal large language models. In Instruct mode, 35B-A3B achieves a higher overall score in less inference time than Qwen3.6 35B-A3B ; the 1B variant further improves on MiniCPM-V 4.6's core capabilities and substantially outperforms Qwen3.5 0.8B in both overall score and inference efficiency . 
📱 The first open-source MoE to run smoothly on-device without compromising performance. Powered by the latest Lookahead Expert Scheduling (LES) inference acceleration technique, MiniCPM-V 4.7 35B-A3B becomes the first open-source MoE model to run smoothly on-device without compromising performance, achieving a decoding speed of 13+ tokens/s with just 3 GB of memory on iPhone 17 Pro Max. We also support DSpark speculative decoding , with dedicated heads available for 1B ( DSpark-BF16 , DSpark-GGUF ) and 35B-A3B ( DSpark-BF16 , DSpark-GGUF ). 
🛠️ Broad platform support and easy customization. MiniCPM-V 4.7 supports iOS, Android, and HarmonyOS , and supports chip platforms from Intel, AMD, Arm, Rockchip, and Houmo , covering a diverse range of mobile devices and local computing scenarios. We also open-source Self-Replay Fine-Tuning (SRFT) , helping developers extend model capabilities at low cost while reducing forgetting of existing capabilities . 

Significantly Advancing the Performance–Efficiency Pareto Frontier 

Model guide · Weights & DSpark heads · Evaluation · On-device inference · Examples · Usage 

Model overview 

| | MiniCPM-o 5.5 | MiniCPM-V 4.7 |
|---|---|---|
| Models | 35B-A3B MoE | 35B-A3B MoE · 1B |
| Core capabilities | Real-time, full-duplex voice and video conversations with native tool calling | Image, multi-image, document and video understanding |
| Technical features | OmniAgent-Flow TDM full-duplex tool calling · DuFlex customizable duplex interaction · LES 2.0 on-device acceleration | Mixed 4×/16× visual token compression; smooth on-device inference without compromising performance |
| Model guides | MiniCPM-o 5.5 model guide | MiniCPM-V 4.7 model guide |
| Examples | Examples | Examples |
| Evaluation | Evaluation | Evaluation | 
Earlier updates 
2026-10-28 · We open-source the MiniCPM-OCR suite , pairing two models for fast, accurate parsing and result verification: MiniCPM-OCR 1.0 (based on MiniCPM-V 4.6, SOTA on Real5-OmniDocBench and OCRBench v2) and MiniCPM-OCR Jev for result correctness checks. 
2026-10-15 · We release DSpark speculative decoding heads in BF16 and GGUF for both MiniCPM-V 4.7 variants: 1B ( DSpark-BF16 , DSpark-GGUF ) and 35B-A3B ( DSpark-BF16 , DSpark-GGUF ). 
2026-10-12 · MiniCPM-V 4.7 released — the first open-source MoE model to run smoothly on-device without compromising performance, setting a new multimodal performance–efficiency Pareto frontier. See what's new . 
2026-06-25 · MiniCPM-V 4.6 joined the official Ollama model library . 
2026-05-17 · Released API access for MiniCPM-V 4.6. 
2026-05-11 · Released MiniCPM-V 4.6 , with mixed 4×/16× visual token compression and mobile deployment support. 
Community milestones 
2025-01-19 · MiniCPM-o reached No. 1 on GitHub Trending and No. 2 on Hugging Face Trending. 
2024-05-23 · MiniCPM-V reached No. 1 on both GitHub Trending and Hugging Face Trending. 
Built with MiniCPM 

| Project | What you can explore |
|---|---|
| OpenAvatarChat | Interactive digital-human conversations on a single PC |
| Ollama-OCR | Extract text from images and PDFs with local vision-language models |
| comfyui_LLM_party | Connect language and vision models to ComfyUI workflows | 
Community projects may support different model generations. Check each project's model list. More community projects 

Project resources 

| Category | Links |
|---|---|
| Model documentation | MiniCPM-o 5.5 · MiniCPM-V 4.7 |
| Deployment & development | Deployment & training · Cookbook · Documentation site |
| Papers | Technical reports & related papers |
| Versions & updates | Earlier models · Full release history |
| Community | Discord · WeChat · Feishu / Lark · MiniCPM Wiki |
| License & usage | Apache-2.0 · Model license · Usage statement | 
Developed by THUNLP and ModelBest . Code and model weights are released under Apache-2.0. 
Citation 
If you find our model/code/paper helpful, please consider citing our papers 📝 and staring us ⭐️！ 
@misc{cui2026minicpmo45realtimefullduplex,
title={MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction},
author={Junbo Cui and Bokai Xu and Chongyi Wang and Tianyu Yu and Weiyue Sun and Yingjing Xu and Tianran Wang and Zhihui He and Wenshuo Ma and Tianchi Cai and others},
year={2026},
url={https://arxiv.org/abs/2604.27393},
}

@proceedings{yu2025minicpmv45cookingefficient,
title={MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and Training Recipe},
author={Tianyu Yu and Zefan Wang and Chongyi Wang and Fuwei Huang and Wenshuo Ma and Zhihui He and Tianchi Cai and Weize Chen and Yuxiang Huang and Yuanqian Zhao and others},
year={2025},
url={https://arxiv.org/abs/2509.18154},
}

@article{yao2024minicpm,
title={MiniCPM-V: A GPT-4V Level MLLM on Your Phone},
author={Yao, Yuan and Yu, Tianyu and Zhang, Ao and Wang, Chongyi and Cui, Junbo and Zhu, Hongji and Cai, Tianchi and Li, Haoyu and Zhao, Weilin and He, Zhihui and others},
journal={arXiv preprint arXiv:2408.01800},
year={2024}
}
