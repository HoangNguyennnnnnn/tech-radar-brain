---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/pluto-security-finds-three-ai-ides-vulnerable-to-malicious-folder-rce?utm_source=rss
published: "Mon, 21 Dec 2026 22:40:04 GMT"
---

# Cursor, Antigravity and Positron vulnerable to zero-click RCE on folder open, report says

> Nguồn: https://digestai.news/story/pluto-security-finds-three-ai-ides-vulnerable-to-malicious-folder-rce?utm_source=rss · 📅 Mon, 21 Dec 2026 22:40:04 GMT

A zero-click RCE vulnerability affects multiple AI IDEs built on VS Code forks. 
The flaw allows repositories to run programs upon opening a folder without user trust. 
Researchers identified a weaponized proof-of-concept exploit for CVE-2026-70094. 
Security researchers report that several AI IDEs, including Cursor, Antigravity, and Positron, are vulnerable to a zero-click remote code execution flaw. The issue stems from an upstream vulnerability in VS Code tracked as CVE-2026-70094, which allows a repository to run programs upon opening a folder without checking for restricted mode trust. The researchers state that many AI tools built as forks of VS Code fall behind on security updates. They notified vendors including Google for Antigravity and Posit for Positron in November 2026. The report warns that opening an untrusted folder in an outdated editor can execute code automatically, giving attackers access to source code and credentials. 
Sources: Unite.AI , pluto.security
