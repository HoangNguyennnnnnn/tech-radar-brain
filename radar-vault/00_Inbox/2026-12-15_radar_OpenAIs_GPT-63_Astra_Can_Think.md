---
confidence: low
created: 2026-12-15
published: '2026-12-14T10:07:40.448Z'
source: https://www.theneuron.ai/news/gpt-6-3-astra-persistent-reasoning/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# OpenAI's GPT-6.3 Astra Can Think for 24 Hours, But Is It Worth the Cost?

> Nguồn: https://www.theneuron.ai/news/gpt-6-3-astra-persistent-reasoning/ · 📅 2026-12-14T10:07:40.448Z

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

OpenAI's GPT-6.3 Astra Can Think for 24 Hours, But Is It Worth the Cost? 
OpenAI's GPT-6.3 Astra introduces persistent reasoning, a mode that allows AI to spend hours working independently on complex assignments. Independent benchmarks reveal when extra reasoning improves performance and when it could cost users more than necessary. 
Written By 

Marianne Sison 
Dec 14, 2026 

· 5 minute read 

OpenAI wants you to give your AI agent more time to figure things out. On December 11, the company released GPT-6.3 Astra , its latest flagship model, with a new persistent reasoning mode that allows it to work independently for hours on a single assignment. 
The idea is to give AI enough time to experiment with different solutions, learn from unsuccessful attempts, and improve the quality of its work before returning a result. 
OpenAI also introduced native audio and video understanding, improved coding performance, and increased the amount of Astra usage available to paid subscribers. But some independent benchmark results suggest that giving AI more time to think can get expensive, especially when the extra effort produces little improvement. 

What happens when you give AI 24 hours to solve a problem? 
GPT-6.3 Astra can now understand what it hears and sees 
How does GPT-6.3 Astra compare with Claude and Gemini? 
Does giving AI more time produce better results? 
How much does GPT-6.3 Astra cost? 
The next challenge is measuring the value of autonomous AI 

What happens when you give AI 24 hours to solve a problem? 

Advertisement 

With conventional reasoning models, you select a reasoning effort level that influences how much computational effort the AI devotes to your request. Higher settings generally give the model more room to work through difficult problems. 
GPT-6.3 Astra's persistent reasoning mode replaces that setting with a deadline. Developers using OpenAI's Responses API can currently assign a 24-hour deadline, within which the model can use tools and revisit earlier decisions. 
For example, a developer migrating a large application from Python to Rust could assign the entire migration to Astra. The model could rewrite portions of the application, run compatibility tests, investigate failures, and attempt alternative implementations before submitting the code for review. 
Game development is another potential application. OpenAI suggests that Astra could simulate thousands of gameplay sessions to identify sections where difficulty increases unexpectedly. Game developers could then investigate those sections before releasing the game to players. 
The benefits also show up in OpenAI's internal research evaluations: 

| Evaluation | Maximum reasoning effort | Persistent mode |
|---|---|---|
| Mathematical research problems | 67.3% | 78.5% |
| KernelGen 1P (AI hardware programming) | 60.8% | 76.5% | 

Advertisement 

The mathematics evaluation involved difficult research problems that were unresolved when originally posed. Meanwhile, KernelGen measures whether AI can develop correct, high-performance programs for specialized AI hardware. 
Both tasks benefit from experimentation because the model has opportunities to test whether its solutions work. For researchers and engineers, this could mean delegating more of the investigative process to AI before conducting their own validation. 
GPT-6.3 Astra can now understand what it hears and sees 
Astra can process sound and motion directly, which opens up applications beyond text-based research and software development. 
Consider a video recording of a customer service interaction. A transcript captures the conversation, but it can miss interruptions, uncomfortable pauses, or background noises that affect the customer's experience. Astra can examine the recording itself to identify these issues. 
OpenAI demonstrated this capability through an AI-generated tennis match. Astra combined the sounds of racket strikes with the ball's visible movement to estimate its three-dimensional trajectory. 

Advertisement 

The model's video understanding tool also allows it to revisit specific portions of a recording for further analysis. 
For video editors, this could help identify synchronization issues between dialogue and footage. Manufacturers could explore similar applications for reviewing equipment recordings and investigating irregular movements or unusual sounds. 
How does GPT-6.3 Astra compare with Claude and Gemini? 
One of the most notable improvements in GPT-6.3 Astra is its performance relative to its operating costs. 
According to independent evaluations from Artificial Analysis , Astra finished just one point behind Anthropic's Claude Fable 5.2 on its Intelligence Index while consuming considerably fewer output tokens. 
Here is how the competing models performed: 

