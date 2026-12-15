---
confidence: low
created: 2026-12-16
published: '2026-12-15T08:02:47.741Z'
source: https://www.theneuron.ai/news/deepseek-ai-model-nvidia-huawei-chips/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# DeepSeek Still Uses Nvidia Chips. What Does That Mean for China's AI Ambitions?

> Nguồn: https://www.theneuron.ai/news/deepseek-ai-model-nvidia-huawei-chips/ · 📅 2026-12-15T08:02:47.741Z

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

DeepSeek Still Uses Nvidia Chips. What Does That Mean for China's AI Ambitions? 
DeepSeek's latest AI model improves autonomous computer use and coding performance at unchanged API prices. Its use of Nvidia and Huawei chips also offers clues about China's progress toward semiconductor independence. 
Written By 

Marianne Sison 
Dec 15, 2026 

· 5 minute read 

DeepSeek has a new AI model that can handle more complicated computer tasks and tackle harder math problems. It also comes with a nice bonus for developers: the upgrade costs the same as its predecessor. 
But perhaps the most interesting detail about this release is the hardware DeepSeek used to build it. 
On December 14, DeepSeek released V4.1-Flash-1214 , an upgraded version of its Flash model trained on a combination of Nvidia GPUs and Huawei's Ascend 950DT chips. You can already access the model through DeepSeek's website, mobile app, and API. 
The timing is interesting because the US introduced additional restrictions on China's access to advanced computing resources less than a month ago. China has been investing heavily in its own AI chips, yet one of its most prominent AI companies continues to use American hardware. 
How close is China to developing competitive AI models entirely on its own chips? 

Why is DeepSeek still using Nvidia chips? 
Why the US chip restrictions matter here 
What can you actually do with the new DeepSeek? 
How does DeepSeek compare with OpenAI and Anthropic? 
DeepSeek wants AI to help improve its own technology 
What does this mean for AI users and developers? 

Why is DeepSeek still using Nvidia chips? 

Advertisement 

Part of the reason Nvidia is so difficult to replace has to do with software. 
Over the years, AI developers have built an entire ecosystem of tools and software libraries around CUDA, Nvidia's computing platform. Researchers know how to train models on Nvidia chips, troubleshoot performance issues, and get thousands of processors to work together. 
Moving to another chip manufacturer can involve rewriting software and figuring out how to achieve similar computing performance on different hardware. That's a considerable engineering challenge when you're training large AI models. 
DeepSeek has been working on this for months. As we reported in September , the company released several software components to make its AI infrastructure compatible with Huawei's Ascend chips. 
It also updated DeepInfer , its open-source inference framework, with additional optimizations for Huawei hardware. Inference is essentially what happens when a trained AI model processes your requests and generates responses. 

Advertisement 

Now we know Huawei's chips were also involved in training DeepSeek's latest model. 
What we don't know, however, is how much of the work Huawei handled. As The Next Web reported , DeepSeek hasn't disclosed which Nvidia chips it used or how it acquired them. 
Huawei could have handled a substantial portion of the training, or Nvidia could still be doing most of the heavy lifting. DeepSeek's announcement leaves both possibilities open. 
Why the US chip restrictions matter here 
Chinese AI companies have previously been able to rent computing resources from overseas data centers, even when certain advanced chips were difficult to purchase directly. 
On November 19, the US Department of Commerce introduced new semiconductor export regulations that restrict certain arrangements involving remote access to advanced computing resources. 
For companies like DeepSeek, this could complicate plans to train future AI models. Training requires enormous amounts of computing power, and developers need a reliable supply of hardware to continue improving their models. 

Advertisement 

To be clear, DeepSeek's use of Nvidia chips doesn't mean the company violated any export restrictions. We simply don't have enough information about the hardware involved. 

