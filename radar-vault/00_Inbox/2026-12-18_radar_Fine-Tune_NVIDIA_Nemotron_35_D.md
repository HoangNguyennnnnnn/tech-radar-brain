---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/fine-tune-nvidia-nemotron-3-5-decision-with-pytorch/
published: "2026-12-17T17:15:10Z"
---

# Fine-Tune NVIDIA Nemotron 3.5 Decision with PyTorch

> Nguồn: https://developer.nvidia.com/blog/fine-tune-nvidia-nemotron-3-5-decision-with-pytorch/ · 📅 2026-12-17T17:15:10Z

Data Science 
Fine-Tune NVIDIA Nemotron 3.5 Decision with PyTorch 
Dec 17, 2026 
By Lavinia Ghita and Dhruv Desai 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA Nemotron 3.5 Decision is an open, post-trainable 8-billion-parameter model that scores candidate outcomes in a single forward pass using context, a question, and outcome descriptions. 
A PyTorch recipe adapts the model to domain-specific tasks such as financial event annotation using low-rank adaptation (LoRA) or full fine-tuning on labeled data. 
Both LoRA and full fine-tuning raised test accuracy from 54.9% to over 91% after one epoch on the FinHeadlineMix dataset with a 35-event taxonomy. 
Training completed in under two hours on one NVIDIA GB200 NVL72 compute tray with four Blackwell GPUs using the shared PyTorch training loop and FSDP2 helpers. 
Fine-tuning also reduced expected calibration error from 39.91% to below 0.55% and cut negative log-likelihood from 2.92 to approximately 0.21. 
Next Steps 
Apply the open-source fine-tuning recipe to FinHeadlineMix with your own taxonomy and labels. 
Use the NeMo AutoModel post-training recipe if you prefer the NeMo framework. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Domain-specific workflows need decisions that reflect their own categories and criteria. Financial news, for example, can describe an earnings surprise, a guidance revision, or a cybersecurity incident. To organize those headlines for research, you need labels that match your event taxonomy. 
NVIDIA Nemotron 3.5 Decision is a new open, post-trainable 8-billion-parameter model that scores candidate outcomes in a single forward pass. You supply context, a question, and descriptions of the possible outcomes; the model returns a probability for each. Fine-tuning on labeled examples adapts its predictions to your taxonomy. For more on the model, see the launch post . 
This tutorial provides a PyTorch recipe for adapting Nemotron 3.5 Decision to domain-specific tasks, using financial event annotation as the working example. You’ll prepare labeled data, apply low-rank adaptation (LoRA) or full fine-tuning, and verify and evaluate the exported checkpoints. In this example, both methods raised test accuracy from 54.9% to over 91% after one epoch. Because NVIDIA Nemotron 3 Super produced the reference labels, this is also a recipe for distilling a larger model’s decisions into an 8B decision model. Each training run completed in under two hours on one NVIDIA GB200 NVL72 compute tray. 
Prerequisites 
To prepare the data, train the model, and evaluate its predictions, you need: 
NVIDIA GPUs with BF16 support 
The Nemotron 3.5 Decision checkpoint , including its tokenizer and model code. 
Transformers 5.24.1 with AutoModelForDecision 
Follow the recipe’s setup instructions, then run the tutorial commands from the repository root. The commands use the path variables defined in the recipe. The training commands below launch four GPU processes and use the batch sizes tested on one NVIDIA GB200 NVL72 compute tray. For other hardware, adjust the process count and batch sizes to fit the available memory. DDP LoRA and grouped FSDP2 have different memory requirements; see the recipe’s advanced training controls . 
Financial event tagging data 
The training data comes from a subset of FinHeadlineMix , a synthetic financial-news headline dataset. For details on how the dataset was generated and semantically deduplicated using NVIDIA NeMo Data Designer and NeMo Curator, see Synthetic Data Generation for Financial AI Research with NVIDIA NeMo . 
The 35-event taxonomy builds in part on the financial classification task described in the paper Scaling Laws for Task-Specific LLM Distillation . Categories include Earnings Surprise, Guidance Revision, Credit Rating Action, Cybersecurity Incident, and OTHER. NVIDIA Nemotron 3 Super generated the reference labels used to train and evaluate the model. 
Define and prepare the decision data 
Define the question and event descriptions in taxonomy.json . Each headline provides the context, the event descriptions define the choices, and the reference label identifies the target outcome. 
Prepare the data in two steps: 
Store each headline and reference label as a chat JSONL row. Enclose the label in double brackets, as shown below. 
Run convert_chat.py to convert the chat records into decisions.jsonl . 
The following row shows the chat format: 
{"messages":[{"role":"user","content":"Example Corp acquired Sample Labs."},{"role":"assistant","content":"[[acquisition]]"}]} 
The bundled four-category example shows the file format and lets you follow the workflow with four categories. Reproducing the reported 35-category results also requires the experiment’s taxonomy, selected headlines, and model-generated reference labels. 
Split the data and establish a baseline 
Run split_data.py to create stratified train.jsonl , validation.jsonl , and test.jsonl files. Use the validation set to select training settings. Reserve the test set for the final comparison of pretrained and fine-tuned checkpoints. 
Run evaluate.py on the pretrained checkpoint and validation set with --native-decision . Use the same decision configuration and taxonomy you’ll use for fine-tuning. This establishes the baseline for measuring the effect of adaptation. 
The financial event tagging experiment used 189,990 training headlines, 10,000 validation headlines, and 10,151 test headlines. 
Run LoRA or full fine-tuning 
During fine-tuning, the model learns from labeled headlines by minimizing cross-entropy over the event probabilities. 
Both methods use finetune_fsdp2.py as the entry point. 
Set CHECKPOINT to the pretrained checkpoint, TRAIN_JSONL to the training split, and RUN_ROOT to a writable output directory. 
Choose LoRA or full fine-tuning and run the corresponding command below. The commands use the settings in Table 1; adjust the batch sizes to fit your GPUs. 
Adapt the model with LoRA 
LoRA keeps the base weights frozen and learns low-rank updates to the attention and feed-forward projections. These updates adapt the model to financial event categories while preserving its decision interface. 
In this experiment, learning rate and adapter rank were the key tuning choices. Changing the AdamW beta parameters had little effect. 
Run the following command to fine-tune with LoRA: 
torchrun --standalone --nproc-per-node=4 \
--module scripts.decision_model.finetune_fsdp2 --method lora \
--checkpoint "$CHECKPOINT" --native-decision \
--lora-backend ddp \
--train "$TRAIN_JSONL" --output "$RUN_ROOT/lora" \
--lr 3e-4 --rank 32 --alpha 64 --dropout 0 \
--batch 768 --per-device-batch-size 192 \
--epochs 1 --no-save-best 
Adapt the model with full fine-tuning 
The full fine-tuning configuration below updates the transformer blocks and final normalization layer while keeping the token embeddings and output head frozen. 
Run the following command to use full fine-tuning: 
torchrun --standalone --nproc-per-node=4 \
--module scripts.decision_model.finetune_fsdp2 --method full \
--checkpoint "$CHECKPOINT" --native-decision \
--fsdp-read-schedule grouped \
--train "$TRAIN_JSONL" --output "$RUN_ROOT/full" \
--lr 5e-6 --batch 768 --per-device-batch-size 192 \
--epochs 1 --no-save-best 
Shared training recipe 
Both methods use the same explicit PyTorch training loop with shared training helpers . The reference runs use PyTorch DistributedDataParallel (DDP) for LoRA and a grouped schedule with Fully Sharded Data Parallel version 2 (FSDP2) for full fine-tuning. Table 1 shows the training settings and wall times for the financial event tagging experiment. For longer runs, the recipe also covers validation-based checkpoint selection and resuming FSDP2 training . 

