---
type: paper
created: 2026-09-23
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2408.11857
arxiv: '2408.11857'
authors:
- Ryan Teknium
- Jeffrey Quesnelle
- Chen Guang
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-06'
ingested_hash: 39555ad3f32f90eb313420510e4471941ff9c2bd
---

# Hermes 3 Technical Report

> Nguồn: https://arxiv.org/abs/2408.11857 · arXiv:2408.11857
> Ryan Teknium, Jeffrey Quesnelle, Chen Guang · 2024-08-15

## Abstract

Instruct (or "chat") tuned models have become the primary way in which most people interact with large language models. As opposed to "base" or "foundation" models, instruct-tuned models are optimized to respond to imperative statements. We present Hermes 3, a neutrally-aligned generalist instruct and tool use model with strong reasoning and creative abilities. Its largest version, Hermes 3 405B, achieves state of the art performance among open weight models on several public benchmarks.

## Toàn văn (arXiv HTML)

Hermes 3 Technical Report 
Ryan Teknium Affiliation: Nous Research Email: $ X $:˜ @Teknium1 Email: teknium@nousresearch.com Jeffrey Quesnelle Affiliation: Nous Research Email: $ X $:˜ @theemozilla Email: emozilla@nousresearch.com Chen Guang Affiliation: Nous Research Email: $ X $:˜ @nullvaluetensor Email: chen@nousresearch.com 

## 1 Introduction 
Large language models are typically trained on a wide and diverse distribution of text.
For example, a “base” or “foundation” model may simultaneously be trained to write news articles, 1990s-era DHTML, and impassioned forum discourse on fictional character romances.
While such wide-ranging modeling capabilities are fascinating, they often prove difficult to control for the average user. 

The release of ChatGPT (and its myriad later offspring) has popularized the “chat” paradigm for interacting with large language models, which imbues a base model with steerability by training it to adopt the persona of a helpful assistant – the “chatbot”.
A more general version of the chat-tuned model is the instruct-tuned model [ 24 , 33 ] , where the base model is trained to respond to imperative statements, e.g. What are some interesting places to visit in San Francisco? or Outline a proof of the Goldbach conjecture . 

Instruct-tuned models can be augmented with other capabilities to further extend their steerability.
For example, a “system prompt” is a meta-command that serves as an overall guide on how all further instructions should be interpreted, e.g. Respond to all requests in pirate speak .
Typically, chatbots are implemented using a carefully crafted system prompt [ 29 ] .
Another common addition is tool use [ 25 ] , where the model can request out-of-band computation or data retrieval, the result of which is appended to the request when performing auto-regressive generation. 

Following this paradigm we release Hermes 3, a series of instruct and tool use model with strong reasoning and creative abilities.
Among open weight models, Hermes 3 achieves state of the art performance on several public benchmarks. 

As discussed in Section 3 , we train on a diverse class of synthetically-created reasoning tasks, as well as expressive applications such as role playing and creative writing.
Crucially, our training data strongly encourages the model to follow the system and instruction prompts exactly and neutrally.
This distinguishes Hermes from popular closed weight commercial models, which may refuse instructions on moral grounds. 

Large language models have very limited direct agency.
Rather, it is the systems and applications that we, as humans, build with them that give them any degree of agency to the outside world.
We believe that a more appropriate place for guardrails and active intervention is at the larger system levels, rather than on the models themselves, which can result in an a priori lobotomization of potential lines of thinking. 

For Hermes, there is no such thing as latent thoughtcrime. 

## 2 Model Overview 
Hermes 3 are highly steerable instruct and chat tuned models created by fine-tuning Llama 3.1 8B, 70B, and 405B.
The models attempt to place themselves within the world view indicated in their system prompt and faithfully respond to the request of the user.
The models are therefore highly sensitive to the system prompt.
The effect of this sensitivity is particularly pronounced in its largest 405B version, where an empty system prompt does not necessarily elicit the "helpful assistant” persona (see Figure 6 ). 

