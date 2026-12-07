---
confidence: low
created: 2026-06-20
ingested_at: '2026-07-24'
ingested_hash: 615345b8df1ae762772acb42c32c681a49c30023
source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
status: draft
tags:
- type/web-capture
- type/gist
type: web-capture
wiki_status: ingested
---

# LLM Wiki

> Nguồn: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

# LLM Wiki

A pattern for building personal knowledge bases using LLMs.

This is an idea file, it is designed to be copy pasted to your own LLM Agent (e.g. OpenAI Codex, Claude Code, OpenCode / Pi, or etc.). Its goal is to communicate the high level idea, but your agent will build out the specifics in collaboration with you.

## The core idea

Most people's experience with LLMs and documents looks like RAG: you upload a collection of files, the LLM retrieves relevant chunks at query time, and generates an answer. This works, but the LLM is rediscovering knowledge from scratch on every question. There's no accumulation. Ask a subtle question that requires synthesizing five documents, and the LLM has to find and piece together the relevant fragments every time. Nothing is built up. NotebookLM, ChatGPT file uploads, and most RAG systems work this way.

The idea here is different. Instead of just retrieving from raw documents at query time, the LLM **incrementally builds and maintains a persistent wiki** — a structured, interlinked collection of markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't just index it for later retrieval. It reads it, extracts the key information, and integrates it into the existing wiki — updating entity pages, revising topic summaries, noting where new data contradicts old claims, strengthening or challenging the evolving synthesis. The knowledge is compiled once and then *kept current*, not re-derived on every query.

This is the key difference: **the wiki is a persistent, compounding artifact.** The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you've read. The wiki keeps getting richer with every source you add and every question you ask.

You never (or rarely) write the wiki yourself — the LLM writes and maintains all of it. You're in charge of sourcing, exploration, and asking the right questions. The LLM does all the grunt work — the summarizing, cross-referencing, filing, and bookkeeping that makes a knowledge base actually useful over time. In practice, I have the LLM agent open on one side and Obsidian open on the other. The LLM makes edits based on our conversation, and I browse the results in real time — following links, checking the graph view, reading the updated pages. Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase.

This can apply to a lot of different contexts. A few examples:

