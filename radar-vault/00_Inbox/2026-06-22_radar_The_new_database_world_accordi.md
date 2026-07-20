---
type: rss-capture
confidence: low
created: 2026-06-22
published: Mon, 22 Jun 2026 17:40:00 +0200
source: https://www.theregister.com/databases/2026/06/22/the-new-database-world-according-to-google-inexact-queries-and-ai-in-everything/5259454
status: draft
tags:
- type/rss-capture
- radar
---

# The new database world according to Google: Inexact queries and AI in everything

> Nguồn: https://www.theregister.com/databases/2026/06/22/the-new-database-world-according-to-google-inexact-queries-and-ai-in-everything/5259454 · 📅 Mon, 22 Jun 2026 17:40:00 +0200

Databases 
 
 
 The new database world according to Google: Inexact queries and AI in everything 
 'Humans are not going to be using data platforms in the next three to five years,' product exec tells us 
 Tim Anderson Tim Anderson 
 
 
 Published mon 22 Jun 2026 // 16:40 UTC 
 
 
 
 Google Cloud Summit came to London last week, and we took the opportunity to sit down with database execs Sailesh Krishnamurthy (VP engineering) and Yasmeen Ahmad (product executive Agentic Data Cloud). 
 The event was wall-to-wall agentic AI, and true to the theme, Ahmad told us that " we're putting agents at the center ... with the goal that humans are not going to be using data platforms in the next three to five years. It’s going to be humans orchestrating agents, and agents actually doing the work." 
 One of the key AI-driven changes, Krishnamurthy said, is that when retrieving data "it’s not so much about getting the exact results, but getting the best results." 
 REG AD 
 
 MORE CONTEXT 
 Why Amazon hates 'human-in-the-loop' AI governance 
 
 Vercel debuts eve open source agent framework, tries to fix shadow AI with Passport 
 
 ERP users may soon get ahead by going headless, says Rimini Street boss 
 
 Google tells database devs to lean hard on AI for PostgreSQL work 
 
 
 
 For developers skilled in crafting SQL queries that get precise results in the most efficient way, the notion of inexact queries that go through some sort of non-deterministic and compute-expensive parsing may seem like a step backwards. 
 REG AD 
 
 "If you have exact questions, you need to be able to provide exact answers," Krishnamurthy told us. "But I think inexact questions are what people are also going to expect. When you think about agentic workloads and operational databases, you want to be able to ask more flexible questions." An example might be a natural language query that takes into account context, such as previous interactions. 
 Krishnamurthy described "AI native infrastructure," including vector indexing, text indexing, and graph technology where "you combine structured and unstructured data, you have to be operating in terms of inexact results and data quality." 
 The company is also investing in the "knowledge catalog," formerly called Dataplex, which is enterprise search now also treated as context for LLMs (large language models). Knowledge catalog aggregates organization data across multiple sources including structured and unstructured sources. 
 Krishnamurthy said that exact SQL queries are not going away, and that sometimes a "fuzzy question in natural language" might generate an SQL query with exact results. 
 How do you verify that AI-generated SQL is producing the results you want? “The answer is the same, not just about SQL, but about many AI-related things," said Krishnamurthy. “The answer is a set of evals you have to maintain ...  you might start with something where some results work well and some don’t. And then you have to keep iterating on your blueprints and other pieces of context until your eval set is 100 percent working well." 
 By eval set, Krishnamurthy means "a set of questions that are representative tests that users may have, and what is the right query that is generated associated with it, and then a determination of is this query, is this answer correct or not?" 
 Google SQL as used in its distributed Spanner database, PostgreSQL-compatible AlloyDB, and in the BigQuery data warehouse engine now has AI functions such as AI.IF, which evaluates a condition described in natural language and returns true or false. The prompt value is evaluated using a Gemini LLM; and could return an error or null if the model fails such as when unavailable or out of quota. 
 The inefficiency of functions like AI.IF is a problem, but there are possible solutions. One is the idea of proxy models, which Krishnamurthy described as "a tiny model in the database." A proxy model is trained on the fly, based on a small sample of the data. The query engine evaluates the results from the proxy model, and if good enough, uses it for inference in place of a call to the LLM. According to a paper on the subject proxy models "consume about 400x less tokens, and the latency goes down by 30x-100x." 
 REG AD 
 
 We asked Ahmad why she believes humans will soon not interact directly with Google’s data platform. The answer, she said, is based on the idea of intent-driven engineering. "Three years ago everyone was doing prompt training classes. Really, these models were co-pilots or assistants. Now these models are doing multi-step execution, parallel execution, handling complexity. So you can define an intent, a goal, an outcome, and the model will figure out the steps to get there." 
 According to Ahmad, humans will act as orchestrators, thinking about business outcomes, and models will do "the hard graft of figuring out the low-level data wrangling." 
 She said that today’s staff need to be skilled not so much in prompt engineering, but rather using AI for spec-driven development.  "The focus for the human is getting to the right plan and iterating with the model on what is the right way to think about the problem." 
 In business intelligence, she said, companies will move away from dashboards because they only "serve the first layer of predictable questions." In their place will be "conversational analytics for business users." 
 She believes that unwelcome aspects of generative AI, such as hallucinations and prompt injections, are mitigated by improved context, such as from Knowledge Catalog. "I have customers who have got 90 percent plus accuracy with conversational analytics, but that was not the case 18 months ago when the models would get one out of every two questions wrong because they would not have that context." 
 A problem here is that even over 90 percent accuracy is not good enough if you are, for example, a customer of a company with heavy AI adoption confronted with a blocked transaction or other rejection because of an inaccurate response. 
 Another issue is that injecting AI into every interaction means paying for tokens on top of the base compute and storage resources traditionally consumed by cloud database platforms. Higher productivity and reduced staff costs may more than compensate, but this cannot be taken for granted, particularly as reducing the skill barrier with features like conversational analytics also tends to increase usage. 
 Giant cloud providers like Google though have plenty to gain. AI, Krishamurthy told us, is driving growth in data storage as well as token usage. He described " a huge overall growth in the business because everyone needs data … Anthropic, for example, rely on BigTable to store all their prompt information. They have other workloads too which are not public." 
 REG AD 
 
 Two metrics he is permitted to talk to us about, he said, are that Spanner "now runs 7 ½ billion queries per second at the peak … a year back Spanner might have been 5 billion queries per second." 
 Spanner, he said, "has about 23 exabytes of data. It’s the same with BigTable, roughly 7 billion queries per second and double-digit exabytes." 
 Models make more queries, he said. "Instead of taking the user request and just sending one query, one pattern I’ve seen is a model will send five different queries … it’s hard to say exactly what is happening because the models are trying different things." ® 
 
 ai agentic ai databases google cloud platform google 
 
 
 
 REG AD 
 
 
 
 
 
 
 
 Security 
 
 
 
 Sniff out stale AI override advice with this open source CLI 
 Package dependencies can create vulnerabilities that are fiendishly hard to find and stamp out 
 
 
 
 
 Security 
 OpenAI: Yoo-hoo, look over here, we do that security stuff too! 
 A plethora of pwn-prevention, including a 'Patch The Planet' pledge 
 
 
 
 
 ZTE and China Telecom Guangdong advance cross‑vendor IP network simulation pilots, paving the way for intelligent network operations 
 PARTNER CONTENT: Leveraging >95% digital twin fidelity and multi-vendor collaboration to eliminate network change risks and achieve zero-error O&M 
 
 
 
 
 
 
 ON-PREM 
 Texas lassoes massive Microsoft datacenter - and 20 years of gas turbine emissions 
 The air turns brown when bit barns come to town … deep in the heart of Texas 
 
 
 Virtualization 
 
 
 
 Lessons from the VMwars – nothing virtual about the Broadcom vs Tesco slugfest 
 Never get involved in a land war in Asia. Also, don't pick a contract fight with a monster of the art 
 
 
 
 
 Software 
 Cloudflare teams up with big browsers to help websites tell welcome from unwelcome visitors 
 Makers of Chrome, Edge, Firefox back bot-fraud defense called Private Access Control Tokens 
 
 
 
 MOST POPULAR 
 security 
 Feds freaked over Fable 5 after simple 'fix this code' prompt, not jailbreak, says researcher 
 
 
 science 
 AI and brain-computer interface allow speechless ALS patient to work a full-time job 
 
 
 PUBLIC SECTOR 
 Capita is about to sail past deadline to fix civil service pensions scheme 
 
 
 virtualization 
 Tesco is sprinting to quit VMware and Broadcom despite rapid migration risks 
 
 
 CYBER-CRIME 
 Massive password-stealing attack hits 75k Fortinet firewalls 
 
 
 
 
 
 AI 
 Security 
 OpenAI: Yoo-hoo, look over here, we do that security stuff too! 
 A plethora of pwn-prevention, including a 'Patch The Planet' pledge 
 
 
 Databases 
 The new database world according to Google: Inexact queries and AI in everything 
 'Humans are not going to be using data platforms in the next three to five years,' product exec tells us 
 
 
 PUBLIC SECTOR 
 As another UK prime minister bites the dust, a contradictory tech legacy remains 
 Attempting to boost growth, efficiency, and sovereign tech proved too difficult. The next leader will face the same challenges... and temptations 
 
 
 AI + ML 
 Anthropic's Mythos mess just keeps getting more complicated 
 It sure seems like the Trump administration is just bullying Anthropic for not acquiescing to its every move, and it's the cybersecurity community who'll suffer for it 
 
 
 Security 
 Why Amazon hates 'human-in-the-loop' AI governance 
 VP Eric Brandwine explains people aren't all that great, actually 
 
 
 
 
 Infosec 
 Security 
 Russians are posing as Signal support to launch phishing attacks 
 PLUS: US takes down Iranian propaganda sites; Marketing company asks 'Why Do We Have Your Information?' And more! 
 
 
 Security 
 Microsoft patches failed to fix on-prem SharePoint, which is now under zero-day attack 
 PLUS: China upgrades smartphone surveillance tools; Ring eases anti-snooping stance; and more 
 
 
 Black Hat and DEF CON 
 DEF CON Franklin project enlists hackers to harden critical infrastructure 
 Voting village reports have been so successful, says Jeff Moss, that the whole of DEF CON will now be included 
 
 
 Security 
 EQT buys majority share in Swiss cybersecurity biz Acronis 
 Went at equivalent of $3.5B+ valuation for entire firm, though portion sold not specified 
 
 
 Malware Month 
 Ten years since the first corp ransomware, Mikko Hyppönen sees no end in sight 
 On the plus side, infosec's a good bet for a long, stable career 
 
 
 
 
 FOSS 
 Bcachefs exits experimental status in new 'performance release' 
 More Rust, but more trouble with AI slop, too 
 
 
 France's digital sovereignty push is struggling to escape the Microsoft gravity well 
 Nextcloud rollout shows locally controlled storage is one thing; getting users off Office is quite another 
 
 
 History of CentOS: How a biochemist's Linux hobby project became the enterprise world's default operating system 
 When a community came together after Red Hat said Windows was 'probably the right product' 
 
 
 Netflix wiz creates app to slash AI bills, then open sources it 
 Project Headroom could save you big money, too 
 
 
 OpenBSD 7.9 arrives, a diamond in the rough proud of every sharp edge 
 Sixtieth release adds more cores, delayed hibernation, and basic Wi-Fi 6 without losing its ascetic streak 
 
 
 Fedora: Microsoft is all aboard, but Deepin is dumped 
 Red Hat’s free distro loses a desktop, but makes an important new friend