Figure 1: Example generation from Hermes 3 405B Hermes 3 is exceptional at maintaining coherent and contextually relevant multi-turn conversations, making it particularly well-suited for interactive and engaging scenarios, especially when leveraging the 128K token context window provided by Llama 3.1.
This behavior is perhaps most apparent in roleplaying, where the model will adopt and consistently maintain diverse personas across various scenarios, dynamically adapting language, knowledge base, and behavioral patterns to suit the chosen role. 

### 2.1 Extended capabilities 
In addition to the standard "helpful assistant” persona, Hermes 3 exhibits a diverse array of advanced capabilities that extend beyond traditional language modeling tasks. 

Inspired by evaluations such as MT-Bench [ 36 ] , the model displays significant improvements in judgment and reward modeling.
This capability enables Hermes 3 to assess the quality of generated text with nuanced understanding, which could potentially be leveraged for effective fine-tuning and iterative improvement of language models.
Figure 7 gives an example of a multi-turn evaluation. 

Hermes 3 also incorporates several agentic capabilities designed to improve interpretable multi-step problem-solving.
These include the use of XML tags for structured output, implementation of scratchpads for intermediate processing, generation of internal monologues for transparent decision-making, creation of Mermaid diagrams for visual communication, and employment of step-labeled reasoning and planning.
Utilizing the extra reserved tokens in the Llama 3.1 tokenizer, the model was trained on reasoning tasks making use of the <SCRATCHPAD> , <REASONING> , <INNER_MONOLOGUE> , <PLAN> , <EXECUTION> , <REFLECTION> , <THINKING> , <SOLUTION> , <EXPLANATION> , and <UNIT_TEST> tokens.
These features collectively improve the model’s ability to handle complex tasks, explain its approach, and communicate ideas effectively across various domains. 

For example, in the domain of code-related tasks, Hermes 3 showcases proficiency in generating complex, functional code snippets across multiple programming languages, as well as providing detailed code explanations and documentation.
The model demonstrates a comprehensive understanding of various coding paradigms and design patterns, making it a valuable tool for software development and code analysis.
Figure 9 shows such an agentic coding generation, planning the implementation of a Discord chatbot. 

Agentic abilities can be further expanded by using Hermes 3’s tool use and retrieval augmented generation (RAG) skills.
Tools can be specified and invoked via the Hermes Function Calling standard 1 1 1 https://github.com/NousResearch/Hermes-Function-Calling which places tool definitions (as JSON schemas) in <tools> and invocations and responses in <tool_call> and <tool_response> respectively.
For RAG, the model has been trained to cite retrieval sources using the <co> tag, as shown in Figure 8 .
When combined, Hermes 3 can perform planning, incorporate outside data, and make use of external tools in an interpretable and transparent manner out-of-the-box, making it an excellent choice for agentic tasks. 

## 3 Data Mixture 
The Hermes 3 dataset comprises a diverse collection of high-quality instruction data, meticulously curated and generated to encompass a wide range of domains and use cases.
The construction of this dataset, which commenced in March 2024 and concluded in August 2024, involved a rigorous selection process to ensure the highest quality and relevance of the included data. 

Our data curation methodology incorporated both existing sources (e.g. [ 11 ] ) and domain-specific data generation.
For existing sources, we evaluated datasets based on coherence, educational value, and reliability.
This process contributed significantly to the General Instructions category, accounting for a substantial portion of its 236 million tokens.
Recognizing the limitations of general instructions, which tend to consist of arbitrary questions posed by everyday users, we supplemented the dataset with domain-specific data.
This approach addressed known weaknesses in older Hermes models and covered areas such as code, mathematics, roleplaying, agentics, and other miscellaneous domains.
We employed generation schemes inspired by Evol-Instruct [ 34 ] for this purpose, despite the increased computational intensity, to ensure comprehensive coverage of crucial domains. 

To refine the collected data and maintain the highest quality standards, we implemented a series of filtering techniques.
These included token length thresholds to balance conversation lengths, removal of refusals and improperly formatted responses, elimination of conversations with missing or empty turns, and prioritization of conversations generated by the strongest models.
This rigorous filtering process was applied to both curated and domain-specific instructions, resulting in a high-quality, diverse, and informative Hermes 3 SFT dataset. 

