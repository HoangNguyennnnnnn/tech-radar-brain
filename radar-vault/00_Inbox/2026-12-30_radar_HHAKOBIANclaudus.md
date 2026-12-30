---
confidence: low
created: 2026-12-30
published: '2026-12-28T13:41:45Z'
signal: stars 309
source: https://github.com/HHAKOBIAN/claudus
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# HHAKOBIAN/claudus

> Nguồn: https://github.com/HHAKOBIAN/claudus · 📅 2026-12-28T13:41:45Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
47 Commits 
47 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| build | build | build | | |
| catalog | catalog | catalog | | |
| docs | docs | docs | | |
| examples/ extensions | examples/ extensions | examples/ extensions | | |
| licenses | licenses | licenses | | |
| scripts | scripts | scripts | | |
| src | src | src | | |
| test | test | test | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| electron.vite.config.ts | electron.vite.config.ts | electron.vite.config.ts | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| vitest.config.ts | vitest.config.ts | vitest.config.ts | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Claudus 

A desktop editor for Claude Code. See what Claude Code does, and work faster with it: follow each step, agent and subagent, check every change, answer questions right away, and start the next task meanwhile. Claudus is a free, open-source app with a graphical interface (GUI) for Claude Code on macOS, Windows and Linux. 

Early version (0.1). Claudus runs the Claude Code you already have. It is an independent project, not made or endorsed by Anthropic. 
Install 

You need git and Claude Code . If Claude Code is missing, the setup guide installs it with Anthropic's own installer. On Windows, it must be the native install ( claude.exe ). 
Download the file for your system from the latest release : 

| System | File |
|---|---|
| Mac with an M chip | Claudus-mac-arm64.dmg |
| Mac with an Intel chip | Claudus-mac-x64.dmg |
| Windows | Claudus-windows-setup.exe |
| Debian, Ubuntu | Claudus-linux-amd64.deb (ARM: Claudus-linux-arm64.deb ) |
| Other Linux | Claudus-linux-x86_64.AppImage (ARM: Claudus-linux-arm64.AppImage ) | 
The first time you open it: 
Mac: macOS asks whether you want to open an app from the internet. Choose Open . Claudus is signed by HAKOBI-TECH LTD and checked by Apple. 
Windows: the installer is not signed yet, so Windows shows a warning. Choose More info , then Run anyway . 
SHA256SUMS in the release lets you check that a download is complete and unchanged. 
Setup guide 

A new install starts with a short guide: get Claude Code and sign in, pick the look, choose where files open, which browser links open in and how chats work, add tools and skills, and open your project. Every step has a choice already, so you can skip any of them. 
At the end it offers to let Claude check how you use it. That runs Claude Code's /doctor in a new chat, which looks at your setup, says what you could do better, and asks before it changes anything. The guide can be opened again from Settings or Help , and everything in it can be changed there too. 
Updates 

When there is a newer version, a button for it appears at the top of the window. Click Update , and after the download Restart to update . Your agents keep working meanwhile. On Debian and Ubuntu, the system asks for your password, because it installs a package. 
Claudus asks GitHub for the newest version when it starts and every six hours. You can turn that off in the settings, and look yourself with Check for Updates… in the menu. Nothing is downloaded or installed until you click. Each download is compared with the checksum of the release, and on a Mac it must also be signed by the same company. 
Versions before 0.1.3 can't do this yet. Install the newest one over them, your settings and chats stay. 
What it does 

