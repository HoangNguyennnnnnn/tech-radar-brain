---
confidence: low
created: 2026-10-15
published: '2026-10-14T16:10:48Z'
source: https://developer.nvidia.com/blog/optimizing-agent-reliability-and-tool-calling-efficiency-for-chip-design-using-nvidia-nemo-gym/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Optimizing Agent Reliability and Tool Calling Efficiency for Chip Design Using NVIDIA NeMo Gym

> Nguồn: https://developer.nvidia.com/blog/optimizing-agent-reliability-and-tool-calling-efficiency-for-chip-design-using-nvidia-nemo-gym/ · 📅 2026-10-14T16:10:48Z

Agentic AI / Generative AI 

Optimizing Agent Reliability and Tool Calling Efficiency for Chip Design Using NVIDIA NeMo Gym 
Siemens EDA used agentic evaluations to cut agent turns by 66% while raising benchmark scores from 55% to 95%. 
Oct 14, 2026 
By Joshua Mabry , Chris Wing , Niranjan Sitapure , Kenton DeLathouwer and Ming Ming Zhang 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA NeMo Gym provides an open evaluation environment that diagnoses failure modes and tracks error propagation across multistage chip design workflows. 
The Siemens Fuse EDA AI Agent used NeMo Gym to evaluate and improve Liberty file generation for standard-cell characterization, increasing the composite verification score from approximately 55% to ~95% across a representative benchmark. 
Agent turns decreased from 155 to 53 and output tokens fell from approximately 81K to 29K after refining skills and Model Context Protocol tool descriptions based on verifier diagnostics. 
A domain-specific verifier checks coverage, validity, relative validation, accuracy, and integrity of final Liberty artifacts, assigning zero reward if any gate fails. 
The same evaluation method applies to engineering agents in EDA, CAE, and other domains by grading final artifacts and optimizing skills through repeated rollouts. 
Next Steps 
Run the NeMo Gym Quickstart to begin evaluating agents on a representative task. 
Watch the Self-Verifying, Long-Running Agentic Characterization Workflow Demo for a detailed walkthrough of the Solido Fuse approach. 
Learn more about the collaboration between NVIDIA and Siemens on industrial AI for chip design. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

