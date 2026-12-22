---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/google-search-console-mcp-spotted-provides-click-data-via-undocumented?utm_source=rss
published: "Tue, 22 Dec 2026 18:40:00 GMT"
---

# Google Search Console MCP spotted, provides click data via undocumented endpoint

> Nguồn: https://digestai.news/story/google-search-console-mcp-spotted-provides-click-data-via-undocumented?utm_source=rss · 📅 Tue, 22 Dec 2026 18:40:00 GMT

SEOs found an undocumented Google Search Console MCP endpoint delivering clicks, impressions, CTR and position. 
Setup requires enabling the Search Console API, creating an OAuth desktop app, and adding MCP URL with credentials. 
MCP returns page‑level data but omits URL checks, sitemaps and query‑level metrics; may produce errors. 
SEO practitioners have uncovered an undocumented Google Search Console Model Context Protocol (MCP) endpoint at https://searchconsole.googleapis.com/mcp. Unlike the traditional Search Console API, MCP is designed for AI models to discover and use tools dynamically. Christian Amling posted on LinkedIn that the MCP server returns clicks, impressions, CTR and position data directly, which previously required a third‑party server, and that the data comes from the GENERATIVEAI scope parameter. Birkhoff shared a short setup guide on X, noting the service is free and can be enabled in about five minutes. The setup involves enabling the Search Console API in Google Cloud, creating an OAuth client of type “Desktop app”, and configuring the MCP URL with the client ID and secret. For read‑only access the scope https://googleapis.com/auth/webmasters.readonly is used. Users may see a “Google hasn't verified this app” warning, which can be bypassed via Advanced → Continue. The response provides page‑level metrics but lacks URL checking, sitemaps and query‑level data, and can return errors. Google has not officially announced MCP support for Search Console. 
Sources: Search Engine Journal , Search Engine Roundtable