Follow the work 
Every step while it happens: what Claude reads, edits and runs, what its commands print, and how far it is with its tasks. 
A progress bar for each task that is running , with the count ("3 of 7 branches"), the time it took so far and the current step. One line above the message box says how many tasks are done, a click shows all of them. 
The eye button chooses how much you see: only final answers, short steps or everything, with or without reasoning. 
The agents of the project you have open come first. Those of your other projects are listed under them. 
Subagents appear under the agent that started them. Open one to read what it did. 
Pick the model by its version, set the effort on a slider, and switch Ultracode on or off, also in a chat that is running. 
Shows the mode, how full the context is, and your 5-hour and weekly limits if your plan has them. 
/context all becomes an overview: what fills the context, what each part is, and what you can do about it. The text of Claude Code is one click away. 
Run what Claude built 
Run starts the project on screen, and turns into Stop while it runs. The arrow next to it has build, test, checks and the project's other scripts. Each one shows the command it runs, and nothing runs until you click. 
It knows JavaScript and TypeScript (npm, pnpm, Yarn, Bun), Python (Django, FastAPI, Flask), Java and Kotlin (Gradle, Maven, Spring Boot, Android), C# (.NET), Go, Rust, PHP (Laravel), Ruby (Rails), Flutter, Swift, C and C++ (CMake, Make) and Docker Compose, also when a project has several parts. 
Missing packages are installed first, for example in a fresh worktree. If a program such as Go is missing, it says so and where to get it. 
When a server is up, one click opens it in your browser. When something fails, one click puts the output into your message to Claude. 
Use what Claude answers 
Links open in the browser you chose. The list shows which of your browsers has the Claude extension. 
Click a command in an answer to copy or run it. You see all of it first, and can change it. 
Scripts can be copied, downloaded or run. 
If your SSH settings ( ~/.ssh/config ) have servers, you choose where it runs: on this computer or on one of them. 
Click a path to copy it, show it in Finder, Explorer or your file manager, or open it here. In the lists of files, folders and chats, a right click does the same. 
Pictures, PDFs and pages open in a tab next to the chat. Zoom and move pictures, and page through PDFs. Pages that Claude made, also the ones it published as artifacts, run there. They get nothing from the internet until you allow it, and see only their own folder. 
Markdown files open formatted, or as text. Switch between the two at the top. The formatted view follows what Claude writes, its links open the files they point to, and nothing in it runs by itself. Pictures from the internet stay links. 
Files that Claude made for you, such as a PDF or a table, are under its answer, also when they are in a temporary folder. Save a copy… puts one where you want it. 
Check and commit 
The files and changes of the worktree Claude is editing. Select code and ask Claude to explain, fix or test it. 
You choose where a file opens: as a tab in the same window as the chat, split with the chat under it, side by side , or large , over the chat and the list of agents. The button at the right of the tabs changes it at any time. 
Says in plain words where the repository stands, with the button that helps: commit, push, pull, publish, merge. 
Commits only the files you choose. Claude can write the message if you ask. 
Never force-pushes. Changes you throw away go to the trash. 
Never overwrites Claude's edit. If a file changed on disk while you were editing, it asks which version to keep. 
Lose less time 
Each chat works in the background, so you can start the next task meanwhile. Chats that wait for you come first, and you get a notification. 
When Claude asks something, the answers are buttons in the chat, with the one it recommends marked. Pick one, several, or write your own. Permissions and plans work the same way, and Claude Code's own screen stays one click away, so everything it can do works. 
A window for each project. When you open a folder, choose whether it gets its own window, and whether its list shows only the agents and subagents of that project or those of all. Windows share your settings, and open again at the next start. 
New chat opens an empty chat. Type / for commands and @ for files. Drop files, images and videos anywhere on the chat, or paste them. Only what you add goes with a message, never the file that happens to be open. 
Show Claude a video , for example a recording of a bug. Claude can't watch videos, so Claudus reads it on your computer and sends up to 24 pictures of the moments where something changes, each with its time. Claude doesn't get the sound. The tag in the message says how many tokens the pictures take. MP4, MOV and WebM usually work. 
When a chat is ready and you are done with it, Mark as ended takes it out of the way. The conversation is kept, and your next message starts it again. A chat that is open in a terminal or another editor is only moved in the list. 
Before a big task that splits into independent parts, Claude asks whether subagents should share the work. That is faster and uses more of your plan, so you see how much of it is used already. Small tasks start right away. 
Earlier chats can be opened and continued. A chat that is open in a terminal or another editor continues in a copy. 
Remote control is on for new chats, so you can follow and answer them on claude.ai or your phone. One click turns it off. While it is on, the conversation is also stored on Anthropic's servers. 
Tune up gathers the checks that make Claude Code cheaper and better, such as /doctor prompt-audit , /context and /skill-doctor . 
More for Claude to work with 
Extensions offers tools and skills for Claude, each with examples to start from: a browser to try out your site (Playwright), speed and errors of a page (Chrome DevTools), current documentation (Context7), and skills by Anthropic. You see what each one runs and sends before you add it. What you have already is marked with where it comes from, such as your claude.ai account or another plugin. How they are chosen 
It also shows which programs are missing on your computer, such as Node.js, and lets Claude install them if you want. 
Yours to change 
Themes, text size, defaults for new chats, and extensions : commands, chat templates, themes and panels. Install them from a link, make your own, or let Claude build one. 

