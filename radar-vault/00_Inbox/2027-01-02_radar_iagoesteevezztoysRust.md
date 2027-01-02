---
confidence: low
created: 2027-01-02
published: '2026-12-27T13:01:40Z'
signal: stars 1014
source: https://github.com/iagoesteevezz/toysRust
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# iagoesteevezz/toysRust

> Nguồn: https://github.com/iagoesteevezz/toysRust · 📅 2026-12-27T13:01:40Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
558 Commits 
558 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .claude/ agents | .claude/ agents | .claude/ agents | | |
| .github | .github | .github | | |
| assets | assets | assets | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| explorer | explorer | explorer | | |
| oracle | oracle | oracle | | |
| plugins | plugins | plugins | | |
| src | src | src | | |
| tests | tests | tests | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| THIRD-PARTY-NOTICES.md | THIRD-PARTY-NOTICES.md | THIRD-PARTY-NOTICES.md | | |
| build.rs | build.rs | build.rs | | |
| env.ps1 | env.ps1 | env.ps1 | | |
| env.sh | env.sh | env.sh | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

English · Español · Français · Deutsch · Italiano · Português (Brasil) · 日本語 · 简体中文 

The PowerToys utilities, rewritten in Rust to use a fraction of the memory. 42 utilities, the same settings files and the same shortcuts, in one small process. Close PowerToys, open ToysRust, and carry on where you were. 

| 3.6 MB of memory with 15 utilities on PowerToys: 255 MB | 1 process in the background PowerToys: 4 when measured | 9 MB on disk PowerToys: 1,062 MB | 42 utilities in 17 languages |
|---|---|---|---| 

ToysRust is free. If it is useful to you, you can support its development. 

| A tour of Settings | Command Palette, as you type | The welcome guide |
|---|---|---| 
Warning 
Windows may warn you when you open it. SmartScreen can show "Windows protected your PC" for new programs. Choose More info › Run anyway if you downloaded it from this page. 

Important 
Download ToysRust only from this repository's Releases . GitHub shows the SHA-256 of each file next to it. Every release is scanned on VirusTotal: the reports are at the end of its notes. The installed copy updates from there too. 

| Light A utility that is off does not exist: no memory, no hooks, no windows. Each window gives back everything it used when you close it. | A drop-in replacement It reads and writes the same settings as PowerToys. Your zones, shortcuts and remapped keys are there from the first minute, and still there if you go back. | Free and private No account, no ads, no telemetry. The installed copy asks GitHub once a day for a new version. MIT licensed. |
|---|---|---| 
The settings window. It follows the light or dark theme of Windows. 
How light 

ToysRust uses 3.6 MB of private memory with 15 utilities on . In PowerToys, Color Picker, Always On Top and Awake alone take 162.7 MB, each in a process of its own, and the main program 92.4 MB more. In processor time there is no real difference: both programs are practically at zero when idle. 

Every measurement, and how it was taken PC: AMD Ryzen 5 7600X, 32 GB of memory, Windows 11 Pro. December 2026. 

| Process | Private memory | Threads |
|---|---|---|
| ToysRust 0.3.1 , 15 utilities on | 3.6 MB | 5 |
| PowerToys 0.103, main program | 92.4 MB | 49 |
| PowerToys.AlwaysOnTop | 18.4 MB | 3 |
| PowerToys.Awake | 14.1 MB | 14 |
| PowerToys.ColorPickerUI | 130.2 MB | 42 | 
ToysRust: the installed copy in daily use, idle for 60 s: 0 ms of processor time. Its working set, which counts memory shared with other programs, was 28.9 MB. With Settings open, that window took another 56.3 MB, until it was closed. 
PowerToys: idle for 50 s, the day before, on the same PC. Each process used less than 20 ms of processor time. 
It is not an exact comparison: the two programs did not have the same utilities on, and PowerToys' main program serves several of them. 
Disk: the PowerToys folder on that PC had 2,929 files. 
ToysRust and PowerToys, side by side 

| | ToysRust | PowerToys |
|---|---|---|
| Memory at rest | 3.6 MB | 255 MB |
| Background processes | 1 | Several, depending on what is on |
| Size on disk | 9 MB | 1,062 MB |
| Settings files | The same | The same |
| Glass and acrylic windows | Yes, adjustable | No |
| Telemetry | None | Optional |
| New utilities of its own | 5 | — | 
What it does 

