---
type: rss-capture
created: 2026-12-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/zidhuship/silvex
published: "2026-12-23T07:20:41Z"
signal: stars 699
---

# zidhuship/silvex

> Nguồn: https://github.com/zidhuship/silvex · 📅 2026-12-23T07:20:41Z

⭐ 699 (repo tạo 2026-12-23) · Swift · chủ đề: gaming, launcher, macbook, porting — A game launcher for Apple Silicon.

Branches Tags 

Open more actions menu 

Latest commit 

History 
54 Commits 
54 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| Silvex | Silvex | Silvex | | |
| docs | docs | docs | | |
| public | public | public | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE | NOTICE | NOTICE | | |
| Play Silvex.command | Play Silvex.command | Play Silvex.command | | |
| README.md | README.md | README.md | | |
| SAFETY.md | SAFETY.md | SAFETY.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| VISION.md | VISION.md | VISION.md | | |
| audio.patch | audio.patch | audio.patch | | |
| check.sh | check.sh | check.sh | | |
| engine.zsh | engine.zsh | engine.zsh | | |
| install.zsh | install.zsh | install.zsh | | |
| managed.patch | managed.patch | managed.patch | | |
| menu.py | menu.py | menu.py | | |
| metal-cache.patch | metal-cache.patch | metal-cache.patch | | |
| performance.patch | performance.patch | performance.patch | | |
| shader-progress.patch | shader-progress.patch | shader-progress.patch | | |
| smooth.patch | smooth.patch | smooth.patch | | |
| stack.zsh | stack.zsh | stack.zsh | | |
| studio.patch | studio.patch | studio.patch | | |
| wasd-v1.1.patch | wasd-v1.1.patch | wasd-v1.1.patch | | |
| wasd.patch | wasd.patch | wasd.patch | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Silvex 

A native game launcher for Apple Silicon Macs, by @zidhuxdev 

Silvex sets up the engine, tunes the picture for your Mac and starts the game you own. It runs on the Silvex Engine , which we develop and build ourselves. The launcher and the engine are both open source. 
Smoother motion with 2x, 3x and 4x frame generation 
Sharp picture with MetalFX or FSR, and finer detail on top 
Steady play that eases the load before a warm Mac slows down 
Controller, keyboard and mouse , mods, and saves you can share 
Nine languages , no account and no analytics 
Silvex contains no game files or download links. Bring your own copy. 

Quick start 

Install. Download Silvex.dmg and drag Silvex onto Applications . 
Allow it once. Apple has not checked the app, so macOS blocks it. If you want to go on, choose System Settings → Privacy & Security → Open Anyway . Why it is not signed 
Install the engine. Open Setup and follow the steps. You need Rosetta and Apple's free Game Porting Toolkit . 
Add your game and click Play . The first minutes are slow while shaders compile. 
What you need 

An Apple Silicon Mac with 16 GB of memory. M3 or newer is better 
macOS 26.4 or newer. On macOS 15 to 26.3, Silvex builds an older engine on your Mac, which takes about an hour 
2 GB for the engine and 4 GB for shaders, plus your game 
A compatible console build of the game that you are entitled to use 
Tested on one Mac only, a MacBook Air M5 with 16 GB. The game itself draws far fewer than 60 frames a second there. The rest are made frames: they look smoother, but do not make the game faster. 
More 

Guide : picture settings, controls, Steam Link, mods, saves, troubleshooting 
Is it safe? and what is inside 
Vision · Measurements · Get help 

Build it yourself 

You need Apple's Command Line Tools ( xcode-select --install ). 
git clone https://github.com/zidhuship/silvex.git 
./silvex/Silvex/build.sh --dmg 
This builds the app without the ready-made engine. The DMG on the release page is built by GitHub Actions , with an engine that was built beforehand. 
License 

Made by @zidhuxdev . GPL-3.0-or-later , without warranty. The source of the Silvex Engine is in the engine branch , and NOTICE has its history and credits. Not affiliated with any game developer, publisher or platform holder. 

About 
A game launcher for Apple Silicon. 
t.me/+HoHORj9xV2QzY2E9 
Topics 
gaming launcher macbook porting 
Resources 
Readme 
GPL-3.0 license 
Security policy 
Security policy 
Activity 

Stars 
699 stars 
Watchers 
5 watching 
Forks 
54 forks 

Report repository 

Releases 

Sponsor this project 

Contributors 

Languages
