---
confidence: low
created: 2026-09-05
published: '2026-09-04T18:05:02Z'
source: https://developer.nvidia.com/blog/building-a-memory-driven-agent-with-nvidia-nemoclaw/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Building a Memory-Driven Agent with NVIDIA NemoClaw

> Nguồn: https://developer.nvidia.com/blog/building-a-memory-driven-agent-with-nvidia-nemoclaw/ · 📅 2026-09-04T18:05:02Z

Agentic AI / Generative AI 

Building a Memory-Driven Agent with NVIDIA NemoClaw 
Sep 04, 2026 
By Xuan Wu , Alexia Huang , Yijie Lai , Joe Liu and Xiaowei Li 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA NemoClaw enables a memory-driven Chief of Staff agent that maintains a structured self model of people, projects, priorities, and working patterns across daily enterprise work. 
The self model stores derived knowledge in Markdown pages while a SQLite ledger records obligations, rankings, corrections, and audit events, separating evidence from judgment to improve agent reasoning. 
An intent gate prioritizes obligations tied to stated user priorities over short-term urgency, and deterministic code enforces tier size, overflow behavior, and ranking order. 
Users can correct agent judgments through an append-only audit trail, and repeated correction patterns update a readable preference policy that remains inspectable and editable. 
Evaluation using the Agent Memory Benchmark shows the self model improves overall accuracy to 90.9% from 82.8% and raises tracking of changed facts to 100% from 60.0% compared with an agentic RAG baseline. 
Runtime enforcement uses NVIDIA OpenShell to sandbox the agent and govern file system, process, and network access, keeping credentials outside the sandbox for managed inference and MCP connections. 
Next Steps 
Review the Memory-Driven Chief of Staff recipe to adapt the memory design for your own NemoClaw example. 
Read the design proposal in the NVIDIA/nemoclaw-community GitHub repo for deeper architectural details. 
Learn more about NVIDIA NemoClaw and NVIDIA OpenShell to explore the underlying frameworks. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Enterprise work spans messages, decisions, projects, and obligations that change over time. An AI agent that starts without this context must reconstruct it before contributing. 
To provide agents with this necessary context, our team used NVIDIA NemoClaw to build a memory-driven Chief of Staff . It maintains a human-readable knowledge layer called the self model : an agent memory of relevant people, projects, priorities, and working patterns. Scheduled jobs periodically review new activity, track obligations, and incorporate user decisions over time. Our experience shows that useful agent memory requires structure, selective retrieval, and governance—not just storage. 
This post demonstrates how a memory-driven agent built with NVIDIA NemoClaw can improve productivity in real-world enterprise workflows. It also shares five design lessons you can apply to your own agents: 
Maintain context across daily work to improve task quality 
Separate evidence, knowledge, and actions to help agents make better judgments 
Design memory-driven agents can prioritize user intent over short-term urgency 
Allow users to correct agent decisions to build trust 
Enforce the boundary of security and authorization with NVIDIA OpenShell 
Maintain context across daily work 
Conversation history provides short-term continuity, but it mixes current priorities with past decisions and temporary requests. Retrieval can find relevant source material, but the agent must still connect information across time. 
Consider a project status question. The answer might depend on an earlier decision, a correction in a later message, an unresolved obligation, and the knowledge that two different names refer to the same project. 
To solve these problems, you can use the self model that maintains these relationships in structured Markdown pages. It organizes information about people, projects, priorities, goals, concepts, and recurring work patterns. Its schema defines indexing, cross-references, provenance, and growth limits. 
The self model stores a derived interpretation rather than replacing source evidence. Keeping the two separate helps you, the developer, determine whether an incorrect answer came from the evidence, memory maintenance, retrieval, or the model’s final decision. 
Separate evidence, knowledge, and action 
You could use the three layers of tuning capabilities from the memory-driven Chief of Staff: 
Evidence → Knowledge → Governed execution 
Evidence supports updates to the self model. For each task, the agent retrieves a bounded set of relevant context. The agent then uses that context within the NVIDIA NemoClaw example. The architecture is shown in Figure 1. 
Figure 1. NVIDIA NemoClaw uses persistent context for governed agent actions 
The example stores two kinds of information: 
Knowledge : People, projects, priorities, and working patterns 
Judgment : Whether an item needs attention, where it ranks, and whether the user ignored it 
A Markdown agent memory stores knowledge. A SQLite ledger stores obligations, rankings, corrections, and audit events. This design preserves the agent’s judgments without writing them into source messages as read flags, labels, or folders. 
A memory page might say that a collaborator prefers Slack. The agent can use that context to recommend Slack, but sending a message still depends on credentials, tool permissions, runtime policy, and user approval. 
Context can inform an action, but it cannot authorize one. 
Prioritize user intent over short-term urgency 
Incoming requests often describe themselves as urgent, but urgency does not necessarily reflect the user’s priorities. An intent gate therefore reserves the highest tier for obligations connected to the user’s stated priorities. 
In the public recipe provided, an urgent expense-policy attestation remains visible but ranks below a quieter request tied to a stated priority. Your NVIDIA NemoClaw could interpret that relationship, while deterministic code enforces tier size, overflow behavior, and ranking order. 
Allow users to correct the agent 
Persistent memory can preserve an incorrect judgment as easily as a correct one. Using the recipe, you could move an obligation to another tier or ignore it, and later agent runs preserve that decision. Each change is recorded once in an append-only audit trail. 
Repeated correction patterns can update a small, readable preference policy. Users can inspect, edit, or delete that policy instead of leaving the preference hidden in model state. 
The feedback loop remains visible: 
Agent judgment → User correction → Audit event → Preference update 
Add memory to improve agent task performance 
Adding the memory-driven Chief of Staff to NemoClaw produced measurable improvements across several agent tasks, as shown in Table 1. The Agent Memory Benchmark and evaluation examples are included in the example repo. The example repo compares an agentic retrieval-augmented generation (RAG) baseline that performs multi-round retrieval with the self model. 

| Metrics | Question counts | Agentic RAG baseline | Self model | Difference |
|---|---|---|---|---|
| Overall accuracy | 186 | 82.8% | 90.9% | +8.1 pp |
| Hard questions | 31 | 67.7% | 87.1% | +19.4 pp |
| Tracking facts that changed over time | 5 | 60.0% | 100.0% | +40.0 pp |
| Point-in-time reasoning | 6 | 33.3% | 66.7% | +33.3 pp |
| Entity disambiguation | 15 | 66.7% | 86.7% | +20.0 pp |
| Multisource synthesis | 73 | 87.7% | 94.5% | +6.8 pp |
| Answered faithfully based on Corpus | 13 | 100.0% | 92.3% | -7.7 pp |
| Single-hop lookup | 30 | 86.7% | 83.3% | -3.3 pp |
| Citation coverage | 186 | 92.5% | 97.8% | +5.4 pp | 
Table 1. Evaluation metrics for the agentic RAG baseline and the self model in the example repo. Both configurations use NVIDIA Nemotron 3 Ultra Enforce the boundary at runtime 
This separation is enforced with NVIDIA NemoClaw and the NVIDIA OpenShell secure runtime for autonomous agents. NemoClaw integrates the example with NVIDIA OpenShell and manages its lifecycle, while NVIDIA OpenShell runs the agent in a sandbox and provides governance and policy enforcement for file system, process, and network access. For managed inference and MCP connections, credentials remain outside the sandbox. 
This is important because memory and retrieved content are inputs to the model, not trusted security policy. If the agent misinterprets that context—or follows malicious instructions—it still operates within operator-defined runtime boundaries. They limit the agent’s access and the potential impact of a failure. 
Get started building agent memory 
To adapt the memory design featured in this post for your own NemoClaw example, review the open source Memory-Driven Chief of Staff recipe and its design proposal in the NVIDIA/nemoclaw-community GitHub repo. 
The recipe packages the example as a deployable Hermes profile for NemoClaw: 
A structured memory schema 
A durable obligation ledger 
Bounded ranking logic 
User correction and audit paths 
Scheduled memory maintenance 
Synthetic messages and memory pages 
An offline walkthrough 
A suite of unit tests 
The sample people, organizations, projects, and messages are invented. Recorded model decisions stand in for inference in the offline walkthrough. The code then applies the ranking, correction, persistence, and validation behavior. 
The current recipe focuses on the memory foundation. It does not send messages or modify source systems. This scope allows you to examine the design without connecting a workplace account. Live connectors require separate handling for credentials, privacy, retention, and deletion. 
Learn more about NVIDIA NemoClaw and NVIDIA OpenShell . 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Developer Tools & Techniques | General | NeMo | Nemotron | Intermediate Technical | Tutorial | AI Agent | Build AI Agents | LLMs | NemoClaw | OpenShell | Retrieval Augmented Generation (RAG) 

About the Authors 

About Xuan Wu 
Xuan Wu is a hardware infrastructure applied AI engineer at NVIDIA, where she works on agentic AI systems that build and maintain long-term memory of a person's work. Her previous work spans retrieval-augmented question answering over domain-specific engineering knowledge and extensible tooling for internal developer workflows. View all posts by Xuan Wu 

About Alexia Huang 
Alexia Huang is a hardware infrastructure applied AI engineer intern at NVIDIA, where she works on agentic AI systems and utilizes long-term user preferences to create personalized tools that improve development efficiency. View all posts by Alexia Huang 

About Yijie Lai 
Yijie Lai is a senior applied AI engineer at NVIDIA, where he develops agentic AI systems that help employees work more effectively, with a particular focus on long-term memory and personal AI assistants. His previous work includes developing retrieval-augmented generation (RAG) systems and large-scale data development platforms. View all posts by Yijie Lai 

About Joe Liu 
At NVIDIA, Joe Liu leads initiatives to build agentic AI solutions and frameworks for hardware infrastructure and engineering workflows. Previously, he held engineering leadership roles at Genesis Molecular AI (backed by NVIDIA), Cruise, Meta, Microsoft, and an early-stage smart TV startup. His experience spans AI for chip design, drug discovery, autonomous vehicles, digital advertising, and consumer products. View all posts by Joe Liu 

About Xiaowei Li 
Xiaowei Li is a director in Hardware Infrastructure at NVIDIA, where he leads teams building agentic AI systems and system profiling infrastructure—spanning AI assistants, coding agents, kernel and inference optimization, and CPU/GPU cluster observability—to improve engineering productivity. Over 20 years at NVIDIA, his work has covered performance modeling, GPU tracing and simulation, the ChipNeMo language model for chip design, and the open-source OneLogger observability framework. View all posts by Xiaowei Li 

Comments