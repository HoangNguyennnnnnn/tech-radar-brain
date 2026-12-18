---
type: web-capture
created: 2026-12-18
tags:
- type/web-capture
status: draft
confidence: low
source: https://github.com/mareasw/ontoskills
wiki_status: ingested
ingested_at: '2026-12-18'
ingested_hash: d7a2fdfd908895f67e94e632824c60482279fdec
---

# GitHub - mareasw/ontoskills: OWL 2 skill compiler for deterministic AI agents — transforms SKILL.md into validated RDF/ Turtle ontologies with SHACL gatekeeper · GitHub

> Nguồn: https://github.com/mareasw/ontoskills

Branches Tags 

Open more actions menu 

Latest commit 

History 
489 Commits 
489 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| assets | assets | assets | | |
| benchmark | benchmark | benchmark | | |
| cli | cli | cli | | |
| core | core | core | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| mcp | mcp | mcp | | |
| schemas | schemas | schemas | | |
| site | site | site | | |
| .env.example | .env.example | .env.example | | |
| .gitignore | .gitignore | .gitignore | | |
| COMPATIBILITY.md | COMPATIBILITY.md | COMPATIBILITY.md | | |
| LICENSE | LICENSE | LICENSE | | |
| PHILOSOPHY.md | PHILOSOPHY.md | PHILOSOPHY.md | | |
| PHILOSOPHY_zh.md | PHILOSOPHY_zh.md | PHILOSOPHY_zh.md | | |
| README.md | README.md | README.md | | |
| README_zh.md | README_zh.md | README_zh.md | | |
| package.json | package.json | package.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

OntoSkills 

🇬🇧 English • 🇨🇳 中文 
Compile your skills and documents into knowledge agents can query deterministically. 
Neuro-symbolic architecture for the Agentic Web — OntoCore • OntoMCP • OntoStore 
Overview • Getting Started • Roadmap • Philosophy 

What is OntoSkills? 

OntoSkills compiles natural-language knowledge into validated, queryable artifacts that AI agents consult deterministically. It takes two kinds of input: 
skills ( SKILL.md ) become a validated OWL 2 ontology — typed knowledge nodes, links, SPARQL over an in-memory graph; 
document folders become a claim graph — every statement is an atomic claim with a verbatim quote and a locator (document, page, section, URL), validated by a deterministic verifier. 
A local MCP runtime, OntoMCP , serves both to the agent through a small, fixed tool surface. At query time no model is called: answers are deterministic, cited, and cost zero tokens. 
The problem: LLMs read skills and documents probabilistically, at a token cost that grows with the text. Same question, different answer. 
The solution: compile once into structured knowledge, query it exactly, every time. 
flowchart LR
SKILLS["SKILL.md"] --> CORE["OntoCore<br/>━━━━━━━━━━<br/>compiler<br/>LLM + SHACL"]
DOCS["folders of documents"] --> CORE
CORE -->|"compiles"| CENTER["OntoSkills artifacts<br/>━━━━━━━━━━<br/>OWL 2 ontology<br/>claim graph"]
CENTER -->|"loads"| MCP["OntoMCP<br/>━━━━━━━━━━<br/>Rust MCP runtime<br/>in-memory SPARQL"]
MCP <-->|"tools"| AGENT["AI Agent<br/>━━━━━━━━━━<br/>Deterministic<br/>reasoning"]

style CORE fill:#e91e63,stroke:#2a2a3e,color:#f0f0f5
style CENTER fill:#abf9cc,stroke:#2a2a3e,color:#0d0d14
style MCP fill:#92eff4,stroke:#2a2a3e,color:#0d0d14
style AGENT fill:#6dc9ee,stroke:#2a2a3e,color:#0d0d14 

Loading 
Why OntoSkills? 

| Problem | Solution |
|---|---|
| LLMs interpret text differently each time | deterministic queries over compiled artifacts |
| 50+ skill files or a folder of documents = context overflow | query only what is needed, with a character budget |
| No verifiable structure for relationships or claims | OWL 2 formal semantics; every claim carries a quote and a locator |
| Small models can't read complex skills or documents | they query only the part they need | 
What the agent reads: the knowledge nodes a query returns, not the whole skill file. 
→ Read the full philosophy 
Quick Start 

# Install the runtime and the query/compile CLI npx ontoskills install mcp --claude
npx ontoskills install core # Install a skill from OntoStore npx ontoskills search test-driven
npx ontoskills install obra/superpowers/test-driven-development # Add the managed binaries to PATH, then query the compiled ontology export PATH= " $HOME /.ontoskills/bin: $PATH " ontocore query ' PREFIX oc: <https://ontoskills.sh/ontology#> SELECT ?intent WHERE { ?skill a oc:Skill . ?skill oc:resolvesIntent ?intent } ' 
No API key is needed for these steps. Compiling your own skills needs an OpenAI-compatible OPENAI_API_KEY (see the full installation guide ). 
→ Full installation guide 
Components 

