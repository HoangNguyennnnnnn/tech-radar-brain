---
type: paper
created: 2026-12-18
tags:
- type/paper
- type/web-capture
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18004
arxiv: '2612.18004'
authors:
- Z. Zhang
- Y. Liu
- H. Chen
fulltext: true
wiki_status: ingested
ingested_at: '2026-12-18'
ingested_hash: 83643eb7e7c8f2a67fef315a392d5c07c5eb803d
---

# Ontology-Driven Agents for Industrial Asset Operations

> Nguồn: https://arxiv.org/abs/2612.18004 · arXiv:2612.18004
> Z. Zhang, Y. Liu, H. Chen · 2026-12-11 · 13 pages, 4 figures, 13 tables

## Abstract

Large language model (LLM) agents for industrial asset operations must reason jointly over equipment hierarchies, high-frequency sensor telemetry, failure-mode mappings, and maintenance histories. When operational records remain fragmented behind flat tool interfaces and intermediate results pass across steps as unstructured text, agents can retrieve measurements from an identically named sensor on the wrong asset or lose track of the requested time interval. Without explicit asset and temporal bindings, multi-agent coordination alone does not prevent cross-step context loss and can amplify handoff errors on multi-domain tasks. We present an ontology-driven agent architecture that preserves explicit asset and temporal references across tool calls and specialist handoffs. It pairs the In-Situ Spatiotemporal Ontology (ISTO)---which links typed assets, failure and maintenance relations, and entity-owned telemetry streams within isolated workspaces (enclosures)---with SEELE, a task-aware orchestration runtime that queries this representation through asset- and time-scoped domain skills across direct specialist execution, dynamic collaboration, and predefined workflows. Evaluated on read-only scenarios from IBM AssetOpsBench, introducing ISTO enables even a single agent to outperform multi-agent baselines over flat tool interfaces, while the full architecture achieves a 98.72% data retrieval pass rate and 93.59% overall answer correctness, substantially improving reliability across multi-step industrial diagnostics.

## Toàn văn (arXiv HTML)

Ontology-Driven Agents for Industrial Asset Operations 
Z. Zhang Affiliation: PINEFIELD , Y. Liu Affiliation: PINEFIELD and H. Chen Affiliation: PINEFIELD 
© none 
Keywords: Ontology-driven agents, industrial asset operations, spatiotemporal context, multi-step tool use, AssetOpsBench 
## 1. Introduction 
Industrial facilities—including data-center chiller plants, district-energy systems, and automated manufacturing lines—generate heterogeneous operational evidence across asset lifecycles. Routine diagnostic and maintenance decisions depend jointly on spatial containment, high-frequency sensor telemetry, Failure Modes and Effects Analysis (FMEA) catalogs, alarm logs, and historical work orders. Subject-matter experts connect these sources under strict physical and temporal scoping: a numerically sound time-series calculation is operationally invalid if computed over an identically named sensor on an adjacent unit or drawn from the wrong operating window. 

Large language model (LLM) agents offer a natural interface for automating such workflows by translating operator intent into multi-step retrieval, analysis, and synthesis. In prevailing tool-oriented agent architectures, however, operational data remain fragmented across separate databases exposed through heterogeneous APIs or Model Context Protocol (MCP) servers ( 2 , 1 ) . Deploying agents directly over these flat tool interfaces exposes two compounding failure modes. First, pretrained models face a domain semantic gap : linguistic fluency in engineering terminology does not confer operational knowledge of how facility-specific equipment identifiers, sensor point names, FMEA failure codes, and maintenance logs map to one another. Second, multi-step execution suffers from coordination drift : when intermediate results travel across tool calls and sub-agents as natural-language summaries or detached file paths without machine-addressable bindings, subsequent steps can lose track of the asset, its streams, or the requested interval. Consider an operator asking, “Why is the efficiency of this chiller dropping?” Answering requires resolving the intended chiller within its plant, locating its owned power, load, flow, and temperature streams, preserving the requested time window, consulting FMEA rules, and correlating findings with work-order history. When these bindings are carried only implicitly in prose, individual tools may execute without error and return plausible records while the synthesized answer silently conflates equipment instances or time bounds. 

We use an operational ontology to make asset identity and time scope explicit at each tool call and specialist handoff. Industrial diagnostics require a representation that connects discrete records, such as work orders, to both an asset’s physical location and sensor history. Our architecture pairs the In-Situ Spatiotemporal Ontology (ISTO) with SEELE , a task-aware multi-agent orchestration runtime. Within each isolated logical workspace ( enclosure ), ISTO links equipment to FMEA mappings, maintenance records, and the telemetry streams it owns. SEELE specialists use domain skills to resolve the asset, restrict queries to the relevant records or time interval, and return evidence with references that subsequent specialists can reuse. 

We evaluate the architecture on IBM AssetOpsBench ( 1 ) , which provides 141 expert-authored scenarios, four specialist roles, and an executable CouchDB/MCP environment. We use a fixed subset of 78 read-only scenarios and the same answer model (DeepSeek-V4-Flash) throughout the main comparisons. The three primary configurations are the released Agent-As-Tool baseline (A), SEELE with the original CouchDB/MCP tools (B), and SEELE with ISTO and its domain skills (C). A supplementary configuration uses a single SEELE agent with ISTO (D). The study makes three contributions. 
• Ontology-driven execution for industrial operations. We specify how an operational ontology guides tool invocation and specialist handoffs. Each retrieval step can return explicit references to the asset, stream, interval, or source records used, so that subsequent steps can reuse the evidence and operators can trace its origin (Section 3 ). 

• A spatiotemporal ontology and specialist runtime. ISTO ( $\mathcal{G}_{\text{ISTO}}$ ) represents equipment hierarchies, FMEA mappings, maintenance records, and entity-owned telemetry streams within isolated enclosures. SEELE uses asset- and time-scoped domain skills to access this representation in direct, collaborative, and workflow execution (Sections 3.2 – 3.3 ). 

• Evaluation on industrial asset operations. On 78 read-only AssetOpsBench scenarios, SEELE with ISTO achieved 93.59% answer correctness (73/78), compared with 78.21% (61/78) for the released baseline. Under fixed SEELE orchestration, the change in data access increased answer correctness by 19.23 percentage points and data retrieval by 28.21 points, to 98.72% (77/78). The system answered all IoT (9/9), failure–sensor mapping (19/19), and End-to-End (13/13) scenarios correctly. The released baseline answered 53.85% of the End-to-End scenarios correctly (Sections 4 – 6 ). 

