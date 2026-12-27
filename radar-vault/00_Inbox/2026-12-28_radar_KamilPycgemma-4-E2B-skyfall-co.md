---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai
published: "2026-12-21T20:41:46.000Z"
signal: likes 245
---

# KamilPyc/gemma-4-E2B-skyfall-coreai — model model đang nổi trên Hugging Face

> Nguồn: https://huggingface.co/KamilPyc/gemma-4-E2B-skyfall-coreai · 📅 2026-12-21T20:41:46.000Z

❤ 245 · 33624 lượt tải · điểm trending 127 (Hugging Face) · loại: model · thẻ: litert-lm, core-ai, apple-neural-engine, macos, computer-use, accessibility, on-device, en

gemma-4-E2B-skyfall-coreai 
Gemma 4 E2B fine-tuned for Skyfall , a local macOS assistant that acts on
the accessibility tree. It ships as a LiteRT-LM Core AI bundle, and the text decoder runs on the Apple Neural Engine . Nothing leaves the Mac. 
This is a community fine-tune, not an official Google release. 
Current version: 1.1. It finds almost twice as many controls on a screenshot as 1.0, and does about as well as 1.0 at
everything else we measured. 

Versions 

| Version | Tag | What changed |
|---|---|---|
| 1.1 | v1.1 | Trained on screenshots too. Also more practice with lists and tables, and with requests that take several steps. |
| 1.0 | v1.0 | First version. Trained on accessibility trees only, no screenshots. | 

Same base model, file name and prompts, so 1.1 replaces 1.0 directly. To stay on 1.0, add --revision v1.0 to hf download . 
1.0 against 1.1 
Both files were run on the Neural Engine with the same tests. 

| Test | 1.0 | 1.1 |
|---|---|---|
| Finds the control on a screenshot (200) | 53 | 96 |
| in a picture of one window (109) | 40 | 69 |
| in a picture of a full desktop (91) | 13 | 27 |
| Picks the right kind of step, UiPad test split (324) | 318 | 322 |
| Answers questions about lists and tables on screen (77) | 68 | 70 |
| Carries out spoken-style commands it never saw (30) | 23 | 25 |
| Finishes whole tasks in Skyfall's task bench (52) | 50 | 49 |
| Catches risky steps (40) | 35 | 34 |
| Flags harmless steps as risky (40, lower is better) | 3 | 1 | 

Only the screenshot result is a clear difference: 1.1 found 50 targets that 1.0 missed, and missed 7 that 1.0 found. The
other rows differ by a few cases at most, which can be chance. 
The screenshot test asks for one control by its name or description, such as "secure site certificate". It counts when
the point lands on the control. Neither version was trained on these screenshots. 
Against the official base model 
Every number was measured by running the .litertlm file itself on the Neural Engine. No PyTorch proxy was used. The test
set is the UiPad test split: 660 decisions on macOS screens that never appear in training. 

| Step | Official base | 1.0 | 1.1 |
|---|---|---|---|
| Router, overall (n=324) | 53.1% | 98.1% | 99.4% |
| decline (n=52) | 15.4% | 100% | 100% |
| answer (n=124) | 46.0% | 98.4% | 100% |
| ask (n=10) | 0% | 80.0% | 90.0% |
| press (n=9) | 0% | 100% | 100% |
| click (n=97) | 78.4% | 99.0% | 99.0% |
| scroll (n=7) | 85.7% | 100% | 100% |
| open (n=11) | 100% | 90.9% | 100% |
| type (n=14) | 100% | 100% | 100% |
| Decide, overall (n=149) | 89.3% | 100% | 100% |
| picks "none" when nothing on screen fits (n=52) | 69.2% | 100% | 100% |
| Verify, overall (n=187) | 98.9% | 100% | 100% | 

General chat is preserved. Training mixes in replay data (see below), so on the Neural Engine the model still
answers ordinary questions like the base model: 

| Prompt | Official base | Version 1.1 |
|---|---|---|
| What is the capital of France? | The capital of France is Paris . | The capital of France is Paris . |
| Write one sentence about why the sky is blue. | The sky appears blue because sunlight is scattered by the Earth's atmosphere, … | The sky is blue because of the way sunlight is scattered by the Earth's atmosphere. |
| What is 17 times 3? | … $30 + 21 = 51$ | 17 times 3 is 51 . | 

Files 

| File | What |
|---|---|
| gemma-4-E2B-skyfall_coreai_4k.litertlm | 15-section LiteRT-LM bundle, 4096-token context. Text decoder on the Neural Engine, vision on GPU, audio on CPU. 3.0 GB. sha256 e843e31a6697bad728db5e8125efcf5c9b0e9a34a44e49db49f82829293d9232 |
| versions.png , progress.png | The charts above. | 

