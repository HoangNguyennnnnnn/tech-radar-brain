---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/yasirnoori/unslop-dashboard
published: "2026-12-31T07:01:02Z"
signal: stars 310
---

# yasirnoori/unslop-dashboard

> Nguồn: https://github.com/yasirnoori/unslop-dashboard · 📅 2026-12-31T07:01:02Z

⭐ 310 (repo tạo 2026-12-31) · CSS — A Claude skill that turns a vibecoded dashboard into one that looks designed.

Branches Tags 

Open more actions menu 

Latest commit 

History 
2 Commits 
2 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| examples | examples | examples | | |
| images | images | images | | |
| unslop-dashboard | unslop-dashboard | unslop-dashboard | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Unslop Dashboard 

A Claude skill that turns a vibecoded dashboard into one that looks designed. 

I designed the Fintrack dashboard in Figma, then turned its rules into a skill: the spacing, colors, icons, type, cards and small charts. Give Claude your AI-made screen and it applies the same thinking to it. 

| Before | After |
|---|---| 
What it does 

It fixes one layer at a time, in this order: 
Space. One scale, one idea per card. 
Color. White surfaces, thin lines, one blue button. Color only where it means something. 
Icons. One set, one stroke. 
Type. Big numbers, quiet labels. 
Charts and details. Small charts, drawn from your real data. 
It also lists your content first and checks it at the end, so names, numbers and dates stay the same. 
Install 

Claude Code 
git clone https://github.com/yasirnoori/unslop-dashboard.git
mkdir -p ~ /.claude/skills
cp -r unslop-dashboard/unslop-dashboard ~ /.claude/skills/ 
Claude app: zip the inner unslop-dashboard folder and upload it where you manage your skills. 
Use it 

Share your code, a screenshot or a Figma frame and say: 
Unslop this dashboard. 
Redesign this admin panel with the unslop-dashboard skill. Keep all the data. 
Example on another product 

The skill is not only for finance. This is a delivery dashboard, made with the same files. Open examples/before.html and examples/after.html . 

| Before | After |
|---|---| 
What is inside 

unslop-dashboard/
├── SKILL.md the method, step by step
├── references/components.md every component and why it looks that way
└── assets/
├── unslop.css colors, type, spacing and ready components
└── charts.js three small charts, no dependencies 
Good to know 

Works best for product screens: dashboards, admin panels, boards. Not for marketing pages. 
Have a brand color? The skill keeps it and uses it in place of the blue. 
Fonts are Geist and Inter. Icons are the free Hugeicons set. All free to use. 
Some status colors are a little darker than in my Figma file, so small text is easier to read. 
Credits 

Designed by Yasir Noori . MIT license. 
Have a project in mind? Book a 15-minute call 

About 
A Claude skill that turns a vibecoded dashboard into one that looks designed. 
Resources 
Readme 
MIT license 
Activity 

Stars 
310 stars 
Watchers 
0 watching 
Forks 
13 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
