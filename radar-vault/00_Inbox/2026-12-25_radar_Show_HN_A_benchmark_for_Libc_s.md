---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/ClickHouse/libcBench
published: "Tue, 22 Dec 2026 14:25:01 +0000"
signal: hn 50
---

# Show HN: A benchmark for Libc string/memory functions

> Nguồn: https://github.com/ClickHouse/libcBench · 📅 Tue, 22 Dec 2026 14:25:01 +0000

When switching between different libc implementations, like glibc, musl, llvm-libc, and cosmopolitan-libc, the main problem is the performance of functions like memcpy, memchr, and similar. It is extremely hard to test these functions because benchmarks often do not represent real applications, where performance depends on - the distribution of sizes of arguments; - their relative locations in space and time; - how the memory is accessed before and after usage; - the multi-threaded usage; - the CPU architecture and the particular instruction set and model; - conformance on corner cases. To my knowledge, this is the first benchmark to accommodate this amount of detail. 
Comments URL: https://news.ycombinator.com/item?id=51007158 
Points: 50 
# Comments: 4
