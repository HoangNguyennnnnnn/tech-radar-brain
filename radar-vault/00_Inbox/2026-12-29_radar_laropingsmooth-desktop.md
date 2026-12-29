---
confidence: low
created: 2026-12-29
published: '2026-12-28T08:20:57Z'
signal: stars 120
source: https://github.com/laroping/smooth-desktop
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# laroping/smooth-desktop

> Nguồn: https://github.com/laroping/smooth-desktop · 📅 2026-12-28T08:20:57Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| licenses/ winrust | licenses/ winrust | licenses/ winrust | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| rustfmt.toml | rustfmt.toml | rustfmt.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Smooth Desktop 

A calm, fast desktop for Windows 11: a floating glass bar, Start, quick search, a file explorer and a task manager. One file. Everything is undone the moment you quit. 

Download · What is better · What it costs · Quit, and it is gone · Changes 

Smooth Desktop takes the place of the taskbar, Start, Alt+Tab, quick settings, File Explorer, Task Manager and the menu of the desktop.
It is one native program written in Rust, drawn by the compositor that Windows itself uses. No browser engine, no service, no account. 

| Smooth Everything moves on springs at the refresh rate of your screen, and can be interrupted at any moment. Even the text cursor glides. | Light The bar rests at 0.02–0.05 % of the processor and about 40 MB of memory. An open folder window takes 11 MB. Nothing runs while nothing happens. | Fast A folder window is on the screen in 115–135 ms, whatever drives are plugged in, and nothing stalls after that. |
|---|---|---|
| Reversible Choose Quit and the taskbar, Explorer and Task Manager of Windows are back at once. No system file is ever touched. | Complete Bar, Start, search, clipboard, screenshots, explorer, task manager. All in one exe, with nothing beside it. | Up to date New versions install themselves, silently, while you are away. One switch turns that off. | 
See it 

| Explorer · tabs, thumbnails, archives, a look into any file with Space | Task Manager · processes, performance, startup, services, rules |
|---|---|
| What you copied · Win + V , with pictures you can actually see | Settings · every change applies at once | 
What is better here 

Smooth Desktop grew out of two good projects: Smooth , a glass bar with Start and panels, and WinRust , a set of tools with a file manager and a task manager. Here they are one program with one look , and
most of the work went into what you feel rather than what you can list: 
Motion. Tabs, hover, menus, dialogs, lists and the caret all follow exact time instead of a coarse timer, so nothing jumps and nothing drags on. 
Opening a folder never waits for a drive. Names and free space of all drives are read in the background. A sleeping USB stick used to freeze the window for up
to a second; now it opens in 115–135 ms. 
Details. Icons sit exactly in the middle of their highlight. Gaps are equal. Cut files fade the moment you press Ctrl + X , even while another
program holds the clipboard. The glass never shows what it should not. 
Close to zero at rest. Closed windows do not run, open ones sleep between events, and the memory needed for starting is given back. 
One exe instead of many. No installer, no administrator rights, no scheduled jobs of its own apart from Start with Windows , if you want it. 
Leaving is one click. Not an uninstaller that restores a list of changes: the changes only hold while the program runs. 
What it does 

The bar has one island per thing: apps, date and weather, memory, processor, disks, network, GitHub activity, screen time, wallpaper. Drag islands and apps to
reorder them. Icons grow under the pointer, windows show live previews that can be dragged to where the window should go, a program that wants you turns amber.
It appears on every screen, at the bottom or at the top, and can hide by itself. 
The pill in the middle shows what matters now: the music with a live sound wave, a running timer, the next event, a notification, a volume change, a
microphone or camera in use, a login code to copy. Click it and it becomes the home panel: a player, timer and focus mode, the last things you copied, files you
dropped there, to-dos, notifications and a calendar. “Dentist at 3 pm tomorrow” is enough to add an event. 
Start and search open with the Windows key: apps, Steam games, settings, files, sums, a few words with a meaning of their own ( timer 10 , yt lo-fi , gh rust ), and the web. 

