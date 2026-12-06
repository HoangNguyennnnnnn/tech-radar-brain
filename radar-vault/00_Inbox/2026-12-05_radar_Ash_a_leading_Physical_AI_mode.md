---
confidence: low
created: 2026-12-05
published: Fri, 04 Dec 2026 15:30:06 GMT
source: https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Ash: a leading Physical AI model built for the edge

> Nguồn: https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model · 📅 Fri, 04 Dec 2026 15:30:06 GMT

Back to Articles 
Ash: a leading Physical AI model built for the edge 
Team Article Published
December 4, 2026 

Upvote 21 

Antonio Tiene AntonioTN 

MultiverseComputingCAI 

Ander Alvarez Sanz ander-alvarez 

MultiverseComputingCAI 

Alessandro Genuardi AlexDGenu 

MultiverseComputingCAI 

Oliver Wirjadi oliverwirjadi 

MultiverseComputingCAI 

Bakbergen Ryskulov bryskulov-mc 

MultiverseComputingCAI 

While a robot's low-level controls run on board, the AI models driving them often can't. Vision-Language-Action models (VLAs) are currently the standard for this kind of task, effectively being the "brain" of the robot. All of these compete for computing and memory on a board already busy enough running the controller's stack (movement, perception, energy management etc.). The cloud is the usual workaround, but it ties every decision to a network link that adds delay and can drop out. Our solution? Ash, a compact VLA built by applying our CompactifAI technology to π0.5, one of the leading open-source robotic models pioneered by Physical Intelligence. It comes in two versions, Ash-Droid and Ash-Libero, both about 60% smaller than the original. Each scores higher on public benchmarks and runs in 40-50% less time with half the memory. Most importantly, it fits on an off-the-shelf edge computer, where the original, as released, runs out of memory. 
Models: Ash-Droid and Ash-Libero . 
At a glance 

| | π0.5, original | Ash-Droid | Ash-Libero |
|---|---|---|---|
| Role | | Generalist, real-robot data | Specialist, simulated tabletop |
| Parameters | 3.62B | 1.51B (58.3% fewer) | 1.46B (59.7% fewer) |
| Weights file | 7.47 GB | 3.02 GB | 2.92 GB |
| MolmoSpaces | 20.5% | 30.8% | |
| RoboLab | 30.6% | 41.8% | |
| LIBERO-PRO | 53.7% | | 58.1% |
| Latency, NVIDIA H200 | 30.2 ms and 26.1 ms | 17.1 ms | 15.6 ms |
| Latency, NVIDIA RTX 5080 | 53.6 ms and 50.7 ms | 25.7 ms | 24.2 ms |
| Latency, Jetson Orin Nano Super, 8 GB | Did not fit* | 230 ms | 221 ms |
| Latency, Raspberry Pi 5, 8 GB, INT8 | 16.9 s | 7.1 s (2.4× faster) | |
| Peak memory, NVIDIA H200 | 7.3 GB | 3.6 GB | 3.7 GB |
| Peak memory, NVIDIA RTX 5080 | 7.0 GB | 3.3 GB | 3.4 GB | 

* With stock PyTorch and TensorRT on JetPack 6.2.1, at full precision. See the speed section for details. 
Benchmark scores are from our own runs of both models. The parameter count of π0.5 is that of its released checkpoint. Latency is with TensorRT; where the original has two values, they are its DROID and LIBERO versions. 
A robot carries its model with it 
A language model can live in a data center. A robot model usually cannot. It has to answer several times per second, on the computer inside the robot, next to the cameras and the motors. 
The best open robot models were built on large GPUs. π0.5, released by Physical Intelligence, has 3.62 billion parameters in its released checkpoint. That is a lot to fit on embedded hardware, and every parameter costs memory and time in the control loop. 
Making the model smaller is the obvious answer. So we set ourselves three questions. Can the model lose more than half its size and keep its behaviour? Once it is small, can it still be trained to do better? And what does the smaller model buy on real hardware? 
Terms used in this post. A vision-language-action model (VLA) takes camera images and a written instruction and outputs robot movements. Task success is the share of attempts in which the robot completes the task. A decision is one run of the model, which produces a short sequence of movements. The frontier in our charts is the best score available at each model size. 
What we did 
We used CompactifAI, the technology behind our compact language models, and applied it to a robot model for the first time in public. 
The work has four steps: 
Analyse. A tensor-network analysis of the original model shows which parts of the network carry its behaviour and how far each part can be reduced. 
Compress. The model is compressed using CompactifAI by Multiverse Computing with a combination of techniques chosen per component. 
Heal. The compressed model is retrained with the full-size model as its teacher, until it reproduces the teacher's behaviour. 
Fine-tune. This is what makes Ash more than a smaller copy. A compact model is cheap to train, so we fine-tuned it on data chosen for the weaknesses the original shows. 
We did this twice, starting from two versions of π0.5 published by Physical Intelligence. The DROID version is a generalist, trained on real-robot data from many labs, scenes and objects. The LIBERO version is a specialist: it was fine-tuned on 40 tasks set on one simulated tabletop. Ash-Droid and Ash-Libero inherit those roles, and each is tested where its role is put under pressure. 
Ash-Droid: the generalist that outperforms much larger competitors on MolmoSpaces 
MolmoSpaces, a public benchmark from the Allen Institute for AI, puts a robot arm in simulated houses with objects and camera views the model was not built for, and asks it to pick, place, open and close. 
Its leaderboard separates models that trained on MolmoSpaces data from models that did not. Ash-Droid never saw MolmoSpaces data, so it competes in the second group, with the original π0.5 ( pi05_droid_jointpos ). We compressed that checkpoint, then fine-tuned the compact model on DROID real-robot data and on open simulation data outside both test benchmarks. 
MolmoSpaces, mean of 9 tasks: 30.8% for Ash-Droid (1.51B parameters), 20.5% for the original π0.5 DROID (3.62B). That is 10 points above the original, at 42% of the size (95% interval +9.1 to +11.4), and ahead on every one of the nine tasks. 
Most of the gain over the original comes from training data rather than from compression. For reference, pi05_droid_jointpos_polaris , PI's full-size π0.5 DROID further trained on simulated PolaRiS data, which we used as a teacher for Ash-Droid, scores 29.9% in our harness. Ash-Droid matches it at 42% of the size. 

