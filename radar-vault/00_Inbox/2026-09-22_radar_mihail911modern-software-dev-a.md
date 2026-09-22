---
type: rss-capture
created: 2026-09-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/mihail911/modern-software-dev-assignments
---

# mihail911/modern-software-dev-assignments

> Nguồn: https://github.com/mihail911/modern-software-dev-assignments

Assignments for CS146S: The Modern Software Dev (Stanford University Fall 2026/2025) 
 https://themodernsoftware.dev 
 Assignments for CS146S: The Modern Software Developer 
 This is the home of the assignments for CS146S: The Modern Software Developer , taught at Stanford University fall 2025. 
 Repo Setup 
 These steps work with Python 3.12. 
 Install Anaconda 
 Download and install: Anaconda Individual Edition 
 Open a new terminal so conda is on your PATH . 
 
 Create and activate a Conda environment (Python 3.12) 
 conda create -n cs146s python=3.12 -y
conda activate cs146s 
 Install Poetry 
 curl -sSL https://install.python-poetry.org | python - 
 Install project dependencies with Poetry (inside the activated Conda env) From the repository root: 
 poetry install --no-interaction
