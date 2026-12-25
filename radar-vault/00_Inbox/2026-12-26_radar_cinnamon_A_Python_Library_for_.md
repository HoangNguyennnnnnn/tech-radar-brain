---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41309
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# cinnamon: A Python Library for Declaring, Checking, and Reusing Configuration Spaces in Machine Learning

> Nguồn: https://arxiv.org/abs/2612.41309 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.41309v1 Announce Type: new 
Abstract: A machine learning study compares many configurations of an experiment, and may build on the models and data loaders of other projects. In Python configuration libraries, however, a configuration typically describes a single run. An invalid combination of parameter values may thus be detected only after other runs have completed, and a study that reuses the configuration of another project has to select or declare its alternative values again. We present cinnamon, an open-source Python library that declares the configuration space of a study, namely the set of configurations it compares, independently of the Python classes implementing its experiments, which we call components. A typed configuration declares each parameter with its default value, range, description, and alternative values, as well as the conditions between parameters. A registration binds each configuration to its component through a key, and other configurations, including those of other projects, depend on it by naming this key. Before constructing any component, cinnamon follows these dependencies, derives every combination of alternative values, and rejects each combination that violates a range or a condition, reporting the reason. cinnamon is available under the MIT license at https://github.com/nlp-unibo/cinnamon.