Every utility has its section in the guide : shortcut, options, and how it differs from PowerToys. 
Only in ToysRust — five utilities PowerToys does not have: actions in the corners of the screen, a shortcut that mutes every microphone, another that changes the speakers, a border around the window you are using and your shortcuts in large letters. 
Hot Corners · Mute Microphone · Audio Switch · Active Window · Keys On Screen 
Windows — snap them into zones, keep one on top, crop them, or open a whole desk at once. 
Always On Top · Active Window · FancyZones · Workspaces · Window Hopper · Grab And Move · Crop And Lock 
Tools — find and launch anything, pick a color, copy text from the screen, measure, zoom and record. 
Command Palette · PowerToys Run · Color Picker · Text Extractor · Screen Ruler · ZoomIt · Shortcut Guide · Awake · Light Switch · Power Display · Mute Microphone · Audio Switch 
Keyboard and mouse — remap keys, type accents, find the pointer, or control several PCs with one mouse. 
Keyboard Manager · Quick Accent · Keys On Screen · Advanced Paste · Mouse Without Borders · Find My Mouse · Mouse Highlighter · Mouse Pointer Crosshairs · Cursor Wrap · Mouse Button Lock · Auto Hide Cursor · Mouse Jump · Hot Corners 
Files — preview with a key, rename or resize in bulk, and see who has a file open. 
Peek · PowerRename · Image Resizer · File Locksmith · New+ · File Explorer add-ons 
System — editors for what Windows hides away. 
Hosts File Editor · Environment Variables · Registry Preview · Command Not Found 

| FancyZones: layouts and the zone editor | Color Picker: history, adjustments and formats |
|---|---|
| PowerRename and Peek | Workspaces and Power Display | 
Install 

Download toysrust-…-x64.exe ( -arm64 for a PC with an ARM processor) from the latest release . 
Close PowerToys from its tray icon, if you have it. The two do not run together. 
Open the file. To keep it, choose Install on this computer in Settings › Updates. 
Coming from PowerToys Your settings are there from the start: ToysRust uses the same folder, %LOCALAPPDATA%\Microsoft\PowerToys . It changes only what you change, and keeps whatever it does not know. 
You can uninstall PowerToys: that folder stays. Only Command Palette's settings go with it. To keep them, first copy what is in %LOCALAPPDATA%\Packages\Microsoft.CommandPalette_8wekyb3d8bbwe\LocalState to %LOCALAPPDATA%\Microsoft.CmdPal . 
You can also go back to PowerToys whenever you want, with your settings as they are. 
Updates, silent install and uninstall It installs for your user only, without administrator rights, in %LOCALAPPDATA%\Programs\ToysRust , with a Start menu shortcut. 
The installed copy looks for a new version once a day and asks before installing it. 
To carry it on a USB drive, do not install it: turn on Portable mode in Settings › Backup and restore, and the settings go in a folder beside the program. 
From a terminal: toysrust.exe --install , or toysrust.exe --install --quiet for no questions. 
To remove it, use Windows' "Installed apps" or toysrust.exe --uninstall . Your settings are kept. 
It needs 64-bit Windows 11. It has not been tested on Windows 10. 
First steps 

ToysRust lives in the notification area. A click on its icon opens Quick Access, with your utilities and their switches; Settings is one click further. The welcome guide explains each utility. The first time, Bricky, the brick of the logo, shows you around. 
The language, English at first, is changed in Settings. So are the material of the windows (Mica, acrylic or glass), the accent color and the animations. 
Build from source 

Building, tests and releases No Visual Studio and no administrator rights needed. With rustup installed: 
winget install MartinStorsjo.LLVM-MinGW.UCRT
rustup toolchain install stable-x86_64-pc-windows-gnullvm . ./env.sh # in Git Bash, once per terminal (PowerShell: . .\env.ps1) cargo build --release # target/release/toysrust.exe and toysrust_explorer.dll: keep them together 
To try it with settings and events of its own: 
target/release/toysrust.exe --settings-dir C:/path/to/a/folder 
Its shortcuts are PowerToys' in that mode too: change them in that folder's settings.json files if both programs are going to be open. 
plugins/ is what runs the community plugins of PowerToys Run, in C#. It needs the .NET 10 SDK, and the program carries it only if it is told where it is: 
dotnet build plugins/Host -c Release -o target/plugins
TOYSRUST_PLUGINS_DIR= " $PWD /target/plugins " cargo build --release 
Tests 

