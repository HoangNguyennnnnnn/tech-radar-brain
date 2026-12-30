---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/MURAD135/TinyPaws
published: "2026-12-30T03:13:31Z"
signal: stars 177
---

# MURAD135/TinyPaws

> Nguồn: https://github.com/MURAD135/TinyPaws · 📅 2026-12-30T03:13:31Z

⭐ 177 (repo tạo 2026-12-30) · C++ — Lightweight desktop pets for Windows 10 and 11. Native C++20 and Win32, five companions, window-edge jumps and interactive toys.

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| art | art | art | | |
| docs | docs | docs | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .clang-format | .clang-format | .clang-format | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CMakeLists.txt | CMakeLists.txt | CMakeLists.txt | | |
| README.md | README.md | README.md | | |
| START.txt | START.txt | START.txt | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

TinyPaws 

Animated desktop pets for Windows 10 and 11 (x64) Developed by Murad Adnan Khayoon · تطوير: مراد عدنان خيون 

Motion preview generated with the project's animation code and simulated windows. 
TinyPaws starts with one orange tabby above the taskbar. Add a black cat, corgi, penguin or rabbit from the tray. Each pet can have its own name and pace. Desktop pets run in small transparent Win32 windows and the app works offline. 
Current source · v0.3.0-alpha.1, revision 3. This is an experimental build. الدليل العربي · Build and test notes 
Build on Windows 

Install Visual Studio with the Desktop development with C++ workload, an x64 MSVC toolchain, the Windows SDK and PowerShell 7. Run these commands from the repository root. 
.\tools\build.ps1 app
.\tools\build.ps1 test
.\build\ TinyPaws.exe 
The app uses C++20, Win32, WIC and GDI. The companion and toy renderer loads the Windows GDI+ library when needed. The default build uses the included artwork. You can regenerate it from the source in art/ . 
Play 

| Action | Result |
|---|---|
| Click, double-click or drag | Pet, play or move your companion |
| Shake while dragging, then release | A short dizzy animation after landing |
| Right-click a pet → Games | Try the ball, yarn, butterfly, feather or laser dot |
| Right-click → Windows → Use visible window edges | Drop a pet above a visible title bar and try a nearby jump |
| Click the tray icon → My pets | Change names, activity and which pets appear | 
Click through and Reduce motion are available in settings. You can still use the tray icon when clicks pass through the pets. Choose Exit in the tray menu to close the app. 

Privacy and limitations 

Settings are stored in %LOCALAPPDATA%\TinyPaws-03a1 . A portable.mode file beside the executable selects a local settings folder instead. Window-edge play is optional. It uses window geometry and visibility. It does not capture the contents of other windows. 
Custom title bars and mixed-DPI setups may behave differently. The 60 fps setting is a target. Clean-machine compatibility, power use on discrete GPUs and long-duration stability still need testing. This repository contains source and artwork. It does not include a signed installer. 
Created & Developed by Murad Adnan Khayoon · إنشاء وتطوير مراد عدنان خيون Copyright © 2026 Murad Adnan Khayoon. 

About 
Lightweight desktop pets for Windows 10 and 11. Native C++20 and Win32, five companions, window-edge jumps and interactive toys. 
Resources 
Readme 
Activity 

Stars 
177 stars 
Watchers 
0 watching 
Forks 
0 forks 

Report repository 

Releases 

Packages 

Contributors