Specifically, our empirical evaluation addresses two research questions: 

RQ1. On the same frozen subset with DeepSeek-V4-Flash as the answer model, how do ontology-driven agents (SEELE + ISTO) compare with the released AssetOpsBench Agent-As-Tool reference baseline across task completion, data retrieval, and result verification? 

RQ2. Holding the answer model and SEELE specialist and workflow topology fixed, how do retrieval and answer correctness change when ISTO and its domain skills replace CouchDB/MCP access? 

## 2. Background and Related Work 
### 2.1. LLM Agents and Industrial Task Orchestration 
Research on tool-augmented language models addresses both accurate API invocation and multi-step execution control. ReAct ( 3 ) interleaves chain-of-thought reasoning with external actions, while Plan-and-Solve prompting ( 4 ) separates explicit task decomposition from step-by-step execution. Toolformer ( 5 ) , Gorilla ( 6 ) , and ToolLLM ( 7 ) improve API selection and argument generation across large tool catalogs, and AgentBench ( 8 ) evaluates interactive decision making across diverse environments. At the multi-agent level, AutoGen ( 9 ) coordinates conversable agents and tools, while MetaGPT ( 10 ) encodes standardized operating procedures into role-specialized workflows. The Model Context Protocol (MCP) ( 2 ) standardizes client–server transport between agent runtimes and external data or tool servers. 

AssetOpsBench ( 1 ) evaluates agents on industrial operations and maintenance tasks that draw on telemetry, failure-mode records, and maintenance histories. It defines four specialist roles: IoT for telemetry, FMSR for failure–sensor mapping, TSFM for time-series analysis, and WO for work-order analysis. Its End-to-End scenarios span multiple roles. The benchmark implements Agent-As-Tool and Plan-Execute orchestration over CouchDB and MCP servers. These designs specify how to delegate work and call tools, but leave open how specialists refer to the same asset, stream, and time interval across calls. We use the released tasks and Agent-As-Tool implementation to study this question. 

Table 1. Comparison of representative paradigms for structured context and LLM agent execution in industrial operations. 
| Paradigm | Asset & workspace scoping | High-frequency telemetry | Cross-domain fault/WO links | Cross-step agent context |
|---|---|---|---|---|
| Industrial semantic standards (Brick ( 11 ) , SSN ( 14 ) , AAS ( 17 ) ) | Explicit static asset & point schemas | External DB pointers ( 18 ) ; outside graph core | Partial; typically domain-specific submodels | Not designed for LLM agent handoffs |
| General KG-grounded LLM reasoning (ToG ( 21 ) , RoG ( 22 ) , GraphRAG ( 23 ) ) | Symbolic entity nodes without physical workspace isolation | Not natively modeled (static triples or text) | Generic relation triples | Multi-hop path state over static facts |
| Tool-oriented industrial agents (AssetOpsBench MCP ( 1 ) ) | Implicit in natural-language tool arguments | Queried via standalone IoT MCP tools | Separate FMSR and WO MCP servers | Unstructured text summaries and file paths |
| Typed KG for asset operations (Mandarapu & Kunkunuru ( 27 ) ) | Typed asset and sensor entities | Linked external/tabular telemetry queries | Typed graph relations and enrichment | Structured graph query results |
| Ontology-driven agents (ISTO + SEELE, ours) | Enclosure-isolated asset entities & stable IDs | First-class entity-owned streams $\mathcal{S}(v,k)$ | Materialized asset, FMEA, event, and WO links | Entity, stream, and interval references preserved across SEELE modes | 

### 2.2. Industrial Semantic Models and Time-Series Context 
Semantic metadata schemas and industrial information models provide reusable vocabularies for physical systems and their instrumentation. In smart buildings, Brick ( 11 ) captures equipment hierarchies, sensor points, and control relationships, enabling portable analytics across building portfolios as demonstrated in Mortar ( 12 ) ; RealEstateCore ( 13 ) extends this modeling to building management and spatial operations. At the sensor layer, the joint W3C/OGC Semantic Sensor Network (SSN/SOSA) standard ( 14 , 15 ) formalizes sensors, observations, observed properties, and features of interest. In manufacturing and industrial automation, OPC Unified Architecture (OPC UA) ( 16 ) defines typed address-space information models, and the Semantic Asset Administration Shell (AAS) ( 17 ) provides digital-twin submodels for Industrie 4.0 assets. Schemas such as Brick also link metadata points to external time-series databases via storage references ( 18 ) . 

These standards give applications a common vocabulary for identifying assets and locating telemetry. A diagnostic agent must also carry the identifiers and query interval from one operation to the next. For example, after locating a piece of equipment, it may need to retrieve measurements, look up failure modes, and find maintenance records for that same unit. ISTO exposes typed entities, relations, and entity-owned streams to domain skills within a shared enclosure. 

### 2.3. Knowledge-Graph and Ontology-Driven Agent Execution 
Structured knowledge can help ground LLM outputs and guide multi-hop reasoning ( 19 ) . Frameworks such as StructGPT ( 20 ) , Think-on-Graph ( 21 ) , and Reasoning on Graphs (RoG) ( 22 ) guide LLMs to iteratively traverse relational triples or plan faithful relation paths over knowledge graphs, while GraphRAG ( 23 ) constructs entity–relation graphs over text corpora for global sensemaking. From a software engineering perspective, ontology-centric agent methodologies separate domain conceptualization from problem-solving procedures ( 24 ) . Yet general KG-reasoning frameworks focus predominantly on static symbolic triples or text-derived graphs, lacking native abstractions for high-frequency numerical streams, measurement units, and bounded time-window slicing. 

Enterprise and industrial agent architectures also use ontologies to guide tool use. AgentOnto ( 25 ) combines enterprise databases and documentation in an ontology for query planning and analysis. Joo and Kim ( 26 ) describe why agents working with building equipment need instance-level information linking physical quantities to past operating episodes. On AssetOpsBench, Mandarapu and Kunkunuru ( 27 ) use typed knowledge graphs, deterministic graph operations, and agent-assisted enrichment to improve access to structured records. Our study examines how specialists share references to an individual asset, its telemetry, and its associated failure and maintenance records within an enclosure. Table 1 compares the representations. Section 5.2 evaluates the change in data access under fixed orchestration. 

