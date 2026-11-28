---
type: rss-capture
created: 2026-11-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://bouncemarket.minhanhday.com/
published: "Fri, 27 Nov 2026 15:01:50 +0000"
---

# Show HN: bouncemarket – a live prediction market game for a bouncing ball

> Nguồn: https://bouncemarket.minhanhday.com/ · 📅 Fri, 27 Nov 2026 15:01:50 +0000

a ball will fall. trade on where it lands. I made this game! Some technical details: The entire drop of the ball is simulated server-side, then streamed to each client as server-sent events with a small buffer. Every drop is deterministic from its starting position, so rounds can be replayed exactly for later analysis, but tiny variations in starting position can change the ultimate outcome. There's some AI traders to keep the market moving, but they drop out in any round that has more than five people. They operate using a naive set of rules that I wrote for them, so they're not too hard to beat -- it's when the market is full of real people that it gets tricky. Curious to get feedback on anything you would change, and especially whether the mechanics were clear right away or not. 
 Comments URL: https://news.ycombinator.com/item?id=50667726 
 Points: 341 
 # Comments: 115
