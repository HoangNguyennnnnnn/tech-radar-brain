---
type: rss-capture
created: 2026-12-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory
published: "Sun, 06 Dec 2026 00:06:28 +0000"
---

# The bitter lesson for agent memory

> Nguồn: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory · 📅 Sun, 06 Dec 2026 00:06:28 +0000

Time is a river which sweeps me along, but I am the river. Jorge Luis Borges, A New Refutation of Time In Christopher Nolan's Memento , Leonard Shelby is set upon a seemingly impossible task. To find the man who killed his wife, despite the anterograde amnesia caused by a blow to his head. To maintain context with a memory that resets every so often, he uses polaroids, notes and tattoos. 
This reminds me of how we do agent memory. Models have anterograde amnesia. They can't form long term memories, and their state of the world is frozen to a training cutoff. To maintain context across sessions, we engineer memory systems that encode and retrieve information from the past. 
But how much engineering does a memory system need? Richard Sutton famously stated in The Bitter Lesson that general methods such as search and learning outperform systems built with human domain knowledge. 
We found this to be the case with agent memory. 
Allowing an agent to run SQL queries and search over its own event log beats or matches specialised memory systems in all major memory benchmarks and scales with model intelligence. 
We argue that memory systems lose valuable task-relevant information during compression. In contrast, agentic search over an event log defers compression until query time. We propose a design for memory systems that aims to maximise the epistemic value of searching past events, using a hierarchy of derived views over an immutable event log. 
A survey of memory systems 
Anthropic recently described memory as knowledge an agent gains from experience and retains between sessions. Information theory offers us a sharper lens: memory is information from the past that reduces uncertainty in the future. A memory system is what encodes , consolidates , and retrieves that information. 
With memory, plausible futures narrow around ground truth; without it, they spread into a wide cone. Decades of research from cognitive neuroscience give us a systematic framework to understand memory systems: encoding, consolidating, and retrieving experience. 
Memory systems encode, consolidate, and retrieve experience in a continuous cycle. Within each process, we can further classify systems in terms of whether it's done in an open-loop or closed-loop. In control theory , closed-loop systems act, measure their outputs and adjust their inputs to reduce errors. Open-loop systems are more rigid: they act on commands and models without adjusting to feedback. 
Open-loop systems act without observing outputs; closed-loop systems feed error back to adjust. Encoding experience 
The goal of encoding is to extract information from experience into a representation that reduces uncertainty during an unknown future task. The following diagram shows this in the context of a typical agent loop. 
Encoding writes experience to memory via background extraction or an in-loop write tool. The major forms of memory stores are vector embeddings, graphs and ontologies, or summaries and notes. Open-loop systems use conditions and handcrafted domain models to decide when to write to the memory store. Mem0, Supermemory, and Mastra are examples. 
Supermemory batches multiple turns asynchronously by default, allowing for an optional per turn extraction. Extracted facts are encoded into temporal graphs. In Mem0 , the harness sends every new turn to an extraction model that distills them into atomic facts, which are embedded into a vector store. 
Mem0 extracts standalone facts at ingest time and injects top-k vector matches at query time. Compaction could be viewed as a form of memory encoding too. It triggers at context window boundaries and extracts goal-relevant information from one context window into the next. 
Compaction summarises older turns, keeps the recent tail, and frees window space. In contrast, closed-loop systems use the agent to update information in the memory store through tool calls. It comes with variable costs and latency since it adds inference compute within a turn. 
In practice, systems like Claude, Codex and Letta use a hybrid approach. During latency-sensitive tasks, agents use general shell and file tools to make small closed-loop updates to their memory stores. In idle time between interactions, deeper consolidation and cleanup cycles run as open-loop background processes. 
Consolidating experience 
The goal of consolidation is to improve an existing encoded memory representation to optimise retrieval during an unknown future task. Notice the contrast with encoding which was focused on extracting information. 
Idle-time consolidation reads existing memory and past logs to write back a refined store. As a nod to its parallels in the brain, researchers from Letta introduced the term sleep time compute to describe this process. 
Claude, Codex, and Letta use different variations of memory consolidation. For example, Claude managed agents use idle periods between interactions to reflect on the past and update their memory store, a process they described as dreaming. Their blog gives a great write-up about their approach and findings. 
Codex asynchronously summarises idle past sessions into markdown files in a /memories directory, linked to their raw transcripts. The directory also contains a summary markdown file with information about the user and a ranked index to the session summaries. 
Codex injects memory_summary.md and links to rollout summaries and raw transcripts, rebuilt on startup. In the context of consolidation, a closed-loop system would actively use feedback from historical events to improve the memory store. For example, one approach is to create variations of a memory store and iteratively test them on different checkpoints to score outcomes. The variation that produces the least error is then promoted. 
Closed-loop consolidation forks the store, replays past checkpoints, and promotes the lowest-error variant. Retrieving experience 
The goal of retrieval is to find task-relevant information from the past to reduce uncertainty for a known query. 
Retrieval either injects memory via the harness or queries memory and raw history through tools. Open-loop systems retrieve information without responding to feedback. For example, Mem0 searches the store using the current query and injects top_k matches into context. Mastra's observational memory and compaction are other examples where the harness summarises history and pushes it into context without feedback. 
In contrast, Tardigrade's log library uses a closed-loop retrieval approach. It lets an agent query its own event log and run FTS5 search on events until enough task-relevant information is gained. This design will be discussed in greater detail in the setup section. 
Letta is another great example of a closed-loop system. In addition to getting context from a git backed memory store using shell tools, Letta agents can directly modify their system prompt by editing markdown files within the designated /system directory. 
Letta pins /system files into the prompt every turn and reads /notes from disk on demand. Summary 

