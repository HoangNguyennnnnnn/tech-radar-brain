---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Sstobo/bloodlathe
published: "2026-12-30T17:38:56Z"
signal: stars 247
---

# Sstobo/bloodlathe

> Nguồn: https://github.com/Sstobo/bloodlathe · 📅 2026-12-30T17:38:56Z

⭐ 247 (repo tạo 2026-12-30) · JavaScript — A Blood language pipeline that converts images to 3d models with skeletons and procedural animation. Run by your Claude Code or Codex agent.

Branches Tags 

Open more actions menu 

Latest commit 

History 
100 Commits 
100 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .agents/ skills | .agents/ skills | .agents/ skills | | |
| .claude/ skills | .claude/ skills | .claude/ skills | | |
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| docs | docs | docs | | |
| engine | engine | engine | | |
| library/ parts | library/ parts | library/ parts | | |
| stage | stage | stage | | |
| studio | studio | studio | | |
| testing | testing | testing | | |
| tools | tools | tools | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| THIRD-PARTY.md | THIRD-PARTY.md | THIRD-PARTY.md | | |
| bloodlathe | bloodlathe | bloodlathe | | |
| fight-preview.mp4 | fight-preview.mp4 | fight-preview.mp4 | | |
| fight-preview.webp | fight-preview.webp | fight-preview.webp | | |
| film.mp4 | film.mp4 | film.mp4 | | |
| film.webp | film.webp | film.webp | | |
| fish-engineer.jpg | fish-engineer.jpg | fish-engineer.jpg | | |
| models.jpg | models.jpg | models.jpg | | |
| package.lock | package.lock | package.lock | | |
| workspace.blood | workspace.blood | workspace.blood | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Bloodlathe 

AI game design in the Blood language. One picture in, a walking 3D character or creature out, ready for your game. Built to be run by your coding agent. 
Requirements and setup · For agents · How it works · In your game · Troubleshooting · Coming up · Changelog 
Important 
This is an early trial and it changes fast. Things will break, probably because I broke them. Fork it, split off your own branch and do whatever you want with it. If you need it to stay still, stay on a commit that works for you. 

▶ Watch the film (1 minute, with sound) 
You say what should be in your game, and your agent makes it. Bloodlathe is the part that makes its characters, creatures and props: shaped, painted, on bones and moving. The tools are written in Blood, so your agent can read them, change them and build new ones beside them. Only the stage, the page that shows a finished model, comes ready-built, without its full source. 
Get started 

We suggest Codex . It also makes the drawings , on your ChatGPT plan. Claude Code or another agent? Just ask it to set Bloodlathe up for you. 
Either way, give it a picture of your character and paste this: 
Set up Bloodlathe from https://github.com/Sstobo/bloodlathe, read its AGENTS.md, and turn this picture into a 3D character. 
Or set it up yourself, on a Mac , on Linux or, as an experiment, on Windows . 
Then AGENTS.md takes you from picture to character: people, monsters, animals, dinosaurs, sharks, hydras, snakes and centipedes , and cars, ships and buildings . When it is done, it stands in the stage, a page in your browser: turn it, play its moves, hit it with a meteor. Beasts also come out knowing how to attack . The file itself is a .glb , which any glTF viewer opens. 
How it works 

The picture, the drawings made from it, and the finished model. Magenta marks where the eyes go in. 
flowchart LR
A([Your<br>picture]) --> B[<b>Your agent</b><br>describes it]
B --> C[<b>Image maker</b><br>draws it from<br>eight sides]
C --> D[<b>Bloodlathe</b><br>carves, paints,<br>adds bones]
D --> E([character<br>.glb]) 

Loading 
An image maker is good at drawing one character from many sides, and bad at 3D. So it only draws. Ordinary code does the 3D, the way a lathe cuts a shape from its outline. 
No 3D AI model and no graphics card. The same drawings give the same model, on a Mac or a small Linux machine. 
Ready to move. The .glb has bones and recorded moves, plus a walk worked out from the character's own weight. 
Only to test with? ./bloodlathe fast NAME "who it is" makes a model that moves from a line of words and one drawing, in a minute or two. 
Quick first. Four or five drawings and a build of one to three minutes give you a model that moves. A finer pass comes after, only if you want it. 
Every step 
System requirements and setup 

| Mac | Apple silicon, M1 or newer, with macOS 15 or newer |
|---|---|
| Linux | Ubuntu 24.04 or newer, or Debian 13, on ARM, or on Intel or AMD: Core from 2013 on (4th generation), or any Ryzen |
| Windows | Experimental. Windows 11, or Windows 10 version 2004 or newer, with Ubuntu inside it through WSL 2. It doesn't run in Windows itself |
| Memory | 8 GB for the quick first model, 16 GB for the finer passes. On Windows, WSL gets half of what the PC has unless you change that |
| Disk | About 5 GB free |
| Graphics card | None needed to build. The page that shows the model wants a current Chrome, Edge or Safari |
| Tools | Node 22 or newer, and Clang 16 or newer. The steps below install them |
| A coding agent | Codex is our suggestion. Claude Code or any other that can run commands and look at pictures works too. It answers questions about your picture and judges the results |
| An image maker | One that takes your picture as a reference and follows long instructions. 4 or 5 pictures for a quick character. The finer passes take about 6 more each. What it must be able to do | 
Let your agent do it 

On any of the three, paste this into your agent. If something in the steps doesn't fit your computer, it can usually work it out: 
Set up https://github.com/Sstobo/bloodlathe on this computer. Follow "System requirements and setup" in its README for my system. On Windows, do everything inside Ubuntu in WSL. Tell me when I have to do something myself, and fix what goes wrong. Then read AGENTS.md and ask me for a picture. 
Mac 

