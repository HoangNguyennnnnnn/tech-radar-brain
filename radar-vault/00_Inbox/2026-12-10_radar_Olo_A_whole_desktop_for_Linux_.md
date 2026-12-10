---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://olo-desktop.com/
published: "Wed, 09 Dec 2026 21:29:44 +0000"
---

# Olo – A whole desktop for Linux, in the spirit of BeOS

> Nguồn: https://olo-desktop.com/ · 📅 Wed, 09 Dec 2026 21:29:44 +0000

The desktop Yellow tabs, a Deskbar, and a menu bar in every window. 
Olo builds on BeOS's windowing model with built-in tools for coding agents and remote hosts, seven tiling layouts, five looks, and in-place upgrades that keep every window open. 

1 2 5 4 6 3 
The whole desktop, at half its size. The whole desktop, small. Every other screenshot on this page renders at 1:1 native pixels. 
The tab. Every window puts its title on a top-left tab, highlighted yellow when active. Fan Out (⌃⌘/) lines all tabs up side by side so none stay hidden. 
A menu bar in every window. Like BeOS, each window keeps its own menus right above its content. 
The desktop. Managed by Tracker, showing your disks, Home folder, and desktop files. 
Deskbar. The Olo menu, the clock with your next events, the tray, live meters, and this workspace's windows. 
Olo Agent Armada. Persistent multi-agent fleets (Claude Code, Codex, Antigravity and Pi), verified resume, a shared Vault and remote hosts. 
Tracker. Spatial folders, Quick Look for images, PDFs, video, and archives, and built-in archive browsing. 

The command palette ( ⌘Space ). Search apps, the active window's menu commands, individual settings, open windows, Agent Armada lanes, passwords, calendar events, and calculations, ranked by a small model trained locally on your choices. 
Seven tiling layouts per workspace, or floating windows like BeOS. Every Olo app adapts down to a half, third, or quarter of the screen. 
Tracker previews images, PDFs, video, documents, spreadsheets, and archives in-process with Quick Look. Windows group under shared tabs, and each folder remembers its own view. 

Two readers Everything you can see, an agent can read. 
Every Olo window has a tree of named controls and their screen coordinates. Agents inspect and drive them by name via the CLI on a screen of their own, without touching your pointer or guessing from pixels. 

1000 ÷ 120 = 8.3 ms, Olo's frame budget at 120 Hz. Point at a line of the tree or a calculator key to highlight its match. Tap “What It Reads” to see the boxes the tree names. Turn on Agent view in Deskbar to inspect this page the same way. 

An agent's terminal 
$ olo-screen tree agent window 1 "DeskCalc" (olo.deskcalc) focused Window "DeskCalc" at 53,66 266x238 Button "7" at 69,134 42x34 Button "8" at 117,134 42x34 Button "9" at 165,134 42x34 Button "(" at 213,134 42x34 Button ")" at 261,134 42x34 Button "4" at 69,174 42x34 Button "5" at 117,174 42x34 Button "6" at 165,174 42x34 Button "×" at 213,174 42x34 Button "÷" at 261,174 42x34 Button "1" at 69,214 42x34 Button "2" at 117,214 42x34 Button "3" at 165,214 42x34 Button "+" at 213,214 42x34 Button "−" at 261,214 42x34 Button "0" at 69,254 42x34 Button "." at 117,254 42x34 Button "⌫" at 165,254 42x34 Button "=" at 213,254 42x34 Button "C" at 261,254 42x34 TextInput "Expression" value="1000/120" at 75,82 222x36 focused $ olo-screen click agent --role Button --name "=" $ olo-screen tree agent --role TextInput TextInput "Expression" value="8.33333333333333" at 75,82 222x36 

Read as structure 
The tree covers Olo's widgets, web page text and fields, and GTK and Qt windows. Every CLI action returns the updated screen state, so agents don't act on stale UI. 

Never in your way 
An agent works on a screen of its own, so nothing it does moves your pointer or takes your keyboard. Every action is kept in the screen's history, to scrub back through or export as a video. 

Remote hosts too 
Remote agents can run software-rendered screens without a GPU or root access. Idle screens use near-zero CPU and stop when the agent's tab closes. 

