---
confidence: low
created: 2026-10-08
published: '2026-10-05T18:53:03Z'
source: https://developer.nvidia.com/blog/validate-ai-factory-changes-with-digital-twins-and-ai-agents/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Validate AI Factory Changes with Digital Twins and AI Agents

> Nguồn: https://developer.nvidia.com/blog/validate-ai-factory-changes-with-digital-twins-and-ai-agents/ · 📅 2026-10-05T18:53:03Z

Simulation / Modeling / Design 

Validate AI Factory Changes with Digital Twins and AI Agents 
Use NVIDIA DSX Air and NVIDIA Brev to test supported configurations and software integrations before production. 
Oct 07, 2026 
By Avi Alkobi 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA DSX Air provides a node-based digital twin that models AI factory infrastructure and software interfaces for validation before hardware arrives. 
Agentic workflows interrogate the twin, run configuration checks, compare outcomes against policy, and produce evidence-backed recommendations within a governed automation loop. 
NVIDIA Brev supplies on-demand GPU compute that connects to the DSX Air environment, enabling AI services to execute validated tasks against the simulated factory. 
The NVIDIA AI Blueprint for Video Search and Summarization demonstrates the pattern by combining video analysis, retrieval-augmented knowledge, and agent orchestration inside the digital twin. 
Teams can extend the feedback loop across Day 0 planning, Day 1 deployment, and Day 2 operations using design, validation, operations, and continuous-improvement agents. 
Next Steps 
Start with NVIDIA DSX Air to model a representative AI factory environment. 
Read the user guide for detailed setup and workflow instructions. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

