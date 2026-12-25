---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
published: "2026-12-19T12:06:19.000Z"
signal: likes 303
---

# jesdga/Muse-Glimmer-1.5-Basalt — model model đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt · 📅 2026-12-19T12:06:19.000Z

❤ 303 · 250289 lượt tải · điểm trending 139 (Hugging Face) · loại: model · thẻ: basalt, museglimmer, dense, vision

Muse Glimmer 1.5 30B for Basalt, on Blackwell 
Website: basaltllm.com 
Model file for Basalt , a local inference engine for NVIDIA Blackwell GPUs (sm_120)
with an OpenAI- and Anthropic-compatible API. It runs Meta's Muse Glimmer 1.5 30B (dense, 52 layers) with text, images,
video, tools and the release's own DFlash 2 drafter. Needs Basalt 0.10.0 or later. 
One self-contained file, built from Meta's NVFP4 release
( meta-models/Muse-Glimmer-1.5-30B-NVFP4 , revision 10be8b0abc62ea899ac715f7d9ad29517b203604 ) and its drafter
( meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant ,
revision 29586efd3008f8df8f0c6fd573ec283e3cd85e43 ): the weights, the tokenizer and chat format, the vision tower and the
drafter. 

| file | size |
|---|---|
| Muse-Glimmer-1.5-30B-NVFP4.basalt | 19.3 GB (17.98 GiB) | 

SHA-256: 81e22de281e86879333edc91f5a0b1c9e0bbd98c58f9a6da013921260cab385e 
Every weight is Meta's, byte for byte. The file repacks the release without rounding anything again, and the converter
checks all 2,931 tensors against Meta's files. 

| part | format |
|---|---|
| Text MLP | NVFP4, Meta's bits, with Meta's static input scales |
| Attention projections, output head, token embedding | NVFP4, Meta's bits |
| Vision tower | MXFP8 attention and second MLP, NVFP4 first MLP, Meta's bits |
| Vision adapter and projection | BF16, as released |
| DFlash 2 drafter | NVFP4, Meta's bits; its convolutions, embedding and head BF16, as released | 

Quality 
Against the BF16 model (meta-models/Muse-Glimmer-1.5-30B) over Basalt's quality suite v2: 417 conversations that the BF16
model wrote itself, 322,164 scored assistant tokens, --kv int8 . 

| | KLD | Top-1 agreement | PPL ratio |
|---|---|---|---|
| All | 0.0493 ± 0.0012 | 93.09% | 1.0707 | 

| kind | KLD | Top-1 |
|---|---|---|
| Chat | 0.0587 | 91.74% |
| Code | 0.0267 | 96.15% |
| Long context | 0.0456 | 94.38% |
| Multilingual | 0.0607 | 91.98% |
| Reasoning | 0.0116 | 97.57% |
| Tools | 0.0106 | 97.62% | 

The distance to BF16 is Meta's own NVFP4 rounding: the file carries Meta's bits unchanged. The reference data is jesdga/basalt-quality-v2 . 
License 
Apache-2.0, Meta's. Use is also subject to the Muse Glimmer 1.5 Usage Policy ( USAGE_POLICY.md in Meta's checkpoint). 

Downloads last month 250,289 

Inference Providers NEW 
This model isn't deployed. 🙋 Ask for provider support 

Model tree for jesdga/Muse-Glimmer-1.5-Basalt 
Base model 

meta-models/Muse-Glimmer-1.5-30B 

Quantized 

meta-models/Muse-Glimmer-1.5-30B-NVFP4 

Quantized 
( 24 ) 
this model 

Space using jesdga/Muse-Glimmer-1.5-Basalt 1
