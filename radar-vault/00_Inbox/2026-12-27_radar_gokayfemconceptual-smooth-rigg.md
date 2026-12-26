---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/gokayfem/conceptual-smooth-rigging
published: "2026-12-25T21:45:04Z"
signal: stars 176
---

# gokayfem/conceptual-smooth-rigging

> Nguồn: https://github.com/gokayfem/conceptual-smooth-rigging · 📅 2026-12-25T21:45:04Z

⭐ 176 (repo tạo 2026-12-25) · Python — Blender rigging workflow, deformation checks and a worked orc parkour scene.

Branches Tags 

Open more actions menu 

Latest commit 

History 
6 Commits 
6 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| adapters | adapters | adapters | | |
| docs | docs | docs | | |
| examples/ orc | examples/ orc | examples/ orc | | |
| gallery | gallery | gallery | | |
| prompts | prompts | prompts | | |
| skills/ conceptual-smooth-rigging | skills/ conceptual-smooth-rigging | skills/ conceptual-smooth-rigging | | |
| tests | tests | tests | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| README.md | README.md | README.md | | |
| gemini-extension.json | gemini-extension.json | gemini-extension.json | | |
| prompt.md | prompt.md | prompt.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Conceptual Smooth Rigging — Blender animation for AI agents 

Use this skill to create a scene from a brief, turn a reference into editable motion, or repair a rig that loses its shape . It guides your agent through character modeling, movement, contact with scenery and checks across the whole action. 
Run this in your animation project with Node.js 22.20+ and Git installed. No GitHub sign-in is required. 
npx skills add gokayfem/conceptual-smooth-rigging 
Choose conceptual-smooth-rigging and your agent. Open a new chat in that project, attach a scene or give its path, and try this. 
Use $conceptual-smooth-rigging on runner.blend. The thigh seems to disappear when the camera turns during the landing. Check both legs through the whole run. Keep the feet planted, save a revised scene, and show me the same landing from two angles. 
Starting without a scene? Try the new scene prompt . Just want to see the result? Watch the demo or open the rig . Neither requires a skill installation. 
Install options · Gallery · Prompt library · Blender walkthrough · Skill guide · Downloads 
Rigging gallery 

Watch the full film with music · 3:42 · Download the scored MP4 
Click a study to open its guide, correction code or scene. These excerpts come from one performance. 

| Hand contact | Thigh width through a turn | Arm rotation |
|---|---|---|
| Seam repair | Landing from two angles | Finished run | 
Compare the turns yourself. Open gallery/studies.html in a browser from a local checkout. It pairs earlier and revised frames with prompts you can reuse. On GitHub, browse the illustrated review . 
Install 

The installer copies the skill, its guides and tools. To create or modify a Blender scene, your agent also needs access to the files and a local Blender executable. A chat-only assistant can review supplied images and draft instructions or scripts. 
Codex, Cursor and other supported agents can use the command above. Installation defaults to the current project. Add -g for all your projects. In Codex, type $conceptual-smooth-rigging to select it. 
Claude Code, Copilot and Gemini CLI have setup instructions and rules . The same guide includes templates for chat tools. 
Manual installation uses the skill ZIP . For Codex, extract it into your project's .agents/skills/ so the file is at .agents/skills/conceptual-smooth-rigging/SKILL.md . Keep its sibling folders. 
To browse the examples and install from a local copy, clone the library into a sibling folder from your animation project. 
git clone https://github.com/gokayfem/conceptual-smooth-rigging.git ../rigging-library
npx skills add ../rigging-library 
If you already have a checkout, pass its path to npx skills add . To check discovery, start a fresh chat and ask your agent to open the skill and name the first test it would run on your scene. 
Prompt library 

Pick a task, paste the prompt and replace the bracketed details. The general brief also works when you have several kinds of reference. 

| You have | Start here | First result to inspect |
|---|---|---|
| An idea and no assets | Create a scene | The hardest 4–8 seconds, rendered from two angles |
| Video, images or motion data | Build editable motion | A short matched performance with uncertain depth identified |
| A joint that pinches or twists | Repair a joint | The failing pose reproduced, then checked across the action |
| Feet sliding or hands missing a prop | Fit movement to the environment | Contact and clearance on the animated set |
| A rendered film or a finished scene | Review the performance | Timecoded findings, evidence and remaining uncertainty | 
Try the orc example 

Download Warrior.blend and open it in Blender 5.2.2. The editable rig plays without installing the skill or running a script. 
Jump to frame 1241 , then 2241 . Orbit the character while paused. Watch what the knee hides as you look along the thigh. Play the surrounding frames to see the hip crease under load. 
Run a three-pose check or rebuild from the earlier rig . The rebuild uses corrections fitted to this character and performance. 
Silent full study · 3:42 · Uninterrupted parkour · 0:40 · Before and after · 0:28 
All films are text-free 1080p60. The scored version adds instrumental music to the full study. The three downloads above are silent. The scene includes the 40-second action and its original audio strip. The film edit and overlays were made separately. Some hip armor still bends into the crease, and some underarm surfaces intersect. See the measurements and remaining defects . 
Inside the library 

| Folder | Use it for |
|---|---|
| skills/conceptual-smooth-rigging | Installable workflow, 18 reference guides, 14 scripts and bundled toolkits |
| prompts and adapters | Ready-to-use requests and agent setup |
| examples/orc | Blender builder, fitted data and comparison script |
| docs/review | Frame maps, stills and measurements from the full run |
| tests | Offline library checks with Python, NumPy and SciPy | 
Verify release files · Contribute · Changes 

About 
Blender rigging workflow, deformation checks and a worked orc parkour scene. 
Resources 
Readme 
Contributing 
Contributing 
Activity 

Stars 
176 stars 
Watchers 
2 watching 
Forks 
12 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
