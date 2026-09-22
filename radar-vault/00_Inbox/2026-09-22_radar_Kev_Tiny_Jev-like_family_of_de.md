---
type: rss-capture
created: 2026-09-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/jaredpalmer/kev/tree/main
published: "Mon, 21 Sep 2026 07:11:55 +0000"
---

# Kev: Tiny Jev-like family of decision models built on top of Qwen3.5

> Nguồn: https://github.com/jaredpalmer/kev/tree/main · 📅 Mon, 21 Sep 2026 07:11:55 +0000

jaredpalmer / kev Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 128 
 Star 2.5k 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 211 Commits 
 211 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 .agents/ skills 
 
 
 
 .agents/ skills 
 
 
 
 
 
 
 
 .github/ workflows 
 
 
 
 .github/ workflows 
 
 
 
 
 
 
 
 docs 
 
 
 
 docs 
 
 
 
 
 
 
 
 evals 
 
 
 
 evals 
 
 
 
 
 
 
 
 experiments 
 
 
 
 experiments 
 
 
 
 
 
 
 
 kev 
 
 
 
 kev 
 
 
 
 
 
 
 
 playground 
 
 
 
 playground 
 
 
 
 
 
 
 
 runs 
 
 
 
 runs 
 
 
 
 
 
 
 
 scripts 
 
 
 
 scripts 
 
 
 
 
 
 
 
 skills/ kev-finetune 
 
 
 
 skills/ kev-finetune 
 
 
 
 
 
 
 
 space 
 
 
 
 space 
 
 
 
 
 
 
 
 tests 
 
 
 
 tests 
 
 
 
 
 
 
 
 .gitattributes 
 
 
 
 .gitattributes 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 AGENTS.md 
 
 
 
 AGENTS.md 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 PLAN.md 
 
 
 
 PLAN.md 
 
 
 
 
 
 
 
 PLAN_27b.md 
 
 
 
 PLAN_27b.md 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 modal_app.py 
 
 
 
 modal_app.py 
 
 
 
 
 
 
 
 pyproject.toml 
 
 
 
 pyproject.toml 
 
 
 
 
 
 
 
 skills-lock.json 
 
 
 
 skills-lock.json 
 
 
 
 
 
 
 
 uv.lock 
 
 
 
 uv.lock 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 Kev 
 
 Small Jev-like decision models you can train and run yourself. 
 
 Kev is a family of small decision models built on Qwen3.5 and based on the architecture described in Jev's Architecture Unmasked . You can use the pretrained weights or train your own. The API matches TypeSafe's System One , so you can point their Python SDK at your local server. 
 Highlights 
 
 0.8B, 4B, and 9B models, with training code and evaluation data. 
 Yes/no ( noul ), multiple-choice ( choice ), and rating ( score ) questions in the same request. 
 Questions share the input text but can't read each other. 
 Runs on CUDA, ROCm, and Apple Silicon. The 4B and 9B models fit a 32 GB Mac using bf16; see Serving Performance for what to expect on a Mac. 
 A web playground for trying your own inputs and checking how option order affects the answers. Or try Kev-4B and Kev-0.8B in the browser at huggingface.co/spaces/jaredpalmer/kev , no install needed. 
 
 Quick Start 
 
 You'll need Python 3.12+ and uv . 
 git clone https://github.com/jaredpalmer/kev.git && cd kev