AI agents offer remarkable productivity gains in complex chip design workflows, but their tendency to generate plausible yet incorrect artifacts makes reliability a major barrier to production adoption. In multistage engineering workflows, an undetected error early in setup can silently propagate through downstream stages and final artifact generation. Evaluating and refining these agents against verified final outputs, rather than isolated intermediate steps, is essential for building trustworthy automation. 
NVIDIA NeMo Gym , an open library for evaluating and improving models and agents using environments, addresses this challenge. The NeMo Gym agentic evaluation environment is designed to diagnose failure modes and track error propagation across complex, multistage workflows. By establishing a domain-specific verifier to inspect final outputs against verified reference artifacts, NeMo Gym enables engineers to trace complete rollout trajectories and identify root causes behind subtle errors. 
This post walks through how NeMo Gym was used to evaluate and improve the reliability of the Siemens Fuse EDA AI Agent when calling characterization tools. The Siemens Fuse team used NeMo Gym to scale up evaluations and verify the resulting Liberty (.lib) files against known references and tracing—both common and rare failures through each rollout. Those findings guided changes to the agent’s skill and Model Context Protocol (MCP) tool descriptions, increasing the measured benchmark composite score from approximately 55% to ~95% across a benchmark of representative standard-cell characterization tasks, while reducing turns and output tokens. 
Siemens’ work provides a practical example for chip design teams and EDA developers on how to leverage the NVIDIA AI software stack and open libraries to improve agent reliability and chip design workflows. 
Automating standard-cell characterization 
Standard-cell characterization is the process of generating accurate timing, power, and noise models for logic cells across operating conditions. It is foundational to chip design and required whenever a semiconductor foundry issues a new process design kit (PDK). Each new PDK carries SPICE transistor models; design rules; and process, voltage, and temperature (PVT) definitions that connect the manufacturing process to design tools. When a foundry updates a PDK, existing characterization datasets may no longer accurately describe the updated devices. Timing and power models must then be regenerated and validated for every affected cell across combinations of input slew, output load, and PVT conditions. 
The Solido Characterization Suite agent automates this process. The agent orchestrates tools from the broader Solido Characterization Suite through Siemens Fuse EDA AI Agent, which exposes MCP servers and skills to common coding harnesses including Claude Code, Codex, and Cursor. 
MCP interfaces make these accelerated tools accessible to engineering agents, while skills guide their use in characterization workflows. Faster simulation helps agents complete engineering iterations sooner, while NVIDIA NeMo Gym helps developers measure and improve how reliably and efficiently agents orchestrate those tools. 
The Solido Characterization Suite agent must perform tool setup, large-scale SPICE simulation, distributed compute, Liberty file generation, debugging, and final validation (Figure 1). Errors often produce plausible outputs instead of clean failures, leaving incorrect thresholds, missing corners, or incomplete cells hidden. Because these stages depended on one another, an early setup error could propagate into every step that followed. Defining a rigorous evaluation protocol was a key step in preparing the Solido Characterization Suite agent for production workflows. 
Figure 1. Agentic characterization workflow from SPICE inputs through pilot validation, scale-out, Liberty generation, and waveform comparison. Early setup errors propagate to the final library 
Measuring and improving agent reliability with NeMo Gym 
Part of the NVIDIA NeMo collection of open libraries for agent specialization and optimization, NeMo Gym integrates with the standard-cell characterization flow inside a controlled evaluation loop (Figure 2). It defines the task, tools, state, and verifier for each rollout so that attempts started from a clean state and produced comparable results. It also records thinking traces, input and output messages, and tool actions. 
This enabled engineers to run the following optimization loop: 
Run baseline rollouts with a versioned task and verifier in a custom NeMo Gym environment 
Inspect trajectories, failed tool calls, and verifier diagnostics 
Identify ambiguous instructions, unproductive actions, and incorrect tool selection 
Refine the agent’s skills and MCP tool descriptions 
Repeat the same tasks under the same evaluation conditions 
Compare verified outcomes and efficiency per successful result 
Figure 2. NeMo Gym checks the Liberty files produced by the Solido Characterization Suite agent and Solido tools, then feeds failure analysis into the next skill and tool-description revision. The entire process is driven by a coding agent with a human in the loop 
Reward design and artifact verification 
As the team analyzed agent trajectories, end-to-end evaluation uncovered failures that intermediate checks missed. For example, final Liberty verification exposed missing cells and operating conditions, incorrect slew thresholds, and timing or power values outside tolerance. These findings show why engineering agents must be evaluated against final artifacts rather than individual tool calls. 
To make the work repeatable, the team implemented verifiers that provide a final composite reward score based on the following metrics: 
Coverage : Whether the agent produced every expected cell and PVT corner. 
Validity : Whether the delivered Liberty files are well-formed and usable by the validation tools. 
Relative validation: Whether the output introduced failures beyond those already present in the reference. 
Accuracy : The fraction of expected timing and power values that falls within the defined tolerance. 
Integrity : Whether the characterization workflow produced the complete result rather than reusing, truncating, or reformatting existing values. 
The reward score is defined as: 
\(R=\mathbf{1}\left[\text{Coverage}\right]\times\mathbf{1}\left[\text{Validity}\right]\times\mathbf{1}\left[\text{Relative Validation}\right]\times\mathbf{1}\left[\text{Integrity}\right]\times\frac{X_{\text{tol}}}{X_{\text{total}}}\) 
Here, \(X_{\mathrm{tol}}\) is the number of values in the output that are within tolerance, and \(X_{\mathrm{total}}\) is the total number of output values. Their ratio represents the fraction of output values within tolerance. 
Each indicator \(\mathbf{1}[\cdot]\) equals \(1\) when its corresponding gate passes and \(0\) when it fails. The reward is zero if any gate fails. 
Using this verifier, the team systematically evaluated and tuned the agent’s performance across multiple iterations. 
Optimizing the agent 
The team used the open source GF180MCU PDK to benchmark the Solido Characterization Suite agent on Liberty-file generation. The dataset includes 229 standard cells across 36 PVT corners, using Solido AFS for SPICE simulation. 
A custom agentic environment was built using NeMo Gym. For each run, the characterization flow was restricted to two cells across 36 PVT corners, as this smaller subset was sufficient for tuning the agentic workflow. Each run took approximately 1.5 to 2 hours, and the team conducted approximately 25 rollouts using Claude Opus 4.8 running in Claude Code as the fixed model and agent harness. 
Across successive evaluation rounds, the team refined the agent’s characterization skills and MCP tool descriptions. To improve tool selection, they simplified overlapping file and shell interfaces and defined tool inputs with explicit JSON schemas, making characterization tools easier for the agent to call. 
Following these refinements, the mean composite verification score across evaluated rollouts increased from approximately 55% to 95%. The improved workflow also required fewer agent turns and output tokens. Agent turns fell from 155 to 53, a reduction of approximately 66%, while output tokens fell from approximately 81K to 29K, a reduction of approximately 64%. 