Quick search opens with Alt + Space in any program: one line, the best answer on top, and the rest sorted into apps, commands, files and the web. 
The explorer opens with Win + E and wherever a folder is opened. It has tabs, a tidy side pane, thumbnails, folder sizes, search, renaming of many
files at once, and undo. Space shows a look into the selected file: pictures, Photoshop files, and music and videos that play. ZIP archives open
like folders and are packed and unpacked without another program. The same menu, and pasting, work on the desktop. 
The task manager opens with Ctrl + Shift + Esc : processes, performance with graphs for every disk, network and graphics card, app
history, startup, users, services, and rules that a program keeps after a restart. 
What you copied opens with Win + V : texts, links, colours, files and pictures. Type to search, and Enter puts it right where you were typing. A screenshot flies into the pill and waits there for a few seconds. Drag it straight into a chat or a folder. 
Alt+Tab shows live windows: type to filter, press a number to jump, Delete to close. Quick settings hold Wi-Fi, Bluetooth, sound output, a volume for every app,
brightness (external monitors too), power mode, a colour picker and the icons other programs keep in the notification area. 

Colours follow the wallpaper. There is a dark and a light theme, keyboard control everywhere, names and values for screen readers, and no movement when Windows is told to
show no animations. 16 languages: English, Čeština, Deutsch, Español, Français, Italiano, Magyar, Polski, Português, Tiếng Việt, Türkçe, Русский, 日本語, 简体中文, 繁體中文, 한국어. 
All keys 
| Keys | |
|---|---|
| Win or Ctrl + Esc | Start and search |
| Alt + Space | quick search |
| Win + E | explorer |
| Ctrl + Shift + Esc | task manager |
| Win + 1 … 9 | that app on the bar; with Shift a new window |
| Win + A | quick settings |
| Win + N | notifications in the home panel |
| Win + Ctrl + V | volume of each app, and where the sound goes |
| Win + B | the notification-area icons, with the arrows |
| Win + V | what you copied; Ctrl + Enter copies it without pasting, Ctrl + P keeps it |
| Alt + Tab | windows |
| middle click on an app | a new window, or close it: Settings → Bar → Apps |
| drag a window's preview | move the window there, also to another screen; Esc puts it back |
| Shift +right click on a tray icon | pin it, unpin it or end its program | 
Each of these can be handed back to Windows in the settings. 
Getting it 

Download smooth-desktop.exe and put it in a folder where it can stay. 
Start it. That is all. 
It is not signed, so Windows SmartScreen may ask the first time: More info → Run anyway . The release page shows the SHA-256 of the file; compare it with Get-FileHash smooth-desktop.exe if you like to be sure. 
smooth-desktop.exe the real thing
smooth-desktop.exe --try beside the Windows taskbar, no keys taken
smooth-desktop.exe --install copies it to your programs, with a shortcut
smooth-desktop.exe --quit ends it
smooth-desktop.exe --restore brings the taskbar of Windows back, whatever happened 
Needs Windows 11 on x64. 
Updates 

Settings → About → Auto-update is on by default. Every six hours the program asks GitHub whether there is a newer release. If there is one: 
it is downloaded in the background, and thrown away unless its size and SHA-256 match what GitHub published; 
it has to start and say its version before anything is replaced; 
it takes over once you have not touched the computer for two minutes, and no game, film, open panel or timer is running. No question, no window; 
the old version watches the first seconds of the new one. If it does not come up, the old one takes its place again and that release is not tried a second time. 
Switch it off and nothing is looked for. Check now and Install now in the same place do it by hand. 
Quit, and it is gone 