| Component | Language | Description |
|---|---|---|
| OntoCore | Python | Neuro-symbolic compiler: SKILL.md → OWL 2 ontology; document folders → claim graph |
| OntoMCP | Rust | Local MCP server: skill / skill_query / graph / graph_query for compiled skills and documents_ask / documents_claim / documents_query for document knowledge bases, over an in-memory SPARQL graph |
| OntoStore | GitHub | Versioned skill registry |
| CLI | Node.js | One-command installer ( npx ontoskills ) | 
Document knowledge base 

The same compiler ingests a folder of documents into a knowledge base. Every
statement is an atomic claim with a verbatim quote and a locator (document, page,
section, URL), and answers are deterministic — no model is called at query time. 
Try it with no API key on the prebuilt six-document demo KB: 
ontocore ask " What counts as a voucher in accounting records? " --kb examples/demo-kb
ontocore view --kb examples/demo-kb --questions-file examples/demo-kb/questions.txt 
cd examples/demo-corpus && ./fetch.sh # 14 public documents, hashes checked ontocore ingest . -o kb --estimate # cost estimate, no API calls ontocore ingest . -o kb --resume # compile (paid, one model per chunk) ontocore ingest . -o kb --resume --semantic # + local vectors, still no network ontocore ask " How quickly must a personal-data breach be notified? " --kb kb
ontocore view --kb kb --questions-file questions.txt 
the compiler never writes a quote: the model returns span ids, the quote and
locator are copied from the segmented text; a list item also carries the span
that opens its list as context evidence, so an item with no subject of its
own is still readable; 
a deterministic verifier (verbatim, locator, page, section, numbers) gates
every claim and ships weak / no verdicts visibly instead of hiding them; ask answers only claims it passed, view shows every claim with its badge; 
a number that names where a rule lives ( Clause 8.2 , Directive (EU) 2019/790 ) is a note, not a failure; a quantity that no quote carries is
refused when the claim is built and recorded in rejected.jsonl ; 
ask ranks with BM25 and groups by document, so a cross-document question
shows which document says what; when the KB carries vectors.jsonl it fuses
BM25 with a local MiniLM ranking (reciprocal rank fusion), offline and with no
paid call, and falls back to BM25 alone if the optional runtime is absent; 
when two documents give the same topic different numbers, the answer reports
a tension with both citations rather than picking a winner; 
output: claims.jsonl , graph.ttl , evidence.csv , text/ , and a
self-contained read-only view.html with copy-citation. 
Measured on that corpus with deepseek-v4.1-flash , one full run: 5,680 claims from 14 documents and 556 pages, 99.8% ok at the verifier (10 weak , 0 no ), $1.27 ; all three demo questions cite claims from at least two
documents, one of them with a cross-document tension. Retrieval is measured, not
assumed: against a 20-question gold set declared before the first run, on the
current ranker the hybrid hits 16/20 and recalls 0.658 (BM25 hits 14/20); the
pre-registered gate asks 18/20 and 0.60 recall, so the hit rate still misses
the gate , and RESULTS.md records both the original measurement and the
re-measurement on the current ranker, with the diagnosis. The weak breakdown
and both measurements are in benchmark/docbench/RESULTS.md . 
The retrieval layer was then compared, on a 279-document slice of
EnterpriseRAG-Bench and 192 gold questions, with GraphRAG, Nano-GraphRAG, RAPTOR
and a BM25 floor at equal context: the claim, the envelope it holds in and the
rows that beat it are in benchmark/layer/README.md . 
See docs/phase2-plan.md for the pipeline and examples/demo-corpus/ for the
corpus manifest, licences and sources. Measured extraction results are in benchmark/docbench/RESULTS.md . 
Documentation 

Overview — What is OntoSkills and why it matters 
Getting Started — Installation and first steps 
Architecture — How the system works 
Knowledge Extraction — Extracting value from skills 
Document knowledge base — Compile a folder of documents into cited claims 
OntoStore — Browse and install skills 
Roadmap — Development phases 
License 

MIT License — see LICENSE for details. 
© 2026 MareaSW 

About 
OWL 2 skill compiler for deterministic AI agents — transforms SKILL.md into validated RDF/ Turtle ontologies with SHACL gatekeeper 
ontoskills.sh 
Topics 
ai ai-agent description-logics deterministic-ai enterprise-ai knowledge-graph llm-tools mcp mcp-server ontology openclaw owl2 python rdf rust semantic-web shacl skill-compiler sparql turtle 
Resources 
Readme 
MIT license 
Activity 
Custom properties 

Stars 
24 stars 
Watchers 
1 watching 
Forks 
2 forks 

Report repository 

Releases 

Contributors 

Languages