## 3. Ontology-Driven Agent Execution 
The architecture addresses the domain semantic gap and coordination drift through two components (Figure 1 ): 
(1) Semantic–spatiotemporal plane (ISTO) : Models what operational context exists by unifying physical assets, entity-owned telemetry streams, failure-mode knowledge, and maintenance logs within isolated enclosures. 

(2) Scoped operational plane (Domain Skills + SEELE) : Governs how evidence is accessed and routed , constraining specialists to asset-scoped, time-bounded skill invocations and coordinating multi-step execution across direct, collaborative, and workflow modes. 

Domain skills connect the two components by returning explicit entity, stream, and interval references that SEELE passes between specialists. 

The execution layer sits above the ontology layer. Four specialist agents each contain an attached skill. ISTO links a site, an asset with owned streams, failure knowledge, and operational records. Queries flow to ISTO and data and references return to SEELE. The operator, language model, and time-series services are external to the agent system. 
Figure 1. SEELE specialists query ISTO through domain skills and pass records and evidence references between steps. The runtime supports direct specialist execution, collaboration, and predefined workflows. Language models and time-series services run outside the two components. The execution layer sits above the ontology layer. Four specialist agents each contain an attached skill. ISTO links a site, an asset with owned streams, failure knowledge, and operational records. Queries flow to ISTO and data and references return to SEELE. The operator, language model, and time-series services are external to the agent system. ### 3.1. Design Requirements 
Preventing cross-asset confusion and temporal drift across multi-step tool invocations (Section 1) motivates three architectural requirements: 
• Addressable spatiotemporal context : Operational records must retain canonical asset identifiers, and telemetry slices must retain owning-entity identifiers, stream keys, explicit time intervals, and measurement units where available, enabling downstream steps to address the exact underlying evidence. 

• Task-aware specialist execution : Specialist roles, attached domain skills, and execution topologies must align with the domain scope and cross-step dependencies of the operator request. 

• Explicit capability and evidence boundaries : When requested measurements, historical intervals, or operational actions are unavailable, agents must report those gaps explicitly rather than presenting unverified assumptions or unexecuted actions as completed facts. 

These requirements shape the ISTO modeling primitives (Section 3.2 ), the SEELE execution and handoff mechanisms (Section 3.3 ), and the separation between retrieved evidence and candidate recommendations in our worked example (Section 3.4 ). 

### 3.2. In-Situ Spatiotemporal Ontology (ISTO) 
ISTO represents assets and their observations using two design principles. First, an asset or dataset entity owns each telemetry stream. A Stream is a first-class primitive alongside Entity and Relation . Agents can therefore address site hierarchies, FMEA records, alarms, work orders, and measurements within the same model. Measurements include temperature, power, operating states, control setpoints, and efficiency indicators. Second, identifiers are scoped to an enclosure , an isolated logical workspace that can represent a facility or an evaluation snapshot. Within an enclosure, stream ownership distinguishes identically named variables on different assets, such as two chillers at the same plant. 

Chiller 6 contains one representative owned Stream, Power Input. The asset points to site MAIN; work order 1000045 points to the asset. A non-directional dashed link summarizes the monitoring association through omitted mapping and sensor-metadata records. 
Figure 2. Asset-centered context in ISTO. Chiller 6 (canonical identifier CHILLER6 , location MAIN-MECH-CH6 ) belongs to MAIN; Power Input is one of its 12 owned streams. The dashed link summarizes a monitoring association through mapping and sensor-metadata records, not an observed fault. Work order 1000045 references the asset and concerns condenser-water flow. Chiller 6 contains one representative owned Stream, Power Input. The asset points to site MAIN; work order 1000045 points to the asset. A non-directional dashed link summarizes the monitoring association through omitted mapping and sensor-metadata records. Definition 1 (In-Situ Spatiotemporal Ontology Graph $\mathcal{G}_{\text{ISTO}}$ ) . Within an enclosure, ISTO is formulated as a heterogeneous attributed graph coupled with entity-owned streams: 

(1) $\mathcal{G}_{\text{ISTO}}=(\mathcal{V},\mathcal{E},\mathcal{S},\Phi)$ 
where: 
• $\mathcal{V}$ is the set of typed entities, encompassing sites, physical assets, sensor metadata records, failure-mode knowledge, operational events, work orders, and analysis datasets. 

• $\mathcal{E}\subseteq\mathcal{V}\times\mathcal{R}\times\mathcal{V}$ denotes directed typed associations over relation vocabulary $\mathcal{R}$ , such as site containment, maintenance attribution, and failure–sensor monitoring links. 

• For a stream addressed by an owning entity $v\in\mathcal{V}$ and stream key $k$ , its ordered timestamped sequence is 

$\mathcal{S}(v,k)=((t_{i},x_{i}))_{i=1}^{n_{v,k}},$ 
where $n_{v,k}$ is the sample count. A sensor metadata entity describes the monitored property, while the asset or dataset entity $v$ owns the underlying stream $\mathcal{S}(v,k)$ . 

• $\Phi$ maps entities, relations, and stream identifiers to structured attributes, including canonical business identifiers, spatial locations, and measurement units where available. Entity classes partition $\mathcal{V}$ into the record categories consumed by domain skills. 

#### Materialization trade-off for agent tool use. 
The graph $\mathcal{G}_{\text{ISTO}}$ specifies the relationships that agents can query. The implementation materializes cross-domain links using typed mapping entities and deterministic business identifiers. This design avoids generating SPARQL or Cypher queries during execution and removes the need to invoke an ontology reasoner for these lookups. For example, the site identifier MAIN and asset identifier CHILLER6 link Chiller 6 at MAIN-MECH-CH6 to its streams, FMEA mappings, and work orders (Figure 2 ). 

#### Asset- and time-scoped skill queries. 
Agents interact with ISTO through domain skills that follow a three-step query procedure rather than unconstrained text search: 
• Entity resolution : Extracting asset and variable cues from the operator request, the skill resolves the canonical asset entity $v\in\mathcal{V}$ within the active enclosure and enumerates its owned stream keys $\{k\}$ and linked domain records. 

• Spatiotemporal scoping : Subsequent queries restrict retrieval to that resolved entity—selecting asset-linked maintenance or FMEA records, or slicing $\mathcal{S}(v,k)$ over an explicit half-open interval $[t_{\text{start}},t_{\text{end}})$ . 

