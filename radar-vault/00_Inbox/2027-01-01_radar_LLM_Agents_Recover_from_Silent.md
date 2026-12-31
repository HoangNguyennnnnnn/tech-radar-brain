---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47719
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# LLM Agents Recover from Silent Tool Failures When Told or When They Know Better

> Nguồn: https://arxiv.org/abs/2612.47719 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.47719v1 Announce Type: cross 
Abstract: LLM agents act on what their tools return, and a tool can fail silently: it returns a wrong value in its normal format. An agent that recovers may have found another route to the value, or the model may already have memorized the answer. We show that this parametric knowledge can make agents look better at recovery than they are. We use fault injection to plant silent failures in ToolHop's multi-step tool-use tasks and in a fictional copy in which every name is invented. We make later tools accept wrong values, such as supplying a birth year for the wrong film star. With a named backup tool and no message, three models together succeed in 45% of the real runs versus 6% of the fictional runs. Without failures, success is 88% on real tasks and 82% on fictional tasks. The difference in success without a message shrinks when later tools expose the failure. Agents can recover on the fictional copy: when a short message, a flag, tells them which result is wrong, they win back most of the lost success. A flag does the same in ALFWorld household tasks and HotpotQA search, but wins back little in ToolMaze when a retry does not work. Error recovery in tool use should therefore be tested on tasks the model cannot answer from memory, as with tools that serve private or recent data. We release the fictional tasks, the code that builds them and all ToolHop runs.
