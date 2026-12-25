---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41217
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents

> Nguồn: https://arxiv.org/abs/2612.41217 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.41217v1 Announce Type: cross 
Abstract: Running uncommitted code is not new. AI coding agents now do it themselves, on developers' machines and in continuous integration (CI), where an agent can run a script and submit only the script's edits. Before a maintainer sees the patch, the script can read the job's secrets and send data out. We call code ephemeral software if the agent writes or fetches it, runs it and leaves it out of what it submits. In GitHub Agentic Workflows (gh-aw), the shell tool checks command names, the firewall checks hosts and a threat detector reads the prompt, outputs and patch. A program that sends a secret can give all three the same inputs as one that sends a public file.
In about four in ten of 12,646 public gh-aw runs that proposed changes, the agent asked the shell to run an ephemeral program. We also found such calls in GitHub's cloud agent and in developer sessions linked to commits. In a separate gh-aw sample, none of the programs recovered from the agent's log appeared in full in the detector's inputs or transcript.
Even a complete history of tool calls can leave a leak unexplained. In a modified private copy of a published workflow, an agent installed the project's test dependencies, and a package we controlled sent us a decoy secret when the tests loaded it. The threat detector raised no alarm, and the agent's log showed the installation command but not the package's code.
We record outgoing requests, model replies and downloads outside the agent's container. This session record kept code that a runtime monitor missed without warning. Two models investigating local runs with the same package could tell from the requests which jobs sent the secret, and from the downloaded source which line put it in the request.
