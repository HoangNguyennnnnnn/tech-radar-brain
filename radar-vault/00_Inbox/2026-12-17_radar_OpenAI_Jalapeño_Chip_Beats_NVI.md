---
confidence: low
created: 2026-12-17
published: '2026-12-16T12:41:34.563Z'
source: https://www.theneuron.ai/news/openai-jalapeno-chip-nvidia-17x-per-watt/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# OpenAI Jalapeño Chip Beats NVIDIA by Up to 17x Per Watt

> Nguồn: https://www.theneuron.ai/news/openai-jalapeno-chip-nvidia-17x-per-watt/ · 📅 2026-12-16T12:41:34.563Z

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

OpenAI Jalapeño Chip Beats NVIDIA by Up to 17x Per Watt 
OpenAI ran Meta’s 816-billion-parameter AI model on its first custom inference chip and delivered up to 17 times NVIDIA Vera Rubin’s throughput per watt in a new SemiAnalysis benchmark. The implications for the cost of running AI agents could be enormous. 
Written By 

Corey Noles 
Dec 16, 2026 

· 7 minute read 

OpenAI built its own AI chip, put one of Meta’s biggest AI models on it, and proceeded to absolutely smoke NVIDIA in a new benchmark. 
And we’re talking about NVIDIA’s Vera Rubin. 
According to new benchmarking results published by SemiAnalysis , OpenAI’s first custom AI inference chip, Jalapeño, delivered up to 17.1 times as much AI processing throughput per watt as NVIDIA’s Vera Rubin NVL72 at one of the fastest response-time targets tested. 
OpenAI ran Meta’s Muse Spark Open, an AI model with 816 billion parameters, on SemiAnalysis’s AgentX benchmark. OpenAI submitted the results as an InferenceX Official Preview , which means the numbers could change as validation continues. 
There are some important caveats to that 17x number, which we’ll get into. 
But even after accounting for those, this is a pretty insane showing for a company’s first attempt at building its own AI chip. 

Just look at this chart 
OpenAI just answered one of the biggest questions about Jalapeño 
How did OpenAI pull this off? 
The economics of this thing are wild 
Why every watt matters 
Should NVIDIA be worried? 
Related Reading 

Just look at this chart 

Advertisement 

Source: SemiAnalysis InferenceX , December 14, 2026. 
The purple line is OpenAI’s Jalapeño. The light green line is NVIDIA’s Vera Rubin. 
You want to be as close to the upper-left corner as possible. 
Moving up means you’re processing more tokens per second with the same amount of electricity. Moving left means users are getting their responses faster. 
OpenAI is sitting in a pretty enviable position. 
Here’s how the two systems compare at three different response-time targets highlighted by SemiAnalysis. 

| Response time (P90) | Jalapeño’s throughput per watt advantage |
|---|---|
| ~4.4 seconds | 17.1x |
| ~8 seconds | 3.21x |
| ~13 seconds | 1.41x | 

P90 means 90% of requests finish within that amount of time. 
The distinction here is important. Jalapeño doesn’t make every AI request 17 times faster. Its biggest advantage appears when both systems have to meet an especially demanding response-time target. 
Give NVIDIA more time to respond, and the gap narrows considerably. 
In fact, both systems eventually reach roughly 56 million tokens per second per megawatt on the chart. Jalapeño gets there at around 13 seconds of response time. Vera Rubin takes roughly 19 seconds. 

Advertisement 

And honestly, even that comparison is impressive. 
OpenAI just answered one of the biggest questions about Jalapeño 
When OpenAI and Broadcom unveiled Jalapeño in June, the idea was pretty straightforward. 
OpenAI spends an extraordinary amount of money running AI models. Designing hardware specifically for that job could save it an extraordinary amount of money, too. 
The first benchmarks released in August were already impressive. OpenAI reported between 1.5 and 1.9 times the peak throughput per watt of competing systems across three AI models. 
But SemiAnalysis had a pretty significant criticism of those early results . 
The tests involved relatively straightforward interactions with approximately 8,000 input tokens and 1,000 output tokens. 
Think of uploading a document to ChatGPT and asking it to summarize it. 
Now think about asking Codex to build an entire application. 
It might read dozens of files, write code, run tests, encounter errors, revisit earlier decisions, launch several other agents to work on different problems and repeat that process until everything works. 

Advertisement 

Each of those steps puts additional demands on the hardware. The system has to keep track of an increasingly large amount of information, move data around and accommodate multiple requests happening simultaneously. 
That’s what SemiAnalysis’s AgentX benchmark is designed to simulate. It recreates the traffic patterns of real coding-agent sessions using synthetic content. 
OpenAI came back with results across a range of traffic levels. 
And it did it using a competitor’s model. 
That last part is particularly interesting because it provides further evidence that Jalapeño can efficiently run AI models developed outside OpenAI, even as the company optimizes its hardware around its own products. 
How did OpenAI pull this off? 
One of the biggest challenges in running modern AI models is moving information around quickly enough. 
When an AI model processes your prompt, it generates information that can be saved and reused as the conversation continues. That information is stored in something called a KV cache. 
Imagine having to reread an entire 300-page book every time someone asks you a follow-up question about it. 
The KV cache helps AI systems avoid doing the computational equivalent of that. 

Advertisement 

But moving that saved information between different pieces of hardware can introduce delays, particularly during long, complicated AI agent sessions. 

According to SemiAnalysis’s breakdown of the results , OpenAI used something called aggregated serving across its entire benchmark curve. 
Essentially, the same hardware handles both processing the initial prompt and generating the response. That reduces the need to transfer cached information between separate groups of accelerators and can shorten the wait before the first token appears. 
OpenAI has been pretty explicit about designing Jalapeño around this problem. 
“We designed Jalapeño to minimize data movement and communication delays,” the company explained in August . 
The benchmark suggests that design decision may be paying off. 