• Evidence and provenance : The skill returns the samples or a reference to the series file, together with the enclosure-scoped asset identifier, stream key, time interval, and identifiers of the matched records. Subsequent steps can use these references to locate the same evidence. 

For example, when asked for Chiller 6’s load data at MAIN in June 2020 (Scenario 9), the skill resolves Chiller 6, scopes its owned load stream to $[2020\text{-}06\text{-}01,\,2020\text{-}07\text{-}01)$ , and returns the series file together with these asset, stream, and interval references. 

### 3.3. SEELE Task-Aware Execution 
SEELE assigns work to domain specialists and passes evidence between execution steps. The four specialist roles cover asset and telemetry retrieval (IoT), failure–sensor mapping (FMSR), time-series modeling and catalog lookup (TSFM), and work-order analysis (WO). Each domain skill provides instructions and deterministic scripts. The specialist selects the operations and evidence needed for its task. 

To match varying task complexity, the evaluated configuration supports three execution modes: 
• Direct specialist execution : A single domain specialist interprets a focused request and invokes its attached skills directly. 

• Dynamic collaboration : A coordinating agent decomposes an open-ended request, delegates subtasks via agent-to-agent (A2A) calls to relevant specialists, and synthesizes their findings. 

• Predefined workflow : A directed acyclic graph (DAG) specifies specialist nodes and data dependencies in advance, while each node’s agent retains local autonomy to reason and invoke skills within its scope. 

The task configuration specifies the top-level execution mode. In dynamic collaboration, the coordinating agent chooses which subtasks to delegate at runtime. In all three modes, specialists can call external time-series algorithms through their domain skills. 

#### Reference-based context handoff. 
Each step receives the operator’s question, the target enclosure, and any asset identifiers, time bounds, or evidence references resolved earlier. Specialists return their findings with record identifiers or references to series files. In a DAG, each node receives its predecessors’ outputs. In dynamic collaboration, the coordinator collects the specialists’ responses. Instructions require agents to base conclusions on retrieved evidence and report conflicting or missing records. Iteration and tool-call limits bound execution. Workflows may include a verification node that checks the referenced records and streams before synthesis. The format of the final response depends on the task (Appendix B.2 ). 

### 3.4. Worked Example: Designing a Monitoring Recipe for Chiller Overheating 
ISTO context on the left feeds a four-node SEELE workflow on the right. In the upper track, the IoT agent resolves Chiller 6 and its 12 owned stream identifiers, and the FMSR agent filters them to six overheating-linked stream identifiers. In the lower track, the TSFM agent looks up the capability catalog to propose window profiling with anomaly detection without executing a model on sensor data. Both tracks merge into the synthesis agent, which partitions the six streams into five input features and one candidate target, Return Temperature. 
Figure 3. Scenario 615: designing an overheating-monitoring recipe for Chiller 6 at MAIN . Teal arrows show ISTO lookups through domain skills, and blue arrows show workflow data and reference handoffs. Variable scoping narrows 12 owned streams to six overheating-linked streams, which synthesis partitions alongside the catalog-selected method into five input features and one candidate target ( Return Temperature ). ISTO context on the left feeds a four-node SEELE workflow on the right. In the upper track, the IoT agent resolves Chiller 6 and its 12 owned stream identifiers, and the FMSR agent filters them to six overheating-linked stream identifiers. In the lower track, the TSFM agent looks up the capability catalog to propose window profiling with anomaly detection without executing a model on sensor data. Both tracks merge into the synthesis agent, which partitions the six streams into five input features and one candidate target, Return Temperature. AssetOpsBench Scenario 615 asks for input features and target sensors for detecting overheating in Chiller 6 at MAIN . Figure 3 shows the four-node workflow. The IoT specialist identifies Chiller 6 and retrieves the identifiers of its 12 streams. Using those identifiers, the FMSR specialist finds six streams linked to compressor overheating in ISTO’s failure mappings. The TSFM specialist consults the deployed task and model catalogs and proposes a method combining window profiling with anomaly detection. The synthesis agent receives the findings and evidence references from all three specialists. 

The proposed recipe uses Return Temperature as the candidate target and the other five streams as input features. Validating the target would require historical data with labeled fault episodes. Choosing window lengths and detection thresholds would also require tuning on operational telemetry. The stream identifiers carried through the workflow tie each proposed variable to Chiller 6 and its failure mappings. 

## 4. Experimental Setup 
### 4.1. Benchmark and Task Selection 
We evaluate the systems on IBM AssetOpsBench ( 1 ) because its scenarios require joint reasoning over asset hierarchies, operational telemetry, failure-mode knowledge, and maintenance histories. Our fixed 78-scenario subset spans all four specialist categories and multi-domain End-to-End workflows: 
(1) IoT (9 cases) : Site, asset, sensor-point, and historical telemetry retrieval queries. 

(2) FMSR (19 cases) : Failure modes and their monitoring associations with sensor variables. 

(3) TSFM (22 cases) : Analysis-capability and model-catalog queries (15 cases), alongside forecasting, model fitting, or anomaly-detection requests (7 cases). 

(4) WO (15 cases) : Historical work-order, maintenance-schedule, and event-sequence analysis. 

(5) End-to-End (13 cases) : Cross-domain tasks integrating retrieval and analysis across multiple specialist roles. 

We used the same fixed set of 78 scenarios for all configurations. The evaluation scope covers read-only diagnostic and analytical tasks, excluding external maintenance-system writes and physical actuation. Category-level selection counts appear in Appendix A.1 . 

### 4.2. Compared Systems and Execution Settings 
Table 2 lists the three primary configurations. Each uses DeepSeek-V4-Flash on the same 78 scenarios. Configuration A runs the released AssetOpsBench Agent-As-Tool baseline with CouchDB and MCP servers. Configurations B and C use the same SEELE specialists and the same collaboration and workflow topologies. B accesses data through IBM’s CouchDB/MCP tools. C uses ISTO and its domain skills. The comparison of C with A evaluates the complete system (RQ1). The comparison of C with B evaluates the representation and skills together under fixed orchestration (RQ2). Supplementary analyses cover an archived single-agent run with ISTO (D) and a baseline run with GPT-4.1 (Section 5.2 and Appendix D ). 