The final dataset mixture, as illustrated in Table 1 , consists of approximately 390 million tokens.
Of these, 270 million (69%) were output (response) tokens contributing to the optimizer’s cross-entropy loss objective, while the remaining 120 million were input (instruction) tokens.
This carefully curated and balanced dataset has significantly contributed to the strong performance of our models.
Through this comprehensive approach to data curation, generation, and filtering, we have created a robust foundation for the Hermes 3 model, addressing a wide range of domains and use cases while maintaining the highest standards of quality and relevance. 

| Category | Proportion (%) | Tokens (millions) |
|---|---|---|
| General Instructions | 60.6 | 236 |
| Domain Expert | 12.8 | 50 |
| Math | 6.7 | 26 |
| Roleplaying | 6.1 | 24 |
| Coding | 4.5 | 18 |
| Tool Use, Agentic, and RAG | 4.3 | 17 |
| Content Generation | 3.0 | 12 |
| Steering and Alignment | 2.5 | 10 |
| Total | 100.0 | 390 | 
Table 1: Proportions and token count of dataset categories in Hermes 3 
## 4 Training Recipe 
Our training recipe consists of two phases: a supervised fine-tuning (SFT) phase and a direct preference optimization (DPO [ 21 ] ) phase. 

### 4.1 Supervised Fine-Tuning 
The SFT phase consists mostly of standard instruct fine-tuning.
For base models we selected the Llama 3.1 Herd of Models [ 28 ] , a set of three decoder-only Transformers [ 30 ] with sizes of $8$ billion (8B), $70$ billion (70B), and $405$ billion (405B) parameters respectively and a context length of $131,072$ (128K) tokens. 

We use the AdamW [ 17 ] optimizer with weight decay of $0.01$ and a peaking learning rate of $7\times 10^{-6}$ following a cosine decay [ 16 ] schedule after 300 steps of warmup over four epochs of the training data.
The learning rate was selected via a hyperparameter sweep by training 8B models to completion and evaluating on the GPT4All benchmarks.
Results of the sweep are shown in Figure 2 . 

Figure 2: Learning rate sweep on GPT4All. Y-axis is accuracy and X-axis is each model trained with the given learning rate, scaled by $10^{-6}$ . Selected learning rate $7\times 10^{-6}$ indicated by a vertical red line For each data sample, the target labels are set to the special ignore value 2 2 2 $-100$ in PyTorch for all tokens in the instruction and tool output sections, which focuses the model’s learning on only instruction response and tool use.
Multiple samples are packed together [ 13 ] into a single sequence, utilizing the attention mask-free variable sequence length ability of Flash Attention 2 [ 4 ] to avoid cross-attention contamination of samples as illustrated in Figure 3 .
Such sample packing greatly increases the efficiency of SFT since the training data includes a highly heterogeneous mix of sample lengths.
We selected a target sequence length off 8192 to match Llama 3.1’s native training context window, and overall packing is achieved at a 96% efficiency, which is to say that only 4% of tokens are the padding token. 

Figure 3: Efficient sample packing using flash_attn_varlen_func For each model size we select the epoch checkpoint that scores highest on a combination of the average of public benchmarks.
Specifically, we use the min-max normalized average of scores from 0-shot ARC-Easy/Challenging [ 3 ] , BoolQ [ 31 ] , HellaSwag [ 35 ] , OpenBookQA [ 20 ] , PIQA [ 2 ] , WinoGrande [ 23 ] (known together as the “GPT4All” benchmarks) and AGIEval [ 37 ] as calculated by lm-evaluation-harness [ 5 ] , as well as IFEval [ 38 ] 3 3 3 For IFEval we use the implementation found at https://github.com/UpstageAI/evalverse-IFEval and MT-Bench [ 36 ] .
By way of illustration Table 5 gives the per-epoch scores of the 70B model. 

