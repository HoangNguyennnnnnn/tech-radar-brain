---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28474
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Exact Input Coupling with Bounded Drift Residuals: Koopman Modeling and Control of Quadrotors

> Nguồn: https://arxiv.org/abs/2612.28474 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28474v1 Announce Type: new 
Abstract: Koopman methods enable linear control of nonlinear robotic systems. However, exact finite-dimensional models remain rare, and the existing analytical quadrotor lift (KQ-LMPC~\cite{rajkumar2025real}) relies on a truncated expansion valid only at small body rates. We prove that no finite-dimensional observable space containing an attitude entry is invariant under the rigid-body drift. In contrast, the thrust and torque input generators admit exact finite-dimensional bilinear representations with constant input matrices that are valid at arbitrary attitudes. This distinction motivates a construction that captures the input coupling exactly while confining approximation to the drift. We construct a $109$-dimensional bilinear Koopman model that closes the complete quadratic dictionary on SE(3), and prove that exactly $15$ additional spin-two observables are necessary and sufficient for thrust closure. The resulting drift residual is input-independent, vanishes on the physical coordinates, and admits an explicit bound in terms of body rate and translational speed. This bound yields a tracking guarantee for any controller that is input-to-state stable with respect to the lifted model. When expressed relative to a planned maneuver, the same model has a residual that depends only on deviations from the plan. In simulation, bilinear MPC tracks six aggressive trajectories (up to $4.5\,\mathrm{m/s}$, $59^\circ$ tilt, and $5\,\mathrm{rad/s}$) with errors within $0.61\,\mathrm{cm}$ of those obtained using nonlinear MPC with the exact plant, whereas an existing analytical Koopman MPC degrades or diverges. Hardware experiments demonstrate onboard operation at $100\,\mathrm{Hz}$ with tracking performance comparable to nonlinear MPC, while the maneuver-relative model enables a $360^\circ$ flip at $18\,\mathrm{rad/s}$.
