---
confidence: low
created: 2026-12-09
published: '2026-12-07T09:45:14.576Z'
source: https://www.theneuron.ai/newsletter/deepmind-turned-28-000-papers-into-code/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# 😺 DeepMind turned 28,000 papers into code

> Nguồn: https://www.theneuron.ai/newsletter/deepmind-turned-28-000-papers-into-code/ · 📅 2026-12-07T09:45:14.576Z

AI Courses 
Podcast 
Top Tools 

Partner 
Events 

Related Topics 
Digest Explainer Articles Guides News Robotics Insider 

Articles 
View All 

Loading stories 

Resource Hubs 
What Makes GTM AI Scale 

Featured Resources 
Link to What Makes GTM AI Scale 

What Makes GTM AI Scale 

Scalable go-to-market AI takes more than connected tools. See how context, agents, and a shared workspace turn scattered workflows into a system that can act on live revenue data. 

linkedin 

instagram 

x 

facebook 

youtube 

rss 

Newsletter 

AI Courses AI Courses 
Podcast Podcast 
Top Tools Top Tools 
Blog Related Topics 
Digest Explainer Articles Guides News Robotics Insider 

Top Articles 

Loading stories 

Partner Partner 
Events Events 
Resources Resource Hubs 
What Makes GTM AI Scale 

Featured Resources 
Link to What Makes GTM AI Scale 

What Makes GTM AI Scale 

Scalable go-to-market AI takes more than connected tools. See how context, agents, and a shared workspace turn scattered workflows into a system that can act on live revenue data. 

SHARE 

Add The Neuron to favorites 

😺 DeepMind turned 28,000 papers into code 
Written By 

Corey Noles 
Co-Authors 

Corey Noles 

Corey Noles 
Dec 7, 2026 

· 8 minute read 

Welcome, humans. 

So apparently the NSA would like to read the AI labs' homework before anyone else does. Reuters reported that the agency is weighing new rules for AI-powered cryptography work. That could mean security clearances for the people doing it and first access to any significant code-breaking findings, according to two people familiar with the matter. Group project energy, except the teacher is the NSA and gets to read your paper first. 

Quick refresher on why a spy agency cares. Encryption is the math that scrambles your bank login and your texts so only the right person can unscramble them, and breaking it means finding a shortcut through that math. AI models keep getting better at exactly that kind of puzzle. The catch: none of this is official. Reuters couldn't say how the restrictions would work or who they would cover, and nobody has confirmed the earlier reports that the agency asked labs to pause this research. 

For what it's worth, the NSA and its partner agencies said the AI findings so far don't pose an immediate, widespread threat, and urged a faster move to quantum-resistant encryption (locks built to hold up against future computers). No panic needed. Maybe just a good week to install your phone updates. 

Here’s what happened in AI today: 

😺 DeepMind turned 28,000 math papers into checkable code 

📰 Hugging Face CEO defended Nvidia's $12.93B deal 

📰 Study found AI writing in state supreme court opinions 

🍪 Nibbu puts Claude Code approvals in your Mac's notch 

🎓 Show AI examples to get the style you want 

…and a whole lot more that you can read about here. 

😺 DeepMind Had AI Turn 28,000 Math Papers Into Code a Computer Can Check 

Google DeepMind quietly put something on GitHub last week with no launch post, and X found it on Saturday. It's called Formal Papers : AI-written versions of 27,939 published math and computer science papers, rewritten in a programming language called Lean so a computer can check every step of the reasoning. 

Here's why that's a big deal. A math proof is a chain of steps, and normally a few human referees read it and decide whether they believe it. Lean works like a robot with zero common sense. You spell out every definition and step so precisely that it can follow along without guessing, and if it reaches the end, the logic holds. Basically spellcheck for arguments. 

