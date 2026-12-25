---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.35695
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents

> Nguồn: https://arxiv.org/abs/2612.35695 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.35695v2 Announce Type: replace-cross 
Abstract: Running dozens or hundreds of stateful AI agents alongside a local open-weights LLM on a single tight-RAM Linux host exposes three concrete bottlenecks in stock Linux and stock vLLM 0.35.0. First, Linux swap keeps idle microVMs alive as host processes; inside a strict 5.0 GiB cgroup v2 cap, even 32 GiB of NVMe swap hits OOM at N=905 calibrated VMs. Second, vLLM's LRU offload policy ignores agent lifecycle state. Third, vLLM's static priority queue never re-ages waiting requests, allowing continuous streams of short turns to starve long-context Turn-0 agents. We present CoPack-Agents (v0.0.1), an open-source Linux prototype that coordinates zero-swap sandbox reclamation, tiered KV eviction, request scheduling, and shared NVMe I/O. Under memory pressure, CoPack-Agents merges only dirty 4 KiB guest pages into a sparse NVMe delta file and exits the idle VM process completely. A quantized ETA eviction policy (auto_belady) uses observed queue-wait and tool-duration EWMAs, while Virtual Finish Time (VFT) deadlines bound arrival cut-in. Because GCP L4 instances lack nested /dev/kvm, we evaluate Firecracker KVM density and live NVIDIA L4 GPU co-location on separate GCP hosts. CoPack-Agents packs 1,024/1,024 calibrated C microVMs and 512/512 Python 3.14 microVMs in 5.0 GiB RAM with zero OOMs and zero swap. On live vLLM 0.35.0, auto_belady+Pri reduces makespan by 5.9% and median TTFT by 17.1% vs. same-priority ARC+Pri. On a randomized mixed coding fleet at N=48, the combined CoPack-Agents scheduler improves makespan by 13.2% and NVMe reads by 28.3% over LRU+FCFS, trading slower cold Complex Turn-0 (67.1 vs. 33.1 s) for faster warm turns (9.19 vs. 11.5 s). At N=96, VFT completes 96/96 agents with zero timeouts while revealing a structural limit: because stock vLLM pins its 3.0 GiB CPU KV buffer statically at startup, KV hits drop to 28.7% once live KV reaches about 15 GiB.
