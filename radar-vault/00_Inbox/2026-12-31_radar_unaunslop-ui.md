---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/una/unslop-ui
published: "2026-12-29T16:27:21Z"
signal: stars 196
---

# una/unslop-ui

> Nguồn: https://github.com/una/unslop-ui · 📅 2026-12-29T16:27:21Z

⭐ 196 (repo tạo 2026-12-29) — A skill with 50 checks for finding and fixing what makes an interface look AI-generated

Branches Tags 

Open more actions menu 

Latest commit 

History 
2 Commits 
2 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| skills/ unslop-ui | skills/ unslop-ui | skills/ unslop-ui | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

unslop-ui 

A skill for coding agents that finds and fixes 50 habits that make an interface look AI-generated: decoration with no meaning, hyped copy, vague errors, competing buttons, uneven alignment, needless toasts and more. 
Each check says what to look for, what to do instead, and when to leave it alone. 
Install 

For Claude Code, Cursor, Codex and other agents (needs Node.js): 
npx skills add una/unslop-ui -g 
Leave out -g to add it to the current project only. 
Or as a Claude Code plugin. Type these inside Claude Code, one at a time: 
/plugin marketplace add una/unslop-ui 
/plugin install unslop-ui@unslop-ui 
Or copy skills/unslop-ui/SKILL.md to ~/.claude/skills/unslop-ui/SKILL.md . 
Use 

Ask for it in your own words, such as "unslop the settings page", or type /unslop-ui . If you installed the plugin, the command is /unslop-ui:unslop-ui . 
The agent opens your screens, measures them, fixes what it finds, and reports what it changed and what it left alone. It keeps colors, layouts and wording you chose on purpose. 
Update 

npx skills update unslop-ui 
For the plugin, type /plugin , open Marketplaces, and turn on auto-update for unslop-ui. 
Credit 

The checks are based on gokhan 's video series "How to unslop your UI", parts 1 , 2 , 3 , 4 and 5 . The wording, grouping and exceptions were written for this skill. 
License 

MIT 

About 
A skill with 50 checks for finding and fixing what makes an interface look AI-generated 
Resources 
Readme 
MIT license 
Activity 

Stars 
196 stars 
Watchers 
2 watching 
Forks 
7 forks 

Report repository 

Releases 

Packages 

Contributors