DeepMind pointed its Gemini 4 model at the papers (27,286 entries name it, per i10X's count ) and had it rewrite each one as Lean code. No file contains a "sorry," which is Lean's version of "trust me, this step works." 

Here's what's in the repos: 

27,939 papers across 42 repositories sorted by publication period, all Apache 2.0 open source. 

1,109 papers (4.0%) carry a "Refuted Key Results" section: 2.1% of math papers and 5.9% of computer science papers. 

94% of the papers date from 2020 or later, and 19 of the 42 period repos hold only a README and a license. 

That 1,109 number is what went viral, with LuminaBench's post pitching it as AI catching flawed proofs. Here's where I'd slow down. A "refutation" means Lean proved that the Lean version of a claim is false. Say a paper claims something holds for every positive number, and the AI's version forgets the word "positive." Lean tries zero, watches the claim fail, and "refutes" something the author never wrote. Lean can verify the logic, but it can't verify that the translation matched the paper. 

DeepMind's README says as much: the flags often reflect omitted conventions, hidden assumptions, or translation mistakes, not errors in the source papers. And 219 of 920 flagged papers with comparable version data (about 24%) already had a newer arXiv version than the one DeepMind formalized. The fair reading of the 1,109 is leads, not findings. Also, the "every era of math" claim on X is a stretch when the oldest paper in there is from 2004. 

Why this matters: Every paper in this pile is a brick somebody else builds on. Optimization and control is the biggest math category here (2,327 papers, per i10X), and that's the math under logistics, trading models, and how AI models get trained. A cracked brick can sit unnoticed for years, because finding it meant a busy human reading the right paper closely. 

If your job involves checking other people's work, picture an auditor who used to sample invoices and now runs every transaction through automated controls, then chases a short exceptions list. Formal Papers is that, for math: 27,939 papers read, 1,109 on the list. And like in an audit, a flag isn't a finding until someone looks. It's also a template for trusting AI output you can't read line by line. A strict checker handles the logic, and a human confirms the AI understood the assignment. Expect that split anywhere AI drafts something you're accountable for. 

The number to watch isn't 1,109. It's the share of flags that authors confirm versus the share where they reply "your AI misread my definition." The second tells us how often the translation step breaks. 

FROM OUR PARTNERS 

AI sped up coding. Can your code reviews keep up? 

Your coding agent has another change ready. Your team is still reviewing the last one. That gap shows up in Sonar’s 2027 State of Code Developer Survey: 76% of the more than 1,000 developers and engineering managers surveyed said they generate AI-assisted code faster than they can verify it. 

The report breaks down how review workloads have shifted and how teams are changing what they check before code ships. 

🎓 AI Skill of the Day: Show the AI What a Good Answer Looks Like 

Ever asked an AI to "make this clearer" and gotten something shorter, or friendlier, or weirdly formal? "Clearer" can mean five different things, and the model picked one. 

Anthropic's prompting guide has a simple fix. Its "before" version just asks the model to rewrite a technical sentence in plain language (the test sentence is about encryption protocols, because apparently everyone is thinking about locks today ). Its "after" version first shows two sample conversions from jargon to plain English, then asks for the same treatment on the real sentence. The examples reveal the pattern you want, like how simple, how long, and what tone, in a way a description can't. 

So next time, hand the AI your favorite finished work as the style guide. Try this with a real email or summary: 

Use the examples below to learn the level of detail and tone I want. Rewrite the new text for [audience] . Preserve all facts and flag anything unclear instead of filling in gaps.

Example input : [paste original]
Example output: [paste your preferred version]
New text: [paste text] 
Then check the result against the original before you send it, especially anywhere your example simplified things. The AI will copy that habit, and it may smooth over a detail that mattered. 

Have a specific skill you want to learn? Request it here. 

FROM OUR PARTNERS 

Alexa+ Delivers What Other AI Channels Still Promise 

Most AI services require customers to come to them. Alexa+ inverts that model, anticipating need and connecting services to customers at the moment they're ready to act. Relevant, personalized experiences from day one, with built-in payments to complete tasks in conversation. The partners building now are defining what AI-native distribution looks like. 

📰 Around the Horn 

That's Lumina's own tally, so keep a salt shaker nearby. But if even half of those 88 hold up, math had a busy year. 

Microsoft CEO Satya Nadella argued that smarter models only pay off when matched to real business outcomes at sustainable cost, calling the alternative "a railroad to nowhere." 

Hugging Face CEO Clem Delangue told Face the Nation he still trusts Nvidia with his company and called the scrutiny of its pending $12.93B acquisition a "smear campaign." 

Taiwan's economy ministry said it is working with US authorities investigating possible illegal shipments of advanced AI servers to China through third countries, Reuters reported. 

A new study estimated that 3.22% of 2026 state supreme court opinions show signs of AI-assisted writing, the highest of any court level studied. 

Pangram CEO Max Spero said its AI-text detector isn't infallible, naming text that mixes human and AI writing as its weakest spot. 

Vibe-coding startup Anything said it is shutting down its AI app builder, with the editor going dark December 11 and hosted apps going offline January 4. 

Want absolutely EVERYTHING that happened in AI this week? Click here! 

🍪 Treats to Try 

*Asterisk = from our partners (only the first one!). Advertise to 700K+ readers here ! 

*Analyze seven voice AI infrastructure capabilities, from latency and call transfers to data controls, observability, integrations, and cost. Read more 

Nibbu shows your Claude Code and Codex permission requests in your Mac's notch, so you can approve or deny a command without switching back to the terminal (needs macOS 26 or later). 

Human Required blocks the sites and Mac apps you pick when a Claude Code or Codex session needs your input, with a one-click jump back to answer (needs macOS 15 or later). 

PandaProbe records every run of your AI agent, scores whether it worked, and turns failures into fixes it tests against your own checks (free plan, then $299/mo). 

Opsh turns a task you describe into a plan you review, then runs it over SSH on the Linux servers you choose (open-source). 

Toat runs your app chores on its own cloud phone, like comparing deals, reordering regulars, or booking a table. Its makers say it asks before spending money (free on iOS and web, US and India only for now). 

Notion Notetaker transcribes your meetings in Zoom, Google Meet, or Teams, writes up the summary and action items, and files them next to the related tasks and projects in Notion. 

😹 Monday Meme 

Just keep…stirring? 🐟️ 

New from The Neuron: AI Explained 

New episodes air every week on Wednesdays: Spotify | Apple Podcasts | YouTube 

A Cat’s Commentary 

| | That’s all for now. If you want to get featured above, fill out the poll below and tell us how we did today! What'd you think of today's email? / 🐾🐾🐾🐾🐾 Like a hit of catnip 🐾🐾🐾 Good, not great 🐾 It sucked |
|---|---| 

Btw: We just launched a robotics newsletter! Sign up for it here . 

P.S. Want The Neuron just once a week? Use Email preferences in the footer. 

Advertisement 

Advertisement 

Corey Noles 
Managing Editor 

Corey Noles is the Managing Editor of the Sales, Business Intelligence, and IT blogs on TechnologyAdvice.com. He comes to TA with more than 20 years of experience in journalism and publishing, running newsrooms, planning content, chasing beats, and hiring great writers. Throughout his career, Corey has covered all aspects of technology, including artificial intelligence, space, business tech, consumer tech, IoT, and much more. 

In recent months, Corey has begun taking courses in artificial intelligence, Generative AI prompt engineering, AI applications for business, AI strategy for business, machine learning, and applying artificial intelligence in python programming. 

Loading more content… 

Don't fall behind on AI. Get the AI trends & tools you need to know. Join 700,000+ professionals from top companies like Microsoft, Apple, Salesforce and more. 
linkedin 

instagram 

x 

facebook 

youtube 

rss 

Company 
Contact us Advertise with us Newsletter AI Courses Write Anything (with AI) 

Categories 
Blog Resources 

Property of TechnologyAdvice. © 2026 TechnologyAdvice. All Rights Reserved 
Advertiser Disclosure: Some of the products that appear on this site are from companies from which TechnologyAdvice receives compensation. This compensation may impact how and where products appear on this site including, for example, the order in which they appear. TechnologyAdvice does not include all companies or all types of products available in the marketplace. 

Terms of Service Privacy Policy California - Do Not Sell My Information 

Stay in the loop 
Get notified when we publish new articles.