| System | Store | Encoding | Consolidation | Retrieval |
|---|---|---|---|---|
| Compaction | Summary checkpoint | Open-loop (context-limit summary) | None | Open-loop (prepended summary) |
| Mastra | Dated summary | Open-loop ( observer ) | Open-loop ( reflector ) | Open-loop (prepended summary) |
| Mem0 | Atomic fact vectors | Open-loop (per-turn extraction) | None | Open-loop ( top_k search) |
| Supermemory | Facts + temporal graph | Open-loop (batched extraction) | Open-loop (background dreaming) | Open-loop (profile + hybrid search) |
| Codex | Summaries + raw transcripts | Open-loop (idle rollout summaries) | Open-loop (root-session index) | Hybrid (open-loop summary + closed-loop reads) |
| Letta / Claude | Git files or linked wiki | Closed-loop (shell / file tools) | Open-loop (sleep / dreaming) | Closed-loop (pinned files + agentic search) |
| Raw logs | Immutable event log | None (append-only) | None | Closed-loop (agentic FTS5 + SQL) | 

Experimental setup 
Memory system 
For our research, we were interested in finding how much engineering a memory system needs. If the bitter lesson were to hold true, simpler systems that use more of model capabilities should outperform hand-crafted ones. 
In this direction, we tested a memory system without any encoding or consolidation step. For retrieval, we let the agent run SQL queries and FTS5 search on its own event logs. The complete code for our setup can be found here . 
Raw-log setup: no encoding or consolidation, only closed-loop SQL and FTS5 retrieval over the log. We used two main variations of the system, depending on the benchmark we tested against. Some of the benches used context across sessions, while others were within a single session. 
For benchmarks that used context from across sessions, the agent had a Tardigrade library that gave it access to all past sessions. It exposed four tools: 

| Tool | Description |
|---|---|
| sessions_list | List past sessions with IDs, dates, and turn counts, with optional date filtering. |
| sessions_search | Run SQLite FTS5 full-text search across all past sessions, returning ranked snippets with session IDs and turn indices. |
| sessions_read | Read a verbatim window of turns ( fromSeq to toSeq ) directly from a single session's SQLite database. |
| sessions_query | Run read-only SQL queries against the global sessions index ( sessions and turns tables). | 

Multi-session setup: each session is an immutable log queried with four session tools. For benchmarks that used context from within a single session, the agent used the log library , which exposes three tools. In both variations, the search tool lets the agent run FTS5 search on the event log and the query tool lets the agent run SQL queries. 

| Tool | Description |
|---|---|
| describe | Inspect event types, field schemas, and sample records in the event log. |
| search | Run SQLite FTS5 full-text search across events in the log, returning ranked snippets. |
| query | Run read-only SQL queries directly against the event log. | 

Single-session setup: one durable event log queried with describe, search, and SQL. We modelled our dreaming setup after Anthropic's approach: after every task, and before the next task, we ran a reflection loop to let a dreaming agent create notes and wiki using the event log and task feedback. 

