---
type: rss-capture
created: 2026-12-08
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://postbirdapp.com/
published: "Tue, 08 Dec 2026 01:55:52 +0000"
---

# Show HN: Postbird – Lightweight Postgres GUI for Mac, Linux and Windows

> Nguồn: https://postbirdapp.com/ · 📅 Tue, 08 Dec 2026 01:55:52 +0000

Open Source · MIT · v0.9.3 
The lightweight PostgreSQL client 
Postbird is an open-source, cross-platform PostgreSQL GUI built with TypeScript, Electrobun & Bun.
Instant startup, tiny memory footprint, and a privacy-first AI SQL assistant. 
Download Postbird View on GitHub 
macOS · Windows · Linux All platforms Nightly builds 

Browse, filter, sort, and edit table rows with instant pagination and inline inspection. 
Write, run, and optimize SQL with query history, CSV export, and the built-in AI Assistant (Cmd+K / Ctrl+K). 
Inspect and modify columns, indexes, foreign keys, and check constraints at a glance. 
Inspect and edit JSON and JSONB cells in a searchable tree or formatted code editor. 
Jump into referenced foreign-key records inline and filter the target table with one click. 
Monitor live connections, buffer cache hit ratio, throughput, active queries, and index memory fit in real time. 

Download Postbird v0.9.3 
187k+ downloads · Signed releases for macOS, Windows, and Linux. All releases . 

| Platform | Package | Size |
|---|---|---|
| macOS · Apple Silicon | Postbird-macos-arm64.dmg | — |
| macOS · Intel (x86_64) | Postbird-macos-x64.dmg | — |
| Windows · 64-bit | Postbird-windows-x64.zip | — |
| Linux · x86_64 | .AppImage .deb .rpm .snap | — |
| Linux · ARM64 | .AppImage .deb .rpm .snap | — | 

Homebrew brew install --cask postbird 

Snapcraft sudo snap install postbird 

Features 

Native speed & tiny footprint — Powered by Electrobun and Bun using your OS webview (WebKit, WebView2, WebKitGTK): ~45 MB idle RAM and sub-80 ms cold startup. 
Full PostgreSQL browser — Inspect and edit tables, views, materialized views, sequences, functions, extensions, indexes, and constraints across PostgreSQL 10–18.2+. 
Inline editing & JSONB viewer — Filter, sort, paginate, edit rows inline, and inspect or edit JSON/JSONB cells in a searchable tree or code view. 
Multi-buffer SQL editor — Work across multiple SQL buffers with syntax highlighting, query history, and one-click copy as CSV, JSON, Markdown, or SQL IN clauses. 
Privacy-first AI SQL Assistant — Press Cmd+K / Ctrl+K to write, explain, or fix queries. Auto-discovers local tools (Claude Code, Ollama, Apple Foundation Models) and shares only schema metadata unless row data is explicitly enabled. 
Real-time Monitoring — View active and slow queries, lock conflicts, index health, buffer cache fit, and one-click EXPLAIN query plans. 
SSH tunnels, SSL & Read-Only mode — Connect through jump hosts with ~/.ssh/config support, custom SSL certificates, and safe read-only sessions for production databases. 
Bundled pg_dump & pg_restore — Export schemas or data and import SQL dumps without installing PostgreSQL CLI tools separately. 
Zero tracking — No accounts, no analytics, no crash reporting. Connections stay locally on your machine. 

What's new in v0.9.3 
Published Dec 8, 2026 · Release notes · Full changelog 

Built-in Auto-Updater: Added Electrobun auto-updater backed by GitHub Releases ( Install & Restart with delta patch/bundle support), updated the update notification dialog to match native macOS alert typography, and fixed About / update-check version reporting to read from package.json . 
Intel Mac ( x64 ) Builds Restored: Updated Electrobun ( 2.0.6 ) and Hutch ( 0.29.0 ) pins so signed and notarized macOS builds are available for both Apple Silicon ( arm64 ) and Intel ( x64 ). 
Opt-In Error Reporting & DevTools Toggle: Added an opt-in error report dialog and a Toggle Developer Tools menu item. 
UI & Packaging: Fixed JSON viewer dialog layout and added Mac App Store build support alongside Windows ( .zip ) and Linux ( .AppImage , .deb , .rpm , .snap ) builds. 

Nightly Builds 
Latest passing CI build from master : master · CI run 

| Platform | CI Artifact | Size |
|---|---|---|
| macOS · Apple Silicon | Postbird-macos-arm64 (.dmg) | — |
| macOS · Intel (x86_64) | Postbird-macos-x64 (.dmg) | — |
| Windows · 64-bit | Postbird-windows-x64 (.zip) | — |
| Linux · x86_64 | Postbird-linux-x64 (.deb / .rpm / .AppImage) | — |
| Linux · ARM64 | Postbird-linux-arm64 (.deb / .rpm / .AppImage) | — | 

GitHub requires signing in to a GitHub account to download Actions artifacts. Nightly CI builds are unsigned and intended for testing.
