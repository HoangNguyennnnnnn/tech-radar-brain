---
confidence: low
created: 2026-12-18
published: '2026-12-17T09:30:27.215Z'
source: https://www.theneuron.ai/newsletter/google-s-cyber-ai-found-100-zero-days-in-48-hours/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# 🐱 Google's cyber AI found 100+ zero-days in 48 hours

> Nguồn: https://www.theneuron.ai/newsletter/google-s-cyber-ai-found-100-zero-days-in-48-hours/ · 📅 2026-12-17T09:30:27.215Z

Skip to content 

🐱 Google's cyber AI found 100+ zero-days in 48 hours 

By Marianne Sison , Marianne Sison and Corey Noles 
Dec 17, 2026 7 min read 

Add The Neuron to favorites 

Welcome, humans. 

Okay, so apparently robots are getting better at finishing their chores. Physical Intelligence's new π₁: model can follow complex instructions involving multiple physical actions, from unpacking groceries to preparing an entire dish. 

Physical Intelligence demonstrates its new π1 robot model autonomously unpacking groceries and following complex instructions. 

The company estimates that π₁ can handle tasks that require 10x as much human work as its previous best model. Its physical task horizon jumped from 39 seconds to nearly seven minutes, based on how long a human operator would need to perform a task and how much progress the robot made. 

The more elaborate demos required additional training, but watch what these robots can do . At this rate, my robot might learn to put away the laundry before I do. 

Here’s what happened in AI today: 

🐱 Google introduced Titanium to find hidden software vulnerabilities. 

⚖️ Four states sued AI companies over frontier-model safety. 

🏫 Google agreed to a $1B school AI settlement. 

💰 Anthropic discussed $17B in Nvidia chip financing. 

🎙️ Krisp launched voice isolation for AI agents. 

... and a whole lot more that you can read about here . 

🐱 Google's new cybersecurity AI uncovered 100+ zero-day vulnerabilities in 48 hours. 

Google's Gemini Titanium led the ExploitBench PLUS cybersecurity benchmark with a 63.5% score, ahead of GPT-6.2 Astra (40.4%) and Claude Mythos 5.2 (36.5%). 

Google introduced Gemini Titanium , its first dedicated frontier cybersecurity model. And unless you're an approved security partner, you won't be getting your hands on it anytime soon. 

Titanium can investigate software vulnerabilities, assess security risks, and help developers repair the underlying code. It can also investigate suspicious activity across corporate networks and test the security of other AI systems. 

Imagine you're responsible for securing a web browser used by billions of people. A flaw buried somewhere in millions of lines of code could expose users to an attack. 

Finding the flaw is only part of the job. Your team also needs to determine how dangerous it is and develop a fix that preserves the software's existing functionality. 

Google wants Titanium to help automate that entire process. 

Here's what happened when Google put Titanium to work: 

Chrome's security team discovered 140 previously unknown vulnerabilities. Titanium found 5x more verified vulnerabilities than competing models in its class. 

Google's security operations team reported 85.2% accuracy on real customer alert benchmarks and more than 2.3x the speed of its previous top-scoring model. 

Five external researchers and research groups discovered and reported more than 100 zero-day vulnerabilities within 48 hours. 

A zero-day vulnerability is a previously unknown software flaw that may leave defenders no opportunity to prepare a fix before someone can exploit it. Google says the researchers' findings are undergoing responsible disclosure, which gives affected organizations an opportunity to address them. 

Imagine being the developer who comes into work and finds an AI-generated backlog of security fixes. 

So who's getting access? Google created Fairwind Beacon, a restricted tier of its cybersecurity program for vetted organizations. Approved partners can access Titanium through its API, with access through Google's automated bug-fixing agent CodeMender planned for the coming weeks. 

Google joins Anthropic and OpenAI in the race to develop advanced AI systems for cybersecurity. 

Our take: Finding more than 100 reported zero-days in just 48 hours suggests Titanium can accelerate the discovery stage of security research, particularly when experienced researchers direct the testing. 

But the reported count doesn't establish how many flaws are critical or how quickly organizations can resolve them. The findings still need verification and coordinated disclosure. Finding the problems is impressive. Getting them fixed is the harder group project. 

