---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/WindySha/WinDroid
published: "2026-12-28T08:46:30Z"
signal: stars 514
---

# WindySha/WinDroid

> Nguồn: https://github.com/WindySha/WinDroid · 📅 2026-12-28T08:46:30Z

⭐ 514 (repo tạo 2026-12-28) · C++ — Run unmodified Windows 10 Mobile (ARM64) natively on Android, inside an ordinary app. No root, no virtual machine.

Branches Tags 

Open more actions menu 

Latest commit 

History 
23 Commits 
23 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| app | app | app | | |
| apps | apps | apps | | |
| assets | assets | assets | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| kernel | kernel | kernel | | |
| licenses | licenses | licenses | | |
| provision | provision | provision | | |
| scripts | scripts | scripts | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| KNOWN-ISSUES.md | KNOWN-ISSUES.md | KNOWN-ISSUES.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| README.zh-CN.md | README.zh-CN.md | README.zh-CN.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| THIRD-PARTY.md | THIRD-PARTY.md | THIRD-PARTY.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

WinDroid 

Run unmodified Windows 10 Mobile natively on Android, inside an ordinary app. No root. No virtual machine. ARM64 code runs natively. 
English · 简体中文 · Build · Known issues · Changelog 
WinDroid starts the ARM64 edition of Windows 10 Mobile (build 10.0.15254) on an Android phone: from the first service to
Start, Settings and apps. Microsoft's programs run unchanged and directly on the phone's processor. What is replaced is the
part below them: a user-mode NT kernel, derived from PocketNT , answers their system
calls from inside the app's sandbox. 
Work in progress, for study. Expect rough edges. On first launch, WinDroid downloads the Windows 10 Mobile image
( windows.w10p ) automatically. You can also build and import your own: see The Windows image . 
Thanks to PocketNT by Everett. WinDroid's kernel is a modified version of it.
Without PocketNT there would be no WinDroid. 
Demo 

Watch the video on YouTube · recorded on an Android 16 virtual machine 

| Start | All apps | Settings |
|---|---|---| 

| File Explorer | Photos+ | Calculator+ |
|---|---|---| 
What works 

