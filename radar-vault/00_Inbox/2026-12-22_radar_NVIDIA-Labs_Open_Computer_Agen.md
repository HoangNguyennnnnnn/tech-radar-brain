---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29645
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use

> Nguồn: https://arxiv.org/abs/2612.29645 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29645v1 Announce Type: new 
Abstract: Computer-use agents operate a machine through its graphical interface, browser, and shell, which lets them complete workflows that no application API exposes. Such an agent acts with a user's authority while it reads content that anyone may have written, so the central security question is whether it can complete an authorized task while controls outside the model keep its effects within the task's scope. We present NVIDIA-Labs Open Computer Agent (NOCA), an open-source research framework for studying secure computer use. NOCA separates proposal from authority: models propose plans, actions, and completion assessments, while a task runtime outside the model decides which proposals take effect, maintains the task state, and determines when the task is complete. NOCA (1) divides authority across agent, host, and target, running the agent in an OpenShell sandbox with provider and tool credentials kept on the host and reaching the target only through authenticated controllers; (2) completes a task only when each requirement cites an eligible recorded observation and no action has an unresolved outcome; and (3) binds each graphical action to the observation it was chosen from, records in-flight actions before dispatch, and reconciles uncertain effects after an interruption instead of replaying them. We also describe how secure computer use can be measured with controls and evaluation outside the authority of the agent under test. NOCA reaches 90.8% mean partial credit on the updated 360-task OSWorld 1.0 suite. On OSWorld 2.1 it ranks first by mean partial score (83.0%) among the leaderboard entries we reviewed, with 44.4% full success on 108 tasks. On MyPCBench and WeaveBench it scores higher than each leaderboard entry that uses the same model with a different harness, and it passes 76.4% of the WebArena-Verified tasks it ran.
