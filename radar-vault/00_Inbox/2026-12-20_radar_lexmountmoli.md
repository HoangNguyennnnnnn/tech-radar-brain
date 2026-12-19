---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/lexmount/moli
---

# lexmount/moli

> Nguồn: https://github.com/lexmount/moli

Best headless browser for AI agents. Lite, Fast, High-Compatibility. Built in Rust 
https://browser.lexmount.com 

Moli 
English | 简体中文 | 日本語 | Deutsch | Français | Español | 한국어 

Moli is a production-ready headless browser for AI agents. Its on-demand layout and rendering design combines a complete browser runtime with a lightweight resource footprint. 
Moli helps your AI agent fetch and extract web pages, search the web, and automate browser tasks. 
Use it through the CLI, CDP, WebDriver Classic, or WebDriver BiDi. 
Moli supports Linux, macOS, and Windows. 
Quick start 
Give this prompt to your AI agent: 
Install the skills under https://github.com/lexmount/moli/tree/main/skills,
follow their instructions to download and install the latest prebuilt Moli
binary, then use moli-webfetch to fetch https://example.com and show me the
result. Direct installation 
On Linux or macOS: 
curl --proto '=https' --tlsv1.2 -fsSL \
https://github.com/lexmount/moli/releases/latest/download/moli-installer.sh | sh On Windows, run in PowerShell: 
powershell -ExecutionPolicy ByPass -c "irm https://github.com/lexmount/moli/releases/latest/download/moli-installer.ps1 | iex" Showcase 

An HTML5 game rendered by Moli and inspected live through Chrome DevTools. 

rust-lang.org rendered by Moli, with its live DOM, CSS, and geometry available in Chrome DevTools. 
CLI usage 
Extract a page 
Render the page as Markdown with Moli's default completion strategy: 
moli fetch \
--dump markdown \
--wait done \
https://example.com Or directly return a compact, model-friendly semantic tree: 
moli fetch \
--dump semantic_tree_text \
--wait-selector body \
https://example.com For visual output, enable on-demand layout and write a viewport PNG, a full-document PNG, or a paginated PDF: 
moli fetch --layout --dump screenshot https://example.com > page.png
moli fetch --layout --dump screenshot_full https://example.com > full-page.png
moli fetch --layout --dump pdf https://example.com > page.pdf To export a page after an explicit interaction, combine --eval (or --eval-file ) with --dump . The expression runs after page readiness; promises are awaited, and any pending navigation is followed before export. Its return value is discarded without serialization. An exception fails the command without emitting a dump. 
moli fetch --eval 'document.querySelector("button.show-details").click()' \
--dump markdown https://example.com Only the supplied expression performs interactions. Without --dump , --eval retains its expression-value output behavior. 
Run fetch --help for the complete option list, including output formats, page-load/response waits, profiles, proxy settings, resource policies, and tracing options. 
Start the automation server 
# Basic automation server for DOM-first workloads
moli serve

# Enable real geometry, coordinate input, and screenshot/screencast surfaces
moli serve --layout

# Also fetch optional image, font, audio, video, media, and text-track resources
moli serve --layout --resource The same endpoint serves all three protocols: CDP, WebDriver Classic, and WebDriver BiDi. Playwright can connect directly over CDP: 
import { chromium } from "playwright";

const browser = await chromium.connectOverCDP("http://127.0.0.1:9222");
const context = browser.contexts()[0];
const page = context.pages()[0] ?? await context.newPage();

await page.goto("https://example.com");
console.log(await page.locator("body").innerText());

await browser.close(); The WebMCP playground includes a CLI to list and call any site's native WebMCP tools, plus booking, restaurant, and pizza demos. 
Why Moli 
Three qualities matter most for agent workloads, and Moli brings them together: 
Full-featured — real JavaScript, DOM, CSS, networking, storage, layout, screenshots, and standard automation protocols, all integrated into one headless browser. 
Fast — most automation requests never need visual rendering, so structure-first operations skip layout and paint entirely. 
Resource-efficient — layout and pixels are generated only when needed, so Moli does not have to continuously maintain and update a fully rendered visual state. 
What most browser automation tasks actually need is page structure, not a continuously rendered visual world. Moli treats the native DOM and style state as the single source of truth, triggering layout or software paint only for operations that genuinely require them. 

| Agent request | What Moli does |
|---|---|
| Extract HTML/Markdown, query the DOM, run JS, inspect network/storage | Reads browser runtime state directly — does not trigger layout or paint |
| Read an element's box, hit-test coordinates, send coordinate input | Runs one layout calculation and retains only the latest frozen layout tree |
| Capture a screenshot | Rebuilds from the current DOM/style, replaces the frozen tree, renders a fresh frame, and discards its paint state after use |
| Poll a screencast | Compares generation metadata only; clean state emits no frame, while changed state rebuilds and emits one fresh frame | 

