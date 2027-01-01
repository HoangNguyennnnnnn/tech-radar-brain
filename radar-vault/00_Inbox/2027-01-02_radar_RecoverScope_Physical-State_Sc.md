---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.49571
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# RecoverScope: Physical-State Scoped Skill Recovery for Robot-Use Agents

> Nguồn: https://arxiv.org/abs/2612.49571 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.49571v1 Announce Type: new 
Abstract: Vision-language models (VLMs) can control manipulators without demonstrations by grounding objects and invoking motion primitives, yet first-attempt grasps fail frequently due to depth noise, collisions, and occlusion. Fixed retries rarely rescue misaligned grasps, while online VLM repair substantially increases inference latency and token overhead and often causes harmful edits. We propose RecoverScope, a two-stage recovery framework for frozen off-the-shelf VLMs requiring zero target-task demonstrations or fine-tuning. Offline on three development tasks, paired replay runs each candidate skill alongside default retry from matched failure checkpoints, fits a 4D observable physical state scope over effective rescue states, prunes harmful regions, and freezes a compact skill library. Online, a tri-state verifier triggers recovery on confirmed misses or cost-gated unresolved grasps, invoking the highest-ranked matching skill with zero online VLM repair or falling back to default retry when no scope matches. On 10 unseen RoboCasa tasks under Qwen3.8-27B, RecoverScope reduces execution time by 29.6 percent and token usage by 50.2 percent over online VLM repair while improving success, and more than doubles the success rate of HexaShell at 2.4 times faster execution. Transferred without retraining to Qwen4, the same frozen library reaches 40.0 percent success on seven open-top tasks, outperforming fixed retry at 29.3 percent, online repair at 35.7 percent, and pi 0.5 at 35.0 percent, while completing 40 of 45 zero-shot trials on a real Franka Panda robot. Code and videos will be available at [https://github.com/Jq-F/RecoverScope].
