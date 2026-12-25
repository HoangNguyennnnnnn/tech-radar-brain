---
confidence: low
created: 2026-12-25
published: '2026-12-21T11:48:14Z'
signal: stars 571
source: https://github.com/madriztra/Madify
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# madriztra/Madify

> Nguồn: https://github.com/madriztra/Madify · 📅 2026-12-21T11:48:14Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
20 Commits 
20 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| images | images | images | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| README.id.md | README.id.md | README.id.md | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Madify 

A lightweight web browser for Windows 10 and 11, written in Rust. 

Download for Windows · Website · Guide · Bahasa Indonesia 

Madify is a free, lightweight web browser for Windows 10 and Windows 11. It has 12 color themes, encrypted DNS, ad and tracker blocking, a download manager, and private tabs that close themselves. 
Features · Install · Shortcuts · Privacy · FAQ · Source · Changelog 
Why Madify 

The whole app, from tabs to settings, is native Rust, about 1.6 MB. Web pages are rendered by Microsoft's WebView2 (Chromium), which Windows 11 already includes, so sites work the way you expect. The web engine only starts when you open a website. 
Built with 

Rust — the entire browser: window, tabs, menus, settings, home page 
Win32 API + GDI+ — the native window and its own-drawn interface 
Microsoft WebView2 (Chromium) — renders web pages; included with Windows 11 
WinHTTP — update checks and downloads 
Chrome Web Store (CRX3) — installing extensions 
Signature features 

| Living Crater | A volcano on your home page. Its lava grows as memory use rises, and its sky follows the time of day. |
|---|---|
| Ember tab | A private tab that burns itself, its history, and its cookies after 5 to 60 minutes. Your normal tabs stay signed in. |
| Fire meter | Live memory use in the toolbar. One click puts every other tab to sleep without closing it. |
| Memory limit | Choose a ceiling. Past it, tabs you are not looking at go to sleep right away. | 
Everything else 

12 themes that recolor the whole window, with dark mode, AMOLED black, and a soft light mode 
6 built-in wallpapers , or your own image 
Downloads with real speed, time left, pause, resume, and a folder of your choice 
Media downloads for direct video and audio files and HLS streams (not YouTube or DRM-protected media) 
Encrypted DNS : Google, Cloudflare, Quad9, AdGuard, OpenDNS, CleanBrowsing, or your own server 
Ad and tracker blocking for common ad networks and trackers, plus YouTube and Spotify ads 
Page translation right in place, in ten languages 
Extensions from the Chrome Web Store, a .crx file, or a folder 
Profiles , tab groups, pinned tabs, and vertical tabs, with a compact mode 
Customizable toolbar and start page , and a compact layout 
Sites that never sleep , for music, chat, and long-running pages 
Bookmark folders you can drag into order, with import from other browsers and export 
Six languages: English, Indonesia, Español, 中文, العربية (with a right-to-left layout), Tiếng Việt 
Bookmarks, history, private windows, zoom, print, find in page, and session restore 
Update notices inside the browser, checked against the release's SHA-256 before installing 

Install 

Download Madify-Setup.exe from the latest release . 
Open it and choose Install now . No administrator rights are needed. 
If Madify is already installed, the installer finds it and offers to update it. 
Madify is not code-signed yet, so Windows SmartScreen may show a warning. Compare the file's SHA-256 with the one on the release page before choosing More info → Run anyway . 
Microsoft reviewed the 1.2.1 installer and decided it is not malware. Since 1.2.1 the release files are built in public by GitHub Actions, so you can check that your download comes from the source code with the GitHub CLI : 
gh attestation verify Madify-Setup.exe -- repo madriztra / Madify - Source 
Portable version 

Download Madify-Portable.zip from the latest release , unzip it, and run Madify.exe . Your data stays in the data folder next to it. 
Install from PowerShell 