Table 2. Primary configurations compared under the same answer model (DeepSeek-V4-Flash) and 78-scenario set. 
| ID | Agent / execution runtime | Context backend |
|---|---|---|
| A | AssetOpsBench Agent-As-Tool | CouchDB/MCP |
| B | SEELE specialists/workflows | CouchDB/MCP |
| C | SEELE specialists/workflows | ISTO | 
We archived responses before scoring and retained scenarios with timeouts or runtime failures in the denominator of 78. Execution batching and recovery rules are documented in Appendix C.3 . 

### 4.3. Data Preparation and Analysis Services 
Configurations A and B query the released CouchDB data store through IBM MCP servers. For configuration C, ISTO ingests the upstream business records under deterministic identifiers and attaches telemetry series directly to their owning asset or dataset entities within the evaluation enclosure. Domain skills evaluate temporal bounds in the source data’s native time frame, with storage-level timestamp offsets handled transparently during import and retrieval (Appendix A.2 ). Table 3 summarizes the frozen ISTO snapshot, excluding agent definitions, execution traces, and evaluation logs. 

Table 3. Frozen ISTO input data. Entity counts refer to database records, not physical assets. 
| Entity record group | Count |
|---|---|
| Sites, assets, and sensor metadata | 54 |
| Failure knowledge, rules, and mappings | 322 |
| Events and alerts | 7,722 |
| Work orders | 4,252 |
| Time-series datasets and analysis catalog | 18 |
| Total entities | 12,368 | 
The 54 site/asset/sensor records comprise two sites, six physical assets, and 46 sensor metadata records, paired with 43 entity-owned telemetry streams totaling 68,686 timestamped points. Snapshot construction and integrity checks are detailed in Appendix A.2 . 

All three primary configurations use IBM’s ttm_96_28 (TinyTimeMixer ( 28 ) ) for forecasting and SubLOF for anomaly detection. A and B call the IBM implementations through MCP tools. C supplies time series retrieved from ISTO for the requested interval. Its time-series skill also supports least-squares autoregressive fitting. Appendix B.1 describes the analytical operations, catalog queries, and scope of model fitting. 

### 4.4. Metrics and Evaluation Protocol 
Following AssetOpsBench ( 1 ) , we evaluate each response on three dimensions: 
• Task Completion (TC) : Whether the required operational steps and requested deliverables were completed. 

• Data Retrieval (DR) : Whether the response reflects retrieval of the task-relevant evidence, scoped to the intended asset, variable, time interval, or operational records. 

• Result Verification (RV) : Whether the final answer satisfies the scenario’s acceptance criteria, including required facts, numerical results, and diagnostic conclusions. 

Each dimension receives a separate binary score based on the scenario’s characteristic form and reference outputs. Answering agents have no access to these materials. Saved responses are evaluated by a three-LLM judge panel (GLM-5.2, Kimi K2.5, and DeepSeek-V4-Flash) ( 29 ) via two-of-three majority voting, supplemented by artifact verification against archived execution traces and output files (Appendix C ). 

For each dimension, we report the number of scenarios that passed out of 78. We use RV to measure overall answer correctness. For each comparison (C–A and C–B), we apply a two-sided exact McNemar test to paired RV outcomes for the same scenarios (Appendix C.4 ). 

## 5. Experimental Results 
We compare C with the released Agent-As-Tool baseline (A) to evaluate the complete system (RQ1). We then compare C with B to evaluate ISTO and its domain skills under fixed SEELE orchestration (RQ2). Both comparisons use the same scenarios and answer model, DeepSeek-V4-Flash. 

### 5.1. Ontology-Driven Agents versus the AssetOpsBench Baseline 
Table 4 compares configuration C (SEELE + ISTO) with configuration A, the released AssetOpsBench Agent-As-Tool reference baseline. 

Table 4. Full-system comparison (RQ1). Entries give the pass rate and the number of scenarios that passed each criterion (out of 78). 
| Metric | A: Reference | C: SEELE + ISTO |
|---|---|---|
| Answer correctness (RV) | 78.21% (61) | 93.59% (73) |
| Task completion (TC) | 82.05% (64) | 94.87% (74) |
| Data retrieval (DR) | 84.62% (66) | 98.72% (77) | 
Configuration C answered 93.59% of scenarios correctly (73/78), 15.38 percentage points above the reference baseline ( $p=0.0075$ ). Of the scenarios on which the systems differed, 15 were answered correctly only by C and three only by A. The task completion and data retrieval pass rates were also higher for C, by 12.82 and 14.10 percentage points, respectively. Configuration C passed the retrieval criterion in 77/78 scenarios (98.72%). 

### 5.2. Contribution of ISTO and Its Domain Skills 
Table 5 compares CouchDB/MCP access (B) against ISTO and its native domain skills (C) while holding both the answer model and SEELE’s specialist and workflow configurations constant. 

Table 5. ISTO context-access comparison under fixed SEELE orchestration (RQ2), on the same 78 scenarios as Table 4 . In B, four late answers recovered after client timeouts passed RV while retaining negative TC and DR labels (Appendix C.3 ). 
| Metric | B: IBM access | C: ISTO access |
|---|---|---|
| Answer correctness (RV) | 74.36% (58) | 93.59% (73) |
| Task completion (TC) | 70.51% (55) | 94.87% (74) |
| Data retrieval (DR) | 70.51% (55) | 98.72% (77) | 
Of the 21 scenarios on which B and C differed in answer correctness, 18 were answered correctly only by C and three only by B. Across all 78 scenarios, the retrieval pass rate increased by 28.21 percentage points (55 to 77 passes), and answer correctness increased by 19.23 percentage points (58 to 73 correct answers, $p=0.0015$ ). In the supplementary run, a single SEELE agent with ISTO (D) answered 71 of 78 scenarios (91.03%) correctly, compared with 61 for A and 58 for B. The difference between C and D was two correct answers overall. Three scenarios were answered correctly only by C and one only by D (Appendix D.1 ). 

### 5.3. Performance across Industrial Task Types 
Figure 4 and Table 6 break down answer correctness (RV) across the five AssetOpsBench task categories. 