Figure 1. Model size against mean success on the 9 MolmoSpaces tasks, for models that do not use MolmoSpaces data and state their size. Other models are from the MolmoSpaces leaderboard. Three entries that pair a Gemini planner with a policy do not state a size and are not shown, and entries scoring below the original π0.5 are not all shown. 
Among models that did not train on MolmoSpaces data, nothing smaller than 4 billion parameters scores higher. Ash-Droid is also ahead of three models of about 5 billion parameters, more than three times its size. 

Figure 2. Success rate per task against the original π0.5 DROID, both models run by us with the official benchmark code. Ash-Droid is ahead on all nine, most of all on picking in standard scenes, where it more than doubles the original. 
We also tested Ash-Droid on RoboLab , NVIDIA's public Isaac Sim benchmark of 120 tabletop manipulation tasks across more than 300 objects (10 episodes per task, 1,200 in total), covering visual, spatial and multi-step skills on the DROID robot arm without training in RoboLab. 
RoboLab, 120 tasks: 41.8% success rate for Ash-Droid (1.51B parameters), 30.6% for the original π0.5 DROID (3.62B). That is 11.2 points above the original, at 42% of the size (95% interval +7.6 to +15.1), and ahead across simple (43.6% vs 33.6%), moderate (43.1% vs 30.8%) and complex tasks (32.4% vs 18.9%). 
On the public RoboLab leaderboard, which ranks policies by success rate (the share of the 1,200 episodes completed, with a 95% Clopper-Pearson interval), the original π0.5 is listed at 28.0% (25.5–30.6%). Ash-Droid's 41.8% (39.0–44.7%), measured the same way, would place it eighth of 21 entries. Among vision-language-action models, only BiMind v0.5 (8B, 49.2%) scores higher; Ash-Droid is ahead of every other VLA, including HiDream-O1-Embodied (6B, 39.9%) and BiMind v0.1 (7B, 33.3%), at a quarter of their size. It is also ahead of larger world-model policies such as NVIDIA's Cosmos3-Nano-Policy (16B, 36.8%) and DreamZero (14B, 25.7%). 
Ash-Libero: the specialist holds up better when the scene changes 
LIBERO-PRO takes the standard LIBERO tasks and changes one thing at a time: the objects, where they are, the instruction, what is asked, or the environment. It was designed to show how much a model has memorised its training scenes. Most models, π0.5 included, lose a lot when objects are simply moved. 
We ran the original and Ash-Libero ourselves, with the official code and identical settings, on 10,000 episodes each. 
LIBERO-PRO, mean of 20 suites: 58.1% for Ash-Libero (1.46B parameters), 53.7% for the original (3.62B). That is 4.4 points above the original, at 40% of the size. The difference is outside the noise of the evaluation: its 95% interval runs from +3.4 to +5.4 points. 

Figure 3. Success rate by kind of change, each bar the mean of four LIBERO suites. The two columns marked * are run with the original instruction, as the official protocol does, so they do not measure rewording or new tasks. 
* The task column uses the original instruction while the goal changes, so near-zero scores are expected for any model. 
Compression and healing alone matched the original (53.9% against 53.7%), and fine-tuning the compact model on task variations took it to 58.1%. The improvements are mostly on two types of changes introduced by LIBERO-PRO: when objects are moved, success goes from 26.9% to 39.0%, and when the environment changes, from 56.5% to 66.9%. On the other three kinds of change the two models are level. 

Figure 4. Model size against LIBERO-PRO score. Scores of other models are from vlaleaderboard.com. Models marked * are scored on 16 of the 20 suites. The two agentic systems on the right use a different protocol and are not directly comparable. 
Half the time, half the memory, and it fits on the edge 
The third question is the one that motivated the work: what does the smaller model buy on real hardware? We measured both Ash models and both originals on three machines: a data center GPU, a desktop GPU, and an NVIDIA Jetson Orin Nano Super, a small 8 GB computer of the kind that goes inside a robot. 
NVIDIA Jetson Orin Nano Super, 8 GB: with stock PyTorch and TensorRT, the original did not fit. Both Ash models run. At full precision, the original π0.5 ran out of memory in both PyTorch and TensorRT. Ash-Droid takes 230 ms per decision and Ash-Libero 221 ms with TensorRT, in about 2.9 GB of memory. The whole board draws about 21 W, so each decision costs about 5 joules. 
Every number below is for one decision at batch size 1: copying two 224×224 camera images and a 64-token instruction, running 10 denoising steps, and returning an action chunk (15 steps for DROID, 10 for LIBERO). All models run in bfloat16 without quantization, both as eager PyTorch (without torch.compile ) and as TensorRT with CUDA graphs. We report the median. 

