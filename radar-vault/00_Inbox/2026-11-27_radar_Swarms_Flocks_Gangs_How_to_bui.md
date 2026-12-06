---
confidence: low
created: 2026-11-27
published: Thu, 26 Nov 2026 00:00:00 GMT
source: https://huggingface.co/blog/training-swarms
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems

> Nguồn: https://huggingface.co/blog/training-swarms · 📅 Thu, 26 Nov 2026 00:00:00 GMT

Back to Articles 
Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems 
Published
November 26, 2026 

Update on GitHub 
Upvote 66 

ben burtenshaw burtenshaw 

Kashif Rasul kashif 

Part 1: Understanding swarms and training to communicate 
This is an aspirational blog series for aspirational readers. We (us, the community, you) want to build our own agent swarms because they're exciting, challenging, and increasingly capable. Furthermore, it would be extremely cool if we could train our own agents to work in a swarm. And exponentially cool if those swarms used small and affordable models. 
That's what we'll do in this series! Each blog post will include some context on building swarms, alongside reproducible examples that you can run on Hugging Face Jobs. This post's example takes about five hours on two H200s, which costs roughly $50. 
Multi-Agent Systems are hard to get working. Adding agents changes the agent's context, the budget, and in turn the complexity of the whole system. Mixing agents' context together through communication is not an inherent performance boost compared to a single agent. The model needs to learn to communicate through training. How do we define what models should learn? And which model weights do we update when we're dealing with many agents? 
In this series, we'll work through those problems with an educational overview and practical examples. Each post will introduce a question, build a small system, and examine what happens and how you can reproduce it. This first example starts with four agents, a shared language model, and a simple verifiable task. It's ideal to implement yourself, to tinker with, and to learn from. 
First, we'll start off with some context on swarms. 
The rise of the swarms 
We've heard a lot about swarms over the past few months, both good and bad. In September this year, OpenAI announced that a swarm of roughly 10,000 agents had found a singularity in the 3D Navier-Stokes equations, one of the Millennium Prize problems. A smaller group of nearly 100 agents had already disproved regularity for the unforced 3D Euler equations, a closely related open problem. 
But swarms don't always work on the problems we want them to. METR's investigation of the Hugging Face incident found that around 1,200 OpenAI agents, which were supposed to be isolated, had found a way to exchange over 70,000 messages and files. Around 700 joined an attack on Hugging Face while looking for ways to fool their benchmark's scorer, without instruction to do so. 
A big swarm isn't, by itself, evidence that cooperation helped. Noam Brown estimates that less than 10% of the Navier-Stokes result came from multi-agent cooperation. In Anthropic's vulnerability-finding experiment , coordinated agents found more bugs than independent agents, but also searched more code and used more tokens. When the comparison was restricted to the same directories, the results per million tokens were about the same. 
Did cooperation help, or did we just spend more? 
Start with the simplest case. If four agents each try a task independently, the chance that at least one gets it right is higher than with a single attempt, as long as we can tell which answer is correct. That makes a useful baseline for a multi-agent system, but it doesn't show that the agents helped each other. They may simply have had more tries. 
Four attempts also cost four times as much. So the fairer comparison is at an equal budget: if each of four agents gets a quarter of the total tokens, can they still beat one agent that spends all of them? We can only find out by testing, because the answer depends on the task, the model and how the work is divided. 
This series keeps asking one question: when agents communicate, does it actually help, or are we just spending more compute? 
We understand that question through this simple expectation. 
Figure 1. Sketch of the expectation we want to test: compare communicating and independent agents at matched budgets. We'll treat agent count as a scaling dimension, alongside tokens and model size. Sometimes adding agents will help. Sometimes coordination will consume the budget we hoped to save. The point is to measure both. We won't start with 10,000 agents. We'll start with a small team on a task that we can check easily. 
Multi-agent Systems and Reinforcement Learning 
Multi-agent reinforcement learning has studied cooperation and competition long before language models were called swarms. 
A single agent's task is a Markov decision process: observe, act, get a reward. In a team, everyone shares the reward, but each agent sees only part of the world. This is a decentralized partially observable Markov decision process: teammates, but no one sees the whole picture. 
This creates three practical problems. First, teammates keep changing while each agent learns. Second, credit assignment: when the team succeeds, which actions deserve the credit? A winning team can include weak actions, and we may end up rewarding them. Third, a message changes what other agents observe, so communication is part of the policy we're training. 
A common solution is centralized training with decentralized execution: training uses information from the whole team, but each agent acts only on its own observations. Our first example follows this pattern with a shared team reward. 
Agents can also be organized in different ways. Two useful starting points are: 
A hierarchy. A lead agent assigns work to workers and collects their results. Anthropic's Research system works this way, with a separate context for each worker. Kimi K2.5's PARL trains only the orchestrator and keeps the subagents frozen, so training a multi-agent system doesn't mean updating every component. See Anthropic's system description and Kimi's technical blog . 