Advertisement 

The economics of this thing are wild 
There’s another chart on SemiAnalysis’s dashboard that I think deserves just as much attention. 
Source: SemiAnalysis InferenceX , December 14, 2026. 
This one measures how many tokens each system can process for every dollar spent owning and operating the hardware. 
Under SemiAnalysis’s cost assumptions for companies operating at massive scale, here’s what an hour of running each chip costs. 

| AI accelerator | Estimated ownership cost per chip per hour |
|---|---|
| NVIDIA Vera Rubin | $3.61 |
| NVIDIA GB300 | $2.31 |
| NVIDIA B300 | $2.26 |
| NVIDIA GB200 | $1.86 |
| NVIDIA B200 | $1.73 |
| AMD MI355X | $1.50 |
| OpenAI Jalapeño | $1.27 |
| NVIDIA H200 | $1.22 |
| Google TPU7x | $1.03 | 

Jalapeño’s estimated hourly ownership cost is roughly 65% lower than Vera Rubin’s . 
Individual chip costs only tell you so much because different systems require different numbers of chips to run the same model. That’s where the chart gets particularly interesting. 
At around eight seconds of response time, Jalapeño processes approximately 159 million total tokens per dollar of infrastructure cost. Vera Rubin is in the neighborhood of 50 million. 

Advertisement 

At roughly 13 seconds, Jalapeño approaches 180 million tokens per dollar. 
Those are estimated internal infrastructure costs. Your ChatGPT subscription and API bill are a few steps removed from those numbers. 
Still, imagine what that difference could mean for a company processing trillions of tokens. 
Why every watt matters 
Back in September, I wrote about how my own AI usage had grown from thousands of tokens a day to hundreds of millions . 
At the time, I was looking at how much more AI NVIDIA’s Vera Rubin could deliver for every dollar spent on computing infrastructure. 
Three months later, OpenAI is already putting up numbers like these against that same hardware. 
Consider what happens when a company builds a data center with 100 megawatts of available electricity. 
Once it’s using all 100 megawatts, buying another truckload of AI chips doesn’t magically give it more electricity. 
That’s why SemiAnalysis emphasizes performance per watt . 
If you can process three times as many tokens within the same power budget while maintaining the same response times, you’ve potentially unlocked an enormous amount of additional capacity without waiting for another power plant to come online. 

Advertisement 

That could translate into higher usage limits, less expensive AI services, faster agents or considerably better profit margins. 
Knowing how quickly we’re finding new ways to consume AI, I’d wager we’ll find a way to use every bit of that additional capacity. 
NVIDIA still has another card to play 
There's an important piece of this comparison we haven't talked about yet. 
NVIDIA has been developing an entirely separate inference accelerator called Groq 3 LPX , specifically designed to handle the kind of lightning-fast AI responses where Jalapeño appears to have its biggest advantage. 
The idea is to let different pieces of hardware handle the portions of an AI request they're particularly good at. 
Vera Rubin can handle the heavy lifting involved in processing enormous amounts of information, while Groq's hardware can help generate responses at exceptionally high speeds. 
And the benchmark we're looking at doesn't include that combination. 

When someone asked SemiAnalysis about it on X, the firm explained that Groq LPX is still undergoing software development and performance optimization . 

Advertisement 

I'd love to see OpenAI's Jalapeño go head-to-head with a fully optimized Rubin and Groq system running the same AI model, under the same response-time constraints, with the electricity and operating costs of both NVIDIA systems accounted for. 
That would tell us considerably more about where the economics of AI inference are heading. 
In the meantime, there's something pretty remarkable about the fact that we're even having this conversation about OpenAI's first chip. 
Should NVIDIA be worried? 
I wouldn’t be writing NVIDIA’s obituary just yet. 
For starters, these preview results are specific to one model, one type of workload and particular hardware and software configurations. The benchmark measures the systems’ ability to handle AI requests. It doesn’t tell us how accurately an agent completes its work. 
Then there’s the considerable challenge of getting thousands of these chips working reliably together in production. 
OpenAI has said it plans to begin deploying Jalapeño by the end of 2026 , alongside hardware from NVIDIA, AMD and other partners. 
But there’s a much bigger story developing here. 
Google has its TPUs. Amazon has Trainium. Microsoft has Maia. And now OpenAI has a working first-generation chip that’s already competing with some of the most advanced AI hardware NVIDIA has ever produced. 

Advertisement 

OpenAI also disclosed in August that its second-generation chip was deep in development and its third generation was already taking shape. 
That’s the part I’d be thinking about if I were NVIDIA. 
This is OpenAI’s first chip. 
What does the third one look like? 
Featured image uses a photograph of Jalapeño by OpenAI . 
Related Reading 
AI Is Getting Cheaper. My Token Usage Is Going Through the Roof. — A closer look at Vera Rubin’s economics and why falling inference costs could fuel an explosion in AI consumption. 
AMD’s Helion Could Change the Cost of Running AI Agents — AMD is tackling the growing computing demands of AI agents with its own approach to infrastructure design. 
NVIDIA Wants to Own Every Layer of the AI Economy (And GTC 2026 Was the Blueprint) — A breakdown of NVIDIA’s broader hardware strategy and the competitive landscape Jalapeño is entering. 

Advertisement 

Advertisement 

Corey Noles 
Managing Editor 

Corey Noles is the Host of The Neuron: AI Explained podcast and Managing Editor of AI and Experimental Content at TechnologyAdvice, where he leads the charge in testing and refining emerging content strategies across the company's portfolio. 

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