Moli still includes the complete set of capabilities: V8, CSS, layout, text shaping, hit-testing, software paint, and more. The only difference is when visual work runs and how long its results are retained. This cost model is especially well suited to crawling, browser-use agents, retrieval pipelines, evaluation environments, and reinforcement-learning workloads. 
Current capabilities 
Complete web runtime — streaming HTML parsing, native DOM, V8 JavaScript, modules/timers/microtasks/events, iframes and workers, CSS cascade, Fetch/XHR/WebSocket, cookies, WebCrypto, and profile-scoped storage (localStorage, IndexedDB, OPFS). 
Extraction-optimized outputs — the CLI directly produces HTML, Markdown, JSON, semantic text trees, and frame-aware serialization, with selector/script/response waits and network tracing. 
Unified automation binary — CDP, WebDriver Classic, and WebDriver BiDi share the same kernel and scheduler. No separate ChromeDriver, geckodriver, or browser installation is required. 
Real visual capabilities on demand — add --layout to enable complete box construction, Taffy layout, Parley text layout, layout-backed hit-testing/input, viewport screenshots, and low-frequency CPU-rendered DevTools screencast frames. 
Controllable operational options — profiles, cookies, HTTP cache, proxies, resource families, connection limits, timeouts, private-network policy, user-agent overrides, diagnostic logging, and network diagnostics are all available. 
Moli's relationship with Lexmount 
Moli is Lexmount's open-source headless browser; Lexmount Browser is the managed cloud runtime and control plane built around it. 
The open-source headless browser is fully usable without Lexmount Browser. 
Cost controls 
Expensive browser operations in Moli require an explicit opt-in and are never enabled by default: 

| Mode or option | Behavior |
|---|---|
| Default | LayoutPolicy::Mock — deterministic geometry in a compatible format, with no real layout or paint |
| --layout | LayoutPolicy::Lazy — real layout, geometry, hit-testing, coordinate input, screenshots, screencast |
| --realtime | LayoutPolicy::Realtime — keeps observable screen geometry current and reuses valid layout work |
| --resource | Fetch all optional visual/media resource families |
| --image , --font , --audio , --video , --media , --text-track | Enable one specific optional resource family |
| --profile-dir , --http-cache-dir , --cookie | Selectively enable the persistence required by the workload | 
With on-demand layout, the first geometry request builds and publishes the current layout. Ordinary geometry reads use the latest publication until an explicit refresh, such as a screenshot. Realtime layout updates observable geometry as the document changes and reuses valid layout work across updates. A screencast subscription uses a visual-state token to skip frames whose inputs have stayed the same. 
Architecture 
Moli is a standalone browser kernel, not a Chromium wrapper. It is built in Rust, has its own ownership and lifecycle rules, and relies on: 
libcurl — network transport and multi-request runtime 
html5ever — HTML parsing 
rusty_v8 / V8 — JavaScript execution 
Servo/Stylo — selectors, cascade, computed style 
Taffy + Parley — box and text layout 
AnyRender/Vello CPU and the Rust image ecosystem — software rendering 
Native DOM and Stylo supply each layout pass. On-demand passes release their working tree, and Realtime keeps a document-owned working tree and numeric caches for incremental layout. Each screen publication owns a DOM-independent FrozenLayoutTree with box and fragment geometry, solved SVG layouts, and CSS layouts embedded by SVG foreignObject elements. Geometry, scrolling, hit testing, and observers query that publication. Captures build a PaintSnapshot with the resources needed to render their output. Realtime can also retain paint inputs for replay of the current publication. 
Benchmark 
The following measurements show Moli's current capability envelope. They cover real websites, automation clients, Chromium/WPT behavior checks, and a large nextest regression suite. 

| Theme | Tests | Moli |
|---|---|---|
| Web crawl and fetch | Mixed public-web crawl, 192 URLs; Web Fetch, 430 live-site tasks and 545 saved pages | 103 useful pages (53.6%); 89.8% pass rate and 39.27% extraction score, first of five browsers |
| Browser automation | Lexbench-Headless-Browser, 1,308 comparable tasks | 81.9% success; Chrome 99.8% |
| Resource use | 557 tasks all four local engines completed; one sample agent episode | 15% of Chrome's CPU time and 13% of its peak memory |
| Web standards | Selected WPT tests | 1.612 million tests passed | 
Web crawl and fetch 
Mixed public-web crawl test 
The test covers 192 public URLs from major Chinese and international sites. A page only counts as successful if it produces meaningful content after JavaScript runs — an HTTP 200, challenge page, login wall, empty response, or shell-only application does not count. 