| Model | Benchmark composite score | Turns | Avg. output of tokens |
|---|---|---|---|
| Claude Opus 4.8 | ~55% → ~95% | 155 → 53 | ~81K → ~29K | 
Table 1. Development benchmark results before and after harness optimization Developing reliable agents in other domains using the same method 
The same evaluation method applies to engineering agents in EDA, CAE, and other engineering domains: 
Evaluate the final engineering artifacts and not just whether individual tool calls succeeded. 
Write a domain-specific grader/verifier that detects missing, truncated, reformatted, or reused results to prevent agent cheating. 
Collect large numbers of rollouts to target improved reliability through optimized skills and MCP tool interfaces. 
Get started with NeMo Gym 
Use the NeMo Gym Quickstart guide to run an initial evaluation. Then apply the approach outlined in this post to one representative task: define a valid final artifact, build a domain-specific verifier, inspect rollout failures, refine skills and tool descriptions, and rerun under consistent evaluation conditions. 
For more details about how Solido Fuse brings generative and agentic AI to Solido Characterization Suite agent, watch the Self-Verifying, Long-Running Agentic Characterization Workflow Demo . 
Learn more about the collaboration between NVIDIA and Siemens . 
Acknowledgments 
We would like to acknowledge Gunjan Shah of NVIDIA, along with Tim Wheler, Lakshminarayanan Ramesh, and Carl Hofmeister of Siemens for their key contributions to developing the agent and establishing the evaluation methodology. 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Simulation / Modeling / Design | Hardware / Semiconductor | NeMo | Intermediate Technical | Best practice | AI Agent | Build AI Agents | featured 

About the Authors 

About Joshua Mabry 
Joshua Mabry is a senior technical lead for enterprise AI partnerships at NVIDIA, where he works with software partners to design and deploy agentic AI solutions. His work spans product strategy, technical architecture, and applied engineering. He contributes to NVIDIA NeMo libraries and Nemotron models. Before joining NVIDIA, he built enterprise AI/ML platforms and delivered applied AI solutions at AlixPartners and Bain & Company. Earlier in his career, he developed scientific software for DNA sequencing and single-molecule research. Joshua holds a bachelor’s degree in Chemical Engineering from Cornell University and a PhD in Chemical Engineering from the University of Colorado Boulder. View all posts by Joshua Mabry 

About Chris Wing 
Chris Wing is the lead product manager for NeMo Gym at NVIDIA, where he focuses on agentic reinforcement learning and RL environments. He has over a decade of experience in the AI industry, including prior roles at Palantir Technologies and Sinovation Ventures. Chris graduated magna cum laude in Computer Science from Georgetown University and earned his MBA from the Wharton School as a Palmer Scholar. View all posts by Chris Wing 

About Niranjan Sitapure 
Niranjan Sitapure, PhD, is the central AI product manager at Siemens EDA. He oversees road mapping, development, strategic AI initiatives, and product marketing for Siemens EDA AI. With a PhD in Engineering from Texas A&M University, Niranjan has honed his expertise in advanced AI/ML technologies, including time-series transformers, LLMs, and digital twins for engineering applications. Niranjan’s strategic thinking and stakeholder management skills were refined at Bain & Company, where he advised Fortune 500 and Private Equity clients on digitization strategies, operating model redesigns, and due diligence. View all posts by Niranjan Sitapure 

About Kenton DeLathouwer 
Kenton DeLathouwer is a software engineering manager with Siemens EDA’s Core AI organization, where he leads work on agentic AI and EDA integration. He has more than 20 years of software development experience spanning electronic design automation, database systems, high availability, and software architecture, with previous roles at IBM, Solido Design Automation, and Mentor Graphics. He remains actively involved in hands-on software development and technical leadership. View all posts by Kenton DeLathouwer 

About Ming Ming Zhang 
Ming Ming Zhang is a software developer at Siemens specializing in applied AI and agentic systems for EDA. He holds a PhD in Mathematics and contributes joint Siemens-NVIDIA initiatives in AI evaluation and model post-training. View all posts by Ming Ming Zhang 

Comments