cargo test # logic, and answers recorded from PowerToys cargo test --release --test live -- --ignored --nocapture # the real program on the desktop 
color_oracle compares Color Picker's formats with what the original C# returns. The program that records those answers is in oracle/ and needs the .NET SDK. 
zones_oracle compares FancyZones' layouts, the zone under the pointer and the moves with the original C++ ( oracle/zones/build.sh records them again). 
live takes the focus for a while. It waits until the PC has been unused for 20 s and leaves a running PowerToys alone. 
oracle/ uses a copy of PowerToys in PowerToys/ (ignored by git), at commit bc4e1883ba70751c937d0da3dc10166436ded72b : 
git clone https://github.com/microsoft/PowerToys
git -C PowerToys checkout bc4e1883ba70751c937d0da3dc10166436ded72b 
Releases 

The tag is the version ( v0.3.2 ) and the file is the program with the File Explorer DLL inside, toysrust-0.3.2-x64.exe . The release workflow , run by hand on the commit to release, builds it on GitHub, attests where it was built and has it scanned on VirusTotal (with the VT_API_KEY secret). Pushing the tag on that same commit publishes the very files that were scanned, the ones no engine flagged, with the notes of their CHANGELOG entry. 
gh workflow run release.yml -- ref release / 0.3 . 2 # and once it is done: git tag v0. 3.2 ; git push origin v0. 3.2 gh attestation verify toysrust-0.3.2-x64.exe -- repo iagoesteevezz / toysRust # anyone can check a download 
Pictures of this page 

They are real windows of ToysRust, drawn off screen with made-up data. make.py says how to make them again. 
How it works inside One process, one message loop, one tray icon. A utility that is off does not exist: no memory, no hooks, no windows. 
Windows come and go. Settings, editors and launchers are the same .exe started as a process of its own; all of its memory is given back when the window closes. 
Drawn with Direct2D and Windows' Composition. No .NET, WinUI or browser. Only Peek uses WebView2, for HTML, Markdown, PDF and SVG, if it is installed. 
Same files, same events. It reads and writes PowerToys' JSON files and answers to its named events. Its own options are in ToysRust\settings.json inside that folder. 
How it is made. Much of the code was written with Claude Code, working from PowerToys' source and checked against answers recorded from the original program. 

| Folder | What it has |
|---|---|
| src/modules , src/input | The utilities that live in the resident process |
| src/settings_ui , src/ui | Settings, and the small window toolkit everything uses |
| src/run , src/cmdpal , src/peek , src/editors , src/workspaces | The utilities with windows of their own |
| explorer | The DLL with File Explorer's previews and thumbnails |
| assets/lang | The translations |
| oracle , tests | Comparison with the original program | 
Status 

All 42 utilities are there, with more than 400 automated tests, some of them against answers recorded from PowerToys itself. How each one works, in detail, is in the guide . 
Found a problem or want something? Tell us . 
Code signing policy 

Free code signing provided by SignPath.io , certificate by SignPath Foundation . 
Committers and reviewers: iagoesteevezz 
Approvers: iagoesteevezz 
Every release is built from this repository by GitHub Actions , from a tagged commit of the main branch, with a build provenance attestation, and scanned on VirusTotal before it is offered. 
Privacy. ToysRust sends no telemetry and collects no personal data. It connects to other systems only to check this repository's releases for updates (Settings › Updates), and when you ask it to: Mouse Without Borders with the computers you connect, a web search from PowerToys Run or Command Palette, the AI service you choose in Advanced Paste (off at first), or .NET, downloaded from Microsoft the first time you add a community plugin to PowerToys Run. 
Contributors 

Thank you to everyone who has helped make ToysRust better. 

Thanks 

To the PowerToys team and community, whose work this is a port of. 
Writing about ToysRust 

Articles, videos and posts are welcome, no need to ask. You can use the name, the logo and the pictures of this page. Please: 
credit Iago Estévez as the developer, 
link to the official website or to this repository , 
send people to the official downloads , not to copies on other sites. 
License 

MIT . Parts are ported from PowerToys, © Microsoft Corporation, also MIT: see THIRD-PARTY-NOTICES.md . ToysRust is an independent project, not affiliated with Microsoft. 

About 
A lightweight, drop-in replacement for Microsoft PowerToys, written in Rust: 42 Windows utilities in one tiny process. 
toysrust.iagoestevez.com/ 
Topics 
color-picker command-palette fancyzones keyboard-remapping launcher lightweight microsoft ocr open-source powertoys powertoys-alternative productivity rust rust-lang screen-ruler utilities win32 window-manager windows windows-11 
Resources 
Readme 
MIT license 
Activity 

Stars 
1.0k stars 
Watchers 
3 watching 
Forks 
33 forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Contributors 

Languages