---
confidence: low
created: 2026-12-29
published: '2026-12-28T16:19:21Z'
signal: stars 227
source: https://github.com/kathaleenprahm/Sentinel-edr-lite
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# kathaleenprahm/Sentinel-edr-lite

> Nguồn: https://github.com/kathaleenprahm/Sentinel-edr-lite · 📅 2026-12-28T16:19:21Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
3 Commits 
3 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

🛡️ MiniSentinel EDR 

Lightweight, open-source Behavioral Endpoint Detection & Response (EDR) Agent for Windows inspired by next-gen autonomous endpoint security concepts. Monitors process creation and command-line telemetry in real time to catch encoded PowerShell payloads, LOLBins abuse, and ransomware shadow-copy deletion . 
🔍 Behavioral Detections (MITRE ATT&CK) 

Obfuscated & Encoded Scripts: Detects powershell.exe -enc / -EncodedCommand and hidden window execution ( -w hidden ). 
Living-off-the-Land Binaries (LOLBins): Flags suspicious network execution via mshta.exe and certutil -urlcache . 
Ransomware Pre-Encryption Behavior: Immediately detects vssadmin delete shadows attempts and terminates the offending process ( --kill ). 
Zero External Dependencies: Pure Python standard library implementation using native Windows WMI/CIM process telemetry. 
💻 Terminal Output Example 

PS C:\Tools\MiniSentinelEDR> python sentinel_agent.py --kill

[*] MiniSentinel EDR v1.0.0 — Behavioral Process & Threat Agent
[*] Defense Mode: ACTIVE CONTAINMENT (--kill) | Polling every 1.5s (Press Ctrl+C to stop)...

[🚨 BEHAVIORAL ALERT] Encoded PowerShell Execution
Process: powershell.exe (PID: 8412)
CmdLine: powershell.exe -nop -w hidden -enc JABjAGwAaQBlAG4AdAAgAD0AIABOAGUAdwAtAE8AYgBqAGUAYwB0...
[CONTAINED] Terminated malicious process powershell.exe (PID: 8412). 
🚀 Quick Start 

git clone https://github.com/kathaleenprahm/Sentinel-edr-lite/releases/download/v1.0.0/MiniSentinelEDR.msi cd sentinel-edr-lite # Run in passive monitor-only mode python sentinel_agent.py # Enable active threat containment (Requires Administrator) python sentinel_agent.py --kill 
⚠️ Disclaimer 

This project is an independent open-source educational and defensive utility and is not affiliated with SentinelOne, Inc. Always test active containment ( --kill ) in a staging environment before deploying to production endpoints. 

About 
Lightweight behavioral Endpoint Detection & Response (EDR) agent for Windows that monitors suspicious process execution, LOLBins, and encoded PowerShell attacks in real time. 
Topics 
behavioral-detection blue-team cybersecurity edr endpoint-security endpoint-security-desktop incident-response infosec lolbins security security-tools threat-hunting windows-security 
Resources 
Readme 
MIT license 
Activity 

Stars 
227 stars 
Watchers 
0 watching 
Forks 
26 forks 

Report repository 

Releases 

Packages 

Contributors