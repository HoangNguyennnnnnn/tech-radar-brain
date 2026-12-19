---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/deepseek-3fs-vnext-open-source-storage/
published: "Sat, 19 Dec 2026 04:30:57 +0000"
---

# DeepSeek opens 3FS vnext storage code under MIT licence

> Nguồn: https://www.aiaffairs.com/technology/deepseek-3fs-vnext-open-source-storage/ · 📅 Sat, 19 Dec 2026 04:30:57 +0000

DeepSeek has opened its 3FS vnext branch under the MIT licence, giving AI developers access to its training and inference storage code, Pandaily reported on 18 December . The release also includes a 15-page paper on DeepSeek’s production system. 
3FS distributes data across storage servers. The vnext branch adds erasure coding, which uses extra data chunks to recover lost data, and a dedicated KVCache client that accesses chunks directly rather than treating cached entries as files. DeepSeek says its production cache uses a 10+2 erasure coding scheme. 
DeepSeek says its training and inference clusters serve more than 100 trillion tokens a day and store roughly 1 EiB across multiple 3FS deployments. For cache offloading, it uses a dedicated 300-node cluster backed by approximately 100 PiB of solid-state drives. In three days of production measurements, that cluster averaged 6.3 TiB/s of read bandwidth, peaked at 10.8 TiB/s and recorded median read latency of 14.7 milliseconds. DeepSeek reported average cache hit rates of 95% for DeepSeek-V4-Flash and 98% for DeepSeek-V4-Pro.
