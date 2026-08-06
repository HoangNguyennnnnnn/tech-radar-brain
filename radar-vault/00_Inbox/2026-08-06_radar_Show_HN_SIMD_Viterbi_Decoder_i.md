---
type: rss-capture
created: 2026-08-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/brian-armstrong/fec
published: "Tue, 04 Aug 2026 22:37:05 +0000"
---

# Show HN: SIMD Viterbi Decoder in Rust

> Nguồn: https://github.com/brian-armstrong/fec · 📅 Tue, 04 Aug 2026 22:37:05 +0000

I wrote libcorrect in C in 2016 and wanted to revisit it in Rust. Instead of doing just a direct conversion, I went down the rabbit hole of making Rust's std::simd work for me. I ended up with a templated, generic Viterbi decoder for convolutional codes that dispatches the decode at runtime depending on which instruction sets are available. For small rates and orders, the entire decode lives in registers. Larger codes work through memory but take advantage of some acceleration structures. I also spent some time building a tool to find optimal (max d_free) conv codes for a given rate and order. Of course, there are better mechanisms available today, but I'm happy to talk through anything I learned in the process. 
 Comments URL: https://news.ycombinator.com/item?id=49176212 
 Points: 60 
 # Comments: 11