Version 1.0.1 and later can install without a window: 
$f = " $ env: TEMP \Madify-Setup.exe " Invoke-WebRequest https: // github.com / madriztra / Madify / releases / latest / download / Madify-Setup.exe - OutFile $f Get-FileHash $f Start-Process $f -- silent - Wait 
Get-FileHash prints the SHA-256, so you can compare it with the release page. Run the same commands to update. Close Madify first. 
Remove 

To remove Madify, open Settings → Apps → Installed apps in Windows. Your bookmarks and history stay unless you choose to delete them. 
Requirements: Windows 10 or 11 (64-bit) and the WebView2 Runtime , included in Windows 11. 

Shortcuts 

| Keys | Action |
|---|---|
| Ctrl+T / Ctrl+W / Ctrl+Shift+T | New tab / close / reopen |
| Ctrl+Shift+E | Ember tab |
| Ctrl+Shift+N | Private window |
| Ctrl+Tab | Switch tab |
| Ctrl+L | Address bar |
| Ctrl+Shift+V | Paste and go, in the address bar |
| Ctrl+Enter | Complete a name with www. and .com , in the address bar |
| Ctrl+D / Ctrl+Shift+O | Bookmark this page / all bookmarks |
| Ctrl+H / Ctrl+J | History / downloads |
| Ctrl+F | Find in page |
| Alt+T | Translate this page, or show the original |
| F11 , then F11 or Esc | Enter and leave full screen | 
Privacy 

Bookmarks, history, and settings stay on your computer. Madify has no server of its own and collects no usage data. It contacts GitHub to look for new versions, and you can turn that off in Settings → About . When you translate a page or selected text, that text is sent to Google Translate. The WebView2 engine is made by Microsoft and follows Microsoft's own privacy terms. Read the full privacy policy . 
FAQ 

Is Madify free? Yes. It has no ads of its own or paid features, and you do not need an account. 
Is Madify a Chromium browser? Web pages are rendered by Microsoft WebView2, which is based on Chromium. The window, tabs, menus, settings, and home page are Madify's own Rust code. 
Is Madify open source? Yes. Madify is open source under the MIT license . The full source code is at madriztra/Madify-Source , and contributions are welcome. This repository holds the releases, documentation, and issue tracker. 
How much memory does it use? Before you open a website, only the small Madify app is running. After that, memory depends on the sites you open. The fire meter shows the current total, and the memory limit puts idle tabs to sleep. 
Does it block ads? It blocks common ad networks and trackers, and hides YouTube and Spotify ads. Spotify audio ads mixed into the music stream cannot be removed. 
Can I change the DNS server? Yes, in Settings → DNS . Only Madify uses it, so your Windows settings stay the same. 
Does it run on macOS or Linux? Not yet. Linux is planned and macOS is under consideration, with no release date for either. Add a 👍 to the one you want. 
Coming soon: Madify Engine 

We are exploring a move from Microsoft WebView2 to our own web engine, Madify Engine , in a future update. It is still early and there is no release date yet. 
Not included yet 

Sync between computers and more than one normal window. 
Feedback 

If Madify is useful to you, a star helps other people find it. 
Found a problem or have an idea? Open an issue . Want to help with the code? Madify is open source at madriztra/Madify-Source — see how to contribute and how to report a security problem . 
© 2026 madriztra. Madify is open source under the MIT license ; the source code is at madriztra/Madify-Source . This repository holds the releases, documentation, and issue tracker. 

About 
Lightweight web browser for Windows 10 and 11, written in Rust. About 1 MB, with 12 themes, encrypted DNS, ad blocking, and self-closing private tabs. 
getmadify.github.io 
Topics 
adblock browser browser-app chromium desktop-app dns-over-https lightweight privacy private-browser rust rust-lang themes web-browser webview2 win32 windows windows-10 windows-11 windows-app windows-desktop 
Resources 
Readme 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
571 stars 
Watchers 
2 watching 
Forks 
31 forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Contributors