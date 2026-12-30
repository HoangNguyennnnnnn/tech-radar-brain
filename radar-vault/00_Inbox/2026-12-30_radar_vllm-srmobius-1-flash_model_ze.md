---
confidence: low
created: 2026-12-30
published: '2026-12-28T01:36:24.000Z'
signal: likes 167
source: https://huggingface.co/vllm-sr/mobius-1-flash
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# vllm-sr/mobius-1-flash — model zero-shot-classification đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/vllm-sr/mobius-1-flash · 📅 2026-12-28T01:36:24.000Z

A Loop Transformer built to decide. 
Give it a text, an image, a video or a PDF. It gives you an answer, and how sure it is. 
Quick start · How it loops · Benchmarks · What it does · Sizes Play with it · ∞ MOBIUS 
Highlights 
Deeper, not bigger. The middle of the network runs twice before it answers: 44 layers of depth in a 32-layer model. 
Punches above its weights. 93.1% on Decision Bench in our own run, above Claude Sonnet 5, GPT-5.6 Luna and GLM-5.3-Flash. 
Ask everything at once. 64 questions in 222 ms, up to 4,096 in one request. 
It tells you when it isn't sure. On Decision Bench it says 92% and is right 93% of the time. 
It reads, it looks, it points. Nine kinds of question, from a plain yes or no to a box around the thing you mean: Choice · Yes / No · Score · Extract · Span · Verify · Relation · Box · Track . 
Runs on the card you have. 6.4 GiB in INT4. A 12 GB graphics card holds it with everything on. 
How it loops 

Most models get one look at your question. This one gets two: the twelve layers in the middle run again, with the same weights, over what they have just understood. Only then does it decide. 
Benchmarks 

MOBIUS-1 Flash's scores come from our own runs with the boards' own tools, in BF16; on Decision Bench FP8 gets 92.8% and INT4 92.3%. All 37 benchmarks, one by one: EVALUATION.md . 
It says how sure it is 

Set a threshold. Let everything above it pass, and look at the rest yourself. 
One read, many answers 

FP8 on one AMD Instinct MI325X, about a text of 2,000 tokens. Up to 256 questions share one read; one request takes up to 4,096, and every one gets its answer. 
What it does 

All nine, in a table 
| Type | You ask | You get |
|---|---|---|
| Choice | Which of these fits best? | one of up to 255 options, and a probability for each |
| Yes / No | Is this so? | yes or no, with its probability |
| Score | How good, how risky, how urgent? | one of up to 10 levels, and a probability for each |
| Extract | What is the value of this field? | a clean text, number or date, and where it stands |
| Span | Where are these things mentioned? | every mention, with its label and place |
| Verify | Does the source support this answer? | supported or not, and the parts that are not |
| Relation | How are these two connected? | one of 96 relations, or none |
| Box | Where is the thing I describe? | a box and its confidence |
| Track | Where does it go? | a box for every moment | 

Choice, Yes / No and Score read everything. Extract, Span, Verify and Relation read text and PDF, Box images and video, Track video. 
Extensible by design 

A new ability does not need a new model. Load one extension, all six or none: the core's answers stay the same, down to the last bit. 
Small enough for one card 

| | Weights | Fits | Choose it for |
|---|---|---|---|
| BF16 (this repository) | 15.7 GiB | 24 GB | the reference |
| FP8 | 9.2 GiB | 16 GB | the fastest of the three; 99 of 100 answers as in BF16 |
| INT4 | 6.4 GiB | 12 GB | the smallest card; 99 of 100 answers as in BF16 | 

Quick start 
pip install "transformers>=5.17" torch pillow On an AMD GPU, PyTorch's ROCm build goes first: pip install torch --index-url https://download.pytorch.org/whl/rocm7.2 . 
from transformers import AutoModel

