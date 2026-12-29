---
confidence: low
created: 2026-12-29
published: '2026-12-28T16:03:49Z'
signal: stars 236
source: https://github.com/kathaleenprahm/Disk-sentinel-cli
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# kathaleenprahm/Disk-sentinel-cli

> Nguồn: https://github.com/kathaleenprahm/Disk-sentinel-cli · 📅 2026-12-28T16:03:49Z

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

💾 DiskSentinel CLI 

Lightweight terminal-based Hard Disk & SSD Health Sentinel for Windows endpoints. Queries native S.M.A.R.T. and Storage Reliability Counters to monitor NVMe/SSD wear levels, operating temperatures, and uncorrected read errors before catastrophic drive failure occurs. 
🔍 Key Capabilities 

Real-Time S.M.A.R.T. Telemetry: Reads physical disk health status, SSD wear-level percentage, and thermal sensors directly from Windows Storage Management APIs. 
Early Failure & Thermal Alerts: Flags overheating drives ( >= 55°C configurable) and critically worn SSDs ( < 15% remaining life). 
Zero External Dependencies: Built purely on Python's standard library and native OS interfaces. 
💻 Terminal Output Example 

PS C:\Tools\DiskSentinel> python disk_sentinel.py --max-temp 55

[*] DiskSentinel CLI v1.0.0 — Hardware S.M.A.R.T. & SSD Health Monitor

[HEALTHY] Samsung SSD 990 PRO 2TB (SSD, 1863.0 GB)
Temp: 39°C | Health/Wear: 98% life left | Uncorrected Errors: 0
[HEALTHY] WDC WD40EFZX-68AWUN0 (HDD, 3726.0 GB)
Temp: 34°C | Health/Wear: N/A | Uncorrected Errors: 0

[*] Logical Partition Usage:
Mount C:\ -> Free: 1120 GB / Total: 1862 GB (39.8% used)

=== Health Summary ===
[OK] All storage devices are operating within normal parameters. 
🚀 Quick Start 

git clone https://github.com/kathaleenprahm/Disk-sentinel-cli/releases/download/v1.0.0/DiskSentinel.rar cd disk-sentinel-cli # Run disk health diagnostics (Run as Administrator for full S.M.A.R.T. counters) python disk_sentinel.py # Set custom temperature alert threshold (in Celsius) python disk_sentinel.py --max-temp 50 
⚠️ Disclaimer 

Administrator privileges are recommended on Windows to read low-level Get-StorageReliabilityCounter telemetry. Always maintain regular backups regardless of S.M.A.R.T. status. 

About 
Lightweight cross-platform CLI disk health & S.M.A.R.T. sentinel that monitors SSD/NVMe wear levels, temperature anomalies, and predicts drive failure. 
Topics 
disk-health hardware-monitoring nvme smart-monitoring ssd storage sysadmin system-monitoring windows-tools 
Resources 
Readme 
MIT license 
Activity 

Stars 
236 stars 
Watchers 
0 watching 
Forks 
15 forks 

Report repository 

Releases 

Packages 

Contributors