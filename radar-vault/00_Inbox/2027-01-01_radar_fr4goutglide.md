---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/fr4gout/glide
published: "2026-12-30T15:15:48Z"
signal: stars 190
---

# fr4gout/glide

> Nguồn: https://github.com/fr4gout/glide · 📅 2026-12-30T15:15:48Z

⭐ 190 (repo tạo 2026-12-30) · Rust — A mouse cursor for Windows that glides, made of liquid glass, metal, ink or clay. Built with Rust.

Branches Tags 

Open more actions menu 

Latest commit 

History 
17 Commits 
17 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| assets | assets | assets | | |
| design | design | design | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| installer | installer | installer | | |
| src | src | src | | |
| ui | ui | ui | | |
| .gitignore | .gitignore | .gitignore | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| build.rs | build.rs | build.rs | | |
| rustfmt.toml | rustfmt.toml | rustfmt.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Your normal cursor jumps. Glide flows, with a soft, springy motion, and your clicks still land exactly where you point. 

Features · Install · Shortcuts · Privacy · Build it yourself 

Features 

Four materials 

Glass bends what is behind it. Badges, click effects and the focus timer always match the material you pick. 

Every cursor glides 

Not only the arrow. The hand, text, loading, zoom, grab, move and resize cursors are all redrawn. 

Easy to see 

High contrast is a black and white cursor with a thick edge that shows on anything. It turns around by itself over dark things. 

Real mouse position puts a small dot on the exact spot while the cursor catches up. Badges tell you things right beside it. 

And the small things 

| Feature | What it does |
|---|---|
| Three feels | Crisp, Smooth or Liquid, with a slider for how much it glides |
| Any size | From 50% to 300% |
| Badges | Typing, Caps Lock, copied, keyboard language and your mic, even when you are muted in Discord and other call apps |
| Focus timer | A drop of water next to the cursor that slowly empties |
| Scroll bead | The cursor stretches and a small bead rolls beside it |
| Zoom and grab | A magnifier over pictures you can zoom, and a hand over maps you can drag, in Chrome and Edge |
| Shake to find | Lost the cursor? Shake the mouse |
| Calm | It breathes when it rests, and fades away while a video plays | 
Light and dark 

One window with every option, and a small panel near the clock. Both follow Windows, or the look you choose. 

Install 

Download Glide_..._setup.exe from the latest release . 
Run it. It installs just for you and needs no administrator. 
Click the Glide icon near the clock for the small panel. For the app window, right-click the icon and choose Settings . 
Note 
Windows may say "Windows protected your PC", because the installer is not code-signed. Choose More info , then Run anyway . 

You need 64-bit Windows 10 or 11. The panel uses Microsoft Edge WebView2, which Windows 11 already has. 
Updates take one click: press Update in the panel. It installs over the old version and keeps your settings. 
Shortcuts 

| Keys | What they do |
|---|---|
| Ctrl + Alt + G | Glide on or off |
| Ctrl + Alt + + or - | Bigger or smaller |
| Ctrl + Alt + F | Start or stop the focus timer |
| Ctrl + Alt + M | Mute or unmute the microphone | 
You can switch off each of them, or all at once, in the app window under App . 
On some keyboards one of these types a letter or a common sign, such as AltGr + + for ] in Italian. Glide leaves that shortcut to your keyboard. Everything here except the microphone is also in the menu of the icon near the clock. 
Privacy 

Nothing about you leaves your PC. 
Microphone: Glide never listens to it. While an app uses it, Glide looks for that app's mute button, the way screen readers do, and reads only whether it is on. You can turn this off under Badges. 
Keyboard: the typing badge only knows that keys are being pressed, not which ones. Glide never reads what you copy. 
Screen: the glass looks at the screen around the cursor only to draw itself. Nothing is saved. 
Internet: once a day, and when you open the panel, Glide asks GitHub if there is a newer version. Only signed updates are accepted. You can turn this off under App. 
Good to know 

Why do some virus scanners flag Glide? On 31 December 2026, 3 of 70 scanners on VirusTotal flagged the 1.2.0 installer: Arctic Wolf, Bkav Pro and SecureAge. The others, including Microsoft, Kaspersky, Bitdefender and ESET, found nothing. See the report . 
I believe these are false alarms. Glide is new and not code-signed, and it does things that scanners are careful about: it replaces the Windows cursors, notices mouse and key presses, looks at the screen around the cursor, and can update itself. Privacy says what it does with each of them. 
You do not have to take my word for it. All the code is here, and you can build it yourself . To check that your download is the real one, run this in PowerShell, in the folder you saved it to: 
Get-FileHash .\Glide_ * _setup.exe 
It should show the same letters and numbers as the sha256 next to that file on its release page . Please keep your antivirus on, and download Glide only from this page. 
Does it show in screenshots, recordings and screen sharing? It shows in recordings and screen sharing, and stays out of screenshots. If you share just one window, choose One window in the app window under App. People then see a still Glide cursor, because an app window is recorded without anything on top of it. 
When do I see my normal cursor? In fullscreen games and over cursors made by other apps. 
Over the Start menu, snap layouts, a taskbar that hides itself and other Windows menus, Glide keeps its look but does not glide. Windows keeps those above normal apps like Glide. 
What if Glide crashes? Your normal cursor comes back. Glide runs as two processes, and the second one is there only for that. 
Does the muted badge work in my language? It knows the mute button in English and many other languages, but not every call app has been tested. If the badge does not show in yours, please open an issue and say what the button is called. 
Build it yourself 

You need Rust ( x86_64-pc-windows-gnu ), MinGW and NSIS. Then, in Git Bash: 
sh installer/build.sh 
The installer appears in release/ . 
What is in each file 
| File | What it holds |
|---|---|
| src/main.rs | The cursor program |
| src/glide.rs | The motion |
| src/shape.rs | Cursor outlines, the four materials and high contrast |
| src/fx.rs | Tail, clicks, scroll bead, badges and focus drop |
| src/overlay.rs | The see-through windows and the screen reader for the glass |
| src/mic.rs | Whether you are muted, in Windows or in a call |
| src/sense.rs | Browser cursors, typing, Caps Lock, language and copy signals, click sounds |
| src/settings.rs | Every setting |
| src/panel.rs , ui/panel.html | The panel near the clock and the app window |
| src/update.rs | Looking for, checking and installing updates |
| examples/art.rs | Draws the cursor pictures ( cargo run --release --example art ) |
| examples/icon.rs | Draws the app icon |
| design/readme.html | The banner, the cards and the button on this page | 
Report a problem · All releases · MIT licence 
The font is Onest, under the SIL Open Font License. 

About 
A mouse cursor for Windows that glides, made of liquid glass, metal, ink or clay. Built with Rust. 
Resources 
Readme 
MIT license 
Activity 

Stars 
190 stars 
Watchers 
3 watching 
Forks 
16 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
