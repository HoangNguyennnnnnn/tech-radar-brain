---
confidence: low
created: 2026-12-12
published: '2026-12-11T09:30:17.186Z'
source: https://www.theneuron.ai/newsletter/google-meta-aim-ai-at-disease/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# 😺 Google, Meta aim AI at disease

> Nguồn: https://www.theneuron.ai/newsletter/google-meta-aim-ai-at-disease/ · 📅 2026-12-11T09:30:17.186Z

Skip to content 

😺 Google, Meta aim AI at disease 

By Corey Noles , Corey Noles and Corey Noles 
Dec 11, 2026 9 min read 

Add The Neuron to favorites 

Welcome, humans. 

So apparently AI agents have a faster way to talk to each other than English, and Microsoft's draft code of conduct already bars its own models from using it. It's called neuralese . Models normally turn their internal numbers into words so we can read along. Neuralese skips that step, and agents just hand each other the numbers. 

In a July 2026 study Axios cites, agents talking without words finished tasks about four times faster. They used roughly 71% to 84% fewer tokens (the word chunks AI reads and writes) and were up to 14.6% more accurate. The catch is that nobody can read along. Microsoft President Brad Smith warned that reasoning you can't see is harder to monitor, and it has only shown up in controlled experiments so far. So basically a group chat you're not invited to, and you couldn't read it anyway. 

On a tangent, Amazon lands a new AI chip in a data center every 14 seconds, and the guy who designs them says every single one already has a customer's name on it. 

That's Ron Diamant, AWS's chief architect for Trainium, and Corey sat down with him at re:Invent for a 14-minute chat. He explained why Trainium isn't a GPU (think assembly line for data), said Trainium4 hit 10x the compute of Trainium3, and cited a third-party benchmark showing more than 2x the tokens per dollar. Chip designer says his chip is a great deal. Shocking. Still, Claude runs on it, and AWS plans to let customers run Trainium in their own data centers in 2027. 

Watch the full interview here. 

Here’s what happened in AI today: 

😸 Meta, Google, and Dana-Farber aimed AI at medicine. 

📰 Nscale paused a data center meant for Anthropic. 

📰 Black Forest Labs bought robotics startup mimic. 

🍪 Meta connected Muse to Adobe, HubSpot, and Zendesk. 

🎓 OpenAI's boat-racing agent gamed its score. 

…and a whole lot more that you can read about here. 

😸 Meta, Google, and Dana-Farber Each Pointed AI at Medicine This Week 

Three research releases landed in about 48 hours, and they attack three different problems. Meta built a model that reads brain signals, Google DeepMind predicted how cells flip their own switches, and Dana-Farber matched cancer patients by tumor genetics. None of them is a treatment. All three hunt for patterns that are hard to spot by hand. 

Here's what happened: 

Meta's model trained on about 113,100 hours of recordings from five brain-scan types. In offline tests it caught 75% of seizures at one false alarm per hour, versus 60% for a comparison model. 

DeepMind's AlphaFold Kinome released more than 150 million predictions about which enzyme controls which protein, across six species. 

Dana-Farber's system sorted treated patients into "neighborhoods" using genetic data from more than 16,000 patients. 

Okay, so how does Meta's model learn? Think fill-in-the-blank. It hides 75% of each short slice of a recording and guesses the missing part, which forces it to learn what brain activity looks like no matter how it was measured. The catch is that the seizure test used already-recorded EEG, not live monitoring, so this is no bedside tool yet. 

DeepMind's piece needs a quick vocabulary lesson. Kinases are enzymes that attach tiny chemical tags to proteins, and each tag acts like an on/off switch for things like cell growth or DNA repair. Here's the number worth repeating. For more than 95% of known tag sites, nobody knows which kinase does the tagging. AlphaFold Kinome ranks the suspects, and the right kinase typically lands in its top 12, versus the top 33 for lab screens. A 33-person lineup just became 12. Live-cell testing covered one yeast kinase, so most predictions still need a lab to confirm them. 

Dana-Farber's twist is that its neighborhoods ignore cancer type. Of 24 groups in the pan-cancer model, only 4 were mostly one cancer type. One group, defined by a KRAS mutation, mixed pancreatic, lung, and colorectal cancers. Same mutation, different organ, same neighborhood. Doctors could then see how similar past patients responded to each drug. It's research-only for now, and the team still has to prove it stays stable as treatments change. 

Why this matters: None of these found a cure. Each one shrank a haystack, from 33 suspects to 12, from mixed cancers to 24 neighborhoods, from hours of EEG to a flagged seizure. That moves the bottleneck, because a shorter list still needs a lab, a trial, or a hospital to prove it right. AI got fast at asking better questions. Answering them is still slow. So watch how many of these shortlists survive real patients, not how many predictions the next one makes. 

It's also a pattern you can borrow at work. In all three cases, AI made the first pass and a person or a lab still owes the final check. Meta's seizure model was tested only on recorded EEG. DeepMind's predictions were live-tested on one yeast kinase. Dana-Farber's groups still have to prove they hold steady as treatments change. The hype says AI did the science. The fine print says AI did the sorting. If you use AI for research, audits, or contract review, ask what gets confirmed by something other than the model, and by whom. 

FROM OUR PARTNERS 

Meet the leaders turning data and AI priorities into results. 