Table 2: Performance metrics of SFT phase of 70B model across four epochs 
| Metric (Norm score) | Epoch 1 | Epoch 2 | Epoch 3 | Epoch 4 |
|---|---|---|---|---|
| GPT4All | 76.85 (100) | 76.70 (95) | 76.59 (91) | 73.63 (0) |
| arc_challenge | 66.21 | 65.10 | 65.53 | 60.67 |
| arc_easy | 85.14 | 84.39 | 82.95 | 79.59 |
| boolq | 87.55 | 88.29 | 88.04 | 88.87 |
| hellaswag | 85.35 | 85.82 | 85.99 | 83.80 |
| openbookqa | 49.00 | 49.20 | 49.40 | 46.20 |
| piqa | 84.87 | 84.87 | 84.44 | 82.37 |
| winogrande | 76.85 | 79.24 | 79.79 | 74.03 |
| AGIEval | 54.21 (10) | 56.10 (100) | 55.99 (94) | 54.00 (0) |
| aqua_rat | 33.07 | 33.86 | 30.31 | 29.53 |
| logiqa_en | 49.00 | 48.85 | 49.62 | 48.08 |
| lsat_ar | 23.48 | 24.35 | 22.17 | 26.96 |
| lsat_lr | 67.25 | 72.16 | 73.53 | 68.04 |
| lsat_rc | 74.72 | 77.32 | 77.32 | 75.84 |
| sat_en | 87.38 | 87.38 | 87.38 | 82.52 |
| sat_en_without | 51.82 | 55.83 | 55.83 | 52.43 |
| sat_math | 45.91 | 49.09 | 51.82 | 48.64 |
| IFEval | 76.52 (0) | 78.92 (23) | 81.33 (47) | 86.61 (100) |
| MT-Bench | 8.37 (0) | 8.59 (35) | 8.99 (100) | 8.67 (48) |
| Turn 1 | 8.86 | 8.88 | 9.21 | 9.03 |
| Turn 2 | 7.88 | 8.30 | 8.76 | 8.31 |
| Total Score | 27.50 | 63.65 | 83.89 | 37.09 | 
We trained using a modified version of the Axolotl [ 15 ] framework and used Weights and Biases [ 1 ] for experiment tracking.
For the 8B and 70B models six HGX 4 4 4 Each HGX contains eight H100 SXM5 GPUs nodes connected with Quantum-2 InfiniBand were used in conjunction PyTorch FSDP to distribute the training. 

Given its size, the 405B model required special consideration.
After several trials we determined that under standard FSDP the absolute minimum system configuration to avoid out-of-memory errors (training at a context length of 8K tokens) is seven HGX nodes in conjunction with CPU parameter offloading.
CPU parameter offloading incurs a non-negligible training speed slowdown, and for our runs we estimate that for the 405B model resulted in a 45% drop in training efficiency. 

For our final run, we trained on 16 HGX nodes, which resulted in an effective batch size of 128.
Lowering the learning rate relative to the 8B and 70B models produced superior results, and we ultimately settled on a learning rate of $3.5\times 10^{-6}$ , which was half of that used for the smaller models. 

Using higher dimensional parallelism (e.g. data+tensor parallelism) rather than simple data parallelism is likely necessary for future 405B training runs, as the high number of GPUs required to train a 405B model would otherwise necessitate overly large batch sizes. 

Figure 4 shows the training loss for the model sizes and Table 3 summarizes the results of each run. 

Table 3: Training details for different model sizes 
| Model Size | 8B | 70B | 405B |
|---|---|---|---|
| GPUs | 48 | 48 | 128 |
| Batch size | 48 | 48 | 128 |
| Learning rate | $7\times 10^{-6}$ | $7\times 10^{-6}$ | $3.5\times 10^{-6}$ |
| Training time (GPU hours) | 147 | 648 | 2086 |
| Selected epoch | 4 | 3 | 4 | 
Figure 4: Training loss of SFT phase 
### 4.2 DPO 
When applying DPO rather than tuning a full model we train a LoRA [ 9 ] adapter which side-steps the need to hold both a reference and trained model in GPU memory.
This is especially critical for the larger model sizes.
For LoRA hyperparameters we set $r=32$ , $\alpha=16$ with a dropout of $0.05$ targeting all linear layers.
We use the RMSProp [ 8 ] optimizer with a peak learning rate of $3\times 10^{-6}$ following a linear decay schedule after nine warmup steps.
In addition, we apply NEFTune [ 12 ] with $\alpha=5$ . 