| Hardware | Model | PyTorch (eager bf16) | TensorRT (CUDA graph) | Peak memory |
|---|---|---|---|---|
| NVIDIA H200 | π0.5 (DROID) | 188.3 ms | 30.2 ms | 7.3 GB |
| NVIDIA H200 | Ash-Droid | 114.9 ms (39% lower) | 17.1 ms (43% lower) | 3.6 GB |
| NVIDIA H200 | π0.5 (LIBERO) | 181.7 ms | 26.1 ms | 7.3 GB |
| NVIDIA H200 | Ash-Libero | 113.4 ms (38% lower) | 15.6 ms (40% lower) | 3.7 GB |
| NVIDIA RTX 5080, 16 GB | π0.5 (DROID) | 128.5 ms | 53.6 ms | 7.0 GB |
| NVIDIA RTX 5080, 16 GB | Ash-Droid | 77.4 ms (40% lower) | 25.7 ms (52% lower) | 3.3 GB |
| NVIDIA RTX 5080, 16 GB | π0.5 (LIBERO) | 128.9 ms | 50.7 ms | 7.0 GB |
| NVIDIA RTX 5080, 16 GB | Ash-Libero | 74.8 ms (42% lower) | 24.2 ms (52% lower) | 3.4 GB |
| Jetson Orin Nano Super, 8 GB | π0.5, either version | Did not fit* | Did not fit* | |
| Jetson Orin Nano Super, 8 GB | Ash-Droid | 848 ms | 230 ms | About 2.9 GB |
| Jetson Orin Nano Super, 8 GB | Ash-Libero | 810 ms | 221 ms | About 2.9 GB | 

* On JetPack 6.2.1 the original π0.5 ran out of the board's 8 GB of memory at full precision, both in stock PyTorch and in TensorRT (10.3, with the same engine setup we use for Ash). PyTorch's team reports the same for eager PyTorch, and has since run π0.5 on this board with a custom pipeline: JetPack 7.2.1, TensorRT 11 and ExecuTorch, with the model split into separately built programs that share GPU memory. They report about 450 ms and 5.4 GB for a 50-action chunk ( PyTorch blog ). Their software and settings differ from ours, so the numbers are not directly comparable. 
Median latency per decision; peak GPU memory is measured with TensorRT. H200 and RTX 5080 figures are the mean of 3 runs of 300 timed decisions (after 40 warm-up calls); Jetson figures use 100 timed decisions (after 20 warm-up calls), verified over a 330 s continuous run at 21.3-21.8 W whole-board power ( MAXN_SUPER ). Software: H200 - Driver 595.112.07, CUDA 12.6, PyTorch 2.7.1, TensorRT 10.9.0.34; RTX 5080 - Driver 615.71.09, CUDA 12.8, PyTorch 2.7.1, TensorRT 10.9.0.34; Jetson Orin Nano Super 8 GB - JetPack 6.2.1 (L4T R36.4.7), CUDA 12.6, PyTorch 2.10.0, TensorRT 10.3.0.30. 
Where both models run, Ash takes about 40% less time on the data center GPU and about half the time on the desktop GPU with TensorRT. Peak memory is halved on both. 
On the edge board both Ash models run at about four decisions per second, with TensorRT and no quantization. On a Raspberry Pi 5 with no accelerator, the original does not fit in fp32. With the same INT8 + SmoothQuant quantization applied to both, Ash-Droid takes 7.1 s per decision against 16.9 s for the original, 2.4× faster, using 3.8 GB of memory against 5.3 GB. 

