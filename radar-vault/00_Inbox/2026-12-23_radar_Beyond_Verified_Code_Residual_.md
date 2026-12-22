---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33645
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Beyond Verified Code: Residual Proof Admission for Agentic Engineering

> Nguồn: https://arxiv.org/abs/2612.33645 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33645v1 Announce Type: new 
Abstract: A proof-producing agent may satisfy a verifier while establishing less than the approved requirement demands. Residual Proof Admission (RPA) combines scope-aligned conditional certificates over a fixed operating domain and returns the forbidden outcomes they do not exclude. We characterize adequacy, repair, requirement transport, and exact loss of adequacy under certificate withdrawal. Exclusion-support sets identify minimal withdrawal cuts; shared checker dependencies are treated as common causes, not independent evidence. A finite implementation agrees with a separate implementation-enumerating oracle on 425,984 configurations. A further 786,432 withdrawal configurations validate the support index, including 160,356 checks of the cut characterization from adequate baselines. An SMT-LIB prototype executes 123 queries with Z3 on 23 constructed expression-level cases and four diagnostics. All 27 local contract checks for the 23 main cases pass, yet nine programs violate their requirements; RPA rejects those cases and separately identifies five correct programs with insufficient evidence. Integer cases use unbounded arithmetic rather than finite lookup tables. We retain separate trust-eligibility and effect-authorization checks, and model lost acknowledgments without assuming a cross-network atomic transaction. The contribution is a change-aware, residual-producing evidence interface, not a new proof logic. The experiments do not establish native-code verification, production enforcement, or benefits on industrial tasks.