uv sync --extra serve
KEV_DTYPE=bf16 uv run --extra serve python -m kev.serve --run jaredpalmer/kev-4b --port 8009 
 This starts Kev-4B locally. The first run downloads the adapter and base model. --run also accepts a local checkpoint directory or a Hub revision, such as jaredpalmer/kev-4b@qwen3 for the previous generation. 
 In another terminal, send it a ticket: 
 curl -s localhost:8009/v1/systemone -H ' content-type: application/json ' -d ' { "state": "Shoes arrived two weeks late and in the wrong size. Also I see two charges on my card.", "model": "kev-latest", "questions": { "department": {"type": "choice", "instructions": "Which team should handle this?", "criteria": {"returns": "Exchanges, refunds, wrong or damaged items", "shipping": "Delivery status, delays, lost packages", "billing": "Charges, invoices, payment problems"}}, "escalate": {"type": "noul", "instructions": "Does this need urgent human attention?"}, "frustration": {"type": "score", "instructions": "How frustrated is the customer?", "criteria": ["Calm", "Frustrated", "Very angry"]} }} ' 
 Example response from Kev-4B, running in bf16 on an Apple M5: 
 { "model" : " kev-latest " , "answers" : { "department" : { "type" : " choice " , "choice" : " returns " , "confidence" : 0.21 , "probabilities" : { "returns" : 0.47 , "shipping" : 0.28 , "billing" : 0.25 } }, "escalate" : { "type" : " noul " , "noul" : 0.93 }, "frustration" : { "type" : " score " , "score" : 1.44 , "confidence" : 0.78 , "legend" : { "0" : " Calm " , "1" : " Frustrated " , "2" : " Very angry " }, "probabilities" : { "0" : 0.00 , "1" : 0.56 , "2" : 0.44 } }
 }, "usage" : { "input_tokens" : 101 , "output_tokens" : 161 }, "latency_ms" : 495 } 
 The ticket mentions a return, a late delivery, and a billing problem, and the department probabilities say so. That is the point of getting probabilities back instead of a single label. 
 Python 
 
 The TypeSafe SDK is included in uv sync --extra serve : 
 from typesafe_sdk import Choice , Noul , Score , TypeSafeClient client = TypeSafeClient ( api_key = "local" , base_url = "http://127.0.0.1:8009" , model = "kev-latest" ,
) response = client . system_one ( state = "I was charged twice. Please fix this ASAP." , questions = { "billing" : Noul ( instructions = "Is this ticket about billing?" ), "tone" : Choice ( instructions = "What is the customer's tone?" , criteria = { "calm" : None , "frustrated" : None , "angry" : None },
 ), "urgency" : Score ( instructions = "How urgent is this ticket?" , criteria = [ "can wait" , "this week" , "today" ],
 ),
 },
) print ( response . nouls [ "billing" ]. noul ) print ( response . choices [ "tone" ]. choice ) print ( response . scores [ "urgency" ]. score ) 
 Playground 
 
 With the server still running, open another terminal. You'll need Node 20.9+: 
 cd playground