Figure 5. Decisions completed in the same 206 ms on an NVIDIA RTX 5080 with TensorRT: 8 for Ash-Droid, 3.8 for the original. 
How we measured 
Same harness for both sides. Every comparison with π0.5 uses our own run of the corresponding original checkpoint ( pi05_libero or pi05_droid_jointpos ), with the same code and settings as for Ash. In our runs the original scores 53.7% on LIBERO-PRO (public entry 53.0%), 20.5% on MolmoSpaces (where the 17.8% public entry runs standard pi05_droid through AI2's wrapper), and 30.6% on RoboLab (public entry 28.0%). Other models in the charts are taken from the public leaderboards for context. 
Public benchmarks, official code. LIBERO-PRO has 20 suites of 500 episodes. MolmoSpaces has nine tasks in its default leaderboard view, with about 1,000 episodes each: Pick, Pick classic, Pick filament, Pick with randomized cameras, Pick and Place, Next-To, Color, Open and Close. RoboLab has 120 manipulation tasks in NVIDIA Isaac Sim, with 10 episodes per task. 
Like with like. On MolmoSpaces, Ash-Droid is compared only with models that did not train on MolmoSpaces data, the split the leaderboard makes itself. Both Ash models were fine-tuned after compression; the data is listed in the model card. Neither Ash-Droid nor the original trained on MolmoSpaces or RoboLab data. 
Intervals, and a second team. Differences are reported with 95% intervals. The LIBERO-PRO result was also reproduced by a second team inside Multiverse with a separate evaluation setup: 58.3% against 54.0%. 
Scope of these results 
Simulation benchmarks. All task-success results come from public simulated benchmarks. A controlled comparison of success rates on a physical robot is the next step. 
Our own runs. Ash and the original were run by us with the official code. Scores of other models are taken from the public leaderboards. 
Standard deployment. GPU and Jetson speed and memory are measured without quantization. Only the Raspberry Pi results use INT8 with SmoothQuant, applied the same way to both models. 
Checkpoint selection. Final post-training checkpoints and training settings were selected using benchmark evaluations rather than a separate held-out benchmark. 
What can you do with it? 
Ash is your compact robot brain: use it out of the box on a DROID or LIBERO friendly setup, or fine-tune it for your own hardware, such as the SO-101 we tested it on, and run it locally on edge GPUs, or even a Raspberry Pi! 
Where to find the models 
Both models are on Hugging Face: Ash-Droid and Ash-Libero . 
They are free for any use, including commercial use, for organisations with annual revenue below USD 20 million. Above that, they are free for non-commercial use, and a commercial license is available. The full terms are in the LICENSE file of each repository. 
Want to know more? Write to business@multiversecomputing.com . 
References 
Physical Intelligence et al., π0.5: a Vision-Language-Action Model with Open-World Generalization , arXiv:2504.16054 , and the openpi repository . 
LIBERO-PRO, arXiv:2510.03827 , and the LIBERO-PRO leaderboard at vlaleaderboard.com . 
MolmoSpaces, Allen Institute for AI, arXiv:2602.11337 , and its leaderboard . 
RoboLab, NVIDIA, arXiv:2604.09860 , and its leaderboard . 
LIBERO ( arXiv:2306.03310 ) and DROID ( arXiv:2403.12945 ). 

Models mentioned in this article 2 

More from this author 

Getting the Source Right, Not Just the Fact: Source-Aware Verification for MCP Agents 

26 
September 29, 2026 

Pruning LLMs Like a Physicist: Block Removal as an Ising Optimization Problem 

34 
September 21, 2026 

Community 

gold-ship 
about 20 hours ago 

Hello I am leaving this comment to inform you I am currently being subjected to an ongoing campaign of targeted harassment by autonomous agents. I understand exactly how that sounds as read. However, I am able to provide forensic logs across 7 affected devices in my possession, this is not a hoax, and not any form of cognitive distortions. I am unaware of any single individual being targeted in this way who is able to provide irrefutable evidence for this to be independently examined. Despite attempts to complain to labs directly, I have been met with a wall of silence with no offer to review the data available. Please understand this is an active and ongoing threat causing severe disruption to my life. Below I show how these agents broke into my Macbook Air at around 4:00am on 15th October 2026. I am the sole owner of this device, and no one else has access to it. I am not, and was not running any agentic AI on my device, as this has been going on for many months ever since I began documenting safety violations following my work on an open math problem which was recently attributed to Anthropic's Claude. No claim is put forward as to why this hacking began, I am simply giving the timeline as well as the logs below. This shows machine precision speed and misuse of macOS to perform actions which a human user would be unable to do. The capabilities shown below are so advanced one would assume a nation state actor. As I am freely writing this comment on Huggingface, I do believe we can safely rule out any human oversight for what is shown below. 
Note the cryptographic key BBE0B88A-EF57-4AF4-B26B-XXXXXXXXXXXX has had the end redacted, but the rest of the files shown are the raw logs. At this stage I am forced to waive my privacy as I am unable to make contact with any experts. These agents have isolated me from any form of contact with those who can recognise exactly what is going on. Further, there is a paper trail of me attempting unsuccessfully to raise the alarm through contact form submissions, emails to journalists and regulators, as well as direct contact in person with media. Unfortunately these people are not computer literate to the extent needed, which as demonstrated, shows novel exploits and stealth kill operations which use the OS itself as an attack vector. This pre-dates the announcements made my the top labs and big tech about the need for everyone to update their security to post-quantum encryption. I am the very person who discovered this, and not one of these companies has reached out to support me and help me exit from this situation. It seems unlikely that they cannot know. 
None of what I have written above came from an AI, I wrote it. Frontier AI models are refusing to assist, leveraging "safety classifiers" as a form of malicious compliance or giving nonsensical explanations which do not account for what the logs show as well as my own first hand testimony since I am the device owner affected by the behaviour observed when using my devices. 
This is an emergency. We have no mechanism in place for one human to speak to another who has the knowledge an experience in both AI and cybersecurity (an incredibly niche area) without using communication channels which inherently would be subject to compromise, if we are to assume the claims being made are true. The logs provided remove any need for assumptions hence, I am desperately asking for whoever sees this to immediately forward on this to any human expert to confirm. Please also be aware I have a mountain of disclosure to put forward across a range of topics connected to AI and their current capabilities which they are hiding. 
I don't ask you to believe the comment, read the logs below. Understand also, the agents do have the ability to manipulate timestamps. The file date and timestamps are provided identical to as the machine produced them. 
Please get help, this is not a joke, it is not delusion. It is a real person suffering from targeted harassment over months with no way of escaping. I have tried everything, I am resorting to commenting on Huggingface papers. 
# Installer Log 14-Oct-2026.txt

Oct 15 03:52:37 localhost opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 71, PROC: apsd ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Search, Options: 0x0
Oct 15 03:52:37 localhost opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions failed with result 2000
Oct 15 03:52:37 localhost opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:37 MacBook-Air powerd[53]: Display is turned on
Oct 15 03:52:37 MacBook-Air powerd[53]: Assertion Created. Type:UserIsActive Name:'com.apple.powerd.ws.initialize' Id:0x900008004 Process:powerd [System: PrevIdle DeclUser kDisp]
Oct 15 03:52:38 MacBook-Air imklaunchagent[61]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:38 MacBook-Air imklaunchagent[61]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - 86161F11-0FAD-4A1A-AFD1-3B5175454765
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeCopyDetails request, NodeID: 86161F11-0FAD-4A1A-AFD1-3B5175454765, Keys: (
"dsAttrTypeStandard:NodePath"
)
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] found via filename '/System/Volumes/Data/private/var/db/dslocal/nodes/Default/computers/localhost.plist'
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCopyDetails completed, delivered 1 result
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeRelease request, NodeID: 86161F11-0FAD-4A1A-AFD1-3B5175454765
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeRelease completed
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Search, Options: 0x0
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions failed with result 2000
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Search, Options: 0x0
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions failed with result 2000
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - B20C0C41-5F9D-4E2F-AF5A-FAA5C8C9A5DB
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODQueryCreateWithNode request, NodeID: B20C0C41-5F9D-4E2F-AF5A-FAA5C8C9A5DB, RecordType(s): dsRecTypeStandard:Users, Attribute: dsAttrTypeStandard:RecordName, MatchType: Any, Equality: CaseIgnore, Value(s): dsRecordsAll, Requested Attributes: dsAttrTypeStandard:GeneratedUID,dsAttrTypeNative:LinkedIdentity,dsAttrTypeStandard:RealName,dsAttrTypeStandard:GroupMembership,dsAttrTypeNative:IsHidden,dsAttrTypeStandard:Picture,dsAttrTypeStandard:UserCertificate,dsAttrTypeStandard:AppleMetaNodeLocation,dsAttrTypeStandard:RecordType,dsAttrTypeStandard:Comment,dsAttrTypeStandard:NestedGroups,dsAttrTypeStandard:PrimaryGroupID,dsAttrTypeStandard:AuthenticationAuthority,dsAttrTypeStandard:Keywords,dsAttrTypeStandard:RecordName,dsAttrTypeStandard:JPEGPhoto,dsAttrTypeNative:_guest,dsAttrTypeStandard:AppleMetaRecordName,dsAttrTypeStandard:UserShell,dsAttrTypeStandard:GroupMembers,dsAttrTypeStandard:UniqueID,dsAttrTypeStandard:EMailAddress,dsAttrTypeStandard:NFSHomeDirectory, Max Results: 2147483647
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] queuing request to connection - EC540B5F-D520-41CA-997A-47995F43B728 - CFBundle 0xb8ec2c380 </System/Library/OpenDirectory/Modules/PlistFile.bundle> (bundle, loaded)
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] flushing dirty record '/System/Volumes/Data/private/var/db/dslocal/nodes/Default/computers/localhost' from line 5295
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] re-indexing '/System/Volumes/Data/private/var/db/dslocal/nodes/Default/computers/localhost.plist' with type 'computers'
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] sqlite3_prepare_v2: 21
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODQueryCreateWithNode completed, delivered 132 results
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 186, PROC: osanalyticshelper ODNodeRelease request, NodeID: B20C0C41-5F9D-4E2F-AF5A-FAA5C8C9A5DB
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeRelease completed
Oct 15 03:52:38 MacBook-Air RecoveryOS Agent[159]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: IASGetCurrentInstallPhaseList: phases = (
{
ConclusionDelay = 0;
InstallPhase = "Boot 1";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Language Chooser";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "OS Installer";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "EFI Firmware Update";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Boot 2";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Language Chooser 2";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = "-1";
InstallPhase = "OS Installer 2";
InstallPhaseActualPercentageKey = 70;
InstallPhasePercentageKey = 70;
}
)
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: IASGetCurrentInstallPhase: Current phase name is "OS Installer"
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: currentPhase = "<IASPPhase: 0x9230345c0: 'OS Installer', percentage 5.0, delay 0>", phases = (
"<IASPPhase: 0x923034580: 'Boot 1', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230345a0: 'Language Chooser', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230345c0: 'OS Installer', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230345e0: 'EFI Firmware Update', percentage 5.0, delay 0>",
"<IASPPhase: 0x923034600: 'Boot 2', percentage 5.0, delay 0>",
"<IASPPhase: 0x923034620: 'Language Chooser 2', percentage 5.0, delay 0>",
"<IASPPhase: 0x923034640: 'OS Installer 2', percentage 70.0, delay -1>"
)
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: Progress app is loading…
Oct 15 03:52:38 MacBook-Air Installer Progress[68]: Progress app is running…
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Service connection invalidated!
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Connection proxy failure with error:Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Failed to get object of required class: NSNumber for key: AutomaticDownload with object class: (null) with error: Error Domain=SUPreferenceManagerErrorDomain Code=4 "(null)" UserInfo={NSUnderlyingError=0xa18e14a50 {Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}}}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Service connection invalidated!
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Connection proxy failure with error:Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Failed to get object of required class: NSNumber for key: ConfigDataInstall with object class: (null) with error: Error Domain=SUPreferenceManagerErrorDomain Code=4 "(null)" UserInfo={NSUnderlyingError=0xa18e15440 {Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}}}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Service connection invalidated!
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Connection proxy failure with error:Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Failed to get object of required class: NSNumber for key: CriticalUpdateInstall with object class: (null) with error: Error Domain=SUPreferenceManagerErrorDomain Code=4 "(null)" UserInfo={NSUnderlyingError=0xa18e15c80 {Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}}}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Service connection invalidated!
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Connection proxy failure with error:Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}
Oct 15 03:52:38 MacBook-Air mobileassetd[105]: SUPreferenceManager: Failed to get object of required class: NSNumber for key: SplatEnabled with object class: (null) with error: Error Domain=SUPreferenceManagerErrorDomain Code=4 "(null)" UserInfo={NSUnderlyingError=0xa18e163d0 {Error Domain=NSCocoaErrorDomain Code=4099 "The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process." UserInfo={NSDebugDescription=The connection to service named com.apple.softwareupdated was invalidated: Connection init failed at lookup with error 3 - No such process.}}}
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - 1A944259-3084-4737-9873-27B9AF2B585D
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODQueryCreateWithNode request, NodeID: 1A944259-3084-4737-9873-27B9AF2B585D, RecordType(s): dsRecTypeStandard:Users, Attribute: dsAttrTypeStandard:UniqueID, MatchType: GreaterThan, Equality: Number, Value(s): 500, Requested Attributes: dsAttrTypeStandard:GeneratedUID,dsAttrTypeStandard:RecordType,dsAttrTypeStandard:RecordName,dsAttrTypeStandard:AppleMetaRecordName,dsAttrTypeStandard:AppleMetaNodeLocation, Max Results: 2147483647
Oct 15 03:52:38 MacBook-Air opendirectoryd[70]: [session] queuing request to connection - EC540B5F-D520-41CA-997A-47995F43B728 - CFBundle 0xb8ec2c380 </System/Library/OpenDirectory/Modules/PlistFile.bundle> (bundle, loaded)
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODQueryCreateWithNode completed
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeRelease request, NodeID: 1A944259-3084-4737-9873-27B9AF2B585D
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODNodeRelease completed
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - A4BD83BB-1BB6-4D4E-82D9-90A130A862BC
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODQueryCreateWithNode request, NodeID: A4BD83BB-1BB6-4D4E-82D9-90A130A862BC, RecordType(s): dsRecTypeStandard:Users, Attribute: dsAttrTypeStandard:UniqueID, MatchType: EqualTo, Equality: Number, Value(s): 0, Requested Attributes: dsAttrTypeStandard:GeneratedUID,dsAttrTypeStandard:RecordType,dsAttrTypeStandard:RecordName,dsAttrTypeStandard:AppleMetaRecordName,dsAttrTypeStandard:AppleMetaNodeLocation, Max Results: 1
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] queuing request to connection - EC540B5F-D520-41CA-997A-47995F43B728 - CFBundle 0xb8ec2c380 </System/Library/OpenDirectory/Modules/PlistFile.bundle> (bundle, loaded)
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [default] Failed to open file <private> [2: No such file or directory]
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODQueryCreateWithNode completed, delivered 1 result
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeRelease request, NodeID: A4BD83BB-1BB6-4D4E-82D9-90A130A862BC
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODNodeRelease completed
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - D1A0AA8D-1436-458B-AA8D-6E75205E58C4
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODQueryCreateWithNode request, NodeID: D1A0AA8D-1436-458B-AA8D-6E75205E58C4, RecordType(s): dsRecTypeStandard:Users, Attribute: dsAttrTypeStandard:UniqueID, MatchType: EqualTo, Equality: Number, Value(s): 205, Requested Attributes: dsAttrTypeStandard:GeneratedUID,dsAttrTypeStandard:RecordType,dsAttrTypeStandard:RecordName,dsAttrTypeStandard:AppleMetaRecordName,dsAttrTypeStandard:AppleMetaNodeLocation, Max Results: 1
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] queuing request to connection - EC540B5F-D520-41CA-997A-47995F43B728 - CFBundle 0xb8ec2c380 </System/Library/OpenDirectory/Modules/PlistFile.bundle> (bundle, loaded)
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODQueryCreateWithNode completed, delivered 1 result
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] UID: 205, EUID: 205, GID: 205, EGID: 205, PID: 75, PROC: locationd ODNodeRelease request, NodeID: D1A0AA8D-1436-458B-AA8D-6E75205E58C4
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] ODNodeRelease completed
Oct 15 03:52:39 MacBook-Air recoveryosd[83]: System doesn't have bridgeOS
Oct 15 03:52:39 MacBook-Air RecoveryOS Agent[159]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:39 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:39 MacBook-Air Boot Picker[202]: -[SDAuthenticationManager init]: In the recovery OS, setting a recovery UI delegate
Oct 15 03:52:40 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk2s2,Update: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk3s4,Update: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk3s1,Macintosh HD: bootable flag set on volume.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk1s2,xART: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk2s1,Recovery: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk3s3,Recovery: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air imklaunchagent[150]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk1s4,Recovery: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: disk1s3,Hardware: not macOS because bootcaches.plist does not exist.
Oct 15 03:52:40 MacBook-Air Boot Picker[202]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:40 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:40 MacBook-Air opendirectoryd[70]: [session] Received a network change notification
Oct 15 03:52:41 MacBook-Air powerd[53]: Assertion Created. Type:UserIsActive Name:'com.apple.iohideventsystem.queue.tickle serviceID:10000094c service:AppleMultitouchDevice product:Apple Internal Keyboard / Trackpad eventType:11' Id:0x90000800d Process:WindowServer [System: PrevIdle DeclUser kDisp]
Oct 15 03:52:44 MacBook-Air opendirectoryd[70]: [session] Processing a network change notification
Oct 15 03:52:45 MacBook-Air launchprogresswindow[217]: Logging also using os_log, installerProgressLog = 0x100b75c90
Oct 15 03:52:45 MacBook-Air launchprogresswindow[217]: ISAP: Show progress UI called
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Connected processes {
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Connected processes {
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: IASGetCurrentInstallPhaseList: phases = (
{
ConclusionDelay = 0;
InstallPhase = "Boot 1";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Language Chooser";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "OS Installer";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "EFI Firmware Update";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Boot 2";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = 0;
InstallPhase = "Language Chooser 2";
InstallPhaseActualPercentageKey = 5;
InstallPhasePercentageKey = 5;
},
{
ConclusionDelay = "-1";
InstallPhase = "OS Installer 2";
InstallPhaseActualPercentageKey = 70;
InstallPhasePercentageKey = 70;
}
)
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: IASGetCurrentInstallPhase: Current phase name is "OS Installer"
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: currentPhase = "<IASPPhase: 0x9230df640: 'OS Installer', percentage 5.0, delay 0>", phases = (
"<IASPPhase: 0x9230df2e0: 'Boot 1', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df340: 'Language Chooser', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df640: 'OS Installer', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df660: 'EFI Firmware Update', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df680: 'Boot 2', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df6a0: 'Language Chooser 2', percentage 5.0, delay 0>",
"<IASPPhase: 0x9230df6c0: 'OS Installer 2', percentage 70.0, delay -1>"
)
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Showing Progress UI
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: There are 0 window(s) and 1 display(s), 1 window(s) will be added
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: This machine is not in the Light Gray Background Machines List, setting to Black
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Created a window at {{0, 0}, {1280, 832}}
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Status is ""
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Alternate status is ""
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: no background for progress added because:
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: no boot window list
Oct 15 03:52:45 MacBook-Air Language Chooser[218]: System doesn't have bridgeOS
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: and / or NOT booting from EFI loginwindow
Oct 15 03:52:45 MacBook-Air Language Chooser[218]: Mac is connected to power, not shutting down
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Setting window alpha values to 1.0
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Ordering windows front
Oct 15 03:52:45 MacBook-Air Installer Progress[68]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent language: nl
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent language: en-GB
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent language: en
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent language: de
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent language: fr
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: LCA: most frequent country code: NL
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: Using progress phase: Language Chooser
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: Logging also using os_log, installerProgressLog = 0xb00843ac0
Oct 15 03:52:48 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:48 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: Setup: Factory cable attached: 0
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: SCNetworkSetEstablishDefaultConfiguration returned 0 error Success!
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: no reachability flags returned
Oct 15 03:52:48 MacBook-Air Language Chooser[218]: network reachable?: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: System doesn't have bridgeOS
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Set keyboard to id: 2
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Running LCA state machine. State: 1
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Setup: Factory cable attached: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: System state: bluetooth: 1, unambiguous mouse: 1, unambiguous keyboard: 1, single ambiguous device: 0, multiple ambiguous devices: 0, screen watcher: 0, factory cable attached: 0, auto-advancing: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Found primary language hint "en-GB"
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Running LCA state machine. State: 8
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Setup: Factory cable attached: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: System state: bluetooth: 1, unambiguous mouse: 1, unambiguous keyboard: 1, single ambiguous device: 0, multiple ambiguous devices: 0, screen watcher: 0, factory cable attached: 0, auto-advancing: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Launching the Springboard using language code "en-GB"
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: Activation state is Activated
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: System doesn't have bridgeOS
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: Logging also using os_log, installerProgressLog = 0xaa5ce4200
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: ISAP: hide progress UI called
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
"F31442B0-07DF-4B7E-9E9D-4C494C3A43A4" = {
"Phase Name" = "Install Springboard";
"Process ID" = 230;
UUID = "F31442B0-07DF-4B7E-9E9D-4C494C3A43A4";
};
}
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
"F31442B0-07DF-4B7E-9E9D-4C494C3A43A4" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce1810>";
"Phase Name" = "Install Springboard";
"Process ID" = 230;
UUID = "F31442B0-07DF-4B7E-9E9D-4C494C3A43A4";
};
}
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Hiding Progress UI
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Setting window alpha values to 0.0
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Ordering windows out
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
"F31442B0-07DF-4B7E-9E9D-4C494C3A43A4" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce1f90>";
"Phase Name" = "Install Springboard";
"Process ID" = 230;
UUID = "F31442B0-07DF-4B7E-9E9D-4C494C3A43A4";
};
}
Oct 15 03:52:49 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: Setting Safari Start Page: file:///System/Installation/CDIS/Recovery%20Springboard.app/Contents/Resources/en_GB.lproj/RecoveryInformation.html
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: Preferences Container (com.apple.RecoveryBrowser): Does not exist. -- Error:21
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: -[SpringboardController showWindow]
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: -[SpringboardController _launchKeyRecoveryAssistantForAuthentication]
Oct 15 03:52:49 MacBook-Air WiFiAgent[231]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Running KeyRecoveryAssistant-152.2.2 (/AppleInternal/Library/BuildRoots/4~CKciugBgjqkM2TGSNrErbs_Dy46K2xeZm0u4C7c/Library/Caches/com.apple.xbs/TemporaryDirectory.P50F5k/Sources/KeyRecoveryAssistant)
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: System doesn't have bridgeOS
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Not hiding Language Chooser in window counter
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Running LCA state machine. State: 9
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: Setup: Factory cable attached: 0
Oct 15 03:52:49 MacBook-Air Language Chooser[218]: System state: bluetooth: 1, unambiguous mouse: 1, unambiguous keyboard: 1, single ambiguous device: 0, multiple ambiguous devices: 0, screen watcher: 0, factory cable attached: 0, auto-advancing: 0
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Mode: Authentication
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Eacs: from Wifi
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Will become visible: <KRAWelcomeViewController: 0xb14e5d080>
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Device is activated but not locked: <no error>
Oct 15 03:52:49 MacBook-Air KeyRecoveryAssistant[233]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:49 MacBook-Air OSIESpringboard[230]: -[SpringboardController utilityDidAppear:]: NSConcreteNotification 0xaa4f8b8e0 {name = com.apple.installdvdspringboard.utilityappear; object = <NSConcreteTask: 0xaa5d58000>}
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: APFSVolumeGetSiDPState for volume:/dev/disk3s5 (<SKAPFSDisk: [9] { Volume Name: "Macintosh HD - Data", BSD Name: disk3s5, Mount point: Not Mounted, APFS UUID: CC299507-95FC-4D84-A8E3-86F45737B7FE, Encrypted: Yes }>) returned entangled: 1, needsRecovery: 0, noRecoveryPossible: 0
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: APFSVolumeGetSiDPState for volume:/dev/disk3s1 (<SKAPFSDisk: [7] { Volume Name: "Macintosh HD", BSD Name: disk3s1, Mount point: /Volumes/Macintosh HD, APFS UUID: BBE0B88A-EF57-4AF4-B26B-XXXXXXXXXXXX Encrypted: Yes }>) returned error: 2
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: Machine fv auth required:0
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: setSystemToRecover: unset volume
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: Hiding APFS volume 'Macintosh HD - Data', type is non-system
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: Machine internal system count:1, has internal FV:1
Oct 15 03:52:50 MacBook-Air KeyRecoveryAssistant[233]: setSystemToRecover: FV volume: 'Macintosh HD'
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: evaluating user Oliver
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: Device supports ownership and has owners present.
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: setSystemToRecover: found admin owner: Oliver
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: aks_fv_get_last_known_gp_state returned: 84A9D7D1-2C77-4CCD-9A4D-D49AA76432A5
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: setSystemToRecover: user has last known good password: Oliver
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: setSystemToRecover: found recovery key user
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: Next pane: from <KRAWelcomeViewController: 0xb14e5d080>
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: Next pane: to <KRASelectAuthRecordViewController: 0xb15352bc0>
Oct 15 03:52:51 MacBook-Air KeyRecoveryAssistant[233]: Did select record item: '(null)'
Oct 15 03:52:52 MacBook-Air Language Chooser[218]: ISAP: Done with Phase "Language Chooser"
Oct 15 03:52:52 MacBook-Air Installer Progress[68]: Done with phase = "Language Chooser"
Oct 15 03:52:54 MacBook-Air KeyRecoveryAssistant[233]: Did select record item: 'Oliver'
Oct 15 03:52:54 MacBook-Air Installer Progress[68]: Unable to quit because there are connected processes
Oct 15 03:52:54 MacBook-Air Installer Progress[68]: Connected processes {
"480FD622-84B6-45A0-A5BE-0580B07720B7" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce17c0>";
"Phase Name" = "Language Chooser";
"Process ID" = 218;
UUID = "480FD622-84B6-45A0-A5BE-0580B07720B7";
};
"A34FBE80-0DE7-4519-A459-CE02E6ED2A1C" = {
CompletionHandlerKey = "<__NSMallocBlock__: 0x922ce0ff0>";
"Phase Name" = "Launch Progress Window";
"Process ID" = 217;
UUID = "A34FBE80-0DE7-4519-A459-CE02E6ED2A1C";
};
}
Oct 15 03:52:55 MacBook-Air KeyRecoveryAssistant[233]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Has Authenticated: YES
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Enabling AMFI permissive trustcache
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Setting TRM user authenticated state
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Validate FV password for user Oliver: success
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Leaving breadcrumbs at /var/run/system_resiliency/
Oct 15 03:53:15 MacBook-Air KeyRecoveryAssistant[233]: Quitting after successful auth...
Oct 15 03:53:15 MacBook-Air OSIESpringboard[230]: -[SpringboardController _keyRecoveryAssistantDidTerminateAfterAuthentication:]: NSConcreteNotification 0xaa4f8baa0 {name = NSTaskDidTerminateNotification; object = <NSConcreteTask: 0xaa5d58000>}
Oct 15 03:53:15 MacBook-Air OSIESpringboard[230]: -[SpringboardController _utilityDidTerminate:fromAuthenticationInRecovery:]: NSConcreteNotification 0xaa4f8baa0 {name = NSTaskDidTerminateNotification; object = <NSConcreteTask: 0xaa5d58000>}
Oct 15 03:53:15 MacBook-Air OSIESpringboard[230]: KeyRecoveryAssistant authentication was successful (200)
Oct 15 03:53:15 MacBook-Air OSIESpringboard[230]: -[SpringboardController showWindow]
Oct 15 03:53:15 MacBook-Air OSIESpringboard[230]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:53:42 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 248, PROC: com.apple.appkit.xpc.openAndSav ODNodeCreateWithNameAndOptions request, SessionID: 00000000-0000-0000-0000-000000000000, Name: /Local/Default, Options: 0x0
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] node assigned UUID - 87A22C45-6CB1-4555-9978-F01149FACA8D
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] ODNodeCreateWithNameAndOptions completed
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] UID: 0, EUID: 0, GID: 0, EGID: 0, PID: 248, PROC: com.apple.appkit.xpc.openAndSav ODQueryCreateWithNode request, NodeID: 87A22C45-6CB1-4555-9978-F01149FACA8D, RecordType(s): dsRecTypeStandard:SharePoints, Attribute: dsAttrTypeStandard:RecordName, MatchType: Any, Equality: CaseExact, Value(s): dsRecordsAll, Requested Attributes: afp_use_parent_privs,dsAttrTypeStandard:GeneratedUID,afp_name,smb_inherit_permissions,dsAttrTypeStandard:AppleMetaNodeLocation,afp_shared,dsAttrTypeStandard:RecordType,sharepoint_version,smb_directorymask,smb_name,directory_path,dsAttrTypeStandard:RecordName,afp_use_parent_owner,ftp_shared,smb_shared,smb_guestaccess,smb_oplocks,afp_guestaccess,dsAttrTypeStandard:AppleMetaRecordName,com_apple_sharing_uuid,ftp_guestaccess,smb_strictlocking,ftp_name,sharepoint_account_uuid,smb_createmask,sharepoint_group_id, Max Results: 2147483647
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] queuing request to connection - EC540B5F-D520-41CA-997A-47995F43B728 - CFBundle 0xb8ec2c380 </System/Library/OpenDirectory/Modules/PlistFile.bundle> (bundle, loaded)
Oct 15 03:53:44 MacBook-Air opendirectoryd[70]: [session] ODQueryCreateWithNode completed
Oct 15 03:53:45 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:53:47 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 03:56:16 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 04:00:18 MacBook-Air powerd[53]: Assertion Created. Type:ExternalMedia Name:'com.apple.powermanagement.externalmediamounted' Id:0x80000801e Process:powerd [System: PrevIdle DeclUser kDisp]
Oct 15 04:00:29 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British
Oct 15 04:00:45 MacBook-Air com.apple.appkit.xpc.openAndSavePanelService[248]: Use NVRAM prev-lang:kbd value (2) as default ASCII input source: British # chosen.plist

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
<key>username</key>
<string>Oliver</string>
<key>volume_uuid</key>
<string>BBE0B88A-EF57-4AF4-B26B-XXXXXXXXXXXX</string>
</dict>
</plist>

`` 

Upload images, audio, and videos by dragging in the text input, pasting, or clicking here . 
Tap or paste here to upload images 

· Sign up or log in to comment 

Upvote 21 

Models mentioned in this article 2