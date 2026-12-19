---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/anthropic-releases-rattle-a-rust-like-language-for-verified-code?utm_source=rss
published: "Fri, 18 Dec 2026 16:15:01 GMT"
---

# Anthropic releases Rattle, a verified Rust-like language for AI-era code

> Nguồn: https://digestai.news/story/anthropic-releases-rattle-a-rust-like-language-for-verified-code?utm_source=rss · 📅 Fri, 18 Dec 2026 16:15:01 GMT

Rattle is a Rust-like language with verified compilation to x86-64 Linux executables 
Includes verified zlib 1.5x faster than libdeflate and a verified ray tracer 
Processor model boots Linux and runs GCC, Python, Java, nginx, Doom 
Anthropic published a research preview of Rattle, a Rust-like dependently typed language with a verified compiler that targets x86-64 Linux. The project aims to enable end-to-end verification of programs down to executable bytes, with goals of 10x faster debug builds than Rust and competitive O3 performance. Rattle uses AnTT for contracts and proofs, and the repository includes a verified zlib decompressor running 1.5x faster than libdeflate, a verified ray tracer, and a bootable x86 processor model that runs Linux, GCC, Python, Java, nginx, and Doom. Nearly all of Lean's Mathlib (over 230,000 theorems) and a 1.4 GB AnTT translation of a Generalized Riemann Hypothesis proof have been checked. The toolchain is bootstrapped from AnTT, which currently relies on the unverified Rust toolchain. Anthropic warns Rattle is not security audited, not maintained, and should not be used for production. The code is under Apache License 2.0. 
Sources: thenewstack.io , The Decoder , modulovalue.com , github.com
