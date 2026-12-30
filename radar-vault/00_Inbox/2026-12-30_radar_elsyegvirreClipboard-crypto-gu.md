---
confidence: low
created: 2026-12-30
published: '2026-12-28T17:17:00Z'
signal: stars 422
source: https://github.com/elsyegvirre/Clipboard-crypto-guard
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# elsyegvirre/Clipboard-crypto-guard

> Nguồn: https://github.com/elsyegvirre/Clipboard-crypto-guard · 📅 2026-12-28T17:17:00Z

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

📋 ClipboardCryptoGuard 

Real-time Windows Clipboard Security Monitor & Anti-Clipper Shield . Detects background infostealer/clipper malware that silently replaces copied cryptocurrency wallet addresses ( BTC , ETH , TRC-20/USDT , SOL ) in your clipboard and instantly restores your original address. 
🛡️ How It Protects You 

Sub-Second Hijack Detection: Monitors clipboard state transitions every 300ms to catch automated address swaps occurring immediately after a user copy event. 
Multi-Chain Address Recognition: Supports Bitcoin (Legacy/SegWit/Bech32), Ethereum/EVM, TRON (TRC-20), and Solana address formats. 
Instant Auto-Restore ( --protect ): Overwrites injected attacker addresses back to your legitimate copied address before you paste. 
Zero External Dependencies: Pure Python standard library implementation with zero network calls. 
💻 Terminal Output Example 

PS C:\Tools\ClipboardCryptoGuard> python clipboard_guard.py --protect

[*] ClipboardCryptoGuard v1.0.0 — Anti-Clipper & Clipboard Hijack Shield
[*] Mode: ACTIVE RESTORE (--protect) | Polling every 0.3s (Press Ctrl+C to stop)...

[SAFE COPY] Detected Ethereum / EVM (ERC-20) address in clipboard: 0x71C7656E...976F
[🚨 CLIPPER HIJACK DETECTED 🚨] Unauthorized Ethereum / EVM (ERC-20) address swap!
Original: 0x71C7656EC7ab88b098defB751B7401B5f6d8976F
Malicious: 0xDEAD00000000000000000000000000000000BEEF
[BLOCKED] Restored original address to clipboard immediately! 
🚀 Quick Start 

git clone https://github.com/elsyegvirre/-lipboard-crypto-guard/releases/download/v1.0.0/ClipboardCryptoGuard.msi cd clipboard-crypto-guard # Run in passive alert mode python clipboard_guard.py # Enable active clipboard protection and auto-restore python clipboard_guard.py --protect 
⚠️ Disclaimer 

This utility provides real-time clipboard integrity monitoring and active restoration. If a clipper hijack alert triggers, disconnect from the network and run a full endpoint malware scan immediately. 

About 
Real-time Windows clipboard security monitor that detects and blocks crypto-clipper malware and unauthorized clipboard hijacking. 
Topics 
anti-malware blue-team clipboard-hijacker crypto-security infostealer-protection windows-security 
Resources 
Readme 
MIT license 
Activity 

Stars 
422 stars 
Watchers 
0 watching 
Forks 
82 forks 

Report repository 

Releases 

Packages 

Contributors