---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/
published: "2026-12-16T22:54:13Z"
---

# Ground Agents in Business Context with NVIDIA Auto-Ontology

> Nguồn: https://developer.nvidia.com/blog/ground-agents-in-business-context-with-nvidia-auto-ontology/ · 📅 2026-12-16T22:54:13Z

Agentic AI / Generative AI 
Ground Agents in Business Context with NVIDIA Auto-Ontology 
Dec 17, 2026 
By Cameron Afzal , Lio Fleishman , Isabel Hulseman , Adi Geva and Inna Tokarev Sela 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA Auto-Ontology gives analytics agents reusable business context through an ontology that defines concepts and maps them to underlying data. 
The open toolkits generate draft ontologies from database metadata for expert review, make context available to agents through MCP or REST, evaluate whether definitions improve answer accuracy, and exchange definitions across platforms via Apache Ossie. 
In a documented example using the Wide World Importers sample database, the ontology returns $588.80 in revenue for a specific product along with the supporting SQL and execution steps. 
On the BIRD-Interact benchmark, Auto-Ontology with Claude Opus 5.5 ranked second with a 24.9% success rate, and on the BEAVER benchmark it ranked first with 14.1% execution accuracy. 
Next Steps 
Try the Auto-Ontology quickstart with the Wide World Importers sample database. 
Use the evaluation toolkit to compare agent answers against a schema-only baseline. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

An analytics agent can combine data from finance, sales, and operations and still misjudge whether your business is on track to meet its goals. It needs the same definitions your teams use to measure progress. For example, sales and finance may use different rules for counting customers or calculating revenue. With the wrong definition, an agent can write valid SQL that answers a different business question. 
NVIDIA Auto-Ontology , part of the NVIDIA Agent Knowledge Foundation , enables you to give agents reusable business context through an ontology that defines business concepts and maps them to underlying data. The open toolkits generate draft ontologies from database metadata for expert review, make that context available to agents, evaluate its effect on answers, and exchange definitions across systems. 
The first use case is structured-data analytics. An agent answering a revenue question can look up the same definition used in a dashboard, find the tables and joins it needs, and return the SQL behind its answer. 
This post shows you how to build and review an ontology, use it to help an analytics agent answer business questions with SQL, compare its answers against a schema-only baseline, and share definitions across systems. 
From database schema to business meaning 
A database schema shows an agent which tables and columns are available. To answer a business question, the agent also needs to know which definitions, calculations, and relationships to use. 
Start with Microsoft’s Wide World Importers sample database and ask a revenue question. 
What was revenue for the USB food flash drive—sushi roll in Pennsylvania in June 2015? 
The agent must identify the product, select a revenue calculation, and connect invoice lines to invoices, customers, cities, and states. A query can execute successfully while using the wrong location or calculating revenue at the wrong level of detail. 
An ontology records business concepts, maps them to tables and columns, and records their relationships, metric calculations, data lineage, and certification status. 
The repository’s documented example returns $588.80 from three invoice lines, together with the SQL and steps used to produce it. 
Now ask for return on ad spend for the same product. The sample database contains no advertising spend. Connected through the Model Context Protocol (MCP), the agent first checks whether the ontology covers ad spend. It offers revenue as an alternative and asks whether another source tracks ad spend. 
Including schemas and documentation in every prompt provides context, but long prompts can increase input token counts and require the agent to interpret the same material repeatedly. Maintaining context separately for each agent also makes definitions harder to reuse across agents and sessions. An ontology gives agents a shared set of definitions they can retrieve through tools. 
A shared ontology is most useful when questions vary, definitions conflict across sources, or several agents need to apply the same definitions. For a small, well-modeled database and a fixed question set, direct SQL may be sufficient. 
Four toolkits for giving agents reusable business context 
Auto-Ontology provides four open and portable toolkits that you can adopt independently in your existing data and agent workflows. The toolkits complement existing semantic layers, so you can add capabilities while keeping your current definitions. Table 1 summarizes the four toolkits and how to integrate them. 

