---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/anomalyco/switchblade
published: "2026-12-28T21:47:40Z"
signal: stars 541
---

# anomalyco/switchblade

> Nguồn: https://github.com/anomalyco/switchblade · 📅 2026-12-28T21:47:40Z

⭐ 541 (repo tạo 2026-12-28) · C · chủ đề: clipboard-manager, desktop-search, launcher, linux, macos, webassembly — A native keyboard launcher for macOS, Windows, and Linux, written in Blood.

Branches Tags 

Open more actions menu 

Latest commit 

History 
244 Commits 
244 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| assets | assets | assets | | |
| bench | bench | bench | | |
| changelog | changelog | changelog | | |
| dev | dev | dev | | |
| docs | docs | docs | | |
| libs | libs | libs | | |
| packaging | packaging | packaging | | |
| plugins | plugins | plugins | | |
| scripts | scripts | scripts | | |
| site-deploy | site-deploy | site-deploy | | |
| site | site | site | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| VERSION | VERSION | VERSION | | |
| blood-lint.json | blood-lint.json | blood-lint.json | | |
| package.blood | package.blood | package.blood | | |
| workspace.blood | workspace.blood | workspace.blood | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Switchblade 

A small, sharp launcher for macOS, Windows and Linux, written in Blood . Press a key to open apps, find files, search your clipboard and get quick answers. 
Try it in your browser , no install needed. 
Download 

| Platform | |
|---|---|
| macOS 15+ , Apple Silicon | Disk image · Zip |
| Windows 11 x64 | Installer · Zip |
| Linux x64 , Wayland or X11 | AppImage · DEB · RPM · AUR · Executable | 
Or install with a package manager: 
brew install --cask anomalyco/tap/switchblade # macOS yay -S switchblade-bin # Arch Linux (AUR) 
The Mac app is signed and notarized, the Windows builds are Authenticode-signed, and both update themselves. 
Linux needs glibc 2.38 or newer ( getconf GNU_LIBC_VERSION ). Make the AppImage or executable runnable with chmod +x and start switchblade --background . The built-in Summon Hotkey defaults to Alt+Space on X11 and on Wayland compositors with the GlobalShortcuts portal (configurable in onboarding and Settings › Hotkeys); when the portal isn’t available, bind a shortcut to switchblade --toggle in your compositor. 
What’s inside 

Search: apps, files, settings and commands, ranked by what you use most. 
Answers: type 20% off 150 , 72 F to C or 3pm pst in est and press Return to copy the result. 
Clipboard history: find a clip by app or by day, or queue several and paste them together. It stays in files only your account can read, and skips password managers. 
Windows: snap windows into place and switch between them. 
Storage and Uninstall (macOS): see what fills your disk, and remove apps with the files they leave behind. 
Everyday tools: emoji, snippets, Quicklinks, translation, weather and timers. 
Extensions: add commands with a text file, or write sandboxed WebAssembly plugins in Blood. 
Command line: script the launcher with switchblade ctl , or connect an agent with switchblade mcp . 
Warning 
Uninstall normally moves apps to the Trash, but Homebrew removals are permanent. The optional Deep Clean runs Homebrew’s --zap , which can also delete data that isn’t on the list you reviewed. 

Build 

git clone https://github.com/anomalyco/switchblade cd switchblade 
macOS on Apple Silicon, with the Xcode Command Line Tools: 
./scripts/bootstrap.sh # installs the pinned Blood compiler and a local signing certificate ./scripts/build.sh
./scripts/run.sh 
Linux x64 , with Clang, wgpu-native and the packages listed in the release workflow : 
./scripts/install-toolchain.sh linux-x86_64
./scripts/build-linux.sh # builds .build/switchblade 
Windows 11 x64 , from Git Bash with LLVM, the MSVC Build Tools and the Windows SDK: 
./scripts/install-toolchain.sh windows-x86_64
./scripts/build-windows.sh # builds .build/win/switchblade.exe 
To report a bug or suggest a feature, open an issue . Pull requests are currently limited to collaborators. 
Docs 

Deep links 
Extensions 
WebAssembly plugins 
Moving from Raycast or Alfred 
Syncing your settings 
Architecture 
License 

MIT 

About 
A native keyboard launcher for macOS, Windows, and Linux, written in Blood. 
anoma.ly/switchblade/ 
Topics 
clipboard-manager desktop-search launcher linux macos webassembly 
Resources 
Readme 
MIT license 
Activity 
Custom properties 

Stars 
541 stars 
Watchers 
1 watching 
Forks 
58 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