Agents Built for coding agents and the machines they run on. 
Run Claude Code, Codex, Antigravity, and Pi locally or on remote Linux hosts, with persistent agent trees, verified resume, shared project vaults, pooled quotas, and headless Agent Screens. Available in Olo Desktop or as a standalone Linux Wayland AppImage. 

Olo Agent Armada 
Run persistent multi-user trees of Claude Code, Codex, Antigravity, and Pi on local or remote Linux hosts over post-quantum CNSA 2.0 QUIC. Every resume verifies the live conversation ID before sending a prompt, and /fork opens read-only until you click Adopt Tree. 
$ oa tree up website --stagger-ms 2000 $ oa watch website --role lead $ oa pool status $ oa screen start qa-desktop --assign qa Read more about Olo Agent Armada , or download the standalone Linux Wayland AppImage . 

Agent Screens 
Give each agent a 120 Hz desktop with its own session bus and Chrome profile. Watch it live, scrub through recorded history, export an MP4, or press ⌘K to take over input and hand it back when you're done. 
$ olo-screen start $ olo-screen run agent olo-styled-edit $ olo-screen click agent --name Save 

Token Pool 
Pool your Claude and ChatGPT subscriptions across Claude Code and Codex. Token Pool spends whichever quota expires soonest while respecting per-model limits, and each remote host keeps its own pool running even when your desktop is off. 
Pin its quota bars, or a heatmap of every account, in Deskbar. 

Terminal 
Shells survive reloads and upgrades. Group tabs by repository and Git worktree, see pull request checks on each tab, and toggle Keep It Going or Auto Approve per agent. 

A Project’s Vault & op:// 
Add project passwords and SSH keys manually or import them from Olo Passwords or 1Password. Any agent in the project can authenticate SSH and Git with those keys and type passwords directly into headless Agent Screens without exposing them in transcripts. 

Integrations 
Manage Google, Fastmail, CalDAV, GitHub, and Telegram accounts in one place. When you add a Google account, Claude Code sets up the Google Cloud app for you on an Agent Screen you can watch. 

Measured No wasted work at rest. 
Olo avoids background polling and skips drawing frames when nothing has changed. Performance work is measured on release builds and recorded in the commit log: 

4 to 10 → 0 
Idle Calendar frames per 10 s. Dropped to 0 frames, 0.0% CPU, and 0 wakeups/s across month, week, and agenda views; stepping through months takes 0.71 ms per frame (against an 8.3 ms budget at 120 Hz). 
a5e17ca28 18 Nov 

1.9% → 0.1% 
Idle Agent Screen CPU. Wakeups fell from 90/s to 8/s, with 37–42 ms from click to first new frame. 
281482885 20 Nov 

200 → 0 
Unchanged chart redraws per 10 s. Identical charts skip redrawing and cut CPU usage from 8.60% to 0.90%. 
6069d2d5f 21 Nov 

244 → 44 MiB 
GPU memory for a full-screen 5K window. After 30 s unfocused, buffers shrink to 44 MiB and restore in 1.4–3.1 ms when you switch back. 
965bdefd3 17 Nov 

3.9% → ~0 
Idle command palette CPU (36,873 watched folders). Adding or removing a folder updates only the affected entry. 
7c02d4d12 14 Nov 

Every number is measured against hardware budgets (8.3 ms per frame at 120 Hz, idle and active CPU, and input-to-pixel latency) rather than compared against other toolkits. 

Apps Twenty-four native apps, all on one kit. 
Bluetooth phone profiles, SSH, Telegram's protocol, CalDAV, PDFs, OCR, video, and archives all run in-process in Rust, so every app shares the same controls, shortcuts, and themes. 

Runs persistent agent trees ( olo-armadad and oa ) on local or remote Linux hosts over CNSA 2.0 QUIC, authenticating with in-memory op:// SSH keys. 
Includes Auto Approve, Keep It Going, Full Permissions, approval alerts, daemon-owned jobs with counted resource slots, a shared project Vault, Token Pool and provider switching with automatic resume, and remote Agent Screens. 
Runs on Olo Desktop or standalone on any Linux Wayland desktop ( Olo-Agent-Armada-x86_64.AppImage ). 