Install Node , and Apple's compiler with xcode-select --install . Then: 
git clone https://github.com/Sstobo/bloodlathe && cd bloodlathe
./bloodlathe setup 
Linux 

On Ubuntu 26.04: 
sudo apt update && sudo apt install -y git curl clang lld nodejs
git clone https://github.com/Sstobo/bloodlathe && cd bloodlathe
./bloodlathe setup 
The Node that comes with Ubuntu 24.04 and Debian 13 is too old. There, run this after the first line: 
curl -fsSL https://deb.nodesource.com/setup_24.x | sudo -E bash - && sudo apt install -y nodejs 
Other distributions should work with the same programs from their own package manager. Nobody has tried them yet. 
Windows (experimental) 

These are the suggested steps: 
Open PowerShell as administrator, run wsl --install , and restart the PC. 
Open Ubuntu from the Start menu and choose a name and a password. 
In that Ubuntu window, follow the Linux steps. Stay in the Linux home folder, where the window opens, not under /mnt/c : a copy made by Git for Windows can break the scripts. 
Run your coding agent inside Ubuntu too. 
When a model is done, open the address it prints, http://localhost:4170 , in Chrome or Edge on Windows, and leave the Ubuntu window open. To get at the files, run explorer.exe out in the bloodlathe folder. 
The drawings 

Bloodlathe can order the drawings by itself on your ChatGPT plan, without an API key: 
Mac: install the ChatGPT app and sign in. 
Linux and WSL (not tried with a real drawing yet): install Codex with curl -fsSL https://chatgpt.com/codex/install.sh | sh , run codex and sign in with ChatGPT. On Windows this has to happen inside Ubuntu, because the ChatGPT app for Windows isn't found from there. 
With any other image maker, your agent gets the exact words for each drawing. 
What has been tried 

| | Setup and a build | Drawings ordered by itself |
|---|---|---|
| Mac | Yes, with real characters | Yes |
| Linux | Yes, from nothing on Ubuntu 26.04 and 24.04 and Debian 13, with a simple test drawing. On Ubuntu 24.04 also with a real character | Not yet |
| Windows, in WSL | Yes, from nothing on one Windows Server machine with Ubuntu 26.04, with a simple test drawing. Not yet on somebody's own Windows 10 or 11 PC | Not yet | 
Something doesn't work? Tell us in an issue , with your system and the last lines it printed. 
Docs 

| AGENTS.md | From picture to character, step by step |
|---|---|
| How it works | What each step does and what it leaves behind |
| Working notes | What went wrong on real characters, why, and what cured it |
| Drawings | Which image maker, which drawings, and how to tell a good one |
| A character's files | Hats, robes, hair, tools, hands, eyes |
| Creatures | Animals, hydras, snakes, centipedes, wings and other bodies that aren't a person's |
| Movement | Ready-made moves, and a walk of its own |
| Props | Barrels, chests and other things without bones |
| In your game | What is in the .glb , bones and moves |
| Troubleshooting | What goes wrong, and what to do | 
Blood 

Blood is the language under all of this. setup installs it. The tools are Blood programs, and so are the parts a game can take over as they are: 

| testing/limbs | Bodies on any number of legs that walk live, on any ground |
|---|---|
| testing/limbs/heads | One attack brain for any beast with heads |
| testing/limbs/slither | Any snake, slithering by the grip of its belly |
| engine/physics/cloth | Robes and long hair |
| engine/play/moves | Moves, necks, and a walk worked out from the body's weight | 
They draw nothing, and compile to native code or to WebAssembly for the browser. The models themselves are plain .glb files for any engine. 
Coming up 

Next, and it may change: 
Fights seen live. The stage in your browser plays every move on the spot. It should follow the path of an attack and go smoothly from one move to the next, as a game can now. 
The picture at the top, made again with nothing but this repository. The deep-sea creature's eyes and the lava giant's feet still needed a few lines of code of their own. 
Not tried enough yet: image makers other than ChatGPT, and sharpen with freshly made drawings. If you try them, tell us in an issue how it went. 
Changelog 

The latest big things. Everything that changed , newest first. 
Blow it up, and it comes apart into its own heads, limbs and chunks, whatever it is. Every build makes the pieces. For one you have: ./bloodlathe explode NAME . More 

Fights that fit the fighter. What a character holds stays above the floor and goes round the body, feet stand or step in place of sliding, and a heavy weapon is swung heavily. A game can go from one move to the next without skating. Build yours again. What a game has to do 
Left: before. Right: now. ▶ Watch it (8 seconds, no sound). Recorded move by Quaternius , CC0. 

A model to test with, in about a minute. ./bloodlathe fast NAME "who it is" needs no picture, only your words and one drawing. More 

Linux and, as an experiment, Windows. What you need and how to set it up 

Dinosaurs, sharks, fish and snakes, each with moves of its own. More 

Animals bite. They get a jaw and teeth, and snap when they attack. More 

Closer still. ./bloodlathe closer NAME has a person's chest, back, belt, knees and shoulders drawn from twice as near. More 

Ready for crowds. ./bloodlathe far NAME makes a light body and snapshots for far away. More 

Issues and licence 

Bugs and ideas are welcome as issues, and changes as pull requests. Bloodlathe is made here, in this repository. 
MIT . What comes from others keeps its own licence: THIRD-PARTY.md . 

About 
A Blood language pipeline that converts images to 3d models with skeletons and procedural animation. Run by your Claude Code or Codex agent. 
Resources 
Readme 
MIT license 
Activity 

Stars 
247 stars 
Watchers 
2 watching 
Forks 
29 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
