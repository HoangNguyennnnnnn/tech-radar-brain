---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/facebook/stem-fission
published: "2026-12-24T07:45:33.000Z"
signal: likes 268
---

# facebook/stem-fission — model audio-to-audio đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/facebook/stem-fission · 📅 2026-12-24T07:45:33.000Z

❤ 268 · 0 lượt tải · điểm trending 186 (Hugging Face) · loại: audio-to-audio · thẻ: stem-fission, music, source-separation, audio-to-audio

Stem Fission 
Stem Fission is a music source separation model. It takes a song and splits it into vocals, bass, drums, and other instruments. At the time of release, it's state-of-the-art, providing extremely high quality results. Human listeners rate the quality of its outputs just as highly as ground truth stems (on average). 
This repository contains the weights of three models. The inference code is at facebookresearch/stem-fission . 

| Model | Input | Stems | Total Parameters | Storage Needed | vRAM Needed at bf16 |
|---|---|---|---|---|---|
| v1-Large (default) | Song | vocals , drums , bass , other | 1034M | 4.1 GB | 7 GB |
| v1-Small | Song | vocals , drums , bass , other | 444M | 1.8 GB | 4 GB |
| dereverb-v1-Large | Isolated vocals | vocals , reverb | 909M | 3.6 GB | 7 GB | 

Usage 
pip install git+https://github.com/facebookresearch/stem-fission
stem-fission song.wav The weights are downloaded on first use. 
License 
The code and the weights are released under the MIT license . The weights of the audio encoders
( stem-fission-*-encoder-*.pt ) are derived from PupuM2D and are also covered by
its MIT license . 
Citation 
If you use Stem Fission in your research, please cite the paper : 
@misc{dunn2026stemfissionsourceseparation,
title={Stem Fission: Source Separation Using Pre-learned Embeddings},
author={Reuben Dunn and Labinot Polisi and Zhentian Qian and Jiahui Cheng and Gene-Ping Yang},
year={2026},
eprint={2612.27694},
archivePrefix={arXiv},
primaryClass={cs.LG},
url={https://arxiv.org/abs/2612.27694},
} 

Downloads last month - 

Downloads are not tracked for this model. How to track 

Model tree for facebook/stem-fission 

Finetunes 

6 models 

Quantizations 

4 models 

Spaces using facebook/stem-fission 4 

Paper for facebook/stem-fission 

Paper • 2612.27694 • Published 14 days ago • 3
