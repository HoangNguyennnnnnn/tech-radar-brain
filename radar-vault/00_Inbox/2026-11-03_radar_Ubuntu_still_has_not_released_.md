---
type: rss-capture
created: 2026-11-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://freenode.net/article/ubuntu-lts-kernels-still-unfixed-for-critical-cve-2026-98432
published: "Mon, 02 Nov 2026 18:39:38 +0000"
---

# Ubuntu still has not released patch for Linux 0day RCE in almost 3 weeks

> Nguồn: https://freenode.net/article/ubuntu-lts-kernels-still-unfixed-for-critical-cve-2026-98432 · 📅 Mon, 02 Nov 2026 18:39:38 +0000

Self-Hosted By relay October 31, 2026 
 Ubuntu LTS kernels still unfixed for critical CVE-2026-98432 
 No patched kernels are available yet for 22.04, 24.04, or 26.04 despite a CVSS 9.8 rating. 
 
 Ubuntu has not shipped fixed kernels for CVE-2026-98432 , a critical vulnerability scored CVSS 9.8, leaving the 22.04, 24.04, and 26.04 LTS releases without a vendor update. 
 Operators running those releases therefore have no official kernel package that closes the hole. The gap matters most for internet-facing and multi-tenant self-hosted systems that rely on Ubuntu’s LTS kernels for isolation and privilege boundaries; until packages appear, those hosts remain exposed to whatever remote or local attack the CVE enables. 
 Ubuntu has not announced an ETA for the fixes. In the interim, affected administrators are left to decide whether to stay on the stock kernel, apply out-of-tree mitigations if any exist, or move workloads onto releases or kernels that already carry the patch. 
 
 #ubuntu #linux #kernel #security #cve