model = AutoModel.from_pretrained( "vllm-sr/mobius-1-flash" ,
trust_remote_code= True , device_map= "cuda" ) print (model.decide( "My order came broken. I want my money back." , { "team" : { "type" : "choice" , "instructions" : "Which team should answer?" , "criteria" : { "returns" : "Damaged or wrong goods" , "billing" : "Invoices and payments" }}, "upset" : { "type" : "noul" , "instructions" : "Is the customer upset?" },
})) {'answers': {'team': {'type': 'choice', 'choice': 'returns', 'confidence': 0.9856538919821829, 'probabilities': {'returns': 0.9928269459910914, 'billing': 0.007173054008908508}}, 'upset': {'type': 'noul', 'noul': 0.9830590574801615}}, 'usage': {'input_tokens': 173, 'output_tokens': 0}} noul is a yes-or-no question; its number is the probability of yes. 
This is the simplest way to try the model. For the speeds on this page, serve it with vLLM Semantic Router , as shown below. 
Pictures, PDF, video and all six extensions, in one place pip install pypdfium2==5.16.0 opencv-python-headless
hf download vllm-sr/mobius-1-flash --include "examples/*" --local-dir . # Three questions about one message print (model.decide( "I ordered the grey desk lamp (order 40-2217) on 3 December. It came today with a cracked shade. I need it for " "a birthday on Saturday, so please send a new one by express or give me my 39 euros back." ,
{ "team" : { "type" : "choice" , "instructions" : "Which team should answer?" , "criteria" : { "returns" : "Damaged or wrong goods" , "shipping" : "Where a parcel is" , "billing" : "Invoices and payments" }}, "deadline" : { "type" : "noul" , "instructions" : "Is there a day by which it has to be solved?" }, "anger" : { "type" : "score" , "instructions" : "How angry is the customer?" , "criteria" : [ "calm" , "annoyed" , "angry" , "furious" ]}},
)) # A picture: two questions, and where the thing is print (model.decide( "A photograph." ,
{ "what" : { "type" : "choice" , "instructions" : "What floats in the middle of the picture?" , "criteria" : { "spacecraft" : "A satellite, a telescope or another craft in orbit" , "aircraft" : "An aircraft or a balloon in the air" , "ship" : "A ship at sea" }}, "earth" : { "type" : "noul" , "instructions" : "Can the Earth be seen in the picture?" }, "telescope" : { "type" : "box" , "instructions" : "The space telescope" }},
assets=[ "examples/hubble.jpg" ],
)) # The fields of a PDF print (model.decide( "An invoice." ,
{ "total" : { "type" : "extract" , "instructions" : "The total amount due" , "value" : "number" }},
assets=[ "examples/invoice.pdf" ],
))

sale = ( "Tidewell Optics in Hamburg has sold 12 microscopes to Halden Instruments for 18,640 euros in all. They leave on " "8 January and arrive by 15 January 2027. Ask Jana Voss about the papers: +49 40 66969 123, j.voss@example.org." ) # Every mention of what you name print (model.decide(sale, { "private" : { "type" : "span" , "criteria" : { "person" : "A person's name" , "phone" : "A phone number" , "email" : "An e-mail address" }}})) # How two names are connected print (model.decide(sale, { "where" : { "type" : "relation" , "head" : "Tidewell Optics" , "tail" : "Hamburg" }})) # An answer held against its source print (model.decide(
{ "context" : "The old Elbe Tunnel in Hamburg opened in 1911. It is 426 metres long and lies 24 metres below the " "surface. Four large lifts carry people and vehicles down to it." , "answer" : "The tunnel opened in 1911 and is 426 metres long. Cars still pay a toll to use it." },
{ "backed" : { "type" : "verify" }},
roles={ "context" : "context" , "answer" : "answer" },
)) # Something followed through a video print (model.decide( "A clip." , { "stag" : { "type" : "track" , "instructions" : "The elk with the antlers" , "rate" : 1 }},
assets=[ "examples/elk.mp4" ])) assets takes paths, bytes or pictures already opened. 
To serve it, also in FP8 and INT4: 
curl -fsSL https://vllm-sr.ai/install.sh | bash -s -- --channel dev --no-launch
vllm-sr serve vllm-sr/mobius-1-flash --engine --platform rocm curl -s localhost:8899/v1/decisions -H 'content-type: application/json' -d '{ "model": "vllm-sr/mobius-1-flash", "state": "My order came broken. I want my money back.", "questions": { "team": { "type": "choice", "instructions": "Which team should answer?", "criteria": {"returns": "Damaged or wrong goods", "billing": "Invoices and payments"} }, "upset": {"type": "noul", "instructions": "Is the customer upset?"} } }' How to ask, and every field 
Next: native support in vLLM, SGLang, Ollama, llama.cpp and Transformers. Follow the work here . 
Need the last points of accuracy? MOBIUS-1 (30B) is the largest of the family. 
License 
Apache-2.0 ( LICENSE , NOTICE ). 
Citation 
@misc{mobius1flash_2026,
title = {{MOBIUS-1 Flash}: A Loop Transformer for Decisions},
author = {{The MOBIUS Team}},
year = {2026},
howpublished = {\url{https://huggingface.co/vllm-sr/mobius-1-flash}}
} 

Downloads last month 400 

Safetensors 
Model size 
8B params 

Tensor type 
BF16 · 

Model tree for vllm-sr/mobius-1-flash 

Quantizations 

3 models 

Space using vllm-sr/mobius-1-flash 1 

Collection including vllm-sr/mobius-1-flash 

To Infinity ♾️ · Open Foundation Extensible Decision Models. • 8 items • Updated 1 day ago • 14