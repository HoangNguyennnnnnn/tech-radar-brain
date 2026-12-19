---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/anthropic-rattle-proof-checks-ai-code/
published: "Sat, 19 Dec 2026 20:10:55 +0000"
---

# Anthropic brings proof checks into AI-code builds

> Nguồn: https://www.aiaffairs.com/technology/anthropic-rattle-proof-checks-ai-code/ · 📅 Sat, 19 Dec 2026 20:10:55 +0000

The New Stack reported Anthropic released Rattle on 19 December. The Rust-like language checks mathematical proofs as AI-written code builds. 
Function contracts state what a function must do. Written in AnTT, Anthropic’s proof assistant, they’re checked against the code’s internal form before an executable is produced. A failed proof stops the build unless verification is disabled through Bazel or the –unproved flag. 
On Anthropic’s preliminary benchmark, its verified zlib decompressed whole files about 1.5 times as fast as libdeflate. The test used 42 held-out files on an AMD EPYC 9R45 Zen 5 processor. Held-out files are reserved for testing. The implementation lacks streaming support and preset dictionaries, so comparisons with full-featured zlib libraries are limited. 
Anthropic says Rattle’s unverified compiler frontend can silently miscompile programs. The frontend processes source code for the rest of the compiler. Verification covers only a single x86-64 Linux userspace process; the proofs cannot rule out resource exhaustion or timing-based side channels. Those side channels can leak information through how long operations take. Anthropic advises against using the unaudited research preview in production. It isn’t maintaining the project or accepting contributions.
