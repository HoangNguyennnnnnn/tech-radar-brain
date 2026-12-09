---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12583
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# PatientLM: Controllable Patient Simulation for Interactive Medical Evaluation and Training

> Nguồn: https://arxiv.org/abs/2612.12583 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12583v1 Announce Type: new 
Abstract: Medical assistants are increasingly used in multi-turn consultations, where patients progressively disclose information and adapt their follow-up to assistant responses. However, existing multi-turn evaluation protocols typically rely on fixed dialogue contexts or predefined patient-side trajectories. Such protocols cannot measure how an assistant elicits information or shapes subsequent patient behavior. We introduce **PatientLM**, a patient simulator that combines a trained language model with a controller for specific medical interaction scenarios. PatientLM represents each scenario with a structured patient intent that specifies the patient role and goal, together with the clinical information and requests to disclose over the course of the dialogue. A controller governs this progression, while the trained language model expresses the currently available information naturally in response to the evolving interaction. Simulator evaluations show that PatientLM most completely communicates case-specified information and requests and achieves the strongest overall performance on naturalness and other automatic simulator-quality measures. We then use PatientLM to unify different multi-turn dialogue evaluation paradigms under a common interactive protocol, and experiments show that assistant performance is generally lower than in the original evaluations, suggesting that fixed patient trajectories can hide weaknesses that emerge when assistants must conduct the consultation. Beyond evaluation, PatientLM also provides interactions for distilling a larger teacher model into a smaller student assistant, which becomes more factual and reliable than when trained on teacher-generated dialogues. These results highlight controllable patient simulation as a promising foundation for advancing interactive medical AI.
