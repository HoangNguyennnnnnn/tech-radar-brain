---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/l0ng-ai/openidea
---

# l0ng-ai/openidea

> Nguồn: https://github.com/l0ng-ai/openidea

The IDE you know, rebuilt in Rust. IntelliJ IDEA–style keymap, tool windows and search-everywhere in a fast native app: editor, code insight, debugger, Git, terminal, database and HTTP clients for 60+ languages. 
https://openidea.sh 

The IDE you know, rebuilt in Rust. 
English · 简体中文 · Türkçe · Azərbaycanca · Русский · 日本語 · العربية 
Download · Website · Docs · Benchmark · Plugins · Community 
https://github.com/user-attachments/assets/234dd54c-1255-4b3a-b35c-533d78d737c0 
OpenIDEA brings the IntelliJ IDEA way of working — its keymap, its tool windows, its search-everything habits — to a native app with a Rust core. 
Editor, code insight, debugger, Git, terminal, database and HTTP clients, for 60+ languages. Builds for macOS, Windows and Linux. 
On macOS you can also install it with Homebrew: 
brew install --cask l0ng-ai/tap/openidea Sponsors 

| | Thanks to HuaLongAI for sponsoring this project! HuaLongAI is a stable, efficient API relay service for Codex, DeepSeek and Claude models, with 100% direct access to official sources, undiluted models and an average SLA above 99.2%. It offers transparent, token-level billing you can verify line by line, plus enterprise contracts and invoices. Sign up through OpenIDEA to get $2 in free credit. |
|---|---| 
Benchmark 
Opening freqtrade (Python, ~770 files) with warm caches, median of 5 runs: 

| | OpenIDEA | IntelliJ IDEA 2026.2.3 |
|---|---|---|
| Window with the project | 0.9 s | 3.1 s |
| Ready (CPU settled) | 1.1 s | 13.2 s |
| Memory (USS, all processes) | 169 MB | 2011 MB |
| CPU time until ready | 2.4 s | 47.9 s |
| Idle CPU | 4 % of a core | 7 % of a core |
| Quit | 0.3 s | 5.9 s | 
A release build of OpenIDEA from main and IDEA with default settings and plugins, on Windows 11, 32-core AMD, 62 GB RAM. IDEA analyses Python more deeply, so "ready" doesn't mean the same work on both sides. Both are measured from the outside, the same way: see perf/compare to run it on your machine and projects. 
Plugins 
Plugins add actions, completion, quick fixes, tool windows, custom editors, themes, file icons and languages. They run as sandboxed WebAssembly components; themes, icon themes and languages need no code at all. 
Install them from Settings › Plugins, or start your own with openidea-plugin new — see Writing OpenIDEA plugins . The plugin API is still a preview. 
Community 
Discord — questions, feedback and release news. 

QQ group (ID 959996167 ) — scan to join: 

WeChat group — scan to join: 

Contributing: see CONTRIBUTING.md and the contributor docs . 

License 
Apache 2.0 . Bundled third-party assets are listed in THIRD_PARTY_LICENSES.md . 
Not affiliated with JetBrains. IntelliJ IDEA is a trademark of JetBrains s.r.o.