| Action | macOS | Linux and Windows |
|---|---|---|
| Commands, files and settings | ⌘K | Ctrl+Shift+K |
| New chat | ⌘N | Ctrl+Shift+N |
| New window | ⇧⌘N | Commands, then “New window” |
| Next agent that needs you | ⌘J | Ctrl+Shift+J |
| Go to file | ⌘P | Ctrl+Shift+P |
| Add selected lines to the message | ⌘L | Ctrl+Shift+L |
| Commit | ⇧⌘K | in the Git menu |
| Save | ⌘S | Ctrl+S |
| Next tab (chat and files) | Ctrl+Tab | Ctrl+Tab |
| Terminal | Ctrl+` | Ctrl+` |
| Run the project | ⌘R | Ctrl+Shift+R |
| Build the project | ⌘B | Ctrl+Shift+B | 
Help in the app lists the rest. 
Limits 

A chat open in another terminal can be read here. A message you send goes on in a copy, unless you type /background there first. 
Reasoning is a summary written by Claude Code, and only in chats started while the switch is on. 
While an agent waits for a decision, the question takes the place of the message box. A click or a number key answers it. If Claudus can't read a question, it shows Claude Code's own screen instead. 
New chats are told to ask with answers to choose from, to offer subagents for big tasks, to count the steps of their tasks, and to write down where a file for you is. You can turn off the first two in the settings, and the counting with the task list, under the eye button. Whether a task is big enough for subagents is Claude's own judgment. 
A progress bar shows what Claude counted, not when it will be finished. It can go back when there turns out to be more to do. Chats that were not started in Claudus don't count, so their bar only shows that work is going on, with the time and the number of steps. 
A published page opens here as long as its file is on this computer. After that, a button opens it on claude.ai. 
A path in an answer can be clicked when it exists on this computer. Paths on network shares are left alone, because looking at one would contact that server. 
Agent view is a research preview, and the format of Claude Code's conversation files is not a stable interface. If an update breaks the message view, the terminal button still works. 
The context percentage and the figures that update while Claude works need an agent started in Claudus. For others you see the number of tokens. 
A connector you added on claude.ai itself, such as Context7, is not recognized as something you have already. 
No language servers beyond Monaco's built-in ones. 
Your account 

Claudus never sees your Claude login. Sign in , Switch account and Sign out run Claude Code's own claude auth commands, so they apply to your terminal and other editors too. 
Build it yourself 

You need Node 22.12 or later. 
git clone https://github.com/HHAKOBIAN/claudus.git cd claudus
npm install
npm run dev 
On Linux, npm install compiles the terminal module, so it also needs Python, make and a C++ compiler. npm run dist builds the installers for the system you run it on. 
How it is built 

Electron, Vue, Monaco, xterm.js and node-pty. 
src/main : runs claude , git and terminals, keeps the windows ( windows.ts ), and installs updates ( updates.ts ). How each kind of project is started is in src/shared/stacks.ts . File access is limited to folders of your agents and folders you open ( roots.ts ). Extension panels are served with rules that match their permissions ( extensions.ts ). 
src/preload : the only calls the interface can make. 
src/renderer : the interface. chat.ts sends messages, bridge.ts answers extension panels. 
src/shared : everything that needs no window, such as reading conversations, git status and extension files. 
examples/extensions : the extensions included with the app. 
catalog : unchanged copies of the skills offered for Claude. src/shared/catalog.ts lists them and the tools. 
npm test runs the unit tests. npm run e2e drives the real app with a stand-in for Claude Code, on macOS, Linux and Windows. On a Linux machine without a screen, use xvfb-run -a npm run e2e . To run one part: npm run e2e -- files . The part claude installs the real Claude Code from the setup guide, so it only runs on build machines. test/update.mjs lets an installed app replace itself with a newer one. Each release has to pass that before it is published. 
Contributing 

See CONTRIBUTING.md . Report security problems as described in SECURITY.md . 
License 

MIT. Bundled fonts (JetBrains Mono and Inter) use the SIL Open Font License. See licenses/ . 

About 
A free, open-source code editor and GUI for Claude Code on Mac, Windows and Linux: see each step, check every change, run several agents at once 
claudus.hakobi-tech.com 
Topics 
ai-agents ai-coding anthropic claude claude-code claude-code-gui code-editor desktop-app electron gui monaco-editor subagents typescript vue 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
309 stars 
Watchers 
0 watching 
Forks 
4 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages