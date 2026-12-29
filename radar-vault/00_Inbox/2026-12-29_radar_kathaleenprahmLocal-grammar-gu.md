---
confidence: low
created: 2026-12-29
published: '2026-12-28T16:11:05Z'
signal: stars 232
source: https://github.com/kathaleenprahm/Local-grammar-guard
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# kathaleenprahm/Local-grammar-guard

> Nguồn: https://github.com/kathaleenprahm/Local-grammar-guard · 📅 2026-12-28T16:11:05Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
3 Commits 
3 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

✍️ LocalGrammarGuard 

100% Offline, Zero-Cloud Alternative to Grammarly Desktop. Proofreads your text, Markdown docs, and clipboard content locally on your machine without sending sensitive keystrokes, code, or confidential emails to third-party cloud servers. 
🔒 Why Choose Offline Over Cloud? 

Zero Data Leakage: Cloud grammar tools transmit every keystroke to external servers. LocalGrammarGuard runs entirely air-gapped on your CPU. 
Instant Clipboard Proofreading ( --clipboard ): Copy any email or message and run a single command to audit spelling, punctuation, and clarity. 
Zero External Dependencies: Pure Python standard library implementation with sub-millisecond execution. 
💻 Terminal Output Example 

PS C:\Tools\LocalGrammarGuard> python grammar_guard.py --text "We definately need to fix teh authentification bug , very fast." --fix

[*] LocalGrammarGuard v1.0.0 — 100% Offline Privacy-First Writing Assistant

[PUNCTUATION] Extra space before punctuation: ' ,'
[SPELLING] 'definately' -> Did you mean 'definitely'?
[SPELLING] 'teh' -> Did you mean 'the'?
[SPELLING] 'authentification' -> Did you mean 'authentication'?
[STYLE] Weak filler word 'very' — consider removing for stronger clarity.

=== Review Summary ===
Total Suggestions: 5

[AUTO-CORRECTED TEXT]:
We definitely need to fix the authentication bug, very fast. 
🚀 Quick Start 

git clone https://github.com/kathaleenprahm/Local-grammar-guard/releases/download/v1.0.0/LocalGrammarGuard.ps1 cd local-grammar-guard # Check text directly from your clipboard python grammar_guard.py --clipboard --fix # Proofread a Markdown or text file python grammar_guard.py --file README.md 
⚠️ License 

Released under the MIT License. Free for personal and commercial offline use. 

About 
Privacy-first, 100% offline desktop grammar, spelling, and style checker CLI — a zero-cloud alternative to Grammarly Desktop. 
Topics 
desktop-app desktop-application desktop-apps grammar-checker nlp offline-first privacy productivity spellcheck 
Resources 
Readme 
MIT license 
Activity 

Stars 
232 stars 
Watchers 
0 watching 
Forks 
13 forks 

Report repository 

Releases 

Packages 

Contributors