AI factories are some of the most complex operations in the world, combining GPUs, CPUs, switches, DPUs, and SuperNICs alongside schedulers, orchestration services, security controls, and a rapidly changing software stack. Deploying this infrastructure effectively is a challenge. But so is being able to validate that the infrastructure, software, and policies work together for the workloads the business intends to run. To minimize time to first token, AI factory operators can’t wait until hardware arrives before validating it. 
Connect AI agents to the digital twin 
A node-based digital twin simulation is a high-fidelity, executable representation of an AI factory’s infrastructure and operational interfaces. Unlike a physical replica, it gives platform teams a safe, API-accessible environment in which to model the hardware topology and software stack, exercise change, observe behavior, and validate outcomes before a production change is made. Integrated into the CI/CD pipeline, it can automatically validate supported configuration and software changes before promotion. It extends simulation from a planning activity into a continuously available operational capability. 
Figure 1. NVIDIA DSX Air node-based simulation 
Agentic AI makes that capability active. Agents can interrogate the twin, run checks, compare outcomes, retrieve relevant operational context, and initiate follow-up workflows. The result is a practical path to shift validation left, shorten time to AI, and improve production efficiency without making production the first place a change is tested. 
Validate configurations before hardware arrives 
An AI factory is a system of systems. Its characteristics emerge from interactions across layers: accelerator configuration, network fabric, storage, Kubernetes and scheduling, GPU orchestration, tenant isolation, identity and access controls, observability, and the AI applications themselves. Validating any one layer in isolation is not sufficient. 
Traditional environments often force teams to wait for physical hardware to be racked and cabled, assemble a lab, perform software bring-up, and then validate that the system is working as planned. That sequence is costly and slow, especially when designs are agile, and many teams contribute changes in parallel. 
A node-based digital twin represents supported infrastructure software and APIs, so teams can work against a representative environment before hardware availability or production deployment. Teams can validate supported configuration and software changes in the logical twin before promoting them through the delivery pipeline. 
Figure 2. Three pillars of effective AI factory simulation: scale, simulated infrastructure, and ecosystem integration 
The immediate benefits are tangible: 
Validate supported configurations and software integrations before the full physical system arrives. 
Reduce the time involved in building a physical lab, bringing up software, and validating multi-tenancy. 
Test representative, large-scale designs and workflows before committing physical infrastructure or production capacity. 
Test supported network configurations and software integrations in the twin before making production changes. 
Use the same model across Day 0 planning, Day 1 deployment, and Day 2 operations. 
The node-based simulation as a logical digital twin is not intended to replace every simulation technique. It becomes the high-fidelity integration and validation layer within a broader simulation strategy. 
Choose the simulation for each decision 
AI-factory teams need more than one way to simulate. Node-based simulation supports integration testing and operational validation of supported configurations and software. Separate cluster, performance, power, and memory models can inform capacity and resource planning within their validated scope. Teams should distinguish those model outputs from the configuration and software behavior they validate in DSX Air. 
The distinction matters. A performance model can predict the effect of a configuration. A node-based simulation can show what happens when the intended stack, APIs, policies, and orchestrators execute together. Agents should be able to use each form of simulation for the question being asked, then save the resulting evidence in the delivery and operations workflow. 
Build a governed agent validation loop 
An agent can be assigned a bounded goal, use approved tools to query or change the digital twin, evaluate the resulting state, and return evidence-backed recommendations or trigger a governed workflow. 
Consider a typical closed loop: 
A proposed infrastructure or software change enters the CI/CD or change-management workflow. 
An agent configures or selects the relevant logical twin, including topology, tenant policy, workload profile, and operational constraints. 
The agent runs the validation tools available to the workflow, such as supported configuration checks, security and compliance checks, and infrastructure health analysis. Workload and performance estimates require appropriate models or measurements; vision-based inspections require relevant image or video inputs. 
It compares results with organizational policy and domain knowledge retrieved from approved documentation. 
It produces an evidence-based report and either recommends promotion, opens a remediation task, or routes the case for human approval. 
Once deployed, the same pattern can observe production signals and continually improve the twin, validation suite, and operating procedures. 
This is a governed automation model, not an invitation to give agents unconstrained production access. The simulation platform provides the sandbox where agents can explore, test, and propose change. Human-in-the-loop gates and policy controls determine when a result can affect production. 
Connect DSX Air simulation with NVIDIA Brev GPU compute 
NVIDIA DSX Air provides a digital twin for the AI factory: a simulation environment where teams can model, validate, and operate against an AI-factory design throughout its lifecycle. Scale is a core capability: teams can validate representative large-scale infrastructure scenarios, including large network fabrics, while retaining the software and API fidelity needed for operational workflows. DSX Air is a foundation for repeatable infrastructure validation and a natural operating environment for agentic workflows. 
NVIDIA Brev complements this foundation by making on-demand GPU resources available to developers and workflows. In a DSX Air environment, a user can connect to Brev, select a GPU-backed launchable, and make that resource available to the logical-twin workflow. The common organizational context in NGC helps streamline the experience across the simulation environment and GPU service. 
Teams can use these capabilities to launch the AI service needed for an experiment or workflow, connect it to a representative factory environment, and let agents execute validated tasks against that environment. By bringing compute-backed AI services into a scalable simulated twin platform, teams can move from an isolated AI demonstration to a repeatable AI-factory workflow. 
Figure 3. Selecting an on-demand GPU instance in NVIDIA Brev 
Figure 4. A Brev GPU resource represented in the NVIDIA DSX Air digital twin 
Figure 5. Brev-powered agents interact with the NVIDIA DSX Air digital twin across the AI factory lifecycle 
Apply video intelligence to an agent workflow 
The NVIDIA AI Blueprint for Video Search and Summarization (VSS) shows what this pattern can enable. The VSS environment is simulated in NVIDIA DSX Air. The AI models run on GPU instances provided through NVIDIA Brev, outside the simulation. VSS connects to those models to analyze and search videos. This brings the workflow into the logical twin at scale, rather than confining it to a standalone service demonstration. For a practical example of combining VSS, NVIDIA NemoClaw, and the NVIDIA RAG Blueprint, see Integrating Context-Aware Video AI Agents Into Enterprise Workflows . 
In this workflow, an agentic orchestration layer coordinates video understanding with retrieval-augmented enterprise knowledge. The agent collects the request parameters, invokes video analysis, retrieves relevant policy or domain context, generates a cited report, and routes the result to downstream systems such as Jira. The architecture separates specialized capabilities—video I/O, search and understanding, knowledge retrieval, report generation, and enterprise action—while making them available through an agent-driven workflow. 
Figure 6. Architecture of VSS and the RAG Blueprint orchestrated by NemoClaw 
Figure 6 shows the VSS video intelligence architecture. The workflow described here has four layers: 
Orchestration: The NVIDIA NemoClaw agent, the vss-generate-video-report-rag skill, and the HITL prompts. 
VSS agent: Video I/O, search, understanding, LVS, knowledge retrieval, and report generation. Knowledge retrieval is part of the agent, not a separate extension. 
NVIDIA RAG Blueprint: NVIDIA RAG API, Milvus vector database, NVIDIA Nemotron reranking NIM , and the indexed reference and organizational documents. 
LLM fusion: Enrichment of the VSS-provided summary with the context retrieved through the RAG Blueprint. 
Data flows downward through the system, with the agent’s tools orchestrating calls to the LVS service and the RAG Blueprint, both of which feed into the report generation tool for final output. 
Placed in the context of a digital twin, VSS represents far more than video summarization. Video feeds, simulated camera views, inspection recordings, or operational recordings can become evidence sources for agents that validate the AI factory. Running this workflow within a scalable simulation environment lets teams evaluate the same agentic pattern against larger, more representative AI-factory scenarios. For example, an agent could: 
Inspect the video associated with a simulated or real facility workflow and identify an exception. 
Retrieve operating procedures, security policy, or service documentation relevant to that exception. 
Correlate the finding with the twin configuration and infrastructure state. 
Generate a traceable report with video evidence and source references. 
Create a prioritized remediation task or request a human decision. 
VSS demonstrates a reusable detect, reason, act pattern. Specialized AI services provide high-quality signals. Retrieval grounds the conclusion in enterprise knowledge. The agent orchestrates the work. And the logical twin provides a safe, high-fidelity context in which to validate the result before it becomes a production action. 
Extend the feedback loop across the lifecycle 
The value of this architecture lies in the feedback loop. Instead of treating simulation as a one-time design task, teams can make it part of the operational system: 
A design agent evaluates proposed topologies and deployment choices before hardware is available. 
A validation agent exercises the authentic software interfaces and checks that a proposed change maintains tenant isolation, security, and resource constraints. 
An operations agent summarizes infrastructure evidence, identifies drift or anomalies, and prepares a ticket or escalation with the necessary context. 
A continuous-improvement agent uses outcomes from deployed workflows to refine scenarios, policies, and test coverage in the logical twin. 
Design agent workflows for enterprise operations 
To move from a proof of concept to a dependable platform, teams should build around a few practical principles: 
Start with a bounded recurring loop. Choose one workflow with a clear input, decision, and action—for example, a pre-deployment policy check, a capacity-validation run, or an inspection-to-ticket process. 
Ground decisions in approved context. Connect agents to curated operational documents, policies, runbooks, and design constraints. Preserve citations and evidence in the resulting report. 
Separate experimentation from production authority. Let agents execute broad experiments in the logical twin; apply explicit policy, approval, and identity controls for production changes. 
Instrument the loop. Track validation coverage, time to decision, false positives, remediation outcomes, and the gap between simulated and observed behavior. 
Use the same model across the lifecycle. A twin that is useful only during design misses its highest-value role: supporting Day 0 planning, Day 1 deployment, and Day 2 operations with a common operational context. 
Start with one supported validation workflow 
The opportunity is to treat the AI factory itself as an intelligent, continuously validated system. Begin by modeling a representative slice of the environment in DSX Air, connect the GPU resources needed to run the selected AI workflow through NVIDIA Brev, and choose one agentic loop that can operate against the twin with clear success criteria. 
The VSS implementation is one compelling example: it turns video evidence and enterprise knowledge into coordinated action. The same architecture can support infrastructure health reporting, security and compliance validation, design verification, performance investigations, and other autonomous workflows across the AI-factory lifecycle. 
When agents can safely work against a digital twin, organizations can move from reactive operations to evidence-driven, continuously-improving AI factories and reduce the time between an infrastructure idea and a validated path to production. 
Get started with NVIDIA DSX Air and learn more by reading the user guide. 

Discuss (0) 

Tags 

Data Center / Cloud | Networking / Communications | Simulation / Modeling / Design | General | Intermediate Technical | Deep dive | AI Agent | DSX | featured | NemoClaw | Retrieval Augmented Generation (RAG) 

About the Authors 

About Avi Alkobi 
Avi Alkobi is Head of Product Management in the Networking Business Unit at NVIDIA. For the past 13 years he has worked at NVIDIA in various roles focusing on the Ethernet switch product line; as a software developer, a team leader of the infrastructure team, and then as a senior application engineer supporting the field on post-sales, pre-sales, and complex proof of concepts. More recently, he has worked as a Senior Director, responsible for the networking business across EMEA. He holds a B.S. degree in Computer Science and M.B.A from the Bar-Ilan University in Israel. View all posts by Avi Alkobi 

Comments