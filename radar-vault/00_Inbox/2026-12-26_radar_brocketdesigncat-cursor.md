---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/brocketdesign/cat-cursor
published: "2026-12-25T02:53:11Z"
signal: stars 326
---

# brocketdesign/cat-cursor

> Nguồn: https://github.com/brocketdesign/cat-cursor · 📅 2026-12-25T02:53:11Z

⭐ 326 (repo tạo 2026-12-25) · Swift · chủ đề: cat, cursor, macos, menubar-app, swift — Your Mac's pointer, replaced by an animated cat (or fox, or bunny). Make your own style.

Branches Tags 

Open more actions menu 

Latest commit 

History 
16 Commits 
16 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| Sounds | Sounds | Sounds | | |
| Sources | Sources | Sources | | |
| docs | docs | docs | | |
| promo | promo | promo | | |
| windows | windows | windows | | |
| .gitignore | .gitignore | .gitignore | | |
| README.md | README.md | README.md | | |
| build.sh | build.sh | build.sh | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Cat Cursor 

Your mouse pointer, replaced by a little cat that runs after your mouse. Or a fox. Or a bunny. 

Download for Mac · macOS 14 or later, Apple Silicon and Intel 
Download for Windows · Windows 10 or 11, new and a little less tested 
Watch the video 
Install on a Mac 

Download and open the zip, then drag Cat Cursor to your Applications folder. 
Open it. macOS blocks it the first time, because the app isn't registered with Apple (that needs a paid developer account). 
Go to System Settings > Privacy & Security , scroll down and click Open Anyway . You only do this once. 
Install on Windows 

Download the zip, right-click it and choose Extract All . 
Open Cat Cursor.exe . Windows shows a blue warning, because the app isn't signed (that needs a paid certificate). Click More info > Run anyway . 
There is nothing else to install. The cat's icon sits next to the clock, and Control-Alt-Shift-C turns it on or off. To remove the app, quit it from that icon and delete the file. 
Turning it off 

The app asks for no permissions and never goes online. On a Mac, to turn the cat off, press Control-Option-Command-C or use its menu bar icon. Quitting brings your normal arrow back. 
What it does 

Clicks, scrolling, purring and dizzy falls have soft sound effects, and each animal has its own voice. Turn them on or off in the app's icon menu, or set the volume in the Cursor tab. 
It also has a ball of yarn you can throw around the screen (in the same menu). 
12 characters 

6 superheroes (Mac only for now) 

Move fast or click to see their powers: lightning, fire, ice, earthquakes, shadow smoke and stars. They're at the end of the Styles row. You can also give a cape, a hero suit or a power to your own characters. 
Watch them in action 
Make your own 

Change the colours, pattern, eyes, ears, tail and accessories, use any emoji or your own picture, or press Surprise me . The app's icons change to match. 

Build it yourself 

./build.sh builds the app, zips it and installs it in ~/Applications . It needs Xcode's command line tools and nothing else. 

| File | What's in it |
|---|---|
| Pose.swift | The moves |
| Rig.swift | The bones |
| Renderer.swift | The GPU drawing |
| Follower.swift | Reactions to the mouse |
| Style.swift | The built-in characters |
| Powers.swift | The superheroes' powers | 
The Windows version is in windows/ (C#, no extra packages). dotnet build windows makes it on a Windows PC, and GitHub builds and tests every change. 
On a Mac, your own styles are saved in ~/Library/Application Support/Cat Cursor/styles.json . CATCURSOR_DIR=$(mktemp -d) "build/Cat Cursor.app/Contents/MacOS/CatCursor" --logictest runs the checks without moving your pointer. promo/ draws the video and pictures, and promo/sound.py makes every sound and the music. 
Inspired by the "Cat cursor" concept by bitan paul (@bitan_builds) . All code and drawings here were made from scratch. 

About 
Your Mac's pointer, replaced by an animated cat (or fox, or bunny). Make your own style. 
Topics 
cat cursor macos menubar-app swift 
Resources 
Readme 
Activity 

Stars 
326 stars 
Watchers 
0 watching 
Forks 
70 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