Shells run in a separate daemon ( olo-termd ), so reloads and upgrades never kill them. 
Create Git worktrees in-process with libgit2 and see pull request checks as badges on each tab. 
Coding agents set their own tab titles; the default shell is brush with olo-complete suggestions. 

Each Agent Screen is a full Olo desktop where an agent reads windows and web pages as structured trees and acts by name without touching your pointer. 
Take control with ⌘K ; recordings keep only the frames that changed. 
Passwords are shared with a screen one item at a time. 

Manage subscriptions across three tabs (Accounts, Activity, and Service). 
Add accounts from your local sign-in or via a separate browser login for the pool. 
Remote hosts run their own pools, managed from Olo Agent Armada's Providers tab. 

Folders open spatially, as BeOS's did, each keeping its own view, or in one window. 
Quick Look reads pictures, PDFs, video, documents, spreadsheets and archives (zip, tar, 7z, RAR, ISO and more) in process. 
DiskBackup's Older Versions of a file are in its menu. 

Styles are kept in the file's attributes, as BeOS's StyledEdit kept them, so the text itself stays plain. 
Code is highlighted; Page View and a ruler show the printed page. 
It opens and saves .docx , .odt , .rtf , HTML and Markdown. 

Crop, rotate, flip, and resize images, or copy text from them with local OCR. 
Search, fill, sign, and present PDFs full screen, and open .pptx decks. 
Play audio or GPU-decoded video from 0.25× to 2× speed. 

Like every Olo window, DeskCalc exposes its buttons in the control tree so agents can click = by name. 
The screenshot shows Olo's frame budget at 120 Hz (1000 ÷ 120 ms). 

Stores events as lossless iCalendar so fields from other calendar apps round-trip untouched. 
Drag to move or resize events, answer invitations, set reminders, and view upcoming events in Deskbar. 

Lists of your own beside Today, Upcoming, All and Done, as a list or a board. 
Quick entry understands plain words; tasks take reminders and attachments, and pin to Deskbar. 

Your vault stays local and encrypted with XChaCha20-Poly1305. Optional 1Password sync lets you review each change before syncing. 
Scan a QR code to set up a one-time code. 
An SSH agent for the session, and items shared with an agent's screen one at a time. 

Implements native Bluetooth profiles (MAP, PBAP, ANCS, and HFP) with no companion app required. 
Verification codes from SMS or email are offered straight to the tab waiting for them. 

Implements Telegram's MTProto protocol in pure Rust. 
Separates unknown senders, keeps an outbox that survives restarts, and supports Ogg Opus voice notes plus Lottie and WebM stickers. 

Forecasts from tomorrow.io, hour by hour. 
Ask the assistant when to go for a run, and its answer is marked on the charts; forecasts can pin to Deskbar too. 

Records MP4 video using hardware GPU encoding (falling back to CPU when unavailable) and saves captures to your clipboard or a chosen folder. 

Monitor CPU, memory and zram, disks, network, displays, inputs, and kernel tunables. 
The built-in Supervisor deprioritises heavy builds and indexers to keep the desktop responsive and alerts you when a process spins or leaks memory. 
Inspect any process: its threads, files, memory and limits. 

Checks drivers, disks, backups, and services across your machine. 
Click Ignore on any finding you want to leave as is. 

Talks directly to the DNF5 daemon instead of wrapping the dnf CLI. 
Shows CVE security advisories, supports Copr and RPM Fusion repositories, and lets you undo full transactions. 

Reads and tails systemd journal files directly. 
Syntax highlighting makes log lines easy to scan, and Show in Context jumps from a filtered match to the surrounding entries. 

Draws each disk's partitions to scale via UDisks2. 
Unlock LUKS volumes, format or resize partitions, flash disk images to USB drives, and run disk benchmarks. 

Click a ring to go into a folder, the middle to come back. 
Drag what you don't need into the Collector, then move it to the Trash, which can be undone. 

Backs up only changed FastCDC chunks, compressed with zstd and encrypted with XChaCha20-Poly1305. 
Defaults to your Home folder while skipping caches and rebuildable files, with fast or full verification and bandwidth limits. 

