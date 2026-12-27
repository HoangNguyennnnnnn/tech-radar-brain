---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/JacksonDam/32Silicon
published: "2026-12-26T02:19:11Z"
signal: stars 150
---

# JacksonDam/32Silicon

> Nguồn: https://github.com/JacksonDam/32Silicon · 📅 2026-12-26T02:19:11Z

⭐ 150 (repo tạo 2026-12-26) · C — Run 32-bit Intel Mac apps and games on Apple silicon, without Rosetta. Breakthrough performance and rapidly improving compatibility.

Branches Tags 

Open more actions menu 

Latest commit 

History 
82 Commits 
82 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| app | app | app | | |
| docs | docs | docs | | |
| runtime | runtime | runtime | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE.md | LICENSE.md | LICENSE.md | | |
| Makefile | Makefile | Makefile | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| THIRD-PARTY.md | THIRD-PARTY.md | THIRD-PARTY.md | | |
| install.sh | install.sh | install.sh | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

32Silicon.mp4 In 2019, macOS stopped running 32-bit programs, and a large part of Mac gaming history stopped with it. 32Silicon runs those programs again on today's Macs. It takes the Intel Mac version you already own, from Steam or from an old disk, and runs it on Apple silicon without Rosetta, without Wine and without changing the program itself. 
For any program. 32Silicon rebuilds the 32-bit side of macOS instead of adapting one game at a time. 
Native. The program's code is translated to arm64 while it runs, and its OpenGL is drawn with Metal. Nothing depends on Rosetta, which Apple is winding down. 
Works with Steam. Patched games start from Steam as before, with your saves, and Restore undoes the patch. 
Install , Speed , What runs , How it works , Other ways to run old games , Known limits 
Install 

You need a Mac with Apple silicon (provisional Intel support) and macOS 14 or later. So far 32Silicon has been built and tested on macOS 27 only; reports from older versions are welcome. 
Download the app 

Download 32Silicon.app.zip from the latest release , unzip it and move 32Silicon to your Applications folder. 
The app is not yet notarized, so you will need to allow it to run the first time: open it once, then go to System Settings → Privacy & Security , scroll down and click Open Anyway . 
Or build it yourself 

An app that you build on your own Mac opens without that step. You need about 1 GB of free space. 
git clone https://github.com/JacksonDam/32Silicon.git
cd 32Silicon
./install.sh 
install.sh checks your Mac, installs Apple's Command Line Tools if they are missing, downloads the open-source libraries it needs, builds 32Silicon and puts it in your Applications folder. The first build takes about 5 minutes on an M4. ./install.sh --check only tells you what is missing. SECURITY.md lists everything it changes on your Mac. 
Use it 

Open 32Silicon: 
Steam Games lists the 32-bit Mac games in your Steam library. Choose some and press Patch . Steam must be running when you play. 
Apps takes any 32-bit app, or a .zip or .dmg that contains one, tells you whether it uses functions that 32Silicon does not have, and makes a copy that opens like any other app. 
Installers unpacks old installer packages that refuse to run on this Mac. 
If a program does not work, choose Save Diagnostics… in the 32Silicon menu and attach the file to an issue. Nothing is sent by itself. 
Speed 

Large games: 2.1 to 3.3 times the frame rate of the fastest other version that ran, with less than half of the processor time for each frame. 
PopCap games: 32Silicon holds each game's own limit, 100 frames per second or 30 in Feeding Frenzy. It uses 1.3 to 1.7 times less processor time than PopSilicon with Rosetta, and nearly 4 times less in Plants vs. Zombies, where PopSilicon falls to 31 frames per second. 
Where others are ahead: the rewritten PvZ-Portable needs about half the processor time of 32Silicon. The Windows version of Portal 2 needs less than half the memory. Five of the PopCap games need 10 to 30% more memory than with PopSilicon. 
Two Windows versions are missing from the charts. DiRT 3 needed several seconds for each frame of its race under Wine on this Mac, and the copy protection of GRID 2 does not start there. 
What runs 

32Silicon is tested and measured with these 16 games: 

