---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/blog/peft-beyond-lora
published: "Thu, 18 Jun 2026 00:00:00 GMT"
---

# Beyond LoRA: Can you beat the most popular fine-tuning technique?

> Nguồn: https://huggingface.co/blog/peft-beyond-lora · 📅 Thu, 18 Jun 2026 00:00:00 GMT

Hugging Face 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Back to Articles 
 Beyond LoRA: Can you beat the most popular fine-tuning technique? 
 Published
 June 18, 2026 
 
 Update on GitHub 
 Upvote 45 
 
 
 
 
 
 
 
 +39 
 
 
 
 
 Benjamin Bossan BenjaminB Follow 
 
 
 
 
 
 
 Sayak Paul sayakpaul Follow 
 
 
 
 
 
 
 Marian hubnemo Follow 
 
 
 
 
 
 
 Kashif Rasul kashif Follow 
 
 
 
 
 
 
 
 
 
 
 
 When you plan to fine-tune a model in a parameter-efficient way, think beyond LoRA 
 If you want to fine-tune an open model on your own data, you are probably interested in so-called parameter-efficient fine-tuning, in short PEFT . This term describes techniques that significantly reduce the memory requirement to fine-tune a model. Although there are dozens of these techniques, almost everyone chooses one called “LoRA”. In this blog post, we explore whether LoRA is really the best choice, what tools are available to make an informed decision, and how you can benefit from extending your horizon beyond LoRA. 
 What is PEFT and when do you need it 
 There are countless open models available, but they often aren't quite good enough for your use case. Prompting may help, but it usually isn't enough. Rather than training a new model from scratch, you should consider fine-tuning an existing one. 
 Fine-tuning, however, is memory-hungry: you generally need enough memory to fit the whole model several times over. Quantization reduces a model's memory footprint, but quantized models can't be fine-tuned directly. So a set of techniques emerged to cut the memory needed for fine-tuning, called "parameter-efficient fine-tuning", or PEFT. 
 With PEFT, you can fine-tune a model using only a fraction of that memory and even fine-tune quantized models. It offers other advantages, such as tiny checkpoint sizes, greater resistance to catastrophic forgetting, and the ability to serve multiple fine-tunes from the same base model. 
 At Hugging F