If AI starts discovering vulnerabilities faster than developers can repair them, security teams will need to prioritize by how easily attackers could exploit each flaw and how much harm it could cause. 

A remotely exploitable bug in a public service deserves attention before an issue that requires unusual conditions. AI-assisted validation and patch suggestions could help teams work through the queue, but safe deployment still requires careful testing. The number worth watching next is how many serious vulnerabilities get fixed, rather than how many get reported. 

Explore Titanium's cybersecurity results. 

FROM OUR PARTNERS 

How Meta cut app deploys from hours to minutes 

A one-line Helm change could take a working day to ship at Meta, because app updates shared a Terraform workflow with infrastructure. Meta’s Cloud Foundation team kept Terraform for infrastructure and moved application delivery to Argo CD and Kargo, open source projects whose original creators founded Akuity. Meta reports routine updates now deploy and pass health checks in minutes, down from more than four hours. The team’s case study won the 2026 CNCF End User Case Study Contest at KubeCon + CloudNativeCon North America. Read the case study. 

🧠 AI Skill of the Day: Teach your voice agent to ignore background conversations. 

Ever tried talking to an AI voice assistant in a crowded coffee shop? Someone at the next table could accidentally interrupt your conversation with the AI. 

Krisp's new Voice Isolation API addresses this problem by filtering out other voices before the audio reaches the system responsible for transcribing speech and deciding when the assistant should respond. 

The order matters. If the AI receives audio from multiple speakers, it could interpret someone else's conversation as part of your request. 

If you're building or evaluating a voice agent, try this experiment: 

Record a conversation with another person speaking nearby. 

Run the recording through your voice agent with voice isolation enabled and disabled. 

Compare transcription errors and how often the agent interrupts the intended speaker. 

Listen to the filtered recording to check whether any important words disappeared. 

You can use the results to assess whether the voice agent can handle the environments where your customers actually use it. 

A quiet demo room is a pretty forgiving test. 

Have a specific skill you want to learn? Request it here. 

FROM OUR PARTNERS 

About 25% of visitors to Fingerprint's own site are bots, and some customers see over 50%. 

About 25% of visitors to Fingerprint's own site are bots, and some customers see over 50%. Fingerprint names nearly 500 bots, AI agents, and AI assistants, so you know who's visiting before you set rules. 

See how to detect AI agents for free with Fingerprint. 

📰 Around the Horn 

Google demonstrates Gemini Live Duplex 1 processing live video and audio while responding in real time, allowing more natural, uninterrupted conversations. 

Four U.S. states sued major AI companies, seeking independent safety oversight and a pause on specified high-risk model development. 

Google agreed to a $1B settlement and will allow schools to disable AI features in Google Search. 

Anthropic entered talks for roughly $17B in financing to purchase Nvidia chips, according to reports. 

New York's attorney general reportedly opened an investigation into what Nvidia's board knew about its CEO's relationship with a businessperson. 

Cyera raised $1B at a $20B valuation to expand technology that monitors AI agents' access to company data. 

Want more AI news? Read today's full digest. 

🍪 Treats to Try 

*Asterisk = from our partners (only the first one!). Advertise to 700K+ readers here ! 

*Analyze seven voice AI infrastructure capabilities, from latency and call transfers to data controls, observability, integrations, and cost. Read more 

Gemini Titanium helps vetted Fairwind partners investigate and remediate security vulnerabilities. 

Hydra 1 Flash is Perplexity's open-weight research model, designed for multiple AI agents to collaborate on research tasks. 

Loyal 6GB compresses a 27B-parameter model into a small package for private, on-device AI assistance. 

Gemini Live Duplex 1 lets developers build voice agents that listen and speak at the same time through the Gemini API. 

Anthropic Rust SDK entered public beta with support for Claude's Messages API and Managed Agents. 

LocalGPT connects a phone to an AI model hosted on the user's own computer. 

Krisp Voice Isolation API removes nearby voices before an AI voice agent transcribes the intended speaker. 

🤔 Thursday Trivia 

One of these is AI, and one is real. Which is which? 

A 

Trivia answer: B is AI-generated; A is a real orchid mantis photographed by Irina Petrova Adamatzky ( Smithsonian Photo Contest ) 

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