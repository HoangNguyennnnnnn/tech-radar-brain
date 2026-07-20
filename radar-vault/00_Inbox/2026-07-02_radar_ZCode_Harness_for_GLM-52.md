---
type: rss-capture
created: 2026-07-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://zcode.z.ai/en
published: "Wed, 01 Jul 2026 22:03:36 +0000"
---

# ZCode – Harness for GLM-5.2

> Nguồn: https://zcode.z.ai/en · 📅 Wed, 01 Jul 2026 22:03:36 +0000

Create an intelligent Gomoku (Five-in-a-Row) game where the player competes against a smart algorithm that can make strategic moves and accurately detect winning conditions. 
 
 
 
 05:10 PM 
 
 Worked for 3m 1s 
 I’m going to inspect the current Gomoku project structure first, then I’ll identify what already exists for board state, rendering, and game flow before wiring in AI and win detection. 
 
 
 Explored 1 search, 1 file Failed 
 
 Ran pwd 
 
 
 Searched List in ~/ryan/gomoku-ai Failed 
 
 
 
 
 
 
 
 The repository looks either empty or nearly empty. I’m checking the actual directory contents now and confirming whether there’s an existing app to extend or whether I should build the game from scratch. 
 
 
 Ran git status --short Failed 
 
 $ git status --short 
 
 2026-04-19 17:10:16.280 xcodebuild[60663:50240053] DVTFilePathFSEvents: Failed to start fs event stream. git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead fatal: not a git repository (or any of the parent directories): .git 
 
 
 
 
 
 There isn’t an existing app here, so I’m building a self-contained implementation from scratch. I’m checking whether there are any local project conventions to respect, then I’ll add a browser-based Gomoku with a heuristic AI, turn handling, and explicit five-in-a-row detection. 
 
 
 Wrote , , 
 +733 
 
 Wrote +62 
 
 
 Wrote +471 
 
 
 Wrote +200 
 
 
 
 
 
 
 
 The full UI and core logic are in place. I’m verifying the JavaScript parses cleanly and reviewing the move-scoring logic for edge cases like first-move response, draw handling, and long-line wins. 
 
 
 Ran node --check app.js 
 
 $ node --check app.js 
 
 No output. 
 
 
 
 
 
 
 I found one avoidable dependency: the page was pulling a web font. I’m removing that so the game stays fully local and works by opening index.html with no network requirement. 
 
 
 Updated , 
 +1 -7 
 
 Updated +1 -1 
 
 
 Updated -6 
 
 
 
 
 
 
 
 
 
 
 
 Built a standalone browser Gomoku game in , , and . It renders a 15x15 board, lets the player place black stones, detects wins in all four directions, highlights the winning line, tracks turns and move count, and supports restarting the match. 
 The AI is heuristic rather than random. It searches nearby candidate moves, scores offensive patterns for itself, scores defensive blocks against the player, adds center preference, and chooses the strongest move. There's also an optional “AI focus area” overlay so you can see the strongest candidate points it considered. 
 Verification: node --check app.js passed. I did not run an interactive browser session here, so the remaining step is to open in a browser and play. 
 
 
 
 
 
 app.js 
 + 471 - 0 
 
 
 index.html 
 + 62 - 6 
 
 
 styles.css 
 + 201 - 1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 GLM Coding 
 Lite 
 
 
 For lightweight workloads 
 $16.2 / month $18 
 Base usage allowance included 
 
 Built for lightweight iteration on small repo 
 Rolling access to the latest flagship models and features 
 Supports 20+ coding tools, including deep ZCode integration 
 
 GLM Coding 
 Pro 
 
 Popular 
 For professional workloads 
 $64.8 / month $72 
 Everything in Lite, plus 5x Lite usage 
 
 Built for day-to-day development on mid-sized repos 
 Priority access to the latest flagship models and features 
 Includes a curated selection of MCP tools 
 Faster generation speeds 
 
 GLM Coding 
 Max 
 
 Max Usage 
 For high-volume workloads 
 $144 / month $160 
 Everything in Pro, plus 20x Lite usage 
 
 Built for advanced users working on mid-to-large repos 
 First access to the latest flagship models and features 
 Dedicated resources during peak times
