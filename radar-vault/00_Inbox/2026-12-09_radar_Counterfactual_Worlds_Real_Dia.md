---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.03674
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Counterfactual Worlds, Real Diagnosis: Training Diagnostic LLMs with Data Flywheels, Causal Weakness Mining, and Stage-Localized RL

> Nguồn: https://arxiv.org/abs/2608.03674 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2608.03674v2 Announce Type: replace 
Abstract: Causal diagnostic models must justify how their conclusions follow from the evidence because diagnoses guide repairs and treatments. Sensitive data and latency constraints also favor local deployment. Training a locally deployable LLM is difficult, however: serious cases are scarce, records rarely contain reasoning paths, and data from one configuration transfer poorly to another. We present DiagLoop, which turns codified physical relations or clinical guidelines, authored once per mechanism family, into supervision beyond recorded cases. A training-only teacher proposes counterfactual worlds by varying causes, contexts, and observations, while a separate hybrid checker decides which worlds are admissible. A student model then answers each world through symptom abstraction, causal-chain construction, and root-cause attribution. Criteria attached to these stages locate the student's earliest failure; for a nonterminal failure, a bounded repair probes the model's downstream competence, and the resulting weakness profile routes subsequent generation. Stage-localized reinforcement learning rewards only the model-generated continuation, while replay and preservation limit forgetting. The same stage criteria govern admission, attribution, reward, and regeneration through operationally separate checks that the proposer never performs. Trained only on synthesized scenarios and without case-level expert reasoning annotations, the resulting 8B model improves strict path correctness by 11.6 and 5.5 points over the strongest conventional baseline across eight LBNL HVAC configurations and ten disease categories, and by 3.9 and 2.3 points over a deranged-routing control. It also exceeds the evaluated proprietary references in path correctness in both domains, even when those references receive few-shot examples or the specification in context.