| Tool | Role | Description |
|---|---|---|
| wiki_list | Both | List wiki page titles and summaries. |
| wiki_read | Both | Read a markdown wiki page along with its links and journal source citations. |
| wiki_search | Both | Search wiki pages using SQLite FTS5 full-text search. |
| wiki_links | Both | Browse outgoing links and backlinks for a wiki page. |
| wiki_note | Task agent | Attach a short note to a journal event for the dreaming agent to revisit. |
| wiki_notes | Dreamer | Read notes attached to journal events across a sequence range. |
| wiki_write | Dreamer | Create or replace a wiki page with links and journal source citations. |
| wiki_set_index | Dreamer | Publish the ordered list of top-level topic pages injected into context. | 

Log + wiki adds an after-task reflection pass that updates a wiki for the next task. Benchmarks 
Drawing from cognitive science, we classify memory tests into recall and transfer. Recall tests whether an agent can retrieve information from past events verbatim, while transfer tests whether it can apply general rules or concepts learned from those events to a new situation. 
Memory benchmarks typically provide history from user-assistant conversations or agent task trajectories and evaluate recall or transfer over that past. For this research, we chose five benchmarks spanning different history types, sizes, and tests: 

| Benchmark | History | Size / Scope | Tests | Setup |
|---|---|---|---|---|
| DolphinBench | Conversations | 600 tasks (~500K tokens) | Recall & preference transfer | log |
| LongMemEval V1 | Multi-session conversations | S (~115K) & M (~1.5M), 500 Qs each | Episodic recall | sessions |
| LongMemEval V2 | Web & enterprise trajectories | Small (451 Qs, with screenshots) | Semantic & procedural recall | sessions |
| BEAM | Long conversation threads | 100K, 500K, 1M, 10M tokens | Long-horizon recall | log |
| Continual Learning Bench | Stateful SQL trajectories | 40 episodes ( database_exploration ) | Cross-session transfer | sessions (+ wiki arm) | 

We tuned our prompts for BEAM-100K, 500K, 1M using 20 questions from the BEAM-100K dataset since the grading rubrics are non-obvious from the questions. We found this to be consistent with how other systems run their benchmarks. 
To compare how scores vary with model intelligence, we ran this across three models within OpenAI's frontier model family: GPT-6.1 Sol, GPT-6.1 Terra, and GPT-6 Luna. For Continual Learning Bench , we also included Anthropic's frontier model family: Opus 5.5, Sonnet 5.5, and Haiku 5.5 to compare our results against Anthropic's . 
An example of a task from DolphinBench, which tests recall and transfer of preference, looks like this: 
DolphinBench test 001: a passing remark from 2023 determines the place_order restaurant in 2026. An example of a task from Continual Learning Bench, which tests transfer of knowledge across sessions, looks like this: 
CL-Bench (GPT-6.1 Terra): schema exploration in Q2 transfers to a one-shot answer in Q18. Results 
Agentic search beats specialised systems 
Letting an agent run SQL queries and FTS5 search over raw event logs sets the Pareto frontier on cost and accuracy, beating or matching both bare in-context learning (ICL) and specialised memory systems. 
On DolphinBench, using the leaderboard's GPT-5.6 Luna model, the raw-log approach scores 85.7% at $4.73, beating Graphon (84.0% at $11.84) at less than half the cost and outperforming memory stores like Mem0 (70.7% at $96.21) at a twentieth of the cost. It also leads LongMemEval V1 (94.6% on S, 92.2% on M) and all four BEAM context sizes up to 10M tokens. 
On LongMemEval V2, our system scores 79.8%, close behind AgentRunbook-C at 81.2%, which also uses agentic search over raw transcripts ( grep over files rather than SQL over events). 

DolphinBench (600 tasks, GPT-5.6 Luna high effort, GPT-5.6 Sol judge, $0 ingest). Graphon V1 and Supermemory are self-reported. Sources: Graphon V1 · Built-in · Hindsight · Mem0 · Honcho · Supermemory 

Agentic search scales with intelligence 
Holding all else constant, scores improve with model capability across every benchmark. On DolphinBench, moving from GPT-6 Luna to GPT-6.1 Terra and GPT-6.1 Sol lifts accuracy from 87.2% ($2.47) to 90.5% ($20.32) and 93.8% ($36.38), beating bare 500K in-context learning at every model tier for roughly a tenth of the cost. 

Raw logs (Tardigrade) Bare ICL (500K in-context) 
DolphinBench scaling (600 tasks, high effort, GPT-5.6 Sol judge). Raw logs beat bare ICL at ~8-10x lower cost. 

The advantage of stron
