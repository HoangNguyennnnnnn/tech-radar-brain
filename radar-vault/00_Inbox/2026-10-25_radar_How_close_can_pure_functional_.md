---
type: rss-capture
created: 2026-10-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://rtfeldman.com/fp-vs-c
published: "Sat, 24 Oct 2026 03:43:54 +0000"
---

# How close can pure functional programming get to C?

> Nguồn: https://rtfeldman.com/fp-vs-c · 📅 Sat, 24 Oct 2026 03:43:54 +0000

How close can pure FP get to C? 
 October 22, 2026 
 In Why Lean is Faster Than Rust , the author shares an impressive result: a DEFLATE compression library written in Lean 4 , a functional programming language and proof assistant, outperforming an equivalent Rust package that crates.io says has been downloaded over a billion times. From the article: 
 lean-zip beats every single compression level miniz_oxide provides, i.e. we're capable of providing the same compression at higher throughput. At its fastest setting we're 15% quicker and the output is 8.8% smaller. 
 However, the article also notes that while they managed to surpass Rust's miniz_oxide , they were no match for the end boss of DEFLATE performance: libdeflate , written in C. 
 lean-zip is certainly not the best here: libdeflate unsurprisingly blows it out of the water (unsurprisingly because this is a very carefully tuned implementation using architecture-specific SIMD, that we can't touch in Lean). 
 Enter Roc , a functional programming language (but not a theorem prover) with an explicit focus on runtime performance. 
 Roc's tagline is "Fast, Friendly, Functional," and Fast comes first because both running fast and compiling fast have always been central goals. Roc is not a mature language (it's still weeks away from its first numbered release, 0.1.0), and its nascent package ecosystem has had almost no optimization work done on it. Still, between its language design, longstanding optimizations , and brand-new compiler implementation , I figured Roc already had enough of a foundation in place to take on the champ: libdeflate. 
 So I spent a bunch of time grinding through performance optimizations on roc-deflate , a package Niclas Ahden wrote (and uses in paid production work ) for DEFLATE compression. I didn't expect to beat libdeflate's performance across the board, but I wanted to see how close it could get on the non-streaming APIs (as roc-deflate hasn't implemented streaming yet), using the classic Silesia corpus for benchmarking and verifying that it produced identical outputs. 
 Under 10% Slower 
 Here's where the benchmarks stand today, running on the 2021 M1 MacBook Pro where I did all the optimization work, as well as on an AMD Ryzen 9 3900X Ubuntu machine for an x64 comparison. 
 roc-deflate ran these 144 benchmarks slower on average than libdeflate, in the median case 8.9% slower on the Ryzen 3900X, and 2.6% on the M1 MacBook Pro. 
 Compression on Silesia corpus 
 M1 MacBook Pro Ryzen 3900X Ubuntu 
 MB/s 
 700 600 500 400 300 200 100 0 
 
 
 
 
 
 
 
 
 
 
 
 
 
 file that ran fastest 
 
 
 
 
 
 
 
 
 
 
 
 
 file that ran slowest 
 
 L1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L2 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L3 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L4 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L5 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L6 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L7 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L8 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L9 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L10 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L11 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 L12 
 
 libdeflate roc-deflate 
 libdeflate at L1 compression 230.57 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L1 compression 248.31 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L1 compression 312.26 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L1 compression 601.03 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L1 compression 169.98 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L1 compression 284.01 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L1 compression 281.14 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L1 compression 344.00 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L1 compression 160.21 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L1 compression 268.58 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L1 compression 145.93 MB/s compressing x-ray 
 (median across 15 runs) 
 
 libdeflate at L1 compression 476.83 MB/s compressing xml 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 202.92 MB/s compressing dickens 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 225.79 MB/s compressing mozilla 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 277.57 MB/s compressing mr 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 529.49 MB/s compressing nci 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 153.99 MB/s compressing ooffice 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 257.14 MB/s compressing osdb 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 245.80 MB/s compressing reymont 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 309.79 MB/s compressing samba 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 145.28 MB/s compressing sao 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 239.18 MB/s compressing webster 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 134.66 MB/s compressing x-ray 
 (median across 15 runs) 
 
 roc-deflate at L1 compression 419.07 MB/s compressing xml 
 (median across 15 runs) 
 
 libdeflate at L2 compression 161.68 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L2 compression 184.55 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L2 compression 204.86 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L2 compression 453.14 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L2 compression 128.05 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L2 compression 203.10 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L2 compression 207.66 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L2 compression 249.57 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L2 compression 112.78 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L2 compression 198.86 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L2 compression 117.18 MB/s compressing x-ray 
 (median across 15 runs) 
 
 libdeflate at L2 compression 352.59 MB/s compressing xml 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 143.60 MB/s compressing dickens 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 168.37 MB/s compressing mozilla 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 182.07 MB/s compressing mr 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 409.82 MB/s compressing nci 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 118.08 MB/s compressing ooffice 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 185.41 MB/s compressing osdb 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 183.69 MB/s compressing reymont 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 228.02 MB/s compressing samba 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 105.68 MB/s compressing sao 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 181.07 MB/s compressing webster 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 107.00 MB/s compressing x-ray 
 (median across 15 runs) 
 
 roc-deflate at L2 compression 323.17 MB/s compressing xml 
 (median across 15 runs) 
 
 libdeflate at L3 compression 130.85 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L3 compression 169.26 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L3 compression 171.11 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L3 compression 415.29 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L3 compression 118.92 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L3 compression 183.10 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L3 compression 169.42 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L3 compression 223.27 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L3 compression 100.60 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L3 compression 173.36 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L3 compression 116.62 MB/s compressing x-ray 
 (median across 15 runs) 
 
 libdeflate at L3 compression 324.65 MB/s compressing xml 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 122.04 MB/s compressing dickens 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 158.29 MB/s compressing mozilla 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 159.07 MB/s compressing mr 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 382.21 MB/s compressing nci 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 111.14 MB/s compressing ooffice 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 171.27 MB/s compressing osdb 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 157.19 MB/s compressing reymont 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 209.86 MB/s compressing samba 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 95.51 MB/s compressing sao 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 162.75 MB/s compressing webster 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 105.93 MB/s compressing x-ray 
 (median across 15 runs) 
 
 roc-deflate at L3 compression 300.31 MB/s compressing xml 
 (median across 15 runs) 
 
 libdeflate at L4 compression 119.94 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L4 compression 158.07 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L4 compression 156.88 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L4 compression 376.70 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L4 compression 113.68 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L4 compression 164.59 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L4 compression 152.16 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L4 compression 207.97 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L4 compression 94.48 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L4 compression 158.64 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L4 compression 116.63 MB/s compressing x-ray 
 (median across 15 runs) 
 
 libdeflate at L4 compression 294.31 MB/s compressing xml 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 113.71 MB/s compressing dickens 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 148.77 MB/s compressing mozilla 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 149.00 MB/s compressing mr 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 356.47 MB/s compressing nci 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 107.59 MB/s compressing ooffice 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 156.41 MB/s compressing osdb 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 142.45 MB/s compressing reymont 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 197.17 MB/s compressing samba 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 89.37 MB/s compressing sao 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 151.15 MB/s compressing webster 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 106.32 MB/s compressing x-ray 
 (median across 15 runs) 
 
 roc-deflate at L4 compression 278.53 MB/s compressing xml 
 (median across 15 runs) 
 
 libdeflate at L5 compression 95.14 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L5 compression 133.06 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L5 compression 129.45 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L5 compression 287.09 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L5 compression 95.87 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L5 compression 140.08 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L5 compression 120.63 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L5 compression 170.75 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L5 compression 83.22 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L5 compression 125.60 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L5 compression 102.48 MB/s compressing x-ray 
 (median across 15 runs) 
 
 libdeflate at L5 compression 229.70 MB/s compressing xml 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 90.27 MB/s compressing dickens 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 125.87 MB/s compressing mozilla 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 122.34 MB/s compressing mr 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 311.35 MB/s compressing nci 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 89.73 MB/s compressing ooffice 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 133.37 MB/s compressing osdb 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 115.52 MB/s compressing reymont 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 167.01 MB/s compressing samba 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 76.99 MB/s compressing sao 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 123.12 MB/s compressing webster 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 90.40 MB/s compressing x-ray 
 (median across 15 runs) 
 
 roc-deflate at L5 compression 237.29 MB/s compressing xml 
 (median across 15 runs) 
 
 libdeflate at L6 compression 70.60 MB/s compressing dickens 
 (median across 15 runs) 
 
 libdeflate at L6 compression 107.04 MB/s compressing mozilla 
 (median across 15 runs) 
 
 libdeflate at L6 compression 96.85 MB/s compressing mr 
 (median across 15 runs) 
 
 libdeflate at L6 compression 221.32 MB/s compressing nci 
 (median across 15 runs) 
 
 libdeflate at L6 compression 82.91 MB/s compressing ooffice 
 (median across 15 runs) 
 
 libdeflate at L6 compression 122.89 MB/s compressing osdb 
 (median across 15 runs) 
 
 libdeflate at L6 compression 79.91 MB/s compressing reymont 
 (median across 15 runs) 
 
 libdeflate at L6 compression 129.19 MB/s compressing samba 
 (median across 15 runs) 
 
 libdeflate at L6 compression 67.48 MB/s compressing sao 
 (median across 15 runs) 
 
 libdeflate at L6 compression 96.76 MB/s compressing webster 
 (median across 15 runs) 
 
 libdeflate at L6 compression 102.50 MB/s 