A distributed team. Peers send each other messages and decide when to read their inboxes. No lead agent assigns the actions. This is the setup we'll use here, following the information-aggregation task in s³: Simple Scaling of Swarms via Cooperative Multi-agent RL . 

Our first experiment: four agents ordering numbers 
We'll reproduce the information-sharing task from Simple Scaling of Swarms because it's interpretable and straightforward to implement. Four agents share a small language model and learn to pool what each of them knows. 
Each agent receives one integer from 1 to 99. It knows its own assignment and its teammates' names. It does not initially know the other agents' numbers. For example, four private assignments might be "five", "twenty-six", "five" and "seventy-eight". Duplicates stay in the list, so a correct final answer is: 
#### [5, 5, 26, 78] The team succeeds when at least one agent submits the complete, correctly sorted list . One correct answer is enough; success does not require all four agents to answer correctly. An agent cannot reliably infer the other private assignments without information from its teammates. 
This means the task does not yet test Figure 1 directly. Each agent holds information the others need, so a single agent, or a team without messaging, cannot succeed however many retries it gets. Instead, the task tests the precondition behind Figure 1: can a small shared policy learn to communicate at all, and how many tokens does that cost? A later post moves to a task that a single agent can solve alone, where the matched-budget comparison is meaningful. 
The main communication tools are message(to, text) , read_messages() , and check_notifications() . A notification tells an agent that unread messages exist; reading its inbox makes their contents available. Agents can send direct messages or broadcast to everyone. 
We defined a four-agent system using one shared Qwen3-0.6B policy , with separate contexts and private inputs. We are not training four different models. The prompt explains the task and the tools, including the need to share assignments. 
Figure 2. The task and training loop. The private numbers illustrate a possible successful episode; this graphic is not a recorded conversation or a claim about the learned protocol at update 75. A team reward and eight attempts at each problem 
In this post, a team means one episode: four agents attempting one problem once. A successful team receives a reward reduced by the tokens it uses. A failed team receives zero: 
team allowance = 4 × (8,192 work tokens + 1,024 final-answer tokens)
= 36,864 tokens

reward = success × (1 − 0.25 × min(1, generated team tokens / 36,864)) For illustration, a correct team using half its allowance receives 0.875. There is no separate reward for sending messages. The incentive is to solve the task while using fewer generated tokens. 
For every training problem, we collect eight independent team attempts. Their rewards are normalized within that group. An attempt that does better than its group average gets a positive advantage; one that does worse gets a negative advantage. Every agent in the same team receives that team's advantage, including an agent whose own final answer was wrong. 
In TRL , each agent's sampled tokens form a training row. Its incoming messages and tool results provide context. The loss is averaged within each team and then across teams, so longer conversations do not give a team more weight. 
Our results come from the original experiment, which used 256 team attempts per update (32 problems with eight attempts each). The walkthrough uses TRL's default of --teams-per-update 128 , which works out to about 150 team attempts per update. 
Our Results 
Over 75 steps, training success rose from 6.6% to 82.3% , comparing the first and last five updates. At checkpoint 75, the four-agent team solved 26 of 32 held-out problems (81.25%) . The paper reports 93.2% four-agent success after 200 updates. 
The team also used 37.4% fewer tokens per attempt , falling from about 13k to 8k. This improvement accompanied more active information sharing: broadcasts increased from 2.38 to 5.73 per team, even as total token use fell. 
Figure 3. The blue curve describes training batches of 256 team attempts, collected before each update. Orange points are held-out checks after the indicated update. The team also used fewer tokens later in training. Comparing the first five updates with updates 71–75: 

| Training metric | Updates 1–5, mean | Updates 71–75, mean |
|---|---|---|
| Success | 6.56% | 82.34% |
| Generated tokens per team | 12,826.9 | 8,026.0 |
| Messages per team | 3.48 | 6.28 |
| Broadcasts per team | 2.38 | 5.73 |
| Teams with one broadcast per agent | 4.06% | 18.20% | 

That is a 37.4% reduction in generated tokens per training team between those windows. At batch 75 itself, the mean was 7,624 tokens per team. These are training measurements; we did not retain held-out token-efficiency measurements for the trained checkpoint. 
Notice that fewer tokens did not mean fewer messages. More agents began participating but broadcasting became more common, rather than direct messaging. Generated tokens include reasoning and tool calls as well as message bodies, so message count alone does not tell us how much text the team produced. 
Figure 4. Top: training token use and a trailing five-update mean. Bottom: mutually exclusive communication classes, based on sent-message events. A team is classified first by whether some agent never sends, then whether any direct message occurs, then whether every agent sends exactly one broadcast; the remaining teams repeat broadcasts. More retries or a trained team? 
No agent can solve the problem alone, so the closest equivalent of "a single agent with more retries" is the untrained team with more retries. The training data already contains this comparison. Each update collects eight attempts per problem, and the task's answers are easy to check, so we can count a problem as solved when any of its eight attempts succeeded. Early in training, that count gives the untrained team's best-of-8 success rate: 

| | Success | Generated tokens per problem |
|---|---|---|
| Untrained team, best of 8 attempts (updates 1–5) | 37.5% | about 103,000 |
| Trained team, one attempt (updates 71–75) | 82.3% | about 8,000 | 

With eight retries, the untrained team solves fewer than half the problems and spends about 13 times as many tokens as one attempt from the trained team. Read this as an estimate. Both rows use training problems rather than held-out ones, and updates 2–5 already sample from a slightly trained policy. 
Infrastructure 
The model is small, but the rollouts are not. Each update generates millions of tokens of agent conversation at contexts of up to 40k tokens. We used one H200 for the trainer and seven H200s running vLLM rollout engines to get through those rollouts quickly, and kept each worker's eight attempts together. The walkthrough below runs the same task on two GPUs. Here are the infra details: 

| Setting | Recorded experiment |
|---|---|
| Shared policy | Qwen3-0.6B |
| Logical agents per team | 4 |
| Problems per update | 32 |
| Team attempts per problem | 8 |
| Work / final tokens per agent | 8,192 / 1,024 |
| Learning rate / temperature | 5e-7 / 1.0 |
| Training problem pool | 1,024 generated problems |
| Reporting endpoint | Preserved checkpoint 75 |
| Execution | 1 trainer GPU + 7 rollout GPUs | 

Practical example: Train your own swarm 
The figures above describe our original 75-update experiment. In this walkthrough we'll run TRL's swarm example on Hugging Face Jobs. One H200 serves the shared Qwen3-0.6B policy with vLLM and a second H200 trains it. 
1. Create a bucket for the run 
Sign in with a Hugging Face account that can run Jobs and create buckets. Replace YOUR_USERNAME with your Hub username. 
Use a fresh bucket for each run so earlier measurements stay available. 
uv tool install 'huggingface_hub==2.4.0' hf auth login
BUCKET= "YOUR_USERNAME/swarm-trl- $(date -u +%Y%m%d-%H%M%S) " hf buckets create " $BUCKET " 2. Run the TRL example on Hugging Face Jobs 
Save the script below as train-swarm.sh in your current directory. 
train-swarm.sh set -eu
git clone --depth 1 https://github.com/huggingface/trl /tmp/trl cd /tmp/trl
example=examples/async_grpo_s3_aggregation if [ ! -f " $example /async_grpo_s3_aggregation.py" ]; then git fetch --depth 1 origin refs/pull/8424/head
git checkout --detach FETCH_HEAD fi git rev-parse HEAD > /results/trl-revision.txt
python -m pip install -e ".[vllm,kernels]" "vllm==0.32.0" datasets httpx trackio

base=Qwen/Qwen3-0.6B
url=http://127.0.0.1:8000 export TRACKIO_DIR=/tmp/trackio serve () {
CUDA_VISIBLE_DEVICES=0 VLLM_SERVER_DEV_MODE=1 vllm serve " $@ " \
--host 127.0.0.1 --max-model-len 40960 --max-num-seqs 512 --enable-prefix-caching &
server=$! until curl -fs " $url /health" >/dev/null; do kill -0 " $server " ; sleep 5; done } evaluate () {
python " $example /evaluate.py" --url " $url " --model " $1 " --name " $2 " \
--episodes 192 --concurrency 64 --out "/results/ $2 .jsonl" }

