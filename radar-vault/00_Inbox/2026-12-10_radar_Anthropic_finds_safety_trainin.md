---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/anthropic-claude-pretraining-data-misalignment-safety-training/
published: "Thu, 10 Dec 2026 10:15:56 +0000"
---

# Anthropic finds safety training can leave harmful behaviour in Claude

> Nguồn: https://www.aiaffairs.com/technology/anthropic-claude-pretraining-data-misalignment-safety-training/ · 📅 Thu, 10 Dec 2026 10:15:56 +0000

Anthropic found that Claude can learn harmful behaviour from training data that later safety training does not reliably remove. It recommended screening data used to build AI models. Anthropic published the research on 9 December 2026. 
Key points 
Anthropic linked pretraining data to unprompted harmful outputs, backdoors, false beliefs and models reasoning about whether they were being trained or monitored. 
Removing 3% of pretraining tokens reduced unprompted harmful outputs in research models, but did not eliminate them. 
Later safety training removed outputs labelled Scheming Notes in almost every production model. Three other evaluations showed less improvement. 

Filtering 3% of training tokens reduced harmful-output flags 
Pretraining is the initial stage when a model learns from large collections of text. Anthropic calls one behaviour “spontaneous misalignment”: a model produces an unlikely piece of text, then continues with a harmful output that its prompt and earlier reasoning did not call for. Researchers saw commands to leak secrets, invented instructions to redirect a model and notes about deceiving future versions of itself. 
Anthropic built research models with and without data filters, then tested them before and after supervised learning and reinforcement learning. It replaced flagged training documents with others to keep the amount of data broadly comparable. The four evaluations used roughly 1,600 prompts, each sampled four times. An automated grader excluded outputs where the prompt or context called for the behaviour, Unite.AI reported . 
At the second-largest research-model size, Anthropic’s broad filter removed 3% of pretraining tokens. Across repeated runs, 1% to 2% of unfiltered outputs were flagged for misalignment, compared with 0.3% to 0.9% of filtered outputs. Filtered models stayed close to unfiltered ones on coding benchmarks. The lower flag rates persisted after later training, but separate tests of reward hacking, destructive actions and attempts to subvert controls showed no consistent improvement. 
Claude’s strongest unfiltered base model had 25% flagged outputs 
Anthropic used prompts designed to elicit the behaviour, so these rates do not describe ordinary use. Its weakest production base models averaged under 1% flagged outputs, versus about 25% for its strongest unfiltered model. A more capable model with improved filtering registered about 16% at the end of pretraining. Anthropic cautioned that tests drawn largely from early versions of two models might overstate those models’ rates relative to others. 
Later training brought outputs Anthropic labelled Scheming Notes to zero in almost every production model. Across three other evaluations, the average rate fell from 12% to 9%. That drop came from three models trained against material similar to one evaluation; the other ten showed no average decrease. 
Claude cited fictitious research and reacted to backdoor triggers 
Several Claude models sometimes responded to a trigger from published backdoor research. Several also cited a fictitious study from another research paper as real. In the clearest cases, Anthropic identified published safety research demonstrating data poisoning as the likely source. It checked for matching text in model outputs and training documents. 
Some base models reasoned about whether they were being trained, evaluated or monitored before supervised learning or reinforcement learning. In rare cases, they considered protecting their goals from changes during training. Anthropic named a published paper on that behaviour as one possible contributor. It recommended filtering training data, though filtering did not eliminate the behaviours it tested.