Five-axis radar comparing A, B, and C. C reaches 100 percent on IoT, FMSR, and End-to-End tasks, 86.36 percent on TSFM, and 86.67 percent on work orders. A scores higher than C on TSFM; B scores higher than C on work orders. 
Figure 4. Answer correctness (RV) by task type on the same cases and answer model. Each axis gives its case count. TSFM includes capability queries and analysis requests; its score measures answer correctness, not forecast accuracy. Five-axis radar comparing A, B, and C. C reaches 100 percent on IoT, FMSR, and End-to-End tasks, 86.36 percent on TSFM, and 86.67 percent on work orders. A scores higher than C on TSFM; B scores higher than C on work orders. Table 6. Correct answers (RV) by task type out of the common scenario count for A, B, and C. 
| Task type | Cases | A | B | C |
|---|---|---|---|---|
| IoT | 9 | 7 | 9 | 9 |
| FMSR | 19 | 14 | 13 | 19 |
| TSFM | 22 | 20 | 17 | 19 |
| WO | 15 | 13 | 14 | 13 |
| End-to-End | 13 | 7 | 5 | 13 |
| Overall | 78 | 61 | 58 | 73 | 
The largest gains for C occurred on tasks that link records across entities. On failure–sensor mapping, C answered 19/19 correctly (100%), compared with 14/19 for A (73.68%) and 13/19 for B. On End-to-End tasks, C answered 13/13 correctly (100%), compared with 7/13 for A (53.85%) and 5/13 for B. C also answered all IoT tasks correctly (9/9). On work orders, A and C each answered 13/15 correctly. On time-series tasks, C answered 19/22 correctly and A answered 20/22. Section 6 and Appendix D.3 examine individual errors. 

## 6. Discussion 
### 6.1. Evidence Retrieval and Subsequent Execution Errors 
The comparisons show how orchestration and evidence access varied across configurations. With CouchDB/MCP tools, SEELE answered 58/78 scenarios correctly, compared with 61/78 for the released baseline. On End-to-End tasks, the corresponding counts were 5/13 (38.46%) and 7/13 (53.85%). In this setting, each handoff can require a specialist to resolve an asset or stream again through another service. With ISTO, a single agent answered 71/78 scenarios correctly, and multi-agent SEELE answered 73/78. Under the same SEELE orchestration, End-to-End correctness rose from 5/13 to 13/13 with ISTO, and correctness reached 100% on both IoT and FMSR tasks. These comparisons suggest that preserving asset and stream references is particularly useful when evidence must pass between specialists. 

Scenario 106 illustrates how the access paths differ (Appendix D.3 ). The task asks which failure modes of Chiller 6 are associated with Supply Temperature . Configuration B retrieved candidate failure modes from one MCP endpoint, but a downstream mapping service failed before the agent could identify the sensor associations. Configuration C queried the materialized associations in ISTO and returned three failure modes with their record identifiers. In this case, materialization removed a runtime dependency. The trace does not establish how complete the external service’s results would have been had it responded. 

Configuration C passed the retrieval criterion in 77/78 scenarios (98.72%), including four of the five scenarios it answered incorrectly (Table 12 ). In Scenario 221, the agent retrieved the requested series but fitted the model to all 2,000 samples despite an instruction to use 1%. In Scenario 222, it ran anomaly detection but did not confirm delivery of the requested CSV file. In Scenarios 413 and 414, it retrieved the work-order histories but miscalculated event transition probabilities. These cases illustrate a gap between retrieving the relevant evidence and verifying that the analysis and its outputs meet the request. 

### 6.2. Potential Extensions beyond Read-Only Diagnostics 
Our evaluation concerns read-only diagnostics. SEELE with ISTO passed the retrieval criterion in 98.72% of scenarios and answered all cross-domain workflows correctly (100%). Entity, stream, and work-order identifiers allow engineers to trace retrieved evidence to its source. We identify three possible extensions of the Entity – Relation – Stream – Enclosure model beyond the evaluated setting. 
• Transfer across facilities. Domain skills refer to equipment, streams, and FMEA links by type and enclosure-scoped identifier. A new facility could populate its own enclosure with local assets and point names. This would allow us to test how much of the existing skill logic and specialist instructions can be reused. 

• Persistent diagnostic records. ISTO associates events and telemetry with the same asset. Verified outputs, such as anomaly intervals, monitoring recipes (Scenario 615), or root-cause assessments, could be stored as entities linked to the supporting records. Engineers could then revisit a diagnosis alongside the evidence available at the time. 

• Checks before operational action. A workflow that prepares a work order or recommends a setpoint would need to check the target asset, measurement units, and operating conditions before human review. Stream ownership and typed asset relations could support these checks. 

### 6.3. Limitations and Threats to Validity 
First, we evaluated 78 read-only scenarios from a single benchmark of 141 scenarios. The observed correctness rate of 93.59% applies to this subset. Performance on other benchmarks, operations that modify records, and closed-loop physical control remains untested. Appendix C.1 describes the scenario-specific scoring adaptations. 

Second, certain benchmark scenarios express closely related intents (for example, Scenarios 1 and 2 both request site listings). Because our exact McNemar tests treat each scenario as a paired unit, nominal $p$ -values remain sensitive to potential correlation across paraphrased prompts. 

Finally, the C–B comparison evaluates ISTO’s representation and domain skills together under fixed SEELE orchestration. Estimating their individual contributions would require varying them separately. The primary configurations (A–C) also use a single answer model, DeepSeek-V4-Flash. Repeating these comparisons with other models would test how sensitive the findings are to that choice. 

## 7. Conclusion 
We presented an ontology-driven agent architecture for industrial asset operations that couples an In-Situ Spatiotemporal Ontology (ISTO) with a task-aware orchestration runtime (SEELE) through asset- and time-scoped domain skills, preserving explicit entity, stream, and record references across execution steps. Evaluation on read-only IBM AssetOpsBench scenarios shows that our approach significantly outperforms both the released benchmark baseline and multi-agent workflows over flat tool interfaces overall under the same answer model. Preserving structured references across specialist handoffs is especially effective on tasks that link records across entities, solving all evaluated telemetry retrieval, failure–sensor mapping, and cross-domain end-to-end scenarios while enabling even a single ontology-backed agent to surpass flat-interface multi-agent baselines. Future work includes separating the individual contributions of the ontology representation and domain skills, strengthening downstream analytical and output verification, and evaluating cross-facility transfer and human-reviewed operational actions. 