| Browser | Useful pages | Success rate | Median time | Median RSS |
|---|---|---|---|---|
| Moli | 103 | 53.6% | 1.43 s | 73 MiB |
| Chrome Headless | 101 | 52.6% | 1.43 s | 773 MiB |
| Lightpanda | 85 | 44.3% | 0.97 s | 40 MiB |
| Obscura | 57 | 29.7% | 1.30 s | 39 MiB | 
Web Fetch 
Moli is compared with four other browsers on live sites and on saved pages. Click a title to switch; each row shows Moli (green) against the range of the other four. Full report · reproduce with Webstone ( guide ). 
Live sites · LexBench-Web-Fetch, 430 tasks A pass needs both site access and correct content ( dataset, v1.0.0 edition ). 
Exact numbers 
| Method | Overall | Static /100 | Anti-bot /100 | Popular /100 | Dynamic /100 | Documents and media /30 |
|---|---|---|---|---|---|---|
| Moli | 386/430 · 89.8% | 97 | 88 | 91 | 90 | 20 |
| Chromium | 234/430 · 54.4% | 99 | 5 | 58 | 58 | 14 |
| Lightpanda | 228/430 · 53.0% | 92 | 37 | 38 | 44 | 17 |
| Obscura | 223/430 · 51.9% | 94 | 16 | 53 | 43 | 17 |
| Kitesurf | 192/430 · 44.7% | 90 | 10 | 40 | 41 | 11 | 
Cells show tasks passed. The last column combines document content, direct media, and media embedded in web pages. 
Saved pages · WebMainBench, 545 pages Main-content extraction scored against human annotations, without live access ( dataset ). 
Exact numbers 
| Method | Body produced | Overall | Text | Code | Formula | Table content | Table structure |
|---|---|---|---|---|---|---|---|
| Moli | 545/545 | 39.27% | 40.73% | 91.06% | 28.20% | 22.62% | 13.75% |
| Lightpanda | 545/545 | 35.00% | 41.52% | 84.71% | 12.97% | 21.81% | 14.00% |
| Obscura | 543/545 | 31.03% | 41.88% | 81.82% | 31.39% | 0.03% | 0.00% |
| Chromium | 545/545 | 27.02% | 39.40% | 35.86% | 21.12% | 25.01% | 13.73% |
| Kitesurf | 524/545 | 33.43% | 36.99% | 80.70% | 19.32% | 18.25% | 11.87% | 
Browser automation 
Moli's performance in Lexbench-Headless-Browser 
The full Lexbench-Headless-Browser corpus contains 1,928 tasks covering raw CDP, 13 pinned automation tools including Playwright, Puppeteer and Selenium, and web-platform semantics. To include Kitesurf, which is only available as a remote endpoint, the chart below uses 1,308 comparable tasks. All browsers use the same task selection rules. 
Moli 0.1.1 passed 1,071 tasks, a success rate of 81.88% , ahead of Kitesurf at 62.08%, Lightpanda at 53.29%, and Obscura at 44.88%; Chrome, the reference engine, reached 99.85%. Kitesurf ran at k=1, uncovered tasks count as not passed, and the reproduction conditions of a remote service differ from those of local binaries. See the benchmark's five-engine report for the full results. 
Resource use 
Kitesurf is a remote service, so its CPU, memory, and process counts cannot be measured. The resource comparison therefore covers only the four local engines. A separate 557-task run includes only work completed by all four. Moli's median CPU time per task was 100.6 ms and its median peak memory was 92 MiB ; Chrome recorded 687 ms and 697 MiB , respectively. Moli used about 15% of Chrome's CPU time and 13% of its peak memory. See the benchmark's resource card for the methodology and full data. 
Sample agent workload 

| Metric | Moli | Chromium |
|---|---|---|
| CDP ready | 34.85 ms | 169.37 ms |
| Episode active p50 | 33.40 ms | 57.13 ms |
| Peak PSS | 102.46 MiB | 348.82 MiB |
| Peak processes / threads | 1 / 24 | 11 / 123 | 
Web standards 
WPT tests 
In the current WPT selection used to validate Moli's agent-browser scope, one full run passed 1.612 million tests . 
Project scope 
Within the agent-browser scenarios defined in its documentation, Moli is ready for production use and remains under active development. 
Its current intentional boundaries include: 
No GUI browser, persistent window, GPU compositor, or retained multi-frame paint architecture. 
It does not pursue pixel-for-pixel parity with Chrome or provide high-fidelity Canvas/WebGL/media playback. 
--layout supports software screenshots and native CDP/CLI PDF with embedded fonts generation, but not every Chrome screenshot or print mode is implemented. 
Unsupported protocol paths return explicit errors — Moli never pretends that a browser action, event, network observation, or visual result occurred. 
Star history 
Generated hourly from the stargazer timeline by lexmount/moli-metrics . 
Moli's Friends 
Find projects, integrations, and deployment options in Awesome Moli . 
Join the Moli community 
Ask questions, share what you're building with Moli, or just say hello. 
Discord · WeChat group QR code
