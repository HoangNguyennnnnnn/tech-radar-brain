---
type: rss-capture
created: 2026-10-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developers.cloudflare.com/changelog/post/2026-10-02-introducing-web-search-api/
published: "Mon, 05 Oct 2026 10:47:06 +0000"
---

# Web Search API

> Nguồn: https://developers.cloudflare.com/changelog/post/2026-10-02-introducing-web-search-api/ · 📅 Mon, 05 Oct 2026 10:47:06 +0000

View RSS feeds Subscribe to RSS 
 
 Back to all posts October 2, 2026 Introducing Web Search API 
 AI Gateway Web Search API 
 
 | View as Markdown | Agent setup 
 Web Search API is now available in beta. Web Search API lets your AI agents and applications search the Internet and ground their responses in live information, instead of guessing URLs or relying on a model's training cutoff. 
 At launch, you can choose between three search providers: Ceramic.ai, Exa, and Linkup . All three support Zero Data Retention for requests made through Cloudflare, and all have committed to Cloudflare's verified bot crawling standards. 
 Web Search API runs through AI Gateway , so search requests appear in your gateway logs and are billed to your AI Gateway credits at each provider's list API price, with no additional markup. You can also bring your own provider API key. 
 Call Web Search API with the REST API: 
 curl https://api.cloudflare.com/client/v4/accounts/ $CLOUDFLARE_ACCOUNT_ID /ai/websearch/ \ --request POST \ --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN " \ --header "Content-Type: application/json" \ --data '{ "query": "What are some fun things to do in Salt Lake City as fall approaches?", "provider": "ceramic", "limit": 5, "options": { "gateway": { "id": "default" } } }' Or from a Worker with the AI binding: 
 const response = await env. AI . websearch ({ gatewayId: "default" , query: "What are some fun things to do in Salt Lake City as fall approaches?" , provider: "exa" , limit: 5 , }); const results = await response. json (); To get started, refer to How to use Web Search API .