Overall, DPO provided a moderate but positive impact on benchmarks as illustrated in Table 4 for our 8B model.
We plot the reward margins (i.e. difference between the reward score for the chosen and rejected samples) in Figure 5 .
For the larger model sizes DPO provided only a negligible performance improvements and thus we chose rather to remain with the SFT-phase checkpoints. 

Table 4: Post-DPO benchmarks for 8B model 
| Model | GPT4All | AGIEval | Big Bench | TruthfulQA | IFEval | MT-Bench |
|---|---|---|---|---|---|---|
| SFT | 72.03 | 40.17 | 44.57 | 56.43 | 66.17 | 8.18 |
| SFT+DPO | 72.30 | 41.26 | 43.04 | 58.69 | 66.70 | 8.27 | 
Figure 5: Reward margins of DPO phase for 8B model 

## 5 Evaluations 
For final downstream task evaluations, we used a mix of the evaluations from Section 4.1 as well as those found in the Open LLM Leaderboard [ 10 ] , namely BBH [ 27 ] , MATH [ 7 ] , GPQA [ 22 ] , MuSR [ 26 ] , MMLU [ 6 ] , and MMLU-PRO [ 32 ] . 

For the 405B models, evaluations were performed under FP8 [ 19 ] quantization.
We used the llm-compressor [ 18 ] library for vLLM [ 14 ] to perform round-to-nearest weight quantization with channelwise activations and per-token scales. 

Table 5: Final downstream task evaluations 
| Metric | Hermes 3 / 405B | Llama 3.1 / Instruct 405B | Hermes 3 / 70B | Llama 3.1 / Instruct 70B | Hermes 3 / 8B | Llama 3.1 / Instruct 8B |
|---|---|---|---|---|---|---|
| AGIEval / 0-shot | 61.84 | 58.60 | 56.18 | 48.26 | 41.26 | 40.49 |
| ARC-C / 0-shot | 69.45 | 66.04 | 65.53 | 63.40 | 58.11 | 55.12 |
| ARC-E / 0-shot | 86.24 | 85.40 | 82.95 | 83.67 | 80.05 | 79.71 |
| BoolQ / 0-shot | 88.93 | 89.52 | 88.04 | 87.76 | 84.95 | 84.01 |
| BBH / 3-shot | 75.37 | 76.25 | 67.82 | 69.24 | 52.94 | 48.83 |
| GPQA / 0-shot | 44.84 | 42.66 | 37.67 | 40.09 | 29.36 | 30.62 |
| Hellaswag / 10-shot | 90.19 | 88.34 | 88.19 | 86.42 | 82.83 | 80.01 |
| IFEval / Strict | 84.87 | 87.09 | 81.21 | 87.25 | 62.25 | 80.15 |
| MATH Lvl 5 / 4-shot | 30.85 | 35.98 | 20.80 | 29.24 | 7.48 | 8.91 |
| MMLU / 5-shot | 85.02 | 86.14 | 79.09 | 82.27 | 64.79 | 68.05 |
| MMLU-PRO / 5-shot | 54.14 | 63.51 | 47.24 | 52.94 | 32.08 | 35.77 |
| MT-Bench / Avg. | 8.93 | 9.17 | 8.99 | 8.93 | 8.27 | 8.39 |
| MuSR / 0-shot | 48.26 | 47.58 | 50.67 | 47.08 | 43.52 | 38.23 |
| OpenbookQA / 0-shot | 48.80 | 48.60 | 49.40 | 47.20 | 47.80 | 43.20 |
| PiQA / 0-shot | 85.96 | 84.93 | 84.44 | 83.73 | 80.25 | 81.01 |
| TruthfulQA / MC2 0-shot | 65.57 | 64.83 | 63.29 | 59.91 | 58.69 | 53.99 |
| Winogrande / 5-shot | 86.27 | 86.82 | 83.19 | 85.00 | 77.74 | 77.90 | 

## Appendix A Generation Samples 

Figure 6: Empty system prompt generation (Hermes 3 405B) 

Figure 7: MT-Bench inspired reward modeling (Hermes 3 70B) 

Figure 8: Retrieval augmented generation (Hermes 3 70B) Figure 9: Agentic coding (Hermes 3 70B)