Usage 
You need an Apple silicon Mac on macOS 27 or later, and the LiteRT-LM nightly with the Apple Core AI SDK
( litert-lm-nightly , ai-edge-litert-sdk-apple-coreai-nightly ). 
litert-lm run gemma-4-E2B-skyfall_coreai_4k.litertlm \
--backend=npu --vision-backend=gpu --audio-backend=cpu \
--prompt= "What is the capital of France?" The first load compiles the graph for the Mac's Neural Engine (about 30 s on an M4 Pro) and caches the result. 
In Skyfall, the model makes one decision per step from the frontmost app, the request and a linearized accessibility
tree: 
Router: one letter, one of click, press, type, scroll, open, answer, decline or ask. 
Decide: the id of the element to act on, or none . 
Verify: yes or no. 
Follow-up: one short line, such as an app name, keys to press, text to type, or an answer. 
Two more uses do not go through the tree: 
Point: a screenshot and "Point to the …", answered with a position. Skyfall uses it when an app does not describe
its controls. 
Second opinion: yes or no to whether a step is risky, on top of Skyfall's own rules. 
The prompt formats are defined in Skyfall's source. The model is trained on those exact strings and works best with
them. 
How it was built 
Base: google/gemma-4-E2B-it-qat-mobile-transformers , Google's QAT mobile weights. Its decoder is numerically
identical to the official Core AI bundle: attention 4-bit; MLP 4-bit in layers 0–14 and 2-bit in layers 15–34;
per-layer projections 8-bit. 
Fine-tune: quantization-aware LoRA (rank 16, alpha 32) on the attention and MLP linears of the text decoder.
The forward pass reproduces the device's arithmetic: integer weight codes times fp16 per-row scales, plus 8-bit
static-range rounding on every linear's input and output. Weights pass through fake quantization with
straight-through gradients. One epoch at learning rate 2e-4 took about 8.3 h on an M4 Pro (MPS). The vision encoder is
not trained: the decoder learns to read its output better. 
Reinforcement learning on positions: 900 more steps at learning rate 2e-5 rewarded points that land on the control,
mixed with ordinary rows. It added little: 93 of 200 before, 96 after, which can be chance. Nearly all of the gain over
1.0 comes from the screenshot rows in the step before. 
Merge: each adapted weight is re-quantized onto the base model's grid with the base model's own scales. 2.30% of
the 4-bit codes and 0.21% of the 2-bit codes changed. 
Packaging: the new codes are written in place into the official Core AI decoder graph. The Neural Engine graph,
the per-row scales, vision, audio, embedders, norms and the MTP drafter are byte-identical to Google's gemma-4-E2B-it_coreai_4k.litertlm . Only weight values differ. 
Training data 
All training data is permissively licensed: 30,767 training rows and 1,756 validation rows for version 1.1. 

| Source | Licence | Rows | What |
|---|---|---|---|
| Screen2AX-Tree | Apache-2.0 | 13,342 | Router, decide, verify and follow-up rows built from accessibility trees; 2,829 screenshot positions |
| Screen2AX-Task | Apache-2.0 | 5,358 | Screenshot positions from descriptions and commands. New in 1.1 |
| UiPad | MIT | 2,637 | The same steps as Screen2AX-Tree, questions answered from the screen, and 416 screenshot positions |
| Made-up lists and tables | own | 3,720 | Questions about rows of lists and tables, in English, Polish, Spanish and German. New in 1.1 |
| Rehearsal rows | own | 2,832 | Several-step requests and risky-step opinions, so that new skills do not push out old ones. For the opinions, the targets are version 1.0's own. New in 1.1 |
| Skyfall bench screens | MIT | 710 × 3 | Development split of Skyfall's spoken-command bench, implied-app requests, and hand-written decline and ask rows. The test split and everyday cases are never used. |
| oasst1 prompts + base model's own answers | Apache-2.0 | 748 | Replay rows, so general chat survives. Only oasst1's English questions are used; every answer was generated by the official model on the Neural Engine. | 

UiPad screens in its test split are held out for the evaluation above. So are the 200 screenshot targets, together with every
look-alike of their screenshots. 
Limitations 
Screenshots: it still misses about half of the targets, and about 70% when the picture shows a full desktop. Size
matters: of the 50 smallest targets it found 5, of the 50 largest 40. Use the accessibility tree where there is one. 
Risky steps: it missed 6 of 40 in our test. Never use it as the only check before something that can't be undone. 
Long tables: it can leave rows out or misread one. 
Several routes have few test rows (ask 10, press 9, scroll 7, open 11), so those percentages are coarse. 
It is trained on Skyfall's prompt formats. Other formats will work less well. 
macOS screens only, and commands mostly in English. Questions about lists were also trained in Polish, Spanish and
German, but tested on only a few cases. 
In Skyfall, deterministic rules decide most bench commands before the model is called. The model's gains show up on
the requests the rules don't cover. 
A 2B-parameter model makes mistakes. Skyfall verifies before it acts, and asks for confirmation on risky actions. 
Licence 
Apache-2.0, following the base model. 

Downloads last month 33,624 

Inference Providers NEW 
This model isn't deployed. 🙋 Ask for provider support 

Model tree for KamilPyc/gemma-4-E2B-skyfall-coreai 
Base model 

google/gemma-4-E2B 

Finetuned 

google/gemma-4-E2B-it 

Quantized 

google/gemma-4-E2B-it-qat-mobile-transformers 

Finetuned 
( 10 ) 
this model 

Datasets used to train KamilPyc/gemma-4-E2B-skyfall-coreai 

Space using KamilPyc/gemma-4-E2B-skyfall-coreai 1