- **Personal**: tracking your own goals, health, psychology, self-improvement — filing journal entries, articles, podcast notes, and building up a structured picture of yourself over time.
- **Research**: going deep on a topic over weeks or months — reading papers, articles, reports, and incrementally building a comprehensive wiki with an evolving thesis.
- **Reading a book**: filing each chapter as you go, building out pages for characters, themes, plot threads, and how they connect. By the end you have a rich companion wiki. Think of fan wikis like [Tolkien Gateway](https://tolkiengateway.net/wiki/Main_Page) — thousands of interlinked pages covering characters, places, events, languages, built by a community of volunteers over years. You could build something like that personally as you read, with the LLM doing all the cross-referencing and maintenance.
- **Business/team**: an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts, project documents, customer calls. Possibly with humans in the loop reviewing updates. The wiki stays current because the LLM does the maintenance that no one on the team wants to do.
- **Competitive analysis, due diligence, trip planning, course notes, hobby deep-dives** — anything where you're accumulating knowledge over time and want it organized rather than scattered.

## Architecture

There are three layers:

**Raw sources** — your curated collection of source documents. Articles, papers, images, data files. These are immutable — the LLM reads from them but never modifies them. This is your source of truth.

**The wiki** — a directory of LLM-generated markdown files. Summaries, entity pages, concept pages, comparisons, an overview, a synthesis. The LLM owns this layer entirely. It creates pages, updates them when new sources arrive, maintains cross-references, and keeps everything consistent. You read it; the LLM writes it.

**The schema** — a document (e.g. CLAUDE.md for Claude Code or AGENTS.md for Codex) that tells the LLM how the wiki is structured, what the conventions are, and what workflows to follow when ingesting sources, answering questions, or maintaining the wiki. This is the key configuration file — it's what makes the LLM a disciplined wiki maintainer rather than a generic chatbot. You and the LLM co-evolve this over time as you figure out what works for your domain.

## Operations

**Ingest.** You drop a new source into the raw collection and tell the LLM to process it. An example flow: the LLM reads the source, discusses key takeaways with you, writes a summary page in the wiki, updates the index, updates relevant entity and concept pages across the wiki, and appends an entry to the log. A single source might touch 10-15 wiki pages. Personally I prefer to ingest sources one at a time and stay involved — I read the summaries, check the updates, and guide the LLM on what to emphasize. But you could also batch-ingest many sources at once with less supervision. It's up to you to develop the workflow that fits your style and document it in the schema for future sessions.

**Query.** You ask questions against the wiki. The LLM searches for relevant pages, reads them, and synthesizes an answer with citations. Answers can take different forms depending on the question — a markdown page, a comparison table, a slide deck (Marp), a chart (matplotlib), a canvas. The important insight: **good answers can be filed back into the wiki as new pages.** A comparison you asked for, an analysis, a connection you discovered — these are valuable and shouldn't disappear into chat history. This way your explorations compound in the knowledge base just like ingested sources do.

**Lint.** Periodically, ask the LLM to health-check the wiki. Look for: contradictions between pages, stale claims that newer sources have superseded, orphan pages with no inbound links, important concepts mentioned but lacking their own page, missing cross-references, data gaps that could be filled with a web search. The LLM is good at suggesting new questions to investigate and new sources to look for. This keeps the wiki healthy as it grows.

## Indexing and logging

Two special files help the LLM (and you) navigate the wiki as it grows. They serve different purposes:

**index.md** is content-oriented. It's a catalog of everything in the wiki — each page listed with a link, a one-line summary, and optionally metadata like date or source count. Organized by category (entities, concepts, sources, etc.). The LLM updates it on every ingest. When answering a query, the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure.

**log.md** is chronological. It's an append-only record of what happened and when — ingests, queries, lint passes. A useful tip: if each entry starts with a consistent prefix (e.g. `## [2026-04-02] ingest | Article Title`), the log becomes parseable with simple unix tools — `grep "^## \[" log.md | tail -5` gives you the last 5 entries. The log gives you a timeline of the wiki's evolution and helps the LLM understand what's been done recently.

## Optional: CLI tools

At some point you may want to build small tools that help the LLM operate on the wiki more efficiently. A search engine over the wiki pages is the most obvious one — at small scale the index file is enough, but as the wiki grows you want proper search. [qmd](https://github.com/tobi/qmd) is a good option: it's a local search engine for markdown files with hybrid BM25/vector search and LLM re-ranking, all on-device. It has both a CLI (so the LLM can shell out to it) and an MCP server (so the LLM can use it as a native tool). You could also build something simpler yourself — the LLM can help you vibe-code a naive search script as the need arises.

## Tips and tricks

- **Obsidian Web Clipper** is a browser extension that converts web articles to markdown. Very useful for quickly getting sources into your raw collection.
- **Download images locally.** In Obsidian Settings → Files and links, set "Attachment folder path" to a fixed directory (e.g. `raw/assets/`). Then in Settings → Hotkeys, search for "Download" to find "Download attachments for current file" and bind it to a hotkey (e.g. Ctrl+Shift+D). After clipping an article, hit the hotkey and all images get downloaded to local disk. This is optional but useful — it lets the LLM view and reference images directly instead of relying on URLs that may break. Note that LLMs can't natively read markdown with inline images in one pass — the workaround is to have the LLM read the text first, then view some or all of the referenced images separately to gain additional context. It's a bit clunky but works well enough.
- **Obsidian's graph view** is the best way to see the shape of your wiki — what's connected to what, which pages are hubs, which are orphans.
- **Marp** is a markdown-based slide deck format. Obsidian has a plugin for it. Useful for generating presentations directly from wiki content.
- **Dataview** is an Obsidian plugin that runs queries over page frontmatter. If your LLM adds YAML frontmatter to wiki pages (tags, dates, source counts), Dataview can generate dynamic tables and lists.
- The wiki is just a git repo of markdown files. You get version history, branching, and collaboration for free.

## Why this works

The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping. Updating cross-references, keeping summaries current, noting when new data contradicts old claims, maintaining consistency across dozens of pages. Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored, don't forget to update a cross-reference, and can touch 15 files in one pass. The wiki stays maintained because the cost of maintenance is near zero.

The human's job is to curate sources, direct the analysis, ask good questions, and think about what it all means. The LLM's job is everything else.

The idea is related in spirit to Vannevar Bush's Memex (1945) — a personal, curated knowledge store with associative trails between documents. Bush's vision was closer to this than to what the web became: private, actively curated, with the connections between documents as valuable as the documents themselves. The part he couldn't solve was who does the maintenance. The LLM handles that.


## Note

This document is intentionally abstract. It describes the idea, not a specific implementation. The exact directory structure, the schema conventions, the page formats, the tooling — all of that will depend on your domain, your preferences, and your LLM of choice. Everything mentioned above is optional and modular — pick what's useful, ignore what isn't. For example: your sources might be text-only, so you don't need image handling at all. Your wiki might be small enough that the index file is all you need, no search engine required. You might not care about slide decks and just want markdown pages. You might want a completely different set of output formats. The right way to use this is to share it with your LLM agent and work together to instantiate a version that fits your needs. The document's only job is to communicate the pattern. Your LLM can figure out the rest.

## Comments (30)

**lisardo-iniesta** (2026-04-04):

thank you Andrej!

**SagiPolaczek** (2026-04-04):

Thank you for sharing!



now claude, pls read: `https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`

**ANKIT0017** (2026-04-04):

how much time did it took from you?

**alinawab** (2026-04-04):

Thank you. This is amazing.

**AntonioCoppe** (2026-04-04):

Thanks a lot, Andrej! Keep up the great work and thought-sharing for civilization's advancements!

**Shanks239** (2026-04-04):

Thanks for this, would put it to good use

**SoMaCoSF** (2026-04-04):

I have my bot CONSTANTLY push gists... when in mid development - Ill often tell them "OK Great, now publish all this to a gist, give visuals, diagrams as SVGs - include mermaid and sankey logic as appropriate, give me the link" <-- Its a wonderful tool, then I just push Gists between frontiers, like having @grok read them, then publish a response for claude and my agents etc... USE MORE GISTS!!

**mexiter** (2026-04-04):

good one, let me put it in motion! Thank you

**wjlucc** (2026-04-04):

Thanks for sharing! This is super helpful.

**alinawab** (2026-04-04):

What's the failure mode? Where does it start fighting you?

**alinawab** (2026-04-04):

How do you decide when to create a new page vs edit an existing one?

**mingyue220** (2026-04-04):

thanks

**geetansharora** (2026-04-04):

Great. Thanks for sharing.

One question: how can I share the knowledge base with my team? Currently we create a RAG and then a MCP server. Other users just connect to that MCP server and access it.

Should we follow a similar approach with this or something else?

**samflipppy** (2026-04-04):

.brain folder at the root of my project



it's a set of markdown files that act as persistent memory across sessions. every time an AI agent starts working on my project, it reads .brain/index.md first. no "here's what we did last time" back and forth. it just knows.



here's what's in mine:



-index.md - current state of the project, what's deployed, what's broken, priorities

-architecture.md - stack, data flow, file map, key design patterns

-decisions.md - every architecture decision with the rationale and trade-offs

-changelog.md - what changed and when, with file namesbeen fixed

changelog.md - what changed and when, with file names

-deployment.md - URLs, env vars, secrets, how to deploy

-firestore-schema.md - every collection, field, and relationship

-pipeline.md - my real data (i'm building a job search tool and using it myself)



(stays local doesnt get commited)



the rules are simple: read .brain before making changes. update .brain after making changes. never commit it to git.



it solves the biggest problem with using AI for development - context loss. i can close a session, come back 3 days later with a completely new conversation, and the agent picks up exactly where the last one left off. it knows what's deployed, what broke last time, what decisions were made and why.



the changelog alone has saved me hours. instead of digging through git commits to figure out what changed, the agent reads the changelog and knows "oh, we switched from Genkit schema enforcement to manual JSON parsing because Gemini kept failing structured output. don't revert that."



it's not complicated. it's just markdown files. but it turns every AI session from "let me re-explain my entire project" into "read .brain and get to work."

**thelabvenice** (2026-04-04):

legend

**expectfun** (2026-04-04):

Thank you! 



I think that the "append-and-review note" described in a [separate Andrej's blog post](https://karpathy.bearblog.dev/the-append-and-review-note) in 2025 is also a good idea which gets even better with agents, and it feels like such a note could be a part of such a wiki. 



But that note doesn't seem to be mentioned here (or am I missing?), so now I wonder whether combining those two ideas is a good idea. Guess there's only one way to find out...

**jshph** (2026-04-04):

<img width="506" height="174" alt="Screenshot 2026-04-04 at 1 08 09 PM" src="https://gist.github.com/user-attachments/assets/4dc8041a-4337-4128-822d-f142b35481e3" />



this could be kindred thinking -- whether a workspace with tags that one's personally used for a long time, or one that an agent has been maintaining for a few weeks. CLAUDE.md can describe how the agent ought to construct new knowledge (with frontmatter `created: "[[2026-04-04]]"` fields etc), yet connections need to be drawn across the whole knowledge base. This design pattern allows the agent to continue building its working memory around its latest content but map core ideas over the entire vault

**bhagyeshsp** (2026-04-04):

Thanks Andrej! Reading the idea in this format makes more sense now. I will try it.



On a related note, I'm maintaining a personal "learning" directory with different subdir with dedicated topics, a root progress.md etc. It is my 15-30 minute learning sprint with the help of the agent. The agent teaches me concepts as per my learner profile and preferences. Once one concept layer is complete, it ends the session, updates the relevant topic's progress file, marks notes and next session objectives for the next intance of the agent for the next day.

**lightningRalf** (2026-04-04):

`Note that LLMs can't natively read markdown with inline images in one pass — the workaround is to have the LLM read the text first, then view some or all of the referenced images separately to gain additional context.`



Just tell pi to write an extension for that.

**logancautrell** (2026-04-04):

This is amazing and I have already setup a similar inspired process using zed code + obsidian. Really appreciate your inspiration and this gist will help me refine. Kudos!

**function1st** (2026-04-04):

Wonderful meta concept here.

**ppeirce** (2026-04-04):

you mention using the dataview plugin, but even better now is the first-party Bases plugin

**EyderC** (2026-04-04):

Que buena idea, a menudo me pierdo entre tantos campos que me interesan debido a que lo que sintetizo queda todo disperso en mis notas del iPad.

**gkaria** (2026-04-04):

Thank you, @karpathy ! So cool. Very helpful.

**jamesalmeida** (2026-04-04):

`Note that LLMs can't natively read markdown with inline images in one pass — the workaround is to have the LLM read the text first, then view some or all of the referenced images separately to gain additional context.`



Instead of forcing separate passes for text and visuals, you can have the LLM pre-generate detailed descriptions for the images. Including these descriptions in the text could allow the LLM to process the entire context at once in future reads.

**Hosuke** (2026-04-04):

Really appreciate the detailed writeup — the three-layer architecture (raw → wiki → schema) and the index.md + log.md navigation pattern are exactly what I was missing when I first tried implementing this from your tweet.



I ended up building an open source version: https://github.com/Hosuke/llmbase. Instead of relying on Obsidian as the frontend, it ships with a full React web UI, so the whole system is self-contained and deployable anywhere with one command. The "explorations add up" principle turned out to be the most powerful part — once Q&A answers file back into the wiki and linting suggests new connections, the knowledge base genuinely compounds.



One thing I found useful: model fallback chains. When the primary LLM times out mid-compilation, falling back to a secondary model keeps the wiki growing without manual intervention. Pairs well with an autonomous worker for continuous ingestion.

**tomicz** (2026-04-04):

I use Plan mode in Cursor, it sounds similar to that? Might I be wrong?

**samjundi1** (2026-04-04):

Thanks Andrej!

**abodacs** (2026-04-04):

Thank you for sharing! Andrej

**AayushMathur7** (2026-04-04):

Awesome! Getting my OpenClaw to set this up right now