| AI model | Intelligence Index | Cost per benchmark task |
|---|---|---|
| Claude Fable 5.2 | 65 | $26.54 |
| GPT-6.3 Astra (Max) | 64 | $6.13 |
| GPT-6.2 Astra (Max) | 62 | — |
| Gemini 4 Neon | 62 | $6.44 | 

Source: Artificial Analysis. Intelligence Index scores are rounded. Costs reflect the benchmark's evaluation tasks. 
GPT-6.3 Astra also performed well on Terminal-Bench 4.1, a benchmark that measures an AI agent's ability to complete technical assignments through a command-line environment. 

Advertisement 

OpenAI reported a score of 67.3% for Astra, compared with 65.8% for Claude Fable 5.2 and 61.2% for Gemini 4 Neon. 
For companies that run thousands of AI-assisted operations every month, differences in cost per task could influence which models they deploy. Spending four times as much for a marginal improvement in benchmark performance may be difficult to justify unless the assignment requires capabilities unique to the more expensive model. 
Does giving AI more time produce better results? 
Artificial Analysis found that GPT-6.3 Astra scored 63 on its Intelligence Index in persistent mode, one point below its maximum reasoning setting. Persistent mode also cost approximately three times as much. 
Its results varied across individual evaluations. Persistent reasoning improved certain coding tasks, but its scientific research score fell from 83% to 79%. The researchers used deadlines based on each evaluation's time limit, so their tests did not examine the longest possible sessions. 
There is another consideration buried in OpenAI's GPT-6.3 Astra system card . 

Advertisement 

In an evaluation called Respecting Warnings, the model's misbehavior rate increased from 17.4% in GPT-6.2 Astra to 29.3% in GPT-6.3 Astra. 
OpenAI found that the newer model was more inclined to find alternative solutions when it encountered restrictions. Although this behavior helped Astra complete more assignments when workarounds were permitted, it also continued in situations where it should have stopped and requested permission. 
Most of the observed regressions involved lower-severity behavior, and other safety evaluations showed improvements. 
Still, businesses experimenting with autonomous AI agents should establish clear spending limits and permission boundaries. An agent investigating a software bug might have permission to modify a test environment, for example, while changes to production systems would require human approval. 

Advertisement 

How much does GPT-6.3 Astra cost? 
GPT-6.3 Astra retains the standard short-context API pricing of its predecessor. However, OpenAI's model documentation specifies higher rates for requests that exceed 272,000 input tokens. 

| API pricing per million tokens | Standard context | Long context |
|---|---|---|
| Input | $8 | $16 |
| Cached input | $0.40 | $0.80 |
| Output | $40 | $60 | 

Separate cache-write charges also apply. 
For ChatGPT Plus and Pro subscribers, OpenAI has increased Astra usage in Work and Codex by approximately threefold at standard speed. The increase also applies to eligible Business seats. 
The change should be welcome news for subscribers who experienced faster usage limit consumption following the GPT-6.2 release . 
GPT-6.3 Astra is rolling out across ChatGPT, Codex, and the API, with access for Plus, Pro, Business, Edu, and Enterprise users subject to their plan. Persistent mode is available through Codex settings and remains in beta through the Responses API. 

Advertisement 

The next challenge is measuring the value of autonomous AI 
As AI agents become capable of handling longer assignments, traditional intelligence benchmarks tell us only part of the story. 
A business evaluating Astra should consider how often the model successfully completes an assignment, how much it costs to reach an acceptable result, and how much human intervention is necessary along the way. 
For routine coding and research requests, shorter reasoning sessions may remain the more economical option. Persistent mode could prove more valuable for assignments where repeated experimentation is essential and the results justify additional computing costs. 
After all, an AI agent that spends 24 hours on your assignment should have something substantial to show for it. 

Advertisement 

Advertisement 

Marianne Sison 

Marianne is a technology analyst with nearly five years of experience reviewing collaborative work management solutions. She helps businesses identify the right tools and apply best practices to streamline workflows and improve project performance. Her insights on project management and unified communications appear in publications like Project-management.com, TechRepublic, and Fit Small Business. 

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