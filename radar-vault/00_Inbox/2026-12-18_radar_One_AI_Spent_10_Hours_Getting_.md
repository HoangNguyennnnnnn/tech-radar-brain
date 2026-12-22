---
confidence: low
created: 2026-12-18
published: '2026-12-17T17:55:21.258Z'
source: https://www.theneuron.ai/news/one-ai-spent-10-hours-getting-doom-to-run-another-learned-to-make-espresso/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# One AI Spent 10 Hours Getting DOOM to Run. Another Learned to Make Espresso.

> Nguồn: https://www.theneuron.ai/news/one-ai-spent-10-hours-getting-doom-to-run-another-learned-to-make-espresso/ · 📅 2026-12-17T17:55:21.258Z

Skip to content 

One AI Spent 10 Hours Getting DOOM to Run. Another Learned to Make Espresso. 
A brain-reading wearable startup released an open-weight AI model that spent nearly 10 hours getting DOOM to run. On the same day, Physical Intelligence unveiled a robot that can cook dinner and troubleshoot an espresso shot. 

By Corey Noles 
Dec 17, 2026 9 min read 

Add The Neuron to favorites 

Apparently, the next big thing in AI is getting it to finish what it started. 
On Wednesday, Sabi released Noema-1.5 , a 27-billion-parameter open-weight AI model that spent nearly 10 hours getting DOOM to run on a different processor architecture. OpenAI's GPT-6 Luna reportedly threw in the towel in under an hour. 
Earlier that same day, robotics startup Physical Intelligence introduced π1 , a model capable of preparing dinner, putting away groceries, assembling electronics and adjusting an espresso grinder until it gets the shot just right. 
One lives inside a computer. The other can operate a soldering iron. 
Both are tackling a problem that anyone who has spent considerable time working with AI agents has probably experienced firsthand. Somewhere between an impressive start and a finished project, things tend to go sideways. 
And both companies have some pretty interesting evidence that they're making progress. 

The brain-reading baseball cap company just dropped an AI model 
A 27B model takes on GPT-6 Luna and Claude Haiku 5.5 
Nearly 10 hours later, it worked 
There's a clever trick inside Noema-1.5 
Meanwhile, an AI robot is figuring out your espresso order 
Physical Intelligence says its robots can tackle tasks 10 times longer 
What happens when something goes wrong? 
Why these two releases belong in the same conversation 
Related Reading 

The brain-reading baseball cap company just dropped an AI model 
If the name Sabi sounds familiar, there's a good chance it's because of a hat. 

Advertisement 

The startup is developing a baseball cap designed to interpret neural signals , with the eventual goal of letting people communicate with AI through their thoughts. It announced a $50 million seed round led by Khosla Ventures in October. 
Its hardware ambitions have attracted some healthy skepticism , particularly around the company's sensor technology and training data claims. 
But Sabi has also been building something you can download and experiment with today. 
Its new Sabi-Noema-1.5 model is built on Alibaba's Qwen3.8-27B, carries an Apache 2.0 license and supports a 256,000-token context window. 
Sabi CEO Rahul Chhabra described it on X as “the open weight model to support Sabi’s BrainLLM.” 
You don't need the hat to use it. 
And if Sabi's benchmark results hold up, developers may find plenty of reasons to use it without ever buying one. 
A 27B model takes on GPT-6 Luna and Claude Haiku 5.5 
Sabi calls Noema-1.5 the most capable open-weight model under 30 billion parameters. 
That's a pretty big claim in an increasingly crowded category. Here's how it performed against a couple of its commercial competitors, according to Sabi's own testing . 

| Benchmark | Sabi Noema-1.5 | GPT-6 Luna | Claude Haiku 5.5 |
|---|---|---|---|
| Terminal-Bench 2.1 | 78.7 | 71.9 | 70.8 |
| DeepSWE | 50.4 | 62.0 | 51.3 |
| SWE-bench Multilingual | 77.3 | 70.7 | 79.0 |
| LiveCodeBench v6 | 87.4 | 88.6 | 76.6 |
| GPQA Diamond | 90.9 | 89.4 | 89.4 |
| IFBench | 79.3 | 70.3 | 66.7 |
| τ²-bench | 92.1 | 73.0 | 86.0 | 

