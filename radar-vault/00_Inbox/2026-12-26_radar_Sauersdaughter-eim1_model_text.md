---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/Sauers/daughter-eim1
published: "2026-12-24T03:00:39.000Z"
signal: likes 188
---

# Sauers/daughter-eim1 — model text-generation đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/Sauers/daughter-eim1 · 📅 2026-12-24T03:00:39.000Z

❤ 188 · 1562 lượt tải · điểm trending 143 (Hugging Face) · loại: text-generation · thẻ: pytorch, safetensors, character-level, poetry, interpretability, text-generation, zh

Daughter (EIM1), checkpoint at step 400 
The small Chinese poetry model described in OpenAI's report Surprising agent behavior in EIM1 . The model was trained by the AI agents in that report, not by this account. 
The weights were unpacked unchanged from the HTML of OpenAI's public poetry sampler (SHA-256 of the page: b64b573c6baa96f0747d6fc91ed2f5b1c61607dc2dd4b3ad92ce6932bc476982 ). The page states no license, so none is given here. 

| Numbers | 638,976 (float32); the page counts 491,520 as trainable |
|---|---|
| Vocabulary | 384 characters |
| Context | 128 characters |
| Layers | 2, each with 2 attention heads and 128 ReLU neurons |
| Output | next-character softmax over the vocabulary and the characters in the context (copying) | 

Use 
# pip install torch safetensors huggingface_hub import sys from huggingface_hub import snapshot_download
folder = snapshot_download( "Sauers/daughter-eim1" )
sys.path.insert( 0 , folder) from daughter import Daughter

m = Daughter.load(folder) print (m.generate( "~今夜的月" , 80 , temperature= 0.85 , seed= 0 )) # ~ starts a poem daughter.py is a PyTorch port of the page's JavaScript. On 1,800 positions, including texts longer than the context, its log-probabilities differ from the original code by at most 6e-7. The sampler's random numbers are different, so the same seed gives another poem than on the page. 
The port and this card were written by Claude Opus 5.6. 

Downloads last month 1,562 

Safetensors 
Model size 
639k params 

Tensor type 
F32 · 

Model tree for Sauers/daughter-eim1 

Finetunes 

4 models 

Merges 

1 model 

Spaces using Sauers/daughter-eim1 3
