---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/samyin999/busy-clawd
published: "2026-12-25T17:10:03Z"
signal: stars 150
---

# samyin999/busy-clawd

> Nguồn: https://github.com/samyin999/busy-clawd · 📅 2026-12-25T17:10:03Z

⭐ 150 (repo tạo 2026-12-25) · TypeScript — A small Clawd on the Claude desktop app's message box who acts out what Claude is doing

Branches Tags 

Open more actions menu 

Latest commit 

History 
27 Commits 
27 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| docs | docs | docs | | |
| hooks | hooks | hooks | | |
| types | types | types | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

busy-clawd 

A small Clawd who stands on the message box in the Claude desktop app and acts out what Claude is doing. Your colours, fonts and panels stay exactly as they are. 

His real size next to the message box. The pictures further down are enlarged. 
Fan-made. Not made, endorsed or supported by Anthropic. Clawd and the Claude logo belong to Anthropic. 
Install 

In the desktop app: click + next to the message box, then Plugins , then Add marketplace . Enter samyin999/busy-clawd , then choose Add plugin . 
From a command line: 
claude plugin install busy-clawd --marketplace samyin999/busy-clawd 
To update him , run these two, then restart Claude: 
claude plugin marketplace update busy-clawd
claude plugin update busy-clawd 
To remove him: claude plugin uninstall busy-clawd 
While Claude works 

| Your message arrives He thinks on his feet | Running a command A terminal | Editing a file Red line out, green line in |
|---|---|---|
| Reading or searching A highlighted line | Browsing the web Pages loading | Thinking partway through His work waits on the screen |
| Writing a reply A page filling up | Compacting the conversation Batch after batch, squashed flat | Finished Two small hops | 
Each response gets one of five computers at random, and he keeps it until the work is over, even if you interrupt. 
With subagents and other sessions 

| Running subagents A mini for each one, up to five | A subagent fails Its laptop gives out. If you stopped it, the screen just goes dark |
|---|---|
| Messaging a subagent A paper plane… | Messaging a subagent …or a call, taking turns |
| Messaging another session He hands over a letter and waits while it is read | Hearing from another session He reads it for as long as Claude does | 
The rest of the time 

| A command still running A small terminal stays on | No connection He keeps trying | Out of usage Nightcap and cocoa |
|---|---|---|
| Waiting for you One of 24 small idles, every 40 seconds or so | Five quiet minutes He falls asleep | You click him A smile and a wave. The minis do it too | 
See all 24 idles 
See the nine ways he turns up A different one each time a session starts, or is switched on again. The lift, the sprout and the parcel are rare. 

The wardrobe 

Right-click him and his wardrobe opens beside the chat. 

Teams dress all six of them at once: a pirate captain with his sailors, Dr Clawd with his nurses, a queen bee with her workers. There are 19. 
Sets are one team member's whole outfit, for whoever you pick at the top. 
Hats, clothes and accessories: about 120 of them, one of each kind at a time, for him or for any mini. Click something again to take it off. 
Favourites: put a look together, press the star, and it is one click away. 
They keep it on in all your sessions, and after a restart. 
Good to know 

