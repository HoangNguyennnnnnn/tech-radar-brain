---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/deepseek-image-search-api-text-search-prices/
published: "Sat, 26 Dec 2026 09:30:56 +0000"
---

# DeepSeek gives developers image search at text-search prices

> Nguồn: https://www.aiaffairs.com/technology/deepseek-image-search-api-text-search-prices/ · 📅 Sat, 26 Dec 2026 09:30:56 +0000

DeepSeek added image search to its Search API on 25 December. Developers can search with words or reference pictures at the text-search price of 5 yuan ($0.75) per 1,000 successful requests. Pandaily reported the update from DeepSeek’s API changelog. 
Key points 
Searches can start with text, an image or a selected region within an image. 
Image search costs the same as text search: 5 yuan ($0.75) per 1,000 successful requests. 
A request can return up to 50 results with images, text and source-page links. 

DeepSeek adds image search to October APIs 
DeepSeek launched its Search and Fetch APIs in October, giving agents access to live web search results and webpage content, TechNode reported. AI Affairs previously covered DeepSeek’s API access to search, file and voice tools . 
The new search modes take a text description or a supplied image. An image request can also include words to guide the search and a region object, coordinates that select part of the picture so the search uses only that area. DeepSeek runs the service on its own search engine. 
Developers can use image search to identify products or find visually similar objects, TechNode reported. 
Image search price and result limits 
Both image modes return 10 results by default; requests can specify one to 50. Each result includes an image address, source-page link, title, snippet and summary. Query images can be supplied by URL or as Base64 data. They can be JPEG, PNG, WebP or the first frame of a GIF. 
DeepSeek bills a request only if it returns a non-empty result list with an HTTP 200 response. Failed requests, empty results and timeouts are not billed, Pandaily reported. AI Affairs previously reported that DeepSeek removed separate fees for model-triggered web tools while retaining direct API charges . 
Text and image searches share an account-level limit of 100 queries per second. Temporary links to result images and thumbnails expire after seven days. They then return HTTP 410, which means the link is gone.