| Toolkit | Why it matters | Integration |
|---|---|---|
| Build | Makes business meaning explicit so agents can reuse reviewed definitions across questions | Connectors for supported data sources, plus a REST API or CLI |
| Answer | Connects business definitions to the tools an agent uses to query data and explain its answer | MCP or REST |
| Evaluate | Tests whether context improves answer accuracy on the questions that matter to a team | Open evaluation repository |
| Exchange | Makes definitions portable so teams can reuse semantic work across platforms | Ossie YAML, through the Auto-Ontology converter in the Apache Ossie converters repository | 
Table 1. Auto-Ontology toolkits and integration options Build an ontology so agents can reuse business meaning 
Auto-Ontology generates a first draft from schemas, keys, metadata, and available context such as query history. It proposes business terms, relationships, and SQL attributes for experts to test, refine, and certify (Figure 1). 
Figure 1. Auto-Ontology generates draft business definitions and relationships for expert review and certification 
The ontology depicted in Figure 2 connects business concepts to related concepts, source tables, and columns while recording calculations, lineage, and review status. Once you establish a revenue definition, for example, agents can reuse it across questions instead of inferring it each time. 
Figure 2. Two views of the same ontology show source tables on the left and business concepts on the right 
Answer questions with business context and supporting SQL 
Auto-Ontology makes ontology context available to agents through MCP or a REST API. Agents can retrieve relevant definitions and relationships, generate and execute SQL, inspect results, and return an answer with supporting SQL and execution steps (Figure 3). 
For “Which products drive the most revenue and have the highest customer count?” the ontology supplies the revenue calculation, customer-count definition, and relationships connecting those metrics to products. You can inspect the SQL and results to check how the agent applied that context. 
Figure 3. The agent retrieves ontology context, queries the database, and returns an answer with supporting SQL. The agent can also call NVIDIA Kumo for predictions 
You can connect existing coding assistants, analytics applications, and agent workflows to the same ontology so they use shared business definitions. 
Reviewed definitions reduce ambiguity, but agents can still select the wrong context or generate incorrect SQL. Evaluate the complete answering workflow to understand where context helps and where it needs refinement. 
Evaluate whether context improves your agent 
The Auto-Ontology evaluation toolkit compares the agent’s answers with a schema-only baseline and shows where definitions or relationships need refinement. It asks one model the same questions twice, once with only the database schema and once grounded in the ontology. The toolkit runs each generated SQL query and the verified reference query on the same database, then compares their results. It reports the difference in accuracy and shows which questions each setup answered correctly and the questions the ontology fixed or broke. Run it on public benchmarks or on your own questions and verified reference SQL. 
Hold the model, database, questions, and execution settings constant so you can compare the two setups under the same conditions. Token efficiency is planned; when you track it, account for ontology generation separately. 
Use questions with verified answers, including ambiguous ones, and inspect the questions that improved or regressed to guide changes. 
Figure 4. The evaluation loop uses questions and data to test the agent and returns SQL and scores to guide ontology updates 
In a pilot, track how long it takes to build and review the first ontology, then how much effort it takes to update it after a source changes. For one workflow, compare how often the agent completes it without manual help while meeting the same quality standard. 
Exchange definitions across platforms 
Business definitions often span catalogs, warehouses, and agent applications. Auto-Ontology uses Apache Ossie (incubating) to exchange definitions between compatible tools, so you can reuse semantic models you already maintain. 
In Auto-Ontology, open Settings → Import / Export and export your model as Ossie YAML. If the receiving tool reads standalone mapping files, use the Auto-Ontology converter to write the ontology and its mapping documents as separate YAML files. For tools that expect a single file, the converter can embed the mappings in the ontology. 
Benchmark results on text-to-SQL accuracy leaderboards 
Public benchmarks test analytics agents on shared tasks. BIRD-Interact evaluates interactive database question answering, while BEAVER tests SQL generation against enterprise warehouse data. 
Table 2 shows how Auto-Ontology with Claude Opus 5.5 scored alongside selected submissions on both benchmarks. 

