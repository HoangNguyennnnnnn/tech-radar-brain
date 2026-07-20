---
type: rss-capture
created: 2026-07-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/welcome-to-the-sunny-side/misa77
published: "Wed, 15 Jul 2026 15:58:59 +0000"
---

# Show HN: misa77 - a codec that decodes 2x faster than LZ4 (at better ratios)

> Nguồn: https://github.com/welcome-to-the-sunny-side/misa77 · 📅 Wed, 15 Jul 2026 15:58:59 +0000

I've spent the last few months working on this codec. It has the following characteristics: - SOTA decompression throughput in its ratio class
 - Decent ratios (comparable to LZ4 at high effort levels)
 - Slow compression Most of the gains can be attributed to reducing branches and making decompression very friendly to out-of-order cores, by using a smart format. Results on the tarred Silesia corpus on Intel x86-64 follow: codec decode ratio encode
 misa77 -0 5219 MB/s 42.64% 54.5 MB/s
 misa77 -1 4274 MB/s 39.65% 51.2 MB/s
 lz4 2505 MB/s 47.59% 371 MB/s
 lz4hc -12 2531 MB/s 36.45% 7.31 MB/s 
 Comments URL: https://news.ycombinator.com/item?id=48922838 
 Points: 124 
 # Comments: 39
