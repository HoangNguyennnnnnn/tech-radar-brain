---
type: rss-capture
created: 2026-12-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Azzurriii/egron
published: "Sat, 12 Dec 2026 14:06:24 +0000"
---

# Show HN: Egron, an open-source macOS firewall in the spirit of Little Snitch

> Nguồn: https://github.com/Azzurriii/egron · 📅 Sat, 12 Dec 2026 14:06:24 +0000

Branches Tags 

Open more actions menu 

Latest commit 

History 
112 Commits 
112 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| App | App | App | | |
| Extension/ EgronFilter | Extension/ EgronFilter | Extension/ EgronFilter | | |
| Resources | Resources | Resources | | |
| Sources | Sources | Sources | | |
| Tests | Tests | Tests | | |
| docs | docs | docs | | |
| scripts | scripts | scripts | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| Package.swift | Package.swift | Package.swift | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| TRADEMARKS.md | TRADEMARKS.md | TRADEMARKS.md | | |
| UNINSTALL.md | UNINSTALL.md | UNINSTALL.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Egron 

An open source firewall and network monitor for macOS. See every connection your Mac makes, and decide which ones go out. 

Download | Website | Report a bug 

Egron shows you which apps on your Mac talk to which servers, and lets you block the ones you don't want. When something new tries to connect, it can stop and ask you first. 
The firewall is free, with no limits and no trial. Egron Pro is a one-time purchase that pays for the project. The code is open source, so you can also build every feature yourself. 
What it does 

Network Monitor : live connections by app or server, with traffic and the rule that matched. 
Alerts : hold new connections until you allow or deny them, once, for a while, or for good. 
Rules : by app, host, domain, IP range, port, protocol or direction. The most specific rule wins. 
Known Trackers : block analytics and ad servers, and see which apps contact them. 
Encrypted DNS : send lookups to Quad9, Cloudflare, Google, NextDNS or your own server over HTTPS, TLS or QUIC. 
Map and Traffic : where your data goes, by country or city, with 12 months of history per app. 
Menu bar : live traffic, recent blocks, and quick mode and pause controls. 
Install 

You need macOS 15 or later. 
Download the DMG from the latest release . 
Drag Egron into Applications . macOS only runs the filter from there. 
Open Egron and follow the setup assistant. It walks you through allowing the filter. 
Until the filter is allowed, Egron can watch connections but not block them. 
To remove it, choose Egron › Uninstall Egron… . UNINSTALL.md covers removing it by hand. 
Verify your download 

Each release lists the commit it was built from and the SHA-256 of the DMG. Egron is signed with Developer ID team 2X8CQ6FBH2 and notarized by Apple. 
shasum -a 256 Egron- * .dmg
codesign -dv --verbose=2 /Applications/Egron.app 2>&1 | grep TeamIdentifier
spctl --assess -vv /Applications/Egron.app 
Free and Pro 

Everything that protects your Mac is free. Pro adds: 
Blocklists, subscribed by address or imported from files 
Unlimited profiles that switch by Wi-Fi network (free has one) 
Application groups 
Rules on a schedule, for chosen days and hours 
Import and export of rules, and traffic as CSV 
Pro is a one-time purchase for up to 5 Macs, with no subscription and no account. If a license is removed, everything you already set up keeps being enforced. Building from source unlocks everything. 
Privacy 

Your rules, history and settings stay on your Mac. There is no account, no analytics and no Egron server. 
Egron itself only connects to: 
Polar ( api.polar.sh ), to activate and check a Pro license. Without a license, never. 
GitHub ( github.com , release-assets.githubusercontent.com ), to check for and download updates. Egron asks before checking automatically. Builds from source never do this. 
DB-IP ( download.db-ip.com ), only if you download the city database for the Map, and monthly if you turn on its updates. 
Blocklists you subscribe to , once when added and then weekly. 
Your encrypted DNS server , only once you turn it on. It sees the names you look up, the same way your network's DNS would. 
The Map uses Apple Maps by default, which loads map tiles from Apple. Pick the Outlines style to keep it fully offline. "You" on the Map comes from your Language & Region country unless you pin a spot or opt in to Location Services, which Egron rounds to about a kilometer and never stores. 
How it compares 

| | Egron | Little Snitch | LuLu |
|---|---|---|---|
| Open source | Yes (AGPL) | | Yes (GPL) |
| Price | Free, or one-time Pro | Paid | Free |
| Alerts for new connections | Yes | Yes | Yes |
| Blocklists | Yes | Yes | Yes |
| Map of destinations | Yes | Yes | |
| 12 months of traffic history | Yes | Yes | |
| Trackers by app and company | Yes | | |
| Encrypted DNS | Yes | Yes | | 
From each project's own website in December 2026, not from testing. If something is wrong, please open an issue . 
Contributing 

CONTRIBUTING.md explains how to build Egron and send changes. For anything big, open an issue first. Report security problems privately as described in SECURITY.md . 
Egron is made by one developer. Buying Egron Pro or sponsoring on GitHub is the best way to keep it going. 
Credits 

IP geolocation by DB-IP (CC BY 4.0) 
Map outlines from Natural Earth 1:110m and 1:50m (public domain) 
Public Suffix List (MPL 2.0, unmodified) 
Country flags from flag-icons 7.2.3 (MIT), drawn to PNG by scripts/render-flags.swift 
Known trackers derived from the Exodus Privacy tracker database (ODbL 1.0) by scripts/build-trackers.py 
License 

AGPL-3.0-or-later . The Egron name and icon are not covered by it; see TRADEMARKS.md . Everyone taking part follows the Code of Conduct . 

About 
An open source application firewall and network monitor for macOS. 
getegron.com 
Topics 
application-firewall firewall little-snitch-alternative lulu-alternative macos network-extension network-monitor networking open-source privacy security swift swiftui tracker-blocker 
Resources 
Readme 
AGPL-3.0 license 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
218 stars 
Watchers 
2 watching 
Forks 
6 forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Used by 

Contributors 

Languages
