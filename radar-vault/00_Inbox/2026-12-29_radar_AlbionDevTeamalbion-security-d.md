---
confidence: low
created: 2026-12-29
published: '2026-12-28T00:05:46Z'
signal: stars 338
source: https://github.com/AlbionDevTeam/albion-security-disclosure
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# AlbionDevTeam/albion-security-disclosure

> Nguồn: https://github.com/AlbionDevTeam/albion-security-disclosure · 📅 2026-12-28T00:05:46Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
2 Commits 
2 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Albion Online — Authorized Memory Research via BYOVD (Bug Bounty) 

This repository outlines the rules for security researchers reporting vulnerabilities that involve reading the memory of the Albion Online client using the BYOVD (Bring Your Own Vulnerable Driver) technique. 
Authorization and Scope 

The following is permitted: 
Using BYOVD to read the memory of the Albion Online client process, provided it is done using your own account and within a controlled environment. 
Testing and documenting any discovered vulnerabilities. 
Using AI as an aid for analysis, hypothesis generation, creating test scripts, and validating vulnerabilities—including bypassing the anti-cheat system. 
Producing evidence for your report. 
The following is prohibited: 
Causing a Denial of Service (DoS) or system instability. 
Exfiltrating data belonging to other players. 
Rules Regarding BYOVD 

The use of BYOVD is permitted and encouraged by the development team, provided that: 
The driver used is identified in the report. 
The SHA-256 hash and the version of the driver are provided. 
Any write operations are documented. 
This repository does not distribute drivers. Please provide only the name, version, hash, and the context in which the driver was used. 
Use of AI 

The use of AI for testing and exploring vulnerabilities is permitted. Every report must state: 
Whether AI was used (yes/no). 
The tool or model employed. 
The purpose of its use. 
Relevant prompts, scripts, or outputs (where applicable). 
Whether the results were reviewed by a human. 
How to Submit a Report 

Please send your report to: 
support@albiononline.com 
Suggested subject line: 
[BYOVD Bug Bounty] <brief summary of the vulnerability> 
Please include the following in your email: 
Researcher's name/handle. 
Date of the test. 
Albion Online client version/build. 
Operating system and version. - Driver used: name, version, signer, and SHA-256; 
Description of the vulnerability; 
Observed impact; 
Reproduction steps; 
Evidence (logs, screenshots, minimal PoC); 
AI usage: yes/no + details; 
Whether memory read or write occurred; 
Any observed limitations or risks. 
Reporting Template 

Title:
Researcher:
Date:
Game build:
OS:
Driver used:
Driver version:
Signer:
SHA-256:
Type of primitive: read / write / other
Vulnerability found:
Impact:
Reproduction steps:
Evidence:
Successfully exploited? yes/no
Used AI? yes/no
Details on AI usage:
Contact: 

About 
Security vulnerability reporting guidelines for Albion Online, including responsible disclosure, technical documentation, AI-assisted research transparency and submission requirements. 
Resources 
Readme 
Activity 

Stars 
338 stars 
Watchers 
0 watching 
Forks 
239 forks 

Report repository 

Releases 

Packages 

Contributors