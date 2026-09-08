---
type: rss-capture
created: 2026-09-08
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.04221
published: "Mon, 07 Sep 2026 00:00:00 -0400"
---

# Automated Deployment of Real-Time Tasks for Phased Execution on Scratchpad-Based Multicore Platforms

> Nguồn: https://arxiv.org/abs/2609.04221 · 📅 Mon, 07 Sep 2026 00:00:00 -0400

arXiv:2609.04221v1 Announce Type: new 
Abstract: The increasing throughput demands in real-time systems and the consolidation of functionality on few, high-performance platforms are driving a shift towards parallel architectures. A key challenge for multicore real-time systems is the interference from contention for access to shared memory. Phased execution approaches address this challenge by restricting shared memory access to mutually exclusive memory phases, while computation is limited to memories local to each core. However, the complexity of managing and scheduling said memory phases hinders the adoption of phased execution in real-time applications. To address this challenge, we propose a model-based deployment methodology that automates the process of adapting applications to phased execution. We present an integrated tool-based deployment process that extends the application through the necessary memory phases and provides a runtime environment to orchestrate execution on the target hardware platform. Our approach requires minimal changes to the application implementation since the deployment tool directly extracts the required information from the generated application binaries. We validate our methodology using an avionics case study on a RISC-V multicore system, showcasing its key components and principles of operation.
