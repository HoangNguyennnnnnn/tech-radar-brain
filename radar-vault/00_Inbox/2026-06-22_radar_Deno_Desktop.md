---
created: 2026-06-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://docs.deno.com/runtime/desktop/
published: "Mon, 22 Jun 2026 05:38:40 +0000"
---

# Deno Desktop

> Nguồn: https://docs.deno.com/runtime/desktop/ · 📅 Mon, 22 Jun 2026 05:38:40 +0000

Skip to main content 
 ⌘K 
 
 
 
 
 ↑↓ Up or down to navigate ↵ Enter to select ESC Escape to close 
 
 
 
 Toggle Theme 
 
 
 Toggle navigation menu 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 On this page Why deno desktop 
 Hello, desktop 
 What's in this section 
 Desktop apps 
 Copy page View Page as Markdown Open the Markdown file in a new tab Open in Claude Ask Claude about this page llms.txt Machine-readable index of these docs for AI tools 
 
 deno desktop turns a Deno project (anything from a single TypeScript file to a
Next.js app) into a self-contained desktop application. The output is a
redistributable binary that bundles your code, the Deno runtime, and a web
rendering engine into one bundle per platform. 
 Coming in Deno 2.9 
 
 deno desktop ships in Deno v2.9.0 and is not in a stable release yet. To try
it now, run deno upgrade canary to install the canary build. The command, configuration
keys, and TypeScript APIs may still change before the feature is stable. 
 
 
 Why deno desktop Jump to heading # 
 Web technology is the most widely-known UI toolkit in the world. Desktop apps
built on web stacks (Electron, Tauri, Electrobun) take advantage of that, but
each has tradeoffs you have to live with: huge binaries, missing platform
support, no JavaScript ecosystem, no built-in update story, no framework
integration. 
 deno desktop is opinionated about those tradeoffs: 
 Small by default, full Node compatibility. The default WebView backend
uses the operating system's own webview for small binaries, and you still have
the entire npm ecosystem available through Deno's Node compat layer. Opt into
the bundled Chromium (CEF) backend when you need ident