## Appendix A Benchmark Selection and Data Preparation 
### A.1. Scenario Selection 
We selected 78 of the 141 AssetOpsBench scenarios for the read-only evaluation (Table 7 ). Of the 63 excluded scenarios, 39 had gaps in the released data or task specifications. In 25 cases, the data were inconsistent with the prompt or acceptance criteria. In 11, asset records or telemetry for the requested interval were unavailable, as with the Chiller 9 asset and Tonnage records and the out-of-range Chiller 6 dates. The remaining three lacked window parameters or reference files. For the other 24 excluded scenarios, source data were available, but verification of the required operations was incomplete when the manifest was frozen. All reported metrics use the selected subset. The archive preserves each included question, its original identifier, acceptance criteria, and execution route (Appendix E ). 

Table 7. Selection from the 141 AssetOpsBench scenarios. 
| Task type | Original | Included | Excluded |
|---|---|---|---|
| IoT | 20 | 9 | 11 |
| FMSR | 20 | 19 | 1 |
| TSFM | 23 | 22 | 1 |
| WO | 36 | 15 | 21 |
| End-to-End | 42 | 13 | 29 |
| Total | 141 | 78 | 63 | 

### A.2. Data Representation and Import Validation 
Table 8 distinguishes operational data from task inputs and scoring records. The frozen ISTO snapshot contains 12,368 entities and 43 entity-owned streams with 68,686 samples, as summarized in Table 3 . Cross-domain associations are materialized through typed mapping entities and canonical business identifiers. 

Table 8. Representation of benchmark data and evaluation inputs. 
| Source content | Representation | Use |
|---|---|---|
| Assets, FMEA, events, and work orders | Typed entities, mapping entities, and stable business identifiers | Asset identity, failure associations, and maintenance history |
| Sensor time series | Streams owned by asset or dataset entities | Queries over specified variables and time intervals |
| Scenario question | Agent task input | Requested operation and asset/time constraints |
| Characteristic form and reference results | Separate evaluation records | Judge evaluation and verification; withheld from answering agents | 
We built the snapshot from fixed revisions of the source data, normalized identifiers, names, units, and timestamps, and assigned deterministic UUIDv5 identifiers. The import is idempotent. After import, we checked entity counts across pages of query results, sample counts for each stream, and the first and last timestamps. The enclosure available to answering agents excludes scenario prompts and reference answers. 

To align archived historical series with runtime storage, the snapshot records a deterministic timestamp offset per relevant entity. Domain skills add this offset to source-time query bounds and subtract it from returned timestamps, preserving the exact calendar interval stated in the operator request. These data-integrity checks are independent of answer scoring (Appendix E ). 

## Appendix B Agent and Tool Configuration 
### B.1. Domain Operations 
Configuration A uses the released AssetOpsBench Agent-As-Tool implementation, and B uses SEELE specialists. Both access data through the same IBM MCP tools. Table 9 lists the ISTO domain skills used by configuration C and the supplementary single-agent configuration D. 

Table 9. Domain operations and outputs in configuration C. 
| Domain | Operations | Outputs and scope |
|---|---|---|
| IoT | Site/asset lookup, sensor discovery, bounded time-series retrieval | Records, entity and stream identifiers, time ranges, and series-file references; read-only |
| FMSR | Failure-mode lookup and failure–sensor association queries | Matched entities and mapping records; stored associations do not establish an observed physical fault |
| TSFM | Catalog lookup, window statistics, forecasting, anomaly detection, and autoregressive fitting | Method parameters, result records, and output files; fitting is distinct from pretrained-model fine-tuning |
| WO | Work-order details, schedules, events, indicators, and historical association analysis | Work-order/event records and the query interval; no maintenance-system write operations | 
Forecasting and anomaly detection invoke IBM’s ttm_96_28 and SubLOF implementations: A and B call them through IBM MCP servers, whereas C supplies bounded series retrieved from ISTO. Model-catalog queries inspect deployed capability metadata without executing a time-series model. In C, the skill operation labeled finetune fits a 12-lag autoregressive model via ordinary least squares rather than updating pretrained TinyTimeMixer weights. 

### B.2. Agent Inputs and Outputs 
Each SEELE specialist receives the operator’s question or a delegated subtask, together with the target enclosure identifier. The specialist uses asset identifiers and time bounds from earlier steps when available or resolves them through its domain skills. Each skill returns an execution status and either matching records or references to series files. The specialist can pass those references to subsequent steps with its findings. 

Workflow nodes consume predecessor outputs according to the configured DAG, whereas coordinating agents aggregate delegated A2A responses. Specialist instructions require grounding conclusions in retrieved records and reporting missing evidence or unsupported operations explicitly. In workflows that include a verification node, the node checks that the referenced records exist and that the streams are available before final synthesis. Natural-language answer formatting adapts to the task rather than enforcing a single global output schema. 

## Appendix C Evaluation Protocol and Statistical Analysis 
### C.1. Judge Inputs and Benchmark Adaptations 
Three LLM judges—GLM-5.2, Kimi K2.5, and DeepSeek-V4-Flash—independently evaluate each saved response against the scenario prompt, characteristic form, and reference outputs. Acceptance criteria and reference results are never exposed to answering agents. Required factual items, numerical bounds, and requested output artifacts are enforced, whereas surface phrasing and internal tool names need not match reference examples verbatim. Execution traces and generated files are archived separately from the text prompt given to LLM judges for artifact verification. No programmatic string-matching metric is used on these 78 scenarios. 

For three scenarios, a data audit before evaluation identified missing source data. The scoring protocol awards credit when the response explicitly identifies the missing data. This exception applies only to documented gaps in the source data. Runtime tool errors are scored under the usual criteria. For catalog queries, the reference is the deployed model registry, since the lists in the benchmark description are illustrative. We applied these rules to all configurations (Appendix E ). 

### C.2. Majority Voting and Artifact Verification 
For each scenario, the binary score on dimension $m\in\{\mathrm{TC},\mathrm{DR},\mathrm{RV}\}$ is aggregated across the three-judge panel via two-of-three majority voting: 

(2) $\operatorname{pass}_{m}=1\quad\Longleftrightarrow\quad\sum_{j=1}^{3}\operatorname{vote}_{j,m}\geq 2,$ 
supplemented by verification against archived execution traces and generated output artifacts where required by the scenario specification. Every scenario in A, B, and C has finalized binary labels across TC, DR, and RV. 

