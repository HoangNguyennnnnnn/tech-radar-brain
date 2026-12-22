---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/reflection-gates-beam-2-base-weights-trusted-access/
published: "Tue, 22 Dec 2026 08:30:57 +0000"
---

# Reflection gates Beam 2.0 Base weights for model builders

> Nguồn: https://www.aiaffairs.com/technology/reflection-gates-beam-2-base-weights-trusted-access/ · 📅 Tue, 22 Dec 2026 08:30:57 +0000

On 21 December, Reflection AI opened applications for companies to customise its 839-billion-parameter Beam 2.0 Base model and own the resulting weights. Access for approved applicants depends on Beam 2.0 being complete and passing its required safety reviews, Unite.AI reported . 
Key points 
Reflection’s Trusted Access Program offers Beam 2.0 Base weights under a proprietary licence. 
Reflection says customers own weights they post-train from the base. 
Reflection reports 2.03x better pretraining compute efficiency for Beam 2.0 Base than Beam 1.0 Base on its validation measure. 

Beam 2.0 Base uses a proprietary licence 
Reflection released Beam 1.0 in October with weights available under Apache 2.0 . Beam 2.0 Base weights are available only through the Trusted Access Program, under a proprietary licence. Reflection says openly releasing the base model poses safety risks because it has not yet been trained to follow instructions reliably, VentureBeat reported . 
A base model needs further training to follow instructions reliably. Reflection says teams able to do that work can add proprietary, domain-specific data before post-training; adding it is harder once the model is finished. Customers own their post-trained weights, and Reflection says it does not claim ownership of their specialised derivative models. 
Beam 2.0 Base activates 39 billion per token 
Beam 2.0 Base has 839 billion parameters. Its sparse mixture-of-experts design uses components containing 39 billion parameters for each token, rather than the whole model. Reflection pretrained it on 31 trillion tokens at a 32K context length using its Nvidia GB300 cluster. 
Beam 2.0 Base scored 0.3823 bits per byte on Reflection’s validation measure, compared with 0.3990 for Beam 1.0 Base. Bits per byte measures prediction error; lower is better. Reflection tested on private code repositories kept out of training, papers posted after November 2026 and recent web essays. It says the results show a 2.03x improvement in pretraining compute efficiency. Reflection also says multi-token prediction, which prepares several possible next tokens at once, speeds up reinforcement-learning and inference rollouts by 30% to 50%. Rollouts are sequences of model outputs used in those processes. 
Reflection screens Beam 2.0 Base applicants 
Reflection asks applicants where they would access the model, whether sanctions or export controls apply to them, and about embargoed destinations and ties to government, military, intelligence or law enforcement. Sanctions restrict dealings with certain countries or people; export controls restrict where technology can be sent or accessed. Joining the Trusted Access Program does not grant model access, Unite.AI reported. 
Reflection’s Open Safety Framework requires a documented safety case, a written account of why deployment is safe. Critical findings involving biological or chemical weapons can pause release until addressed. A critical loss-of-control finding also suspends internal use of the affected checkpoint, a saved version of the model, Unite.AI reported. 
Reflection plans to release the finished, post-trained Beam 2.0 under a permissive licence such as Apache 2.0 in early 2027, subject to safety reviews.
