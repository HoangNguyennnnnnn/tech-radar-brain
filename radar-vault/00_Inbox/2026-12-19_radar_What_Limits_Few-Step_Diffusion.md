---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27924
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# What Limits Few-Step Diffusion Bridge Sampling?

> Nguồn: https://arxiv.org/abs/2612.27924 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27924v1 Announce Type: new 
Abstract: Training-free samplers for diffusion bridge models differ in the coordinate in which the denoiser is integrated and where along each step it is evaluated. Why one choice succeeds where another fails has not been fully understood. We analyze these samplers as approximations to one weighted integral of the denoiser per step, whose weighted measure is determined by the bridge dynamics and prediction parametrization. The coordinate, the interpolation basis, and the evaluation nodes remain free. This lets us examine each choice separately. In DBMSolver's log-SNR coordinate, the quadratic integration moment has no elementary closed form but can be computed numerically. In DBIM's coordinate $\log u$, every polynomial moment is elementary and follows from a one-step recurrence. For the constant-mixing parametrizations considered, the weight density is monotone in $u$, and $x_0$-prediction places 78% of its mass where the denoiser shows under 9% of its variation. Node placement has a particularly large effect. With the basis and moments held fixed, moving the evaluation nodes increases FID by 40% to 311%. These results give High-Order Bridge Samplers (HOBS), which use a single configuration across benchmarks. At 8 NFE, HOBS-3 reduces FID by 6.7% to 47.4% relative to the stronger of DBIM-3 and DBMSolver on each of four benchmarks. HOBS-3 also achieves lower FID than our extension of DBMSolver with numerically computed moments on all four benchmarks.