Tests four parallel connections each way against Cloudflare's servers, displaying Linux kernel diagnostics ( TCP_INFO , BBRv3) alongside server stats. 

Kache caches compiled Rust artifacts so unchanged crates aren't rebuilt. 
Inspect active build slots and test caches, tune cache limits with sliders, and pin live status to Deskbar. 

24 items Point at an app to read what it does; open it for more, and a picture. Tap an app to read what it does. 

Also includes 29 Preferences panels (every setting searchable from the command palette) and Notifications with an inbox and snooze. Google Chrome and Slack run natively on Wayland, and GTK, Qt, and Electron apps follow Olo's colour scheme. 

Looks Five classic looks, twenty‑three colour schemes. 
Each look brings its own window frames, icons and wallpaper; each scheme recolours them, in light, dark and night. Everything renders pixel-exact at 1×, 1.25×, 1.5×, 1.75×, and 2× without bitmap resampling. 

Look 
Classic after BeOS, Olo's own Platinum after Mac OS 9 BeOS R5's palette and icons AmigaOS Workbench 3 Aqua early Mac OS X Tokyo Night one of 23 schemes 

Icon set 
Classic glossy, bright and friendly Platinum black outlines, lilac greys BeOS R5's 8-bit colours AmigaOS a screen's sixteen pens Aqua shinier and bluer Flat plain faces, for any look 
Folder 
Home 
Disk 
Trash 
Terminal 
Tracker 
StyledEdit 
Mail 
Music 
Pictures 
Calendar 
DeskCalc 
Preferences 
Network 
Printer 
Olo Agent Armada 
Classic. After BeOS: glossy, bright and friendly. 
Try Olo's three appearance modes in Deskbar: Light, Dark, and Night (which warms the screen like Olo's night light). 

Install Try it beside GNOME. Going back costs nothing. 
On a stock Fedora 44 or 45 Workstation, download the Installer from the latest release and run it. It asks for your password once; you choose Olo or GNOME each time you log in. 

Download the Installer The latest release, for x86_64. Then make it executable and run it, or do both in a terminal: 

Terminal, on Fedora 
$ curl -LO \ https://github.com/ benmyles/ olo/ releases/ latest/ download/ olo-installer-x86_64 $ chmod +x olo-installer-x86_64 && ./olo-installer-x86_64 

Agree, then Begin. The full-screen Installer (inspired by BeOS) installs Fedora dependencies, downloads and verifies Olo, and puts it in your home folder. 
Log out, choose Olo. If you like, it also installs Olo's own login screen and boot splash. GNOME stays installed and untouched. 
Upgrade from the tray. Deskbar checks for new releases and offers an Upgrade button in the tray that installs the update and reloads the desktop in place. 
Or run Olo Agent Armada standalone on any Linux Wayland desktop No Olo Desktop required. Download the standalone Linux Wayland AppImage, plus the Linux host daemon ( olo-armadad ) and oa CLI: 
Linux Wayland x86_64 AppImage ( Olo-Agent-Armada-x86_64.AppImage ) 
Linux Host Daemon ( olo-armadad ) & oa CLI (arm64 hosts: daemon , oa ) 
Build it from source instead On Fedora 44 or 45, Workstation or an atomic desktop such as Silverblue, on x86_64 or aarch64. tools/setup.sh installs what's missing, builds Olo into ~/.local/bin and adds it to the login screen; run it again any time. 
$ git clone https://github.com/benmyles/olo $ cd olo && tools/setup.sh 

The Installer fills the screen in BeOS's blue, as BeOS's own did. 
Olo is beta software 
Olo is developed and tested mainly on a Lenovo ThinkPad P1 Gen 9 running Fedora 44 and 45. On untested hardware, expect rough edges like unmapped function keys, untuned touchpads, or missing display modes. 

Add support for your hardware 
The olo-hardware skill lets your coding agent inspect your machine, compare it against what Olo supports, agree on a plan with you, and build and test the missing support. 
$ claude --model claude-opus-5-5 --effort xhigh # then: /olo-hardware
