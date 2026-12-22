---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31815
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Near-Optimal Robust Learning of Halfspaces over the Hypercube

> Nguồn: https://arxiv.org/abs/2612.31815 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31815v1 Announce Type: new 
Abstract: We study the problem of learning halfspaces under the uniform distribution on the Boolean hypercube $\{\pm1\}^d$ in the presence of adversarial noise. In the agnostic model, we give a $poly(d,1/\epsilon)$ time algorithm with misclassification error $\widetilde{O}(opt)+\epsilon$, where $opt$ is the minimum error achievable by any halfspace. In the stronger nasty noise model, where an adversary can arbitrarily corrupt an $\eta$-fraction of the examples, including both the points and their labels, we give a $poly(d,1/\eta)$ time algorithm that learns the target halfspace to error $\widetilde{O}(\eta)$. The best previously known error guarantees achievable in fully polynomial time were $O(opt^c)+\epsilon$ and $O(\eta^c)+\epsilon$, respectively, for $c\approx 1/25$(Chandrasekaran et al., STOC 2026). In both models, our algorithms achieve the information-theoretically optimal dependence on the noise rate, up to logarithmic factors.
Our main technical contribution is a new algorithm for learning halfspaces with adversarial label noise that succeeds under a broader family of distributions on the hypercube. This generality allows us to handle nasty noise using standard filtering techniques from robust statistics. Our algorithm proceeds in a sequence of rounds. In each round, we minimize the hinge loss over the unclassified examples and use the resulting halfspace to classify a subset of the remaining domain. The main challenge is to choose this subset so that each round makes sufficient progress and contributes little to the overall error. We show how to do so using the spectrum of the second-moment matrix of the examples misclassified by the current halfspace.