| Benchmark | Rank | System and model | Metric | Score |
|---|---|---|---|---|
| BIRD-Interact (agentic, stress mode, with follow-ups) | 1 | openJiuwen DataSwarm + GPT-6.2-Sol | Success rate | 27.6% |
| BIRD-Interact (agentic, stress mode, with follow-ups) | 2 | Auto-Ontology + Claude Opus 5.5 | Success rate | 24.9% |
| BIRD-Interact (agentic, stress mode, with follow-ups) | 3 | AIDBS-DataAgent (Alibaba Cloud) | Success rate | 23.4% |
| BIRD-Interact (agentic, stress mode, with follow-ups) | 4 | QwenPaw-Data (Alibaba) + Qwen4-Max | Success rate | 21.2% |
| BIRD-Interact (agentic, stress mode, with follow-ups) | 5 | Quick-BlendedIntelligence (AWS Quick Science) | Success rate | 17.3% |
| … | … | … | | |
| BIRD-Interact (agentic, stress mode, with follow-ups) | 8 | Claude Opus 4.6, LLM + schema | Success rate | 12.2% |
| BEAVER (Setting 0) | 1 | Auto-Ontology + Claude Opus 5.5 | Execution accuracy | 14.1% |
| BEAVER (Setting 0) | 2 | ReFoRCE (Snowflake) + Claude Opus 5.5 | Execution accuracy | 14.0% |
| BEAVER (Setting 0) | 3 | ReFoRCE (Snowflake) + GPT-5.6-Sol | Execution accuracy | 11.5% |
| BEAVER (Setting 0) | 7 | ReFoRCE (Snowflake) + Nemotron 3.5 Lightning | Execution accuracy | 9.8% |
| … | … | … | | |
| BEAVER (Setting 0) | 16 | GPT-5.6-Sol, LLM + schema (few-shot) | Execution accuracy | 7.0% | 
Table 2. BIRD-Interact and BEAVER leaderboard results for selected submissions as of December 10, 2026 These results compare complete systems. Use the schema-only comparison in the evaluation toolkit to test how much the Auto-Ontology workflow changes answer accuracy on your own questions. 
Auto-Ontology in action 
Auto-Ontology provides agents business context drawn from structured data. You can combine it with tools for specific tasks, such as retrieval, prediction, and optimization. 
These three examples pair Auto-Ontology with tools for optimization, retrieval, and prediction. 
Supply chain planning . Check inventory and demand after a supplier cuts its next shipment. Use NVIDIA cuOpt to propose an allocation, then compare it with the current plan to see which sites would still fall short. 
Market research . Compare median 20-session returns by sector in a synthetic equity market. In a separate task, use NVIDIA Nemotron Retriever to look up what SEC Form 8-K requires companies to disclose about material cybersecurity incidents. 
Provider billing review . Query synthetic billing records to find providers that share a bank account. Use NVIDIA Kumo to estimate which providers are likely to have audit findings in the next 90 days. 
Learn more about these examples on GitHub . 
Get started 
Try the Auto-Ontology quickstart with the Wide World Importers sample database. When you’re ready to try your own data, generate a draft ontology from your database schema, review its definitions, and use the evaluation toolkit to compare your agent’s answers against a schema-only baseline. 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Data Science | Developer Tools & Techniques | General | cuOpt | Nemotron | NIM | Intermediate Technical | Deep dive | AI Agent | Data Analytics / Processing | SQL 

About the Authors 

About Cameron Afzal 
Cameron Afzal leads product for agentic analytics at NVIDIA, spanning open models like NVIDIA Nemotron and knowledge tools, such as NVIDIA Auto-Ontology. He previously built new data and AI products at startups including dbt Labs and RelationalAI. Across these roles, his focus is helping enterprises make better decisions with their data. View all posts by Cameron Afzal 

About Lio Fleishman 
Lio Fleishman is a senior engineer on the NVIDIA Auto-Ontology team, where he works on helping AI agents understand a business before they answer questions about it. He has spent at least 15 years at the intersection of data, engineering, and the people who depend on both. Most recently, at Illumex, he helped Fortune 500 teams make their data understandable to GenAI. View all posts by Lio Fleishman 

About Isabel Hulseman 
Isabel Hulseman is a product marketing manager at NVIDIA, where she focuses on enterprise AI software and the rapidly evolving field of agentic AI. With over five years at NVIDIA and an MBA in marketing, she specializes in go-to-market strategy and translating complex AI technologies into clear, actionable value for developers and enterprise teams. Her work is centered on enabling organizations to build AI agents that are specialized, well-governed, and ready for real-world deployment. View all posts by Isabel Hulseman 

About Adi Geva 
Adi Geva is a technical marketing engineer at NVIDIA, focused on bringing AI solutions to enterprises using NVIDIA GPU-accelerated frameworks across different AI applications. She received her bachelor’s degree in computer science and applied mathematics from the University of Massachusetts Amherst. View all posts by Adi Geva 

About Inna Tokarev Sela 
Inna Tokarev Sela is the director of engineering for NVIDIA Analytics and Data Processing. She founded and served as CEO of illumex before it was acquired by NVIDIA. Inna brings 20 years of experience in AI, data, and graphs, and previously served as vice president of AI at Sisense and senior director of machine learning at SAP. View all posts by Inna Tokarev Sela 

Comments
