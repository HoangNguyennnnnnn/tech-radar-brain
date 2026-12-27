---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/SiddDevZ/launch-video-skill
published: "2026-12-26T12:53:40Z"
signal: stars 155
---

# SiddDevZ/launch-video-skill

> Nguồn: https://github.com/SiddDevZ/launch-video-skill · 📅 2026-12-26T12:53:40Z

⭐ 155 (repo tạo 2026-12-26) · JavaScript — A skill that makes a cool launch video for your product. The logo stays still, everything else cuts around it.

Branches Tags 

Open more actions menu 

Latest commit 

History 
3 Commits 
3 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| demo | demo | demo | | |
| skills/ launch-video | skills/ launch-video | skills/ launch-video | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

launch video 

A skill for Claude Code (and other agents that read skills) that makes a 7 second launch video for your product. Your logo sits dead centre and never moves. Everything around it hard-cuts, one dry tick per cut, and it ends on your name. 
It asks about your brand and your taste first, draws things from your world, and deals a different film every time. 
Install 

npx skills add SiddDevZ/launch-video-skill 
Or copy skills/launch-video into ~/.claude/skills/ . 
You need Node 20 or newer, Google Chrome and ffmpeg. The agent installs one small package ( playwright-core ) the first time. 
Use 

make a launch video for my product, here's the site and the logo 
It will ask a few questions in one go, build a set of pictures and scenes that are only yours, show you two or three different deals, and render the one you pick to mp4 with sound. 
After that, just talk: "shot 7 is boring", "less busy at the start", "another one but louder", "now a vertical one", "put this song under it". 
It also comes with a taste guide : colour, type, pictures, rhythm, sound, and how to tell a good film from a cheap one. 
What changes every time 

colours : only yours, yours plus one spark, a riot, or mostly ink 
print : ordered dots, halftone, engraved lines, pixels, stencil, flat 
shape , rhythm , ending , sound (seven ticks, all made from scratch, no samples) 
which scenes : 64 stock scenes and 4 endings, plus the ones it writes for your brand 
look : start from seedpacket , timetable , flyer , toybox , broadsheet , fieldguide , arcade or matchbox , or from nothing 
--seed brings any film back exactly. 
Demo 

demo/film.mp4 was made with this skill, for a surf forecast that does not exist. Everything used to build it is in the same folder. 

By hand 

node skills/launch-video/scripts/film.mjs 
prints every command. 
MIT 

About 
A skill that makes a cool launch video for your product. The logo stays still, everything else cuts around it. 
Resources 
Readme 
MIT license 
Activity 

Stars 
155 stars 
Watchers 
1 watching 
Forks 
6 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