Source: Sabi Research. Higher scores are better. These results have yet to be independently reproduced. 
The model holds its own across several important categories, particularly instruction following, tool use and working inside a terminal. Luna still has a substantial advantage on DeepSWE, a software engineering benchmark. 
But the most interesting result came when Sabi decided to see what would happen if it let its model keep working past the usual two-hour cutoff. 
Naturally, someone asked it to run DOOM. 
Nearly 10 hours later, it worked 
There's a particularly challenging task in Terminal-Bench 2.1 that requires an AI agent to compile the original DOOM game engine for the MIPS processor architecture and get it running inside an emulator. 
The agent has to figure out the build process, resolve compatibility issues and produce a rendered frame that matches a reference image with at least 95% similarity. 
Sabi says Noema-1.5 pulled it off after 9.73 hours and 209 episodes of work. 
GPT-6 Luna stopped after roughly 53 minutes. 
On another task, compiling and verifying the CompCert compiler from source, Noema-1.5 worked for nearly five and a half hours before succeeding. Luna stopped after 35 minutes. 
That's a long time to wait for a computer to do anything. It's also considerably more appealing than waking up to discover your coding agent abandoned its assignment 20 minutes after you went to bed. 

Advertisement 

There are a couple of caveats worth mentioning here. 
Sabi explicitly says it lifted the time limit for Noema-1.5. Its published results leave some questions about the precise conditions of the comparison runs. We also don't know how many other tasks continued beyond two hours and ultimately failed. 
One particularly good question from an X user gets to the heart of it. 
“How many went on to pass with the cap lifted?” 
That's the number we'd really like to see. 
There's a clever trick inside Noema-1.5 
Part of what makes Sabi's model interesting is how it squeezes additional processing out of a relatively small model. 
It uses a technique called LoopRes . 
Imagine you're reading a particularly complicated book. You read the introduction, work through the difficult chapters in the middle, go back through those chapters a second time and then finish the book. 
You've done considerably more reading without buying a bigger book. 
Noema-1.5 does something similar. It has 64 stored layers, but it passes through the middle 32 twice. That gives it 96 sequential processing steps per token while keeping the same basic 27-billion-parameter weight footprint. 
There's still a computational cost associated with that extra work. Sabi says it offsets some of that expense by generating between 34% and 57% fewer output tokens than competing open models in its tests. 
For anyone interested in running it locally, there are several downloadable versions on Hugging Face . 
16 GB for the four-bit version. 
27 GB for the eight-bit version. 
55 GB for the full BF16 release, including vision weights. 
Those are download sizes. You'll need additional memory to actually run the model, particularly with longer conversations. 

There's also a pretty important installation catch. The standard versions of popular inference engines, including vLLM, SGLang and llama.cpp, can load the model while silently skipping that second processing pass. 
Sabi provides the necessary plugins and patches in its repositories. If you're testing it locally, make sure both passes are active before drawing any conclusions about its performance. 
The company's published capability benchmarks also used the BF16 version, so don't assume the 16 GB download will deliver identical results. 
Meanwhile, an AI robot is figuring out your espresso order 
While Sabi was busy getting a 33-year-old video game running, Physical Intelligence was working on a surprisingly complicated problem of its own. 
Making a decent espresso. 
In one of the company's new demonstrations , a robot operating on π1 pulls a shot, checks how long it took, adjusts the grinder, cleans the portafilter and tries again. 
Anyone who has ever purchased a nice espresso machine and subsequently discovered that they've acquired an expensive new hobby will appreciate what's happening here. 
The robot has to read a display, understand what went wrong, remember its previous settings and physically manipulate a dial with enough precision to improve the next attempt. 
The results are buried in Physical Intelligence's technical paper , and they're arguably more interesting than the video. 
Across 10 trials, π1 missed the requested espresso extraction time by an average of 2.1 seconds. Its predecessor, π0.7, missed by 11.4 seconds on average. 
The researchers capped errors at 12 seconds, including attempts that failed to produce a shot. 
The company also demonstrated robots assembling wire harnesses , preparing dinner in an unfamiliar apartment and packing hardware kits for roughly five hours straight. 
Those specialized demonstrations involved additional training. The underlying model is where things get particularly interesting. 
Physical Intelligence says its robots can tackle tasks 10 times longer 
We've previously covered Physical Intelligence's efforts to measure robotic capabilities through its Robot Olympics for household chores . 
With π1, the company has developed another way of measuring progress. 
It's called the physical task horizon , and it's inspired by METR's research into how long AI agents can work on software engineering tasks . 
Physical Intelligence evaluated its models across more than 300 instructions, 10,000 individual runs and 600 hours of testing. 
Here's how successive generations performed. 

