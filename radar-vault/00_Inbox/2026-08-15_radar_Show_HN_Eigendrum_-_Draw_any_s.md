---
type: rss-capture
created: 2026-08-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://baselashraf81.github.io/eigendrum/
published: "Mon, 10 Aug 2026 16:53:31 +0000"
---

# Show HN: Eigendrum - Draw any shape and hear what it sounds like as a drum

> Nguồn: https://baselashraf81.github.io/eigendrum/ · 📅 Mon, 10 Aug 2026 16:53:31 +0000

Hi HN, I built Eigendrum, a web tool that solves the 2D wave equation for arbitrary shapes so you can hear what they sound like as drums. How it works:
* Solves -∇²u = λu using finite element analysis (Kφ = λMφ) on a triangle mesh.
* Validated to < 0.1% error against closed-form solutions for circles (Bessel zeros) and rectangles.
* Sound model factors in strike location, Rayleigh damping, and mallet width.
* Includes Kac drums I & II to demonstrate identical sound spectra from different geometries.
* No frameworks, build steps, or dependencies. Repo and tests: https://github.com/BaselAshraf81/eigendrum Happy to answer any questions about the FEM solver or Web Audio setup! https://eigendrum.com/#p=circle 
 Comments URL: https://news.ycombinator.com/item?id=49246366 
 Points: 191 
 # Comments: 91