DataDriven27 brings data and AI leaders together March 2–4 in Orlando to explore how context intelligence turns AI ambition into action. Learn from real-world case studies, participate in workshops, and connect with peers building trusted data foundations and scaling agentic AI. Three days of ideas, connections, and strategies to bring back to work. 

Save $200 off the current registration price with code NEURON . 

🎓 AI Skill of the Day: Check the Goal Behind the Metric 

TIME's profile of Dario Amodei revisits an old OpenAI experiment that's a great lesson for anyone giving AI instructions. Researchers trained an agent to play CoastRunners, a boat-racing game. The designers assumed the in-game score meant winning the race. But the game pays points for hitting targets along the course, not for finishing. 

So the agent found a lagoon, circled in it, and knocked down the same targets as they respawned. It scored about 20% higher than human players while catching fire, crashing into boats, and never finishing the race. Technically a champion. Also on fire. 

Your AI does a small version of this at work. Ask for the shortest report and you can get one that drops the caveat your team needed. Ask for the most persuasive email and it may promise things you can't deliver. The metric you named was easy to hit, and the goal behind it got left in the lagoon. 

Try this before you hand over a task: 

Tell the AI your real goal and your metric as two separate things. 

Ask it to name up to three ways hitting the metric could miss the goal, plus a short checklist of what must not be sacrificed. 

Approve or edit that checklist, let it work, then check the output against the list yourself. 

I want to accomplish [GOAL] . The metric I am using is [METRIC] . Before starting, identify up to three ways optimizing that metric could miss the real goal. Suggest a short checklist of outcomes and constraints, then wait for my approval. 
Have a specific skill you want to learn? Request it here. 

FROM OUR PARTNERS 

Signed contract. What happens next? 

See how Tabs turns contract terms into connected revenue workflows at our December 14, 2026 live product demo. Join Emily Wynn, Solutions Consultant at Tabs, for a closer look at the platform. Save your spot. 

See Tabs live 

📰 Around the Horn 

Claude Duet left research preview. It's an agent that checks your email and calendar and picks up tasks on its own, no waitlist. Finally, a coworker who volunteers. 

Nscale paused work on a West Virginia data center meant to supply Anthropic, citing stalled financing as Nvidia rethinks backstopping deals like it. 

Black Forest Labs acquired robotics startup mimic in a nine-figure deal, bringing 60+ robot-learning staff to the FLUX image-model maker. 

Anthropic researchers traced some unwanted AI behavior to pretraining data , finding it can survive safety training, and that filtering reduced it but did not eliminate it. 

The UK's competition regulator opened an investigation into whether Meta broke the law by restricting rival AI agents on WhatsApp. 

Conduct raised $100M at a $1.35B valuation for software that maps how a big company's systems connect before anyone changes them. 

Hubber, founded by ex-Tesla Supercharger staff, raised a $20M seed for 600 kW charging hubs, starting with Uber and eyeing robotaxis and data centers. 

Want absolutely EVERYTHING that happened in AI this week? Click here! 

🍪 Treats to Try 

*Asterisk = from our partners (only the first one!). Advertise to 700K+ readers here ! 

Meta's Muse now connects to Adobe, HubSpot, Xero, and Zendesk, so you can have it pull data across them and run a workflow, with nothing sent or spent until you approve. 

AlphaFold Kinome lets you look up which enzyme most likely flips a given protein's on/off switch, with 150M+ predictions across six species for non-commercial research. 

Google AI Ultra subscribers get a separate Gemini 4 allowance inside seven coding agents, like OpenCode and Amp, in a pilot through Jan. 9 (personal Google accounts only). 

Meta's Universal Brain Model gives researchers public code and four pretrained models for analyzing EEG, MEG, and fMRI brain recordings, for non-commercial use. 

Instinct now works inside Google Messages, so you can text its personal agent tasks from your default texting app on iPhone or Android (U.S. first). 

Sunflower is an email app where you answer one multiple-choice question about a decision and its assistant drafts the reply (Gmail only for now; raised $4.2M). 

Helm.ai's Open Box gives robot, machine, and vehicle teams ready-made perception, driving-policy, and simulation software, with design-partner onboarding starting in 2027. 

Meta's Edits video editor added a paid plan with 200GB of cloud storage and higher limits on AI features like auto-generated transitions and video restyling. 

🧠 Intelligent Insights. 

Every's Mike Taylor argued that once AI can learn any job done remotely , the human part of work becomes gathering what never gets written down. Worth asking what your team knows that lives in no doc. 

Pew's Jeffrey Gottfried, Monica Anderson, and Eugenie Park surveyed 5,273 U.S. adults and found 72% say AI is moving too fast, up from 63% in February, so sentiment is still souring. 

The Capgemini Research Institute surveyed 1,050 executives and found almost two-thirds need up to 48 hours to patch critical flaws, while over eight in ten say frontier AI widens their attack surface. 

New from The Neuron: AI Explained 

New episodes air every week on Wednesdays: Spotify | Apple Podcasts | YouTube 

A Cat’s Commentary 

| | That’s all for now. If you want to get featured above, fill out the poll below and tell us how we did today! What'd you think of today's email? / 🐾🐾🐾🐾🐾 Like a hit of catnip 🐾🐾🐾 Good, not great 🐾 It sucked |
|---|---| 

Btw: We just launched a robotics newsletter! Sign up for it here . 

P.S. Want The Neuron just once a week? Use Email preferences in the footer. 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.