| Setting | LoRA | Full fine-tuning |
|---|---|---|
| Hardware | 1 GB200 NVL72 tray | 1 GB200 NVL72 tray |
| Optimizer steps (1 epoch) | 248 | 248 |
| Learning rate | 3e-4 | 5e-6 |
| Global batch size | 768 | 768 |
| LoRA rank/alpha | 32 / 64 | — |
| Trainer wall time | 1h 56m 44s | 1h 36m 58s | 
Table 1. Training settings and trainer wall times on one NVIDIA GB200 NVL72 compute tray (two GB200 Superchips, four Blackwell GPUs). Both methods complete one epoch in under two hours One epoch covered 189,990 headlines containing 5.1 million tokens of headline text. Including the prompt and 35 class descriptions repeated for each headline, the full training input contained 262.3 million tokens. 
Both methods completed one epoch in under two hours on one NVIDIA GB200 NVL72 compute tray with four NVIDIA Blackwell GPUs. These wall times include model loading, distributed setup, training, and checkpoint export. 
Full fine-tuning’s grouped FSDP2 schedule reuses gathered weights and avoids activation recomputation, trading more GPU memory for less repeated work. LoRA uses less memory but adds adapter matrix operations, so fewer trainable parameters do not necessarily mean faster training. 
Both methods showed a sharp initial decrease in training loss, followed by smaller fluctuations later in the epoch (Figure 1). 
Figure 1. Training cross-entropy over one epoch of 189,990 headlines for LoRA and full fine-tuning, using the same batch settings. The x-axis shows cumulative training examples 
Verify the exported checkpoint 
Training exports a complete Hugging Face checkpoint to last/ , preserving the decision configuration and template. For LoRA runs, the export merges the adapters into the base weights. 
Set METHOD to lora or full, FINETUNED_CHECKPOINT to that run’s last/ directory, and VALIDATION_JSONL to the validation split. 
Run the following command to reload the exported checkpoint and check readout consistency on one input record. 
CUDA_VISIBLE_DEVICES=0 python -m \
scripts.decision_model.validate_checkpoint \
--checkpoint "$FINETUNED_CHECKPOINT" \
--data "$VALIDATION_JSONL" --method "$METHOD" --native-decision 
The validator checks readout consistency; evaluate predictions on the test set next. 
Evaluate and inspect the results 
Run evaluate.py with --native-decision on the same reserved test set for the pretrained checkpoint and each fine-tuned checkpoint, matching the training decision configuration. 
Run score.py with the same taxonomy to score each set of predictions and produce score.json and score.md alongside predictions.jsonl and run.json . 
Compare the pretrained and fine-tuned results using the metrics in Table 2. 
Accuracy and macro F1 measure agreement with the reference labels. Class imbalance makes macro F1 useful alongside accuracy because it weights each event type equally. Negative log-likelihood (NLL) penalizes confident errors, while expected calibration error (ECE) measures how closely confidence matches accuracy. Lower NLL and ECE are better. All reported scores were measured on the test set against the reference labels. 

