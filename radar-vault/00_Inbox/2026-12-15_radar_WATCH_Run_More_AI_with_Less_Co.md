---
confidence: low
created: 2026-12-15
published: '2026-12-14T21:16:51.027Z'
source: https://www.theneuron.ai/newsletter/watch-run-more-ai-with-less-computer/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# 😸 WATCH: Run More AI with Less Computer?!

> Nguồn: https://www.theneuron.ai/newsletter/watch-run-more-ai-with-less-computer/ · 📅 2026-12-14T21:16:51.027Z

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

😸 WATCH: Run More AI with Less Computer?! 
Written By 

Jaren Nichols 
Co-Authors 

Jaren Nichols 

Khan Smith 

Kimberlee Tom DP 
Dominique Pugh 

Muhammad Usman 

Eddie Pinto 

Snket Desai 

Max Crampton-Thomas 

Mike Toole 

Kirsten Doyle 
Dec 14, 2026 

· 7 minute read 

Welcome, humans. 

How much of an AI model could you throw away before it starts getting noticeably dumber? According to physicist Dr. Román Orús, co-founder of Multiverse Computing , quite a bit. His team has compressed some language models by as much as 95%. Across its compression work, Orús says the average loss in benchmark accuracy is around 3%. 

In our latest episode of The Neuron AI Explained , Corey Noles sits down with Orús to explore how math developed to study quantum physics is making AI smaller, cheaper, and easier to run on our own computers. They also get into what happens when you bring an actual quantum computer into the equation. 

Our favorite moments: 

(26:34) What breaks first when you shrink an AI? Interestingly, a model can still hold a perfectly normal conversation even as its ability to reason starts deteriorating. Orús explains what his team watches for. 

(35:37) Teaching a quantum computer to talk. Multiverse has already conducted a pilot experiment involving language models and real quantum hardware. Orús explains why he's excited about the results and what's holding the technology back. 

(09:46) How to perform surgery on an AI model. Orús walks us through the four stages of compression, including a process called "healing" that restores capabilities lost along the way. 

(25:01) They're working on trillion-parameter models. When Corey asks whether they've attempted to compress models of that size, Orús reveals they're already burning GPU time doing exactly that. 

(28:49) Running AI without a GPU. A collaboration with HPE and Intel roughly doubled speech-to-text throughput using server CPUs alone. Imagine what that could mean for businesses with rooms full of perfectly good servers. 

One particularly interesting thing Orús shared: larger models tend to be easier to compress than smaller ones because, in his experience, they contain more redundant information. There may be considerably more room for improvement in today's biggest models than we realize. 

Why watch? Whether you're experimenting with models in Ollama, paying an API bill for an AI application, or wondering how much RAM your next computer actually needs, this conversation will help you understand why a model's parameter count doesn't tell you everything about its intelligence. 

Watch or listen: YouTube | Spotify | Apple Podcasts 

P.S. Jump to (33:15) to hear how Multiverse used an IBM quantum computer to help generate training data for its Quasar 1.1 model. This is a particularly neat example of how advances in quantum computing and AI could feed into one another. 

Keep scrolling for a closer look at how AI compression works, some compressed models you can download yourself, and why Amazon is building its own AI chips. 

Additional Resources: How do you shrink an AI without making it dumber? 

If you've ever downloaded a quantized model to run on your computer, you're already familiar with one form of AI compression. 

Quantization essentially reduces the numerical precision used to store a model's weights. You still have the same number of parameters, but storing them requires less memory. 

Multiverse takes a different approach using something called tensor networks . These are mathematical tools that help researchers identify how different pieces of information within a system relate to one another. 

Here's how the company puts that idea to work through its CompactifAI compression technology : 

Profiling: Examine the model layer by layer to determine where information is redundant and how aggressively each layer can be compressed. 

Compression: Remove redundant information and reduce the number of parameters needed to represent the model. 

Healing: Retrain the smaller model, sometimes using the original model as its teacher, to recover capabilities lost during compression. 

Post-processing: Apply additional techniques, such as quantization or further training, to improve performance and make the model easier to deploy. 