Replacing a part of the system is only acceptable if it can never leave you without one. 
Settings → About → Quit , or --quit : the taskbar, Explorer, Task Manager and all keys are those of Windows again, at once. 
What the taskbar was like is written down before it is hidden. 
A second, tiny process waits for the first. When Smooth Desktop crashes or is killed, even together with its process tree, that one puts the taskbar back. 
No system file is touched, nothing is injected into other programs, no administrator rights are needed. 
To remove it for good, switch off Start with Windows if you had it on, quit, and delete the file. If you used --install , use Installed apps in Windows or --uninstall . Settings and lists live in %LOCALAPPDATA%\Smooth Desktop and stay unless you delete them. 
What it costs 

Measured with the release build on an ordinary desktop with 8 cores (16 threads) and Windows 11, December 2026. Processor time is that of the whole computer: 

| | Processor at rest | Private memory |
|---|---|---|
| The bar, with memory, processor and disk islands on | 0.02–0.05 % | 36–42 MB, up to 60 MB after an hour of real use |
| The menu of the desktop, kept ready | 0 % | 11 MB |
| An open explorer window | 0–0.05 % | 11–12 MB |
| The open task manager, refreshing its list | 0.1–0.2 % | 14–15 MB |
| The guard that brings the taskbar back | 0 % | 3 MB | 

| From opening a folder to seeing the window | 115–135 ms |
|---|---|
| Program file | 10.8 MB, nothing beside it | 
The interface sleeps between events, and the compositor moves things without it. Processor time at rest comes from reading the load for the islands
every two seconds. 
Privacy 

No telemetry and no account. It talks to the network only for this: 

| Auto-update | asks GitHub for the latest release. Nothing about you is sent. Can be switched off |
|---|---|
| Weather | what you type to find your town, then its coordinates, to Open-Meteo , once you switch it on |
| GitHub activity | your public contributions page, once you enter a user name |
| Calendars | the .ics addresses you add | 
Login codes are found by looking at notifications on your computer, stay there, and are never written to the disk unless you pin one. The clipboard list is a folder on your
computer and nothing else. It can be switched off, and leaves out what password managers mark as private. 
Known limits 

Virtual desktops and Win+Tab stay with Windows. 
While a program that runs as administrator is in front, Windows keeps its keys from normal programs. smooth-desktop --keys-install sets up a small helper with
administrator rights that passes them on; --keys-remove takes it away. It is not updated by itself. 
Archives other than ZIP open in the program you have for them. 
Not tried: touch screens, ARM64. 
Building it 

Get Rust and the Visual Studio C++ build tools, then: 
cargo build --release -p smooth-shell target\release\smooth-desktop.exe
cargo test --workspace 

| crates/shell | the program: bar, panels, settings, updates |
|---|---|
| crates/files | the explorer and the desktop |
| crates/tasks | the task manager |
| crates/picker , crates/common | what those two share |
| crates/core | everything decided without asking Windows; fully unit-tested |
| crates/platform | windows, sound, media, notifications, network, taskbar |
| crates/compose , crates/motion , crates/shapes | glass and text on the compositor, springs, colours | 
docs/DESIGN.md explains how it works and why. CONTRIBUTING.md says how to change it. 
Licence and thanks 

Free software under the GNU GPL, version 3 . Smooth Desktop is a changed version of Smooth by fursonek and its contributors
(GPL-3.0), changed since December 2026. The explorer, the task manager and what they share come from WinRust , © 2026 Lemxy, MIT or
Apache-2.0 ( licenses/winrust ), and are changed as well. Thank you both. Problems with this version belong here , not there. 
motion , shapes and compose can be used in anything, under MIT or Apache 2.0. Weather data by Open-Meteo , CC BY 4.0. 
An independent project, not affiliated with or endorsed by Microsoft. Windows is a trademark of Microsoft. 

About 
A smooth, light desktop for Windows 11: glass bar, Start, quick search, file explorer and task manager in one Rust exe. Quit, and it is gone. 
Topics 
customization desktop file-manager rust shell start-menu task-manager taskbar windows-11 
Resources 
Readme 
GPL-3.0 license 
Contributing 
Contributing 
Activity 

Stars 
120 stars 
Watchers 
1 watching 
Forks 
7 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages