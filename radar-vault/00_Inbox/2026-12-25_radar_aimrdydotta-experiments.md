---
confidence: low
created: 2026-12-25
published: '2026-12-24T06:10:45Z'
signal: stars 202
source: https://github.com/aimrdy/dotta-experiments
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# aimrdy/dotta-experiments

> Nguồn: https://github.com/aimrdy/dotta-experiments · 📅 2026-12-24T06:10:45Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
3 Commits 
3 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| skills/ dotta-experiments | skills/ dotta-experiments | skills/ dotta-experiments | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

dotta-experiments 

A Claude Code skill for hi-bit style: real 3D objects drawn as crisp, detailed pixel art. Say what you want, and Claude builds it as a real 3D model, looks at it from every side and fixes what is wrong. 
It comes with three finished ones to play with and to start from. 
Katana : cherry blossoms, light that runs along the steel, three looks (pixel, blocks, cel shaded) 

Pistol : sight, laser, lamp, silencer, five colour themes, and it comes apart into 80 pieces 

F-35 : in flight with two wingmen, missiles, flares, enemies, onboard cameras and pilots who talk 

Drag to turn, scroll to zoom. The pixels stay sharp at every size and in every movement. It runs in the browser with WebGPU and Three.js. 
Install 

The easy way: give Claude Code (or another agent) this link and say "install this skill". 
https://github.com/aimrdy/dotta-experiments 
By hand: copy the folder skills/dotta-experiments into ~/.claude/skills/ . 
As a plugin, typed into Claude Code: 
/plugin marketplace add aimrdy/dotta-experiments
/plugin install dotta-experiments@dotta-experiments 
Use 

Just ask: 
"Make me an ice sword like the katana" 
"Give the pistol a longer barrel and a green theme" 
"A pixel art helicopter that flies like the jet" 
The first time, Claude sets up a project with all three. The menu in the upper left corner changes between them. 
Want to look first, without an agent? Clone this repository, then: 
node skills/dotta-experiments/scripts/new-project.mjs my-project "My Project"
cd my-project
npm install
npm run dev 
and open http://localhost:5210 . 
You need 

Node 20.19 or newer 
Chrome or Edge with WebGPU 
For the optional Windows desktop app: Rust 
Tested on Windows. It should run on macOS and Linux too; if something breaks, please open an issue. 
Sounds 

The sounds are included. Metal, wood and cloth are recordings by Kenney (CC0), the rest is synthesised. The jet's pilots talk in speech bubbles; to give them voices of your own, see references/jet.md in the skill. 
License 

MIT . What you make with it is yours. 

About 
A Claude Code skill for hi-bit style: real 3D objects drawn as crisp pixel art. Comes with a katana, a pistol that comes apart and an F-35. WebGPU + Three.js. 
Topics 
claude-code claude-skill pixel-art threejs webgpu 
Resources 
Readme 
MIT license 
Activity 

Stars 
202 stars 
Watchers 
0 watching 
Forks 
5 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages