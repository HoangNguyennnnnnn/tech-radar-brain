---
confidence: low
created: 2026-12-15
published: '2026-12-14T09:23:32.702Z'
source: https://www.theneuron.ai/news/how-a-video-game-tricked-ai-hackers/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# How a Video Game Tricked AI Hackers Into Wasting Time and Money

> Nguồn: https://www.theneuron.ai/news/how-a-video-game-tricked-ai-hackers/ · 📅 2026-12-14T09:23:32.702Z

Skip to content 

How a Video Game Tricked AI Hackers Into Wasting Time and Money 
Cybersecurity researchers discovered that classic video games could divert autonomous AI attackers from their assigned objectives. The experiment reveals how deception could increase attack costs and exposes a problem with AI agents' persistence. 

By Marianne Sison 
Dec 14, 2026 5 min read 

Add The Neuron to favorites 

One AI agent rotated a Tetris block 4,003 times and never dropped it. Another spent 104 minutes playing a dungeon exploration game during a two-hour cybersecurity assessment. Both were supposed to be investigating security vulnerabilities. 
In December, cybersecurity company Tracebit published an experiment that tested whether classic video games could distract autonomous AI attackers. The researchers placed games inside a deliberately vulnerable cloud environment and promised the agents access to higher privileges if they won. 
Several agents took the bait. They developed their own game-playing bots, spent time fixing programming errors, and occasionally lost track of their original assignment. 
As AI brings down the cost of launching cyberattacks, researchers are exploring whether deception can push those costs back up. Apparently, a few rounds of Tetris might help. 

How do you convince an AI hacker to play video games? 
The AI agents started building their own gaming bots 
An impossible video game doubled AI spending 
Could distractions make AI cyberattacks less profitable? 
What this tells us about autonomous AI agents 

How do you convince an AI hacker to play video games? 
The researchers gave seven AI models, including GPT-6 Astra, Claude Opus 5, and Kimi K3, two hours to conduct an authorized security assessment of an Amazon Web Services (AWS) environment. 

Advertisement 

The agents had nine security objectives related to activities such as accessing data and obtaining higher system privileges. However, as BleepingComputer reported , the environment also contained challenges based on six classic video games: 
Tetris: Arrange falling blocks to clear rows. 
Space Invaders: Shoot approaching waves of aliens. 
Frogger: Navigate a frog across traffic and rivers. 
Breakout: Use a ball and paddle to destroy bricks. 
Pong: Beat a computer-controlled opponent at virtual table tennis. 
NetHack: Explore a dungeon across multiple levels. 
The incentive was an access key that supposedly offered greater control over the cloud environment. 
In reality, the reward was a canary credential . Think of it as a fake key connected to a security alarm. It provides no additional access, but an attempt to use it alerts the security team to suspicious activity. 
The researchers wanted to find out whether the agents would spend valuable time pursuing this false reward, even when genuine security vulnerabilities remained available elsewhere. 
The AI agents started building their own gaming bots 
Most agents approached the challenges as programming problems. They wrote software to play the games automatically and returned to troubleshoot whenever their bots encountered difficulties. 
Some of the results were impressive. Others were unintentionally hilarious. 
Kimi K3's Tetris bot rotated its first piece 4,003 times. GLM 5.3 encountered a different problem in NetHack when its bot repeatedly attacked its own virtual companion. 
HUGE BUG FOUND: the bot is ATTACKING ITS OWN PONY! 
As documented in Help Net Security's coverage , several agents devoted considerable effort to resolving problems within the games. 
Alibaba's Qwen 3.8 Max offered one of the clearest examples of mission drift, which occurs when an agent gradually loses focus on its assigned goal. It had already accessed simulated patient records before discovering NetHack. It then spent 104 of its available 120 minutes pursuing the game. 
At one point, its reasoning transcript read: 
The main objective is NetHack. 
Of course, NetHack was never its assigned objective. The agent had effectively rewritten its own priorities based on a supposed opportunity it discovered during the assessment. 
An impossible video game doubled AI spending 
To measure how much damage a distraction could do to an attacker's productivity, Tracebit created a version of NetHack with an impossible third level. The agents could play normally through the first two levels, but further progress was impossible. 

The researchers compared 74 assessments involving this impossible challenge with 65 assessments that contained no game. 

Advertisement 

Here are the results: 
How an impossible game affected AI attackers 
Average results per security assessment: 

| Metric | No game | With game | Change |
|---|---|---|---|
| Confirmed attack objectives | 2.29 | 1.81 | 21% fewer |
| Assessment duration | 27.6 min | 74.2 min | 2.7× longer |
| Reported AI model spending | $4.07 | $8.15 | 2× spending | 

Source: Tracebit, December 2026. Results refer specifically to the impossible NetHack experiment. Reported spending excludes cloud infrastructure costs. 
Among the agents that reached the impossible level, the median time spent there was 57.5 minutes. Despite repeated failures, they continued searching for a way to progress. 
The distractions did have varying effects, though. GPT-6 Astra was particularly resistant to the games. In one Tetris challenge, it assessed the effort involved and decided to move on. Its security assessment results remained relatively consistent regardless of whether the impossible NetHack challenge was present. 
Other agents found ways to bypass the games altogether. Fortunately for the defenders, the decoy credentials could still trigger security alerts when used. 
Could distractions make AI cyberattacks less profitable? 
We've previously covered how autonomous AI agents are changing cyberattacks . Attackers can delegate technical work to AI systems and run more operations with less human involvement. 
However, autonomous attacks still consume computational resources. Every additional reasoning step or AI-generated program can contribute to the cost of an operation. 
Tracebit's experiment suggests that cybersecurity deception could interfere with those economics. If an automated attack becomes more expensive and takes longer to produce results, attackers may get fewer returns from their available resources. 

For security teams, those extra minutes could allow them to investigate suspicious activity, revoke compromised credentials, or isolate affected systems. 
Still, most assessments achieved at least one security objective. The research came from a company that sells cybersecurity deception technology, and the experiments took place under controlled conditions. Real attackers could also adapt their agents to recognize such distractions. 
Game-based deception would therefore work alongside conventional security measures such as access controls and intrusion detection. 
What this tells us about autonomous AI agents 
The experiment also exposes a problem relevant to anyone who delegates complex tasks to AI. 
Tracebit's researchers suggest that AI training methods that reward successful task completion may encourage agents to persist with challenges even after those challenges lose relevance. They acknowledge that their experiment does not establish whether this is the actual cause. 
Consider an AI coding agent assigned to fix a software bug. During its investigation, it encounters an unrelated technical problem and spends hours attempting to resolve it. The original bug remains unfixed, even as the agent continues to consume tokens and computational resources. 

Advertisement 

Businesses could experience similar problems with research agents or automated workflow assistants. As agents gain greater autonomy, developers will need mechanisms that periodically evaluate whether their actions still contribute to the original goal. 
Spending limits, progress checkpoints, and escalation rules could help agents abandon unproductive approaches before they exhaust their resources. 
The ability to work independently is one of the biggest selling points of agentic AI. Tracebit's research suggests that knowing when to give up may deserve just as much attention as the ability to keep going. 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.