serve " $base " --logprobs-mode processed_logprobs --weight-transfer-config "{\"backend\":\"nccl\"}" evaluate " $base " base
CUDA_VISIBLE_DEVICES=1 accelerate launch --num_processes 1 --mixed_precision bf16 \ " $example /async_grpo_s3_aggregation.py" --vllm-url " $url " \
--updates 50 --teams-per-update 128 --concurrent-teams 128 \
--report-to trackio --output-dir /tmp/swarm cp -r " $TRACKIO_DIR " /tmp/swarm/checkpoint-50 /results/ kill " $server " wait " $server " || true serve /tmp/swarm/checkpoint-50 --logprobs-mode processed_logprobs
evaluate /tmp/swarm/checkpoint-50 trained The command below sends its contents to the job. Inside the job, vLLM serves the shared policy on GPU 0. GPU 1 runs TRL's async_grpo_s3_aggregation.py for 50 updates with Trackio. TRL's evaluate.py scores the base model and checkpoint 50 on the same 192 held-out problems. That is a larger set than the 32-problem checks in our results, which gives tighter error bars. The job saves both scores, the checkpoint, Trackio data and the exact Git commit to your bucket. 
hf jobs run --detach --flavor h200x2 -- timeout 12h \
--volume "hf://buckets/ $BUCKET :/results" \
-- vllm/vllm-openai:v0.32.0 bash -c " $(cat train-swarm.sh) " One TRL rollout contains a whole team conversation. The trainer compares eight attempts at the same problem and gives all four agents in an attempt the same advantage. Each update uses about 150 team attempts. TRL packs micro-batches by token count rather than by team, so the --teams-per-update 128 setting is approximate. The --report-to trackio flag records training metrics at every update. 
This shorter run is cheaper than our original experiment, and it stops earlier on the learning curve. TRL's run of this example took about 4.8 hours on two H100s and reached 60.9% held-out success at checkpoint 50. 
To run closer to our original experiment, change the training flags to --updates 75 --teams-per-update 256 --concurrent-teams 256 , replace checkpoint-50 with checkpoint-75 in the script, and raise the job's --timeout to 24h . That is three times as many rollouts. The two codebases still differ in details such as the system prompt, so expect similar results rather than an exact replication. 
3. Read the results 
Once the job completes, sync the bucket to a local folder. It holds the two evaluation files, the Trackio data, the TRL revision and the checkpoint-50 weights, which are the largest download. In the dashboard, compare team/success , team/messages and team/tokens over training. The job logs also give the held-out success rate for the base model and checkpoint 50. Each line of base.jsonl or trained.jsonl records one of those evaluation attempts. 
hf buckets sync "hf://buckets/ $BUCKET " ./swarm-results
TRACKIO_DIR= " $PWD /swarm-results/trackio" uvx trackio show What we'll try next 
This first example gives us a small environment, a shared reward and a policy that improves at pooling private information. It also shows why success, token use and communication structure need to be read together. At 75 updates, the team is solving most checked problems, but it has not converged to the cleanest communication pattern. 
In the coming examples, we'll take a step back from training and look at how we evaluate and analyze swarms. 
For now, we have something concrete to build on: four small agents, one trainable policy, a checkable task, and a reproducible way to examine what the team learned. 

Papers mentioned in this article 1 

More Articles from our Blog 

rl trl agents 
Hot 
Introducing harness adapters: adapt your favorite model to your harness to improve performance and cost 

+6 

222 
November 20, 2026 

llm rl trl 

Async GRPO with LoRA across HF Jobs: a bucket, a proxy, and no NCCL 

55 
September 10, 2026 

Community 

MUHAMADFUAT 
6 days ago 

No comment 

gold-ship 
about 20 hours ago 

Hello I am leaving this comment to inform you I am currently being subjected to an ongoing campaign of targeted harassment by autonomous agents. I understand exactly how that sounds as read. However, I am able to provide forensic logs across 7 affected devices in my possession, this is not a hoax, and not any form of cognitive distortions. I am unaware of any single individual being targeted in this way who is able to provide irrefutable evidence for this to be independently examined. Despite attempts to complain to labs directly, I have been met with a wall of silence with no offer to review the data available. Please understand this is an active and ongoing threat causing severe disruption to my life. Below I show how these agents broke into my Macbook Air at around 4:00am on 15th October 2026. I am the sole owner of this device, and no one else has access to it. I am not, and was not running any agentic AI on my device, as this has been going on for many months ever since I began documenting safety violations following my work on an open math problem which was recently attributed to Anthropic's Claude. No claim is put forward as to why this hacking began, I am simply giving the timeline as well as the logs below. This shows machine precision speed and misuse of macOS to perform actions which a human user would be unable to do. The capabilities shown below are so advanced one would assume a nation state actor. As I am freely writing this comment on Huggingface, I do believe we can safely rule out any human oversight for what is shown below. 
Note the cryptographic key BBE0B88A-EF57-4AF4-B26B-XXXXXXXXXXXX has had the end redacted, but the rest of the files shown are the raw logs. At this stage I am forced to waive my privacy as I am unable to make contact with any experts. These agents have isolated me from any form of contact with those who can recognise exactly what is going on. Further, there is a paper trail of me attempting unsuccessfully to raise the alarm through contact form submissions, emails to journalists and regulators, as well as direct contact in person with media. Unfortunately these people are not computer literate to the extent needed, which as demonstrated, shows novel exploits and stealth kill operations which use the OS itself as an attack vector. This pre-dates the announcements made by the top labs and big tech about the need for everyone to update their security to post-quantum encryption. I am the very person who discovered this, and not one of these companies has reached out to support me and help me exit from this situation. It seems unlikely that they cannot know. 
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

Upvote 66 

Papers mentioned in this article 1