| Area | State |
|---|---|
| System | Services, accounts, lsass , COM and RPC, the setup wizard, Microsoft's own shell with Start, the app list, the task switcher and the touch keyboard, in English and Simplified Chinese |
| Built-in & Store apps | Native Microsoft Edge plus most preinstalled Windows and Microsoft Store apps open and run natively: Settings, File Explorer, Storage, Cortana, Alarms & Clock, Calculator, Photos, Word, Excel, PowerPoint, OneNote, Outlook Mail & Calendar, Groove Music, Movies & TV, Maps, Messaging, People, Phone (virtual no-SIM line), Voice Recorder, Wallet, Xbox, View 3D Preview, Tips, Skype, Weather, News, Money, Store and more. Preinstalled stub apps are automatically upgraded to their full offline bundles on first setup |
| Apps of this project | Calculator+, Photos+, Notes+, Clock+, Camera+ and Browser+: lightweight native ARM64 companion apps in apps/ |
| Your own apps | Install .appx , .appxbundle , .msix , .msixbundle , .xap , .cer , and .zip packages for ARM64, ARM32, or Neutral — including unsigned and debug-signed builds — by tapping the file in Android, via Menu → Install Windows App , via the built-in Web Device Portal , or in Windows File Explorer |
| ARM32 programs | Run with instruction translation ( dynarmic ), the only case where code is translated |
| Graphics | Microsoft's compositor and Direct3D on its software renderer (WARP); Start can be drawn by the phone's GPU through Vulkan, off by default |
| Phone & files | Touch, keys, network, sound, camera, battery, time zone; easy two-way Android ↔ Windows file transfer via Menu → File Transfer , Android's Share menu, Android's Files app, or the built-in Web Device Portal ( http:// :8080 ) |
| Image & updates | The image is downloaded automatically, or imported from a local .w10p file; updates keep files and settings |
| Life cycle | Runs on in the background, shuts down cleanly from its notification | 
What does not work: retired Microsoft online services for Windows 10 Mobile (Microsoft account sign-in, downloading new apps from
Microsoft Store, OneDrive sync and other features that depend on shut-down servers). Telephony, SMS, Bluetooth and NFC are not
goals. KNOWN-ISSUES.md has the whole list. 
How it works 

Windows 10 Mobile and Android phones share the arm64 architecture, so only the kernel has to be replaced. 
Windows' own files, unchanged services · lsass · svchost · dwm with the shell · Start · apps
──────────────────────────────────────────────────────────────────────────────────────────────
system calls (svc), caught with seccomp
──────────────────────────────────────────────────────────────────────────────────────────────
WinDroid's kernel (C++) memory · objects · files · registry · ALPC · processes · tokens
windows and input · DirectComposition · ARM32 translation
The app (Kotlin, Rust) unpacking · screen · touch · sound · camera · notification
──────────────────────────────────────────────────────────────────────────────────────────────
Android Linux · Vulkan · AAudio · Camera2 
Real processes. Every Windows process is a Linux process in the app's sandbox. State of the kernel that they share lives in
shared memory. 
System calls. Each svc in Windows code raises a signal, and the kernel answers it in the same process. The call numbers are
read from Windows' own DLLs. 
Microsoft's shell. The status bar, the navigation bar and Start belong to dwm.exe in this Windows, so that runs as it is. 
Devices. Screen, touch, speaker, camera and battery of the phone are described to Windows as its own devices. 
docs/architecture.md goes through the parts. The reasons and the research behind it are in docs/DESIGN.md and docs/research . 
Requirements 

| Phone | arm64, Android 12 or later |
|---|---|
| Memory pages | 4 KB. Phones with pages of 16 KB cannot run Windows; the app says so when it starts |
| Free storage | about 4–5 GB: Windows takes ~2.6 GB unpacked, plus ~0.65 GB for windows.w10p while downloading and unpacking |
| A setting of Android | Disable child process restrictions in the developer options. The app leads there, and can do without it, with fewer apps open |
| Windows image | Windows 10 Mobile 10.0.15254 ARM64 ( windows.w10p ): downloaded automatically by the app, or built and imported by yourself ( how it is made ) | 
Getting started 

Download and install the APK from Releases (or build it yourself: docs/building.md , or
grab a CI build from the APK workflow ). 
Open WinDroid and follow the guide for Android's child process limit (recommended so more apps can stay open at once). 
Tap Download , and WinDroid downloads the image automatically, or choose a local windows.w10p that you built yourself
( docs/windows-image.md ). 
Windows starts and sets itself up in one to three minutes. Its first pages ask for language, region and Microsoft's licence
terms; once initial setup finishes, W10MApps automatically installs the project's companion apps and upgrades preinstalled
Store stub apps to their full bundles. 
Swipe and tap as on any phone. Back, Start and Search are at the bottom of the screen; a long press on Back shows the open apps. Turn off in Android's notification shuts Windows down. 
Transferring files & installing Windows apps 

Two-way File Transfer : Tap Menu → File Transfer (or long-press the WinDroid launcher icon) to browse Windows' Downloads , Documents , Pictures , Videos , Music , or C:\ , import files/folders from Android, export Windows files to Android Downloads/WinDroid/ , or share them to any Android app. You can also use Android's Share sheet on any file to send it directly to Windows, or browse WinDroid in Android's system Files app. 
Installing Apps ( .appx , .appxbundle , .msix , .msixbundle , .xap , .cer , .zip ) : Tap any package file in Android (or share it to WinDroid), or open Menu → Install Windows App . WinDroid automatically handles signed, debug-signed, and unsigned packages (via Developer Mode registration), clamps newer MinVersion values to 10.0.15254.0 , extracts dependencies/certificates from .zip releases, and supports XAP packages. 
Web Device Portal : Turn on Web Device Portal in Menu or File Transfer to upload/download files and install Windows apps from a PC browser ( http://<phone-ip>:8080 ) or from native Microsoft Edge inside Windows ( http://127.0.0.1:8080 ). 
Safety 

Windows 10 Mobile has had no security updates for years. Its programs have the rights of the app and nothing more, but inside
Windows its own boundaries are only partly enforced. Do not use it for accounts, passwords or pages that you do not trust.
See SECURITY.md . 
Repository 

| Folder | What | Language |
|---|---|---|
| kernel/ | the user-mode NT kernel, its drivers for graphics, sound, camera and Wi-Fi, and their tests | C++, C |
| app/ | the Android app | Kotlin |
| crates/ | w10m-image puts a drive together, w10m-pack packs and unpacks it, and the native parts of screen, sound and camera | Rust |
| apps/ | the programs of this project that run inside Windows | C++ |
| provision/ | tools that record a first start | C, shell |
| scripts/ | image build and release publishing, signing, checks | shell | 
Documentation 

Building : the kernel, the app, signing, GitHub Actions 
The Windows image : what is needed, and how the pack is made 
Architecture : how the parts work together 
Known issues · Changelog · Contributing · Security 
Design and research notes , in English and in Chinese ( *.zh-CN.md ) 
Thanks 

PocketNT by Everett: kernel/ is a modified version of it. Without it there would be no
WinDroid. 
iDroid , which runs iOS on Android the same way, for the idea and for how the project is set up. 
dynarmic and the libraries it uses, for ARM32 code; zlib and liblzma , for the packs. THIRD-PARTY.md has their licences. 
Legal 

This repository and the APK contain no code and no files of Microsoft. Windows is Microsoft's software under Microsoft's licence:
having the right to use the files, and complying with that licence, is up to you. 
WinDroid is an independent project, not affiliated with or endorsed by Microsoft or Google. Windows is a trademark of Microsoft
Corporation, Android of Google LLC. 
License 

GNU General Public License, version 3 , as PocketNT, from which the kernel derives. What you distribute that is built on
WinDroid has to be under the same licence, with its source. Third-party code keeps its own licence ( THIRD-PARTY.md ). 

About 
Run unmodified Windows 10 Mobile (ARM64) natively on Android, inside an ordinary app. No root, no virtual machine. 
Resources 
Readme 
GPL-3.0 license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
514 stars 
Watchers 
9 watching 
Forks 
22 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