| Valve | Portal, Portal 2 |
|---|---|
| 2K and Aspyr | BioShock Infinite |
| Feral Interactive | DiRT 3, GRID 2 |
| Bossa Studios | Surgeon Simulator 2013 |
| PopCap | Bejeweled 2, Bejeweled 3, Bookworm Deluxe, Chuzzle Deluxe, Feeding Frenzy, Peggle, Peggle Nights, Plants vs. Zombies, Zuma Deluxe, Zuma's Revenge | 
More games by Valve run too: Counter-Strike, Condition Zero and its Deleted Scenes, Counter-Strike: Source, Day of Defeat, Day of Defeat: Source, Deathmatch Classic, Half-Life, Blue Shift, Opposing Force, Half-Life: Source, Half-Life Deathmatch: Source, Half-Life 2, Episode One, Episode Two, Lost Coast, Half-Life 2: Deathmatch, Left 4 Dead, Left 4 Dead 2, Ricochet, Team Fortress Classic and Team Fortress 2. 
Four of them need an older build, because the current one does not start on any Mac. In Steam, open the game's Properties and choose this under Betas, then patch the game: 
previous_build for Counter-Strike: Source, Day of Defeat: Source and Half-Life Deathmatch: Source 
steam_legacy for Half-Life 2: Deathmatch 
Steam has no Play button for these four on a Mac. Start them in Terminal, for example Counter-Strike: Source: 
cd ~/Library/Application\ Support/Steam/steamapps/common/Counter-Strike\ Source
SteamAppId=240 ./hl2.sh -steam -game cstrike 
For the others, use 300 and dod , 320 and hl2mp , or 360 and hl1mp , in the game's own folder. 
Apps and free games that also start and work include Firefox 45, iMovie HD 6, QuickTime Player 7, Angry Birds, VLC 1.1, Adium 1.4, DOSBox 0.74, ScummVM, Battle for Wesnoth 1.8, SuperTuxKart 0.6, Neverball, Nexuiz, Sauerbraten and AssaultCube. 
Many others should run, because they use the same parts of macOS. 32Silicon has not been tried with most of them. 
How it works 

A 32-bit program needs two things that macOS no longer has: something that runs its code, and 32-bit versions of the system libraries it calls. 
Code. A translator turns i386 code, including x87, MMX and SSE, into arm64 while the program runs. An interpreter does what the translator leaves out. Both are checked against 900,000 random instruction sequences, whose correct results were recorded with Rosetta. 
System functions. 32Silicon supplies about 18,900 functions of the 10.6 system. Most exist in macOS today and only need their numbers, structures, objects and callbacks converted. The rest, such as QuickTime, QuickDraw, the Carbon toolbox and the Sound Manager, are written again from Apple's public documentation. 
Graphics. OpenGL is drawn with Metal by 32Silicon's own implementation. 
Checking. More than 700 test programs also ran on a real Mac OS X 10.7.5, and 95% of the results they print are the same. Every other result has a reason . 
32Silicon is written under clean-room rules : Apple's code must not be disassembled, and what it does is learned from documentation and from running programs. 
Other ways to run old games 

Each has its strengths: 

| | Good at | Costs |
|---|---|---|
| 32Silicon | Original Mac programs, many of them, no Rosetta | A function that is missing or behaves differently can break a program |
| Rosetta wrapper , such as PopSilicon | Runs the game’s code exactly as an Intel Mac would | Needs Rosetta; each game needs work of its own |
| mac32 | Counter-Strike, Half-Life and other games by Valve, with a ready-made setup for Counter-Strike 1.6 | Needs Rosetta; Counter-Strike: Source and Team Fortress 2 need files copied by hand |
| Game-specific launcher , such as DiRT 3 Launcher | Extras for that game, such as modern controllers | Needs Rosetta; one game |
| Recompilation , such as bioshock-infinite-recomp and portal2-recomp | Native code, can go to other devices such as the iPhone | This approach needs the user to reobtain recomps for each game and recomps are not always well optimised despite being native code |
| Rewrite , such as PvZ-Portable | Native, open to changes, runs almost anywhere | Some rewrites may not have full parity with the original game |
| Wine , with DXMT or Apple's Game Porting Toolkit | Windows programs, a much larger library | Needs Rosetta and the Windows version, and used the most processor time in our tests |
| AArchX | 64-bit Intel programs too, no Rosetta | Fewer old games so far: in our test of version 1.0.7, 14 of the 16 games above did not get as far as playing, and the other two were not tested to the end | 
Known limits 

PowerPC programs do not run. Neither do 64-bit Intel programs, which is what Rosetta is for. 
Programs that need their own kernel extension, such as some copy protection, do not run. 
Controller support is hit and miss. 
Online play on servers with Valve's anti-cheat (VAC) has not been tried. For most of Valve's games, 32Silicon only changes the script that starts the game, not its program or libraries. Valve hasn't said how VAC treats translated games, and a VAC ban is permanent. To stay off protected servers, add -insecure to the game's launch options in Steam. 
32Silicon also builds on Intel Macs, where it runs the program's code directly on the processor. That version is tested far less. 
You need your own copy of every program. 32Silicon contains none and does not remove the ownership check of Steam games. 
Documentation 

docs explains the parts in detail. Good places to start: 
Running programs from Terminal, and every setting 
Building, testing and the tools 
Architecture and performance 
Fixes for bugs in particular games 
Licence 

MIT . The projects that the build downloads keep their own licences, listed in THIRD-PARTY.md . To report a security problem, see SECURITY.md . 
32Silicon is not made or endorsed by Apple, Valve or the makers of the programs named here. 

About 
Run 32-bit Intel Mac apps and games on Apple silicon, without Rosetta. Breakthrough performance and rapidly improving compatibility. 
Resources 
Readme 
MIT license 
Security policy 
Security policy 
Activity 

Stars 
150 stars 
Watchers 
0 watching 
Forks 
5 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