| Version | Accuracy | Macro F1 | NLL | ECE |
|---|---|---|---|---|
| Pretrained checkpoint (frozen) | 54.90% | 54.96% | 2.9196 | 39.91% |
| After LoRA fine-tuning | 91.80% | 80.92% | 0.2067 | 0.54% |
| After full fine-tuning | 91.63% | 81.35% | 0.2080 | 0.48% | 
Table 2. Single-run accuracy, macro F1, NLL, and ECE on the complete 10,151-example test set before and after domain fine-tuning In this experiment, one epoch of fine-tuning raised accuracy from 54.90% to 91.80% with LoRA and 91.63% with full fine-tuning. Macro F1 rose from 54.96% to 80.92% and 81.35%, respectively. Fine-tuning also brought confidence closer to accuracy, cutting test-set ECE from 39.91% to 0.54% with LoRA and 0.48% with full fine-tuning. ECE was calculated using the same probability processing as inference. These scores measure agreement with the model-generated reference labels on the held-out test set. Figure 2 shows the accuracy gains after fine-tuning. 
Figure 2. Accuracy on the 10,151-example financial event test set. Light green shows the pretrained Nemotron 3.5 Decision 8B checkpoint; darker green shows the gain after one epoch of fine-tuning 
Get started 
Apply the open-source fine-tuning recipe to FinHeadlineMix with your own taxonomy and labels. 
If you prefer to use the NeMo framework, see the NeMo AutoModel post-training recipe . 
Apply the workflow to other quantitative research decisions, including document relevance, sentiment, stance classification, and annotation across alternative-data sources. Define the task’s context, question, candidate outcomes, and labeled examples, then compare the base and adapted models on representative held-out data. 
Nemotron 3.5 Decision: model checkpoint and model card . 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Data Science | General | NeMo | Nemotron | Intermediate Technical | Tutorial | Financial Services 

About the Authors 

About Lavinia Ghita 
Lavinia is a solutions architect manager at NVIDIA, leading the EMEA technical team for the Financial Services Industry (FSI). Her work focuses on large‑scale AI systems, with emphasis on distillation methods, domain-adaption techniques and model compression methods for efficient AI pipelines. Her research also covers foundation‑model architectures for time‑series analysis and the development of general methods for modeling structure and latent dynamics in temporal processes. Prior to NVIDIA, Lavinia worked on research and applications in this space at a quantitative hedge fund and in big tech. She holds advanced degrees in Mathematics from the École Polytechnique Fédérale de Lausanne (EPFL). View all posts by Lavinia Ghita 

About Dhruv Desai 
Dhruv Desai is a senior solutions architect at NVIDIA, focusing on capital markets. His background spans quantitative finance and applied ML/AI research. Before NVIDIA, he worked as a Data Scientist at BlackRock, where he led research on trading-liquidity algorithms and risk management frameworks for AI models, following his role as a Senior Machine Learning Engineer at Vanguard, building end-to-end AI solutions. He holds a Master’s degree in Electrical Engineering from the University of Pennsylvania and has authored multiple peer-reviewed publications. View all posts by Dhruv Desai 

Comments