However, you can see why DeepSeek has an incentive to invest in Huawei's chip ecosystem. If the company can run more of its AI workloads on domestically produced hardware, future changes to US export policies could have less influence over its development plans. 
What can you actually do with the new DeepSeek? 
DeepSeek has put considerable effort into improving its model's ability to work as an AI agent, particularly for tasks that involve computers and software development. 
Through compatible agent frameworks, the upgraded model can interpret what's displayed on a computer screen and interact with applications. 
You could, for instance, ask an AI agent to go through a folder of research documents and prepare a report based on their contents. With the appropriate tools and permissions, the agent could open the files, extract the information it needs, and compile its findings. 
DeepSeek supports several popular agent frameworks, including Claude Code, Codex, and OpenCode. 

Advertisement 

The company has also improved something called parallel tool calling. The concept is fairly simple: an AI agent can use multiple tools at the same time instead of waiting for each individual operation to finish. 
If you ask an agent to research five companies, it could look up information about several of them simultaneously. For assignments that involve dozens of individual operations, this could save a considerable amount of time. 
According to DeepSeek, the updated model completes tasks faster while generating roughly the same number of output tokens as its predecessor. 
How does DeepSeek compare with OpenAI and Anthropic? 
DeepSeek shared the following benchmark results in its official model card on Hugging Face : 

| Benchmark | Previous DeepSeek Flash | New DeepSeek Flash | GPT-6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|
| Terminal-Bench 4.1 | 39.2 | 61.1 | 61.5 | 66.4 |
| Terminal-Bench Science 0.1 | 11.3 | 46.5 | 67.1 | 63.3 |
| SWE-sweep | 4.9 | 13.1 | 11.6 | 10.1 |
| OSWorld V2.1 | 74.9 | 83.3 | 75.5 | 87.2 |
| THU-ResearchMath | 42.7 | 65.7 | 86.2 | 81.3 | 

The biggest improvements are in tasks that involve computer operations and technical problem-solving. 
On Terminal-Bench 4.1, which tests how well AI agents perform tasks through a command-line interface, DeepSeek comes remarkably close to GPT-6.2 Sol. It also outperforms both OpenAI and Anthropic on SWE-sweep, a software engineering benchmark. 

Advertisement 

There's still considerable room for improvement in scientific reasoning and advanced mathematics, where both competitors outperform DeepSeek. 
Of course, these are DeepSeek's own benchmark results. The company conducted its coding-agent tests through Claude Code, while its OSWorld evaluation covered an offline subset of 82 tasks. We'd need independent testing to get a better idea of how the models compare under everyday working conditions. 
DeepSeek wants AI to help improve its own technology 
DeepSeek is also exploring whether its AI models can contribute to the engineering work required to build future AI systems. 
The company developed two internal benchmarks. One tests whether its model can handle engineering tasks related to AI training infrastructure. The other evaluates its ability to write optimized code for Huawei's Ascend 950DT chips. 
Why spend time teaching an AI model to write code specifically for Huawei processors? 

Remember how difficult it is for AI companies to move away from Nvidia's software ecosystem? If an AI model can help engineers write and optimize software for alternative chips, some of that development work could become easier. 

Advertisement 

Over time, DeepSeek could use its own models to improve the software needed to train future models on Chinese hardware. 
We're still a long way from AI systems that can independently redesign and improve themselves, but DeepSeek is exploring a specific engineering application of recursive self-improvement. 
What does this mean for AI users and developers? 
DeepSeek has released the model weights under the MIT license, so developers can download and modify the model for their own applications. API pricing also remains unchanged. 
For anyone building AI agents, that's good news. If the upgraded model can complete more assignments successfully on its first attempt, developers could spend less money on repeated API requests and less time correcting the AI's mistakes. 
The hardware developments could have longer-term consequences for the cost of AI. More competition among chip manufacturers could eventually give developers additional options when choosing where to train and run their models. 
I'll be particularly interested in what hardware DeepSeek uses for its next major release. The involvement of Huawei in this upgrade suggests that Chinese chips are becoming more relevant to the company's development process. Whether DeepSeek can eventually train a competitive AI model entirely on domestic hardware remains an open question. 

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