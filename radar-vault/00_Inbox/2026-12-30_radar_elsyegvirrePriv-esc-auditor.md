---
confidence: low
created: 2026-12-30
published: '2026-12-28T17:24:40Z'
signal: stars 413
source: https://github.com/elsyegvirre/Priv-esc-auditor
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# elsyegvirre/Priv-esc-auditor

> Nguồn: https://github.com/elsyegvirre/Priv-esc-auditor · 📅 2026-12-28T17:24:40Z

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

⬆️ PrivEscAuditor 

Windows Local Privilege Escalation (LPE) Auditor & Auto-Remediator . Scans installed system services in the Windows Registry for Unquoted Service Path vulnerabilities (CWE-428) and automatically quotes binary paths to prevent low-privileged malware from escalating to NT AUTHORITY\SYSTEM . 
🛡️ What It Protects Against 

Unquoted Service Path Exploitation (CWE-428): Identifies third-party services containing spaces in ImagePath without enclosing quotation marks. 
One-Click Registry Remediation ( --fix ): Safely wraps vulnerable executable paths in quotes while preserving command-line arguments. 
Zero External Dependencies: Uses Python's native winreg module for instant, transparent registry auditing. 
💻 Terminal Output Example 

PS C:\Tools\PrivEscAuditor> python privesc_auditor.py --fix

[*] PrivEscAuditor v1.0.0 — Windows Local Privilege Escalation Scanner (AUTO-REMEDIATE (--fix))

[LPE VULN] Service 'CustomUpdaterSvc' has an Unquoted Service Path:
Current: C:\Program Files\Custom App\Updater\service.exe --daemon
[FIXED] Patched to: "C:\Program Files\Custom App\Updater\service.exe" --daemon

=== Audit Summary ===
Services Scanned: 284 | LPE Vulnerabilities: 1 | Patched: 1 
🚀 Quick Start 

git clone https://github.com/elsyegvirre/Priv-esc-auditor/releases/download/v1.0.0/PrivEscAuditor.msi cd priv-esc-auditor # Run read-only LPE service audit python privesc_auditor.py # Automatically patch vulnerable service paths (Requires Administrator) python privesc_auditor.py --fix 
⚠️ Disclaimer 

Modifying Windows service registry keys requires Administrator privileges. Always test remediations in a staging environment before deploying to production endpoints. 

About 
Windows local privilege escalation (LPE) auditor and auto-remediator that detects and patches Unquoted Service Paths and insecure service permissions. 
Topics 
blue-team blue-team-tool blue-teams hardening indows-security privilege-escalation privilege-escalation-linux privilege-escalation-tool vulnerability-scanner vulnerability-scanner-tools vulnerability-scanners 
Resources 
Readme 
MIT license 
Activity 

Stars 
413 stars 
Watchers 
0 watching 
Forks 
83 forks 

Report repository 

Releases 

Packages 

Contributors