npm install
npm run dev -- -p 3001 
 Open localhost:3001 , load a preset, and edit the text and questions. Press ⌘↵ to run it. "Packed vs separate" compares asking all questions at once with asking them one at a time. "Permute" runs a Choice question with six option orders. There are also presets for testing question isolation and fake delimiter tokens. 
 There's a chess demo , too. The board is the input, legal moves are Choice options, and a Score question rates the position. You can play against Kev or let it play itself. Games are saved in localStorage . 
 
 Models 
 
 Start with Kev-4B. Use Kev-9B when accuracy and calibration matter more than memory. Use Kev-0.8B if you need the smallest model. All three are built on Qwen3.5 bases with the same training data and settings. 
 Model Base Accuracy: Trained Sources Accuracy: New Sources Brier: New Sources Model Card 
 Kev-0.8B Qwen3.5-0.8B-Base 0.825 / 0.834 0.652 / 0.684 0.499 / 0.460 Details 
 Kev-4B Qwen3.5-4B-Base 0.872 / 0.871 0.797 / 0.837 0.299 / 0.255 Details 
 Kev-9B Qwen3.5-9B-Base 0.872 / 0.874 0.822 / 0.852 0.286 / 0.237 Details 
 Jev Hosted 0.845 / – 0.857 / – 0.211 / – – 
 Each cell is development / test . "Trained sources" means held-out examples from the datasets used to train Kev. "New sources" means datasets and policy rule types Kev wasn't trained on. Every model was evaluated on the same development sets ( decision-v7 , transfer-v4 ) and the same test sets, which were read once per released checkpoint, after model selection. Lower Brier is better. 
 Kev-9B trails Jev by 3.5 points on the new-source development set (0.822 vs 0.857) and scores 0.852 on the test set, which Jev hasn't been run on. We don't know which datasets Jev was trained on, so this isn't a controlled comparison of the two architectures. 
 All three models were updated on 2026-09-21 with a short second training pass on generated examples: policy cases with explicit day counts, and cases whose deciding evidence was removed, trained toward a uniform answer. On the test set this moved Kev-9B from 0.837 to 0.852 (95% CI +0.8 to +2.9 points), Kev-4B from 0.832 to 0.837, and Kev-0.8B from 0.668 to 0.684. The previous weights are at revision v7-base . Details and costs are in the model cards and PLAN.md . 
 Probabilities are calibrated by default. Each checkpoint stores a temperature (about 2.1–2.4) fitted on its in-distribution development set, and the pointer head applies it when the model is loaded. It never changes an answer: on new sources Kev-9B's calibration error goes from 0.106 to 0.042 and its confident errors (wrong answers with probability ≥ 0.9) from 8.7% to 4.0%, about Jev's 3.7%, with accuracy identical. Set KEV_TEMPERATURE=1.0 for the raw logits. The accuracy numbers in the table are the same either way; the Brier numbers are for the raw logits. 
 One optional setting: KEV_DATE_FACTS=1 appends the number of days between any two absolute dates found in the state ("June 26, 2026 is 8 days before July 4, 2026"). Kev can't subtract dates reliably but it can use a stated day count: on the deadline policy questions Kev-9B goes from 0.80 to 0.90 (Jev 0.93). The table above doesn't use it. 
 
 All weights are in the Kev collection and the GitHub release , which includes tarballs and SHA-256 checksums. 
 Previous generation (Qwen3) and the prototype The first Kev family used Qwen3 bases with the same data and settings. Those weights stay published and are the faster choice on a Mac (see Serving Performance ), but they are no longer developed. 
 Model Base Accuracy: Trained Sources Accuracy: New Sources Brier: New Sources Model Card 
 Kev-0.6B (Qwen3) — jaredpalmer/kev-0.6b Qwen3-0.6B-Base 0.801 / 0.808 0.620 / 0.642 0.536 / 0.483 Details 
 Kev-4B (Qwen3) — jaredpalmer/kev-4b@qwen3 Qwen3-4B-Base 0.854 / 0.856 0.790 / 0.806 0.328 / 0.294 Details 
 Kev-8B (Qwen3) — jaredpalmer/kev-8b Qwen3-8B-Base 0.863 / 0.870 0.796 / 0.780 0.337 / 0.327 Details 
 Because only the base changed, the two generations are a controlled comparison. On the development set the accuracy gain is within noise; on the test set Kev-9B is 7.3 points ahead of Kev-8B (95% CI +2.8 to +11.7) with a Brier score 0.08 lower, Kev-4B is 2.9 points ahead of its predecessor (−0.9 to +6.4), and Kev-0.8B is 4.8 points ahead of Kev-0.6B (+0.2 to +9.3). The research log has the full experiment, including the criteria we set in advance and how the results measured against them. 
 The original Kev-0.5B used Qwen2.5-0.5B and is kept for reference; see its model card . 
 API 
 
 POST /v1/systemone 
 
 state is the text to evaluate. Each question has instructions and, where needed, a set of answers to choose from. 
 { "state" : " … " , // string | object | array — the content to evaluate "model" : " kev-latest " , "questions" : { "<id>" : { // you choose the id; the model never sees it "type" : " noul " | " choice " | " score " , "instructions" : " … " , // string | object | array "criteria" : … // noul: {true?, false?} choice: {option: description|null} score: [level, …] }
 }
} 
 Type Criteria Answer 
 noul Optional descriptions for true and false noul : probability of yes 
 choice 1–255 option names, each with a description or null choice : most likely option; probabilities and confidence 
 score 2–255 descriptions, ordered from lowest to highest score : mean level index, starting at 0; legend , probabilities , and confidence 
 For Choice with K > 1 options, confidence is (p_max − 1/K) / (1 − 1/K) . A single option has confidence 1. Score confidence measures how close the distribution is to its most likely level. It's an approximation of TypeSafe's formula, which isn't public. Neither field is a measured accuracy rate. 
 Objects and arrays are converted to labeled text. Delimiter-like strings in user input are escaped before tokenization. Invalid requests return 422 . usage.output_tokens counts tokens in the serialized answers, not generated tokens. 
 Method Path Purpose 
 GET /v1/models Loaded model and checkpoint information 
 POST /v1/systemone/permute Run one Choice question with different option orders 
 POST /v1/systemone/separate Run each question in its own forward pass 
 The server binds to 127.0.0.1 and has no authentication. Keep it local unless you add authentication yourself. 
 How It Works 
 
 Each checkpoint is a rank-16 LoRA adapter and a small pointer head on a Qwen base model. On an attention-only base (Qwen3), the state and questions go into one token sequence: 
 <state> …state…
<q> instructions <opt> option 1 </opt> <opt> option 2 </opt> … <decide>
<q> instructions <opt> option 1 </opt> <opt> option 2 </opt> … <decide> 
 The attention mask lets a token read the state and its own question, but not other questions or future tokens. Each question's position IDs restart just after the state. This lets the model process the state once and answer each question independently. 
 Qwen3.5 mixes attention layers with Gated DeltaNet layers, which are recurrent and ignore attention masks. For those models, each question runs as its own row: the state followed by that question, with the same positions as above. The rows are independent, so isolation is exact, and the server computes the state once and reuses its cache for every row. On attention-only models the two forms give identical probabilities ( tests/test_model.py ). 
 The pointer head scores each option's </opt> hidden state against the question's <decide> hidden state. A softmax turns those scores into probabilities. Because <decide> comes last, it can attend to the full option list. 
 Training uses cross-entropy on the correct answer. The adapter and head are trained together; the rest of the base weights stay fixed. Training examples and API requests use the same text format. No Jev outputs were used for training. 
 Asking questions together or separately produces probabilities within 4e-6 in the fp32 tests. This does not mean option order is irrelevant: options within a question can still affect one another. See the model code and parity tests . 
 Serving Performance 
 
 On CUDA and ROCm, install flash-linear-attention for the Qwen3.5 models (the Modal image does this); a five-question request takes tens of milliseconds on an H100 and MI300X. 
 On Apple Silicon there are no fast kernels for the DeltaNet layers, so PyTorch runs reference code. Median model time in bf16 on an M5, five questions with three options each on a ~230-token state: 
 Model Time Previous generation on the same request 
 Kev-0.8B 329 ms Kev-0.6B (Qwen3): 123 ms 
 Kev-4B 779 ms Kev-4B (Qwen3), jaredpalmer/kev-4b@qwen3 : 174 ms 
 Kev-9B about 2 s Kev-8B (Qwen3): about 300 ms 
 If you serve on a Mac and need low latency, use the Qwen3 models for now. An MLX backend for the Qwen3.5 models is the next planned change. 
 For the attention-only models the server merges the LoRA weights in fp32 before casting, uses SDPA attention on Apple GPUs, pads MPS inputs to 64-token buckets, and caches the state prefix for repeated requests (four states of at least 384 tokens by default). With a repeated 772-token state, Kev-4B (Qwen3) answers in 242 ms instead of 861 ms. 
 You can disable these with KEV_MERGE=0 , KEV_ATTN=eager , KEV_SHAPE_BUCKET=1 , and KEV_PREFIX_CACHE=0 . On 24 new-source records, bf16 probabilities differed from fp32 by at most 0.017, with no change in the highest-probability answer. That is a small check, not a guarantee for every input. 
 Training 
 
 The released models use decision-v7 : 10,000 examples from ten public datasets, 896 generated policy examples, and 1,680 examples from 60 generated rule structures. All train for
