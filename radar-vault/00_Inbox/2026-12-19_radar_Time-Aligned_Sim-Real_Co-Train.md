---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27965
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Time-Aligned Sim-Real Co-Training and Guarded Execution for Dual-Arm Manipulation

> Nguồn: https://arxiv.org/abs/2612.27965 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27965v1 Announce Type: new 
Abstract: We present PeaceVLA, our entry to the final phase of RoboSynChallenge 2026. It is a single multitask $\pi_{0.5}$ policy for the ten bimanual tasks, trained jointly on synthetic and real demonstrations, with three changes to the released baseline. First, we add 13,082 scripted expert episodes to the 10,000 released ones, with wider randomization that stays fixed within an episode. A randomization profile is accepted only if the experts keep their success rate on the official evaluation seeds. Second, the 600 real demonstrations are mapped onto the time base of the synthetic data, compressed twofold and sampled as often as synthetic data. Four training seeds are then averaged in weight space. Third, a guard layer resamples, blends and limits every action chunk and recovers from stalls. In the official preliminary evaluation, our preliminary model, trained on synthetic data alone, ranked 6th of 47 teams with 56.3% success and a score of 48.8. With the organisers' code and seeds on an RTX 5090, this model reaches 66.4% and the final model 68.4% (684 of 1,000 episodes). Joint training also lowers the action error on withheld real demonstrations from 0.091 to 0.013 rad. In the final evaluation on the physical robot, PeaceVLA succeeds in 54 of 200 trials (27.0%) and ranks 8th of 19 finalists. It reaches the highest success of all teams on drawer open and place (85%), while water pouring and item assembly remain unsolved. Code is available at https://github.com/peacelwh/robosyn_team_submission.