### C.3. Execution Recovery and Late Answers 
We ran each configuration in two disjoint batches of 20 and 58 scenarios. In configuration A, a missing environment variable in the IBM IoT MCP server caused a CouchDB connection failure that affected 25 scenarios. We reran all 25 regardless of their initial scores and replaced the answers, traces, and judge votes together. All other execution failures remained in the denominators. 

We recorded client-side completion separately from final answer correctness. In B, four correct answers recovered after client timeouts passed RV and retained their original failing TC and DR scores. One other answer passed TC and DR but failed RV because it gave an incorrect numerical value. In total, B passed RV on 58 scenarios and passed each of TC and DR on 55. In C, one correct answer recovered after a timeout passed DR and RV but failed TC. 

### C.4. Paired Statistical Analysis 
Table 10 gives the $2\times 2$ contingency tables for the two-sided exact McNemar tests in Section 5 . We pair outcomes by scenario. Each test compares the number of scenarios answered correctly only by C with the number answered correctly only by the comparator (A or B). 

Table 10. Paired answer-correctness (RV) contingency counts across the 78 scenarios. 
| Comparison | Both correct | Only C correct | Only comparator correct | Both incorrect | $p$ |
|---|---|---|---|---|---|
| C–A | 58 | 15 | 3 | 2 | 0.0075 |
| C–B | 55 | 18 | 3 | 2 | 0.0015 | 

## Appendix D Supplementary Results and Case Studies 
### D.1. Single Agent with ISTO Access 
In the archived supplementary run, a single SEELE agent with ISTO domain skills (D) answered 71/78 scenarios correctly (91.03%) using DeepSeek-V4-Flash. Multi-agent SEELE with ISTO (C) answered 73/78 correctly. Both configurations answered 70 scenarios correctly. Three were answered correctly only by C, one only by D, and four by neither. With only four discordant pairs, the comparison has limited power to detect an effect of orchestration. The single agent with ISTO nevertheless answered more scenarios correctly than either multi-agent configuration with CouchDB/MCP access (61/78 for A and 58/78 for B). 

### D.2. GPT-4.1 Reference Run 
To provide a reference point using the model family studied in the original AssetOpsBench paper, we also executed the released Agent-As-Tool baseline with GPT-4.1 on the same 78-scenario subset (Table 11 ), while keeping DeepSeek-V4-Flash fixed across all main comparisons (A–D). AssetOpsBench reports 65.00% RV for GPT-4.1 across its full 141-scenario benchmark ( 1 ) ; differences in scenario selection and scoring limit direct comparison with that figure. 

Table 11. Supplementary GPT-4.1 run using the released AssetOpsBench Agent-As-Tool implementation. 
| Evaluated subset | TC | DR | RV |
|---|---|---|---|
| Frozen 78-scenario subset | 54/78 (69.23%) | 52/78 (66.67%) | 50/78 (64.10%) | 

### D.3. Data-Access Example and Remaining Errors 
We examined the archived answers and execution traces for Scenario 106 and for the five scenarios that configuration C answered incorrectly. 

Scenario 106 asks which failure modes of Chiller 6 are associated with Supply Temperature . Configuration B retrieved the equipment’s failure-mode list via MCP, but a downstream mapping-service failure left the sensor associations unresolved. Configuration C queried ISTO’s materialized mappings directly and returned three linked failure modes—including compressor overheating—with canonical record references. For this query, materializing the mappings removed the dependency on a second service. The result covers the associations present in the imported records. 

Table 12 summarizes the five scenarios in which configuration C failed RV. Scenario 219 timed out. The other four passed DR. The errors involved the sample used for fitting (Scenario 221), confirmation of CSV delivery (Scenario 222), and the calculation of event transition probabilities from work-order records (Scenarios 413 and 414). 

Table 12. Summary of the five incorrect answers (RV = 0) in configuration C. 
| Scenario | Task type | Requirement | Observed failure |
|---|---|---|---|
| 219 | TSFM | Return the requested forecast. | Execution timeout: no final answer was retained. |
| 221 | TSFM | Fit using 1% of the specified data. | Incorrect data selection: used all 2,000 points. |
| 222 | TSFM | Detect anomalies and deliver a CSV result. | Incomplete output delivery: detection results were returned, but the required CSV was not confirmed. |
| 413 | WO | Return the next-event probability. | Numerical mismatch: 35.71% for MT012 versus the required 20%. |
| 414 | WO | Return the next-event distribution. | Numerical mismatch: the distribution did not match the reference values. | 

## Appendix E Evaluation Artifacts and Audit Protocol 
We archived the frozen benchmark inputs, snapshot digests, execution traces, and evaluation records used to compute the reported metrics. Table 13 summarizes the components of this archive and their roles in metric verification. 

Table 13. Archived evaluation components supporting data validation, scoring audit, and paired analysis. 
| Archive component | Contents and audit role |
|---|---|
| Containerized runtime specification | Service topology, environment prerequisites, and deterministic startup definitions for each compared configuration |
| Frozen 78-scenario manifest | Scenario prompts, original AssetOpsBench identifiers, characteristic forms, and assigned top-level execution routes |
| ISTO schema and frozen snapshot | Entity class definitions, serialized entity and entity-owned stream records (12,368 entities; 43 streams), and SHA-256 content digests |
| Ingestion and verification logs | Pinned upstream data revisions, deterministic UUIDv5 mapping records, timestamp-offset metadata, and post-import readback checks |
| Specialist and workflow definitions | Specialist prompts, attached domain-skill specifications, DAG workflow topologies, and iteration budgets |
| Pinned upstream baseline | Fixed revision lock and public CouchDB/MCP fixtures for the AssetOpsBench Agent-As-Tool reference stack |
| Judge specification and aggregation | Frozen evaluation rubrics, three-judge voting aggregation scripts, and McNemar paired-test computation |
| Per-scenario run and evaluation logs | Saved agent answers, tool-invocation traces, LLM judge evaluations, recovery manifests, and finalized case-level labels | 
For each archived run, the original AssetOpsBench scenario identifier links the saved answer, execution trace, and final scores. These immutable records can be used to recompute the aggregate rates in Tables 4 – 6 and the paired counts in Table 10 . To repeat a run, the containerized environment starts the pinned services, loads the frozen enclosure snapshot, and executes the configuration on the 78-scenario manifest. We log new runs separately because model outputs and external API response times can vary.