Desktop app only: he appears in local sessions in the Code tab, not in the terminal or on mobile. 
He hides while Claude asks you something , because the app hides that spot. 
He is only there while a session is running. The app pauses sessions you leave idle, sooner when memory is low or many are open, and then takes every mod's drawing away. He is back with your next message, and climbs, drops or springs back into place. 
He keeps up: he finishes the movement he is in before the next thing, within about half a second. 
Narrow windows show fewer minis, and reduced motion keeps him still. 
He needs Claude Code 2.1.334 or newer. On an older one he just doesn't appear. Before 2.1.337 his wardrobe is a plain list, without pictures. 
Made and tested on Windows 11 with Claude Code 2.1.358. He is sharpest at 150% display scaling. 
The small print Subagents: he carries on with his own work beside them. While he only waits, his screen has a bar for each one, up to about 15. 
Messages to a subagent play for about three seconds, and then his work goes on from where it was. A letter is read for as long as Claude thinks, and for a second at least: one from another session by him, and one to another session by the Clawd on his screen. About a second after that his work is back. Only a message that went through is shown, and he puts it away early if something else comes up before a letter has changed hands, or if you interrupt. If several letters come at once, one is shown, and none while he is out of usage or compacting. If there is no room to see a mini, its face on his screen has to do. 
No connection shows from the second failed try in a row, or eight seconds after a single one. If Claude Code gives up, he stays at his desk for half a minute, as he does when you interrupt. 
The nightcap is only for a usage window of your account that is full. A limit that Claude Code doesn't report as a full window, such as one for a single model, looks like an interruption. 
The small terminal also covers commands that Claude Code moves to the background itself. It ends with a green tick, or a red cross if the command failed. If nothing has been heard of a command for two hours it goes dark, and it comes back after the next response if the command does still run. 
Compacting shows for /compact , for the compaction Claude Code does by itself, and for one a mod asks for, but not for a subagent's own. With something else to do he is off the laptop within about a second. 
On a very busy computer the app can lose his drawing, because it gives mods' drawings the lowest priority. He holds still while things are slow, and if he is lost he comes back by himself, a second or two later at first. 
Privacy 

He sees what kind of thing Claude is doing, never what you or Claude write. He opens no files, uses no network and has no dependencies. What he is doing now is kept in the session's own state. What he and his minis wear, your favourites, and which way he last turned up are the only things kept between sessions, in Claude Code's own store for mods. 
Exactly what he uses Mods run code with your permissions, so here is the whole list: 
the names of the tools Claude calls, and whether it is thinking, writing or using a tool. He follows only a few of them from start to finish: commands, subagents and messages to other sessions. The rest never pass through him, so they work exactly as they do without him 
when a response starts and ends, and whether you or a finished agent started it 
the ids and status of subagents, and how each one ended 
that a request to Claude failed and is being tried again, and what kind of error ended a response 
that a message is being sent or has arrived, and whether it is for one of Claude's own subagents: only the name it is sent to, whether it got there, and the first word of the note Claude Code puts around one that arrives are looked at, never what it says 
that the conversation is being compacted, and whether that worked, or that another one takes its place, such as after /clear 
how full your account's usage windows are, only after an error that says a limit was reached 
that the app lost his drawing, so that he can come back 
what you picked in the wardrobe. He saves the names of those things, and the number of the way he last turned up, and looks up nothing else 
the ids of commands running in the background, and whether each one finished, failed or was stopped. When one ends, Claude Code writes itself a note, and only the id and the status at the top of it are looked at 
Working on him 

claude --plugin-dir . # try your copy
claude plugin validate .
claude plugin test . 

| File | What's in it |
|---|---|
| hooks/register.tsx | follows the session and places him on the message box |
| hooks/acts.ts | which tool gets which screen |
| hooks/motion.ts | timing, movement and blinking |
| hooks/scenes.ts | the computers, screens, helpers and celebration |
| hooks/cases.ts | no connection, out of usage, a subagent that fails, a command left running, compacting |
| hooks/mail.ts | the planes, calls and letters |
| hooks/post.ts | when a message is played, and what cuts it short |
| hooks/idles.ts | the 24 idles |
| hooks/arrivals.ts | the nine ways he turns up |
| hooks/pixels.ts | colours, sizes and drawing |
| hooks/clicks.ts | how he and the minis answer a click |
| hooks/wardrobe.ts | everything there is to wear, and how it goes on him |
| hooks/costumes.ts | the hats, clothes and accessories themselves |
| hooks/crews.ts | who wears what in each team |
| hooks/minis.ts | how it all looks on a mini |
| hooks/closet.ts | what everyone has on, and keeping it |
| hooks/window.tsx | the wardrobe's window |
| hooks/clawd.tsx | draws each frame and hears clicks | 
Licence 

The code is MIT . That doesn't cover the Clawd character or the Claude logo, which are Anthropic's. 

About 
A small Clawd on the Claude desktop app's message box who acts out what Claude is doing 
Resources 
Readme 
MIT license 
Activity 

Stars 
150 stars 
Watchers 
0 watching 
Forks 
11 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