| Model | Physical task horizon |
|---|---|
| π0.5 | 8 seconds |
| π0.7 | 39 seconds |
| π1 development version 1 | 1 minute, 11 seconds |
| π1 development version 2 | 2 minutes, 10 seconds |
| π1 | 6 minutes, 53 seconds | 

Source: Physical Intelligence's π1 research paper . 
That's a roughly 10.6-fold improvement over the company's previous best model in eight months. 
Now, before you start wondering how a robot with a seven-minute attention span managed to cook dinner, there's an important distinction here. 
The clock measures how long an expert human operating the same robot would need to finish a task. The researchers then estimate how much of that task the AI can complete. 
At six minutes and 53 seconds of equivalent human work, π1 reaches an estimated 50% task progress. 
That figure measures the proportion of steps completed. A robot could get halfway through every assignment and still leave you with a kitchen full of unfinished dinners. 
It's an encouraging measure of increasing capability, and there's still plenty of room for improvement. 
What happens when something goes wrong? 
One of the more revealing clips circulating after the announcement shows π1 repeatedly attempting to open a box of potatoes . 
According to the person who shared it, the robot spent about five minutes trying to get the thing open. 
It's the sort of footage that probably wouldn't make the cut for most robotics companies' launch trailers. It's also exactly the sort of thing we need to see more often. 
Physical Intelligence built π1 around what it calls action-native multimodal pretraining . Essentially, the company trained the model to understand physical actions alongside language, images and video from an early stage. 
It started with Qwen3's eight-billion-parameter language model and trained it to reason at two different levels. 

One handles the overall assignment, like putting away groceries. The other figures out the individual movements required to pick up a carton, open a drawer or position a gripper. 
That gives the system a way to keep track of its broader objective while dealing with whatever is happening directly in front of it. 
It's far from foolproof. 
When someone asked Physical Intelligence what would happen if the robot dropped a vegetable on the floor or got its espresso portafilter stuck, the company offered a refreshingly candid response . 
“honestly, it will probably fail in many of those scenarios.” 
Fair enough. 
Why these two releases belong in the same conversation 
There's an important difference between what these companies released this week. 
You can download Sabi's model, modify it and run your own experiments. Physical Intelligence is making π1 available to partners through an API beta program . Its model weights haven't been released. 
Their headline numbers measure fundamentally different things, too. Sabi is reporting how long its agent actually worked on a particular problem. Physical Intelligence is estimating the complexity of jobs its robots can handle across hundreds of assignments. 
But both companies are pushing toward something that would make AI considerably more useful in everyday life. 
The ability to recover from a mistake and keep working toward an objective. 
We've gotten pretty accustomed to AI generating a first draft, writing an initial version of an app or explaining how to accomplish something. The harder part is getting it to check its work, recognize a problem and make the necessary corrections without constantly dragging a human back into the process. 
That's where these two releases get interesting. 
There's also a point at which persistence becomes a liability. An AI agent that spends 10 hours pursuing the wrong solution can rack up a considerable bill. A robot that stubbornly keeps trying to force open a stuck drawer could leave you shopping for a new kitchen. 
Knowing when to try something different, when to ask for help and when to stop will matter just as much as how long these systems can keep going. 
In the meantime, there's something wonderfully appropriate about two of this week's more interesting AI breakthroughs involving DOOM and coffee. 
Developers have been using that combination to get through all-night coding sessions for decades. 
Related Reading 
Robot Olympics Just Dropped — Our earlier coverage of Physical Intelligence's π0.6 model provides a useful look at how far its robots have come. 
GLM 5.2 Brings 1M Context — Another open-weight model challenging commercial AI providers on complex, long-running coding assignments. 
Meet Memo, the Robot Experts Love — A different approach to teaching robots the physical skills they'll need to be useful inside our homes. 

Advertisement 

Advertisement 

Add The Neuron to favorites 

Loading more content… 

Stay in the loop 
Get notified when we publish new articles.