What's particularly cool is that several compression techniques can be combined. You don't necessarily have to choose between a compressed model and a quantized one. 

Want to explore this yourself? 

Comet 60B : Multiverse took NVIDIA's 124.5B-parameter Nemotron 3.5 Super VL model and compressed it to 61.1B parameters while retaining support for text, images, and video. In the company's testing, it came within five points of the original on 26 of 28 benchmarks. 

Multiverse on Hugging Face : Explore the company's collection of downloadable compressed models, including options for considerably less powerful hardware. 

Luminary : A tool for evaluating which AI model works best for your particular business application, taking into account cost, latency, and how successfully it completes tasks. 

Inside Quasar 1.1 : A technical look at how quantum-generated data became part of the training process for a 438B-parameter AI model. 

Quantum-enhanced language models : For our more technically inclined readers, here's the research paper detailing an experiment that integrated quantum circuits running on IBM hardware into existing language models. 

One important distinction: the compressed models you can download today run on conventional hardware. You don't need a quantum computer in your basement. 

Which is probably good news for your electric bill. 

🎙️ In Case You Missed It… 

Four recent interviews and episodes we think you’ll love. 

1. Why is Amazon building its own AI chips? 

TL;DW: AWS VP and Chief Trainium Architect Ron Diamant explains why Amazon is investing in its own AI processors, how it measures their value, and why every chip it installs already has a customer waiting for it. 

Why watch: If you're trying to understand the economics behind AI infrastructure, this conversation explains what companies actually stand to gain by moving beyond GPUs. 

Watch or Listen: YouTube | Spotify | Apple Podcasts 

2. Shipping more AI-written code than you can review? 

TL;DW: Former GitHub CEO Thomas Dohmke and Apiiro co-founder Idan Plotnik talk through what happens when coding agents outpace line-by-line review. One of Thomas's agents left a 20-minute recording in his repo, and the agent's session history helped him figure out how it got there. 

Why watch: If you've ever approved an agent's plan a little too quickly, this gives you a way to decide which changes still need a human sign-off. 

Watch or Listen: YouTube | Spotify | Apple Podcasts 

3. Picking one AI platform for a 10-person team? 

TL;DW: At The Neuron IRL in San Francisco, a startup adviser asked Corey where a small team should start. Someone working alongside 6,000 developers had a different answer. 

Why watch: The two answers help you decide which tools to standardize and where to let people choose. 

Watch or Listen: YouTube | Spotify | Apple Podcasts 

4. How much should your work AI know about you? 

TL;DW: Three Microsoft executives explain how GitHub chooses where to run a model, how Copilot handles personal context, and how a Saturday request from Satya Nadella turned into a dashboard. 

Why watch: Corey's work AI knows his calendar. His personal AI knows how he cooks chicken. It's a surprisingly good test of which details you'd want an assistant to carry between the two. 

Watch or Listen: YouTube | Spotify | Apple Podcasts 

Bonus | Open-weight AI is having a moment. 

If today's conversation has you thinking more about running your own AI models, check out our recent coverage of open-weight models accounting for 62% of AI traffic measured in a recent report . 

And if you want to understand how everyday people can build and customize models of their own, don't miss our conversation with Hugging Face's Jeff Boudier . 

Enjoy these conversations? Subscribe to The Neuron on YouTube to catch our upcoming interviews, AI news livestreams, and hands-on explorations of new technology. 

Stay curious, 

The Neuron Team 

| What'd you think of this podcast episode? Pick an answer below, then tell us why with the "additional feedback" option. |
|---|
| 🐾🐾🐾🐾🐾 Exactly what I wanted!!! More like this... 🐾🐾🐾 Pretty interesting, for what it was! 🐾 Not for me (and here's why). | 

Advertisement 

Advertisement 

Jaren Nichols 
President and Chief Operating Officer at PDQ 

Jaren Nichols has served as President and Chief Operating Officer at PDQ, a provider of endpoint management and IT automation solutions. His leadership focuses on business growth and operational strategy, supporting PDQ’s mission to simplify IT management through automated patching, software deployment, and device management solutions. 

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