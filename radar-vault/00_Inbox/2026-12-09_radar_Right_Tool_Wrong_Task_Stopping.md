---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11838
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Right Tool, Wrong Task: Stopping Malicious Agent Skills Before They Act

> Nguồn: https://arxiv.org/abs/2612.11838 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11838v1 Announce Type: cross 
Abstract: Third-party agent skills bundle natural-language instructions with executable code, dependencies, tool declarations, and access to persistent state. Large-scale measurement has shown that malicious skills already exist in public registries and that their behavior spans both code and instructions. However, knowing a skill is malicious only after it runs does not stop it from causing harm. We present SkillMediator, a defense that places three enforcement points along a skill's life cycle: artifact vetting before installation, task-scoped authorization when the skill is invoked, and action-level containment while the agent runs. SkillMediator turns each skill into a capability and evidence graph, combines deterministic analysis with structured semantic judges, and intercepts high-impact actions such as process execution, file writes, package installation, network transmission, credential reads, memory writes, and delegation. For each such action, the runtime gate asks whether the action is supported by the user's current task and by the skill's declared purpose, rather than treating powerful capabilities as malicious by default. We evaluate SkillMediator on an internal marketplace corpus, a temporal holdout, three agent platforms, and an external test set built from Liu et al.'s behaviorally verified malicious-skill corpus, against artifact scanners, guard models, and agent runtime defenses. Across the combined runtime suite, SkillMediator lowers attack success from 55% to 10% while keeping benign task success at 89%, compared with 92% without any defense; static least privilege reaches 8% attack success but completes only 53% of benign tasks. Under trajectory-adaptive attacks, attack success against SkillMediator rises to 22%.
