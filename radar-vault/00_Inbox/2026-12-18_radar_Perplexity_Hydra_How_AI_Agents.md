---
confidence: low
created: 2026-12-18
published: '2026-12-17T03:18:23.130Z'
source: https://www.theneuron.ai/explainer-articles/perplexity-hydra-ai-agents-research-together/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Perplexity Hydra: How AI Agents Learn to Research Together

> Nguồn: https://www.theneuron.ai/explainer-articles/perplexity-hydra-ai-agents-research-together/ · 📅 2026-12-17T03:18:23.130Z

Skip to content 

Perplexity Hydra: How AI Agents Learn to Research Together 
Perplexity's Hydra trains AI agents to divide research assignments and check one another's evidence. The company's tests reveal when additional agents improve research results and how the costs of collaboration change as teams grow. 

By Marianne Sison 
Dec 17, 2026 4 min read 

Add The Neuron to favorites 

Perplexity gave four AI agents an assignment: research six chip companies and find two years' worth of earnings figures, plus several other details about each business. One agent handled the earnings data, while its teammates checked the numbers and explored other aspects of each company. 
The agents even had their own message board for exchanging notes as they worked. The experiment is part of Hydra, Perplexity's new AI research system , announced on December 16. The idea is to teach AI agents to work together on research assignments and figure out when they need help from a teammate. 
How AI agents split up the research 
When you're researching several companies, you'd probably start by deciding which information you need from each one. If you had a few coworkers helping, you could each take responsibility for a set of companies and compare your findings later. 
Hydra works in much the same way. Each agent can access web search and run its own code to gather information. The group shares a workspace where teammates can read one another's findings and exchange messages. 

Advertisement 

One agent starts by figuring out who should handle which assignment. Once Perplexity tested teams of four or more agents, other teammates also began assigning work among themselves. 
During one company funding investigation, an agent noticed that another teammate was about to research a company the team had already covered. It sent a message asking the teammate to choose a different company. Researchers also observed agents warning each other about misleading sources. 
How do you teach an AI to check its sources? 
Perplexity used a technique called reinforcement learning, where an AI model tries different approaches to a research problem and receives feedback based on how well it performs. 
The tricky part is figuring out what counts as a correct answer. One of Perplexity's examples involves finding the annual tuition fees of 20 international schools in Tokyo. Even if the researchers don't know every school's current tuition, they can check the figures against the web pages that the AI cites. 
Hydra learns to gather information and provide evidence that supports its findings. It can also mark an answer as unverified if it can't find enough evidence. 

Perplexity trained individual agents first, then moved on to teams. When the researchers initially penalized the cost of searches alone, the agents tended to take turns. One would do the work while others waited. Perplexity added another penalty based on how long it took the entire team to finish, which encouraged agents to work in parallel. 
How much better is a team of 16 AI agents? 
Perplexity used its WANDR benchmark to evaluate research assignments that require agents to collect and verify information from many sources. 
Here's how team size affected Hydra's score at high reasoning effort: 

| Number of agents | WANDR score |
|---|---|
| 1 | 65.5% |
| 4 | 80.6% |
| 8 | 82.5% |
| 16 | 87.3% | 

According to the Hydra model card , the estimated research time also dropped from 97 minutes with one agent to 69.3 minutes with four. The researchers modeled these durations rather than measuring actual elapsed time. 
Perplexity only trained Hydra with up to four agents. When researchers tested groups of eight and 16, the agents could still organize their work using what they had already learned. 
Of course, every additional agent consumes computing resources and may run more web searches. Eight agents cost more than four in Perplexity's tests, even when they finished sooner. And at maximum reasoning effort, 16 agents took longer in the modeled evaluation than eight. 

Advertisement 

A similar issue came up with Polylane's software repair workflow . The company eventually replaced a team of up to 18 agents with one. 
Could you use Hydra for your own research? 
Independent evaluator Vals AI has also tested Hydra on legal and financial research. On its Legal Research Bench v2 , Hydra scored 55.77% at $0.09 per task, compared with 47.60% at $0.23 for its base model, GLM-5.3-Flash. 
On Finance Agent v2.1 , Hydra scored 63.52%, up from its base model's 60.59%. Both evaluations used a single Hydra agent, so we still need independent tests of how well entire teams perform in these fields. 
Developers can now download the model weights and experiment with agent teams using Perplexity's open research software on GitHub . 
One potential application is competitive research. A team of AI agents could investigate different vendors at the same time, with each agent checking the others' findings when something seems off. The challenge is that several agents could still agree on an incorrect claim or miss the same piece of evidence. 
Perplexity points to adjusting team size during an investigation as a possible next step. A straightforward question might need just one researcher, while others could benefit from additional help as new leads appear. Eventually, your AI research assistant might be able to make that call on its own. 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.