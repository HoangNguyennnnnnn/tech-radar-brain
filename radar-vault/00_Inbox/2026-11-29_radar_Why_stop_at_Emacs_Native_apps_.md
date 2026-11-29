---
type: rss-capture
created: 2026-11-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/RiccardoSottini/AffrescoUI
published: "Sat, 28 Nov 2026 14:09:39 +0000"
---

# Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run

> Nguồn: https://github.com/RiccardoSottini/AffrescoUI · 📅 Sat, 28 Nov 2026 14:09:39 +0000

Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 180 Commits 
 180 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 .github 
 
 
 
 .github 
 
 
 
 
 
 
 
 apps 
 
 
 
 apps 
 
 
 
 
 
 
 
 benchmarks/ agents 
 
 
 
 benchmarks/ agents 
 
 
 
 
 
 
 
 bindings/ python 
 
 
 
 bindings/ python 
 
 
 
 
 
 
 
 brand 
 
 
 
 brand 
 
 
 
 
 
 
 
 catalogue 
 
 
 
 catalogue 
 
 
 
 
 
 
 
 cmake 
 
 
 
 cmake 
 
 
 
 
 
 
 
 editors 
 
 
 
 editors 
 
 
 
 
 
 
 
 examples 
 
 
 
 examples 
 
 
 
 
 
 
 
 external/ glad 
 
 
 
 external/ glad 
 
 
 
 
 
 
 
 mcp 
 
 
 
 mcp 
 
 
 
 
 
 
 
 modules 
 
 
 
 modules 
 
 
 
 
 
 
 
 packaging 
 
 
 
 packaging 
 
 
 
 
 
 
 
 rfcs 
 
 
 
 rfcs 
 
 
 
 
 
 
 
 schema 
 
 
 
 schema 
 
 
 
 
 
 
 
 tests 
 
 
 
 tests 
 
 
 
 
 
 
 
 tools 
 
 
 
 tools 
 
 
 
 
 
 
 
 web 
 
 
 
 web 
 
 
 
 
 
 
 
 website 
 
 
 
 website 
 
 
 
 
 
 
 
 .clang-format 
 
 
 
 .clang-format 
 
 
 
 
 
 
 
 .clang-tidy 
 
 
 
 .clang-tidy 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 .worktreeinclude 
 
 
 
 .worktreeinclude 
 
 
 
 
 
 
 
 ACCESSIBILITY.md 
 
 
 
 ACCESSIBILITY.md 
 
 
 
 
 
 
 
 ARCHITECTURE.md 
 
 
 
 ARCHITECTURE.md 
 
 
 
 
 
 
 
 BENCHMARKS.md 
 
 
 
 BENCHMARKS.md 
 
 
 
 
 
 
 
 CHANGELOG.md 
 
 
 
 CHANGELOG.md 
 
 
 
 
 
 
 
 CLAUDE.md 
 
 
 
 CLAUDE.md 
 
 
 
 
 
 
 
 CMakeLists.txt 
 
 
 
 CMakeLists.txt 
 
 
 
 
 
 
 
 CONTRIBUTING.md 
 
 
 
 CONTRIBUTING.md 
 
 
 
 
 
 
 
 Doxyfile 
 
 
 
 Doxyfile 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 LISP.md 
 
 
 
 LISP.md 
 
 
 
 
 
 
 
 NOTICE 
 
 
 
 NOTICE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 SCREEN_FORMAT.md 
 
 
 
 SCREEN_FORMAT.md 
 
 
 
 
 
 
 
 SECURITY.md 
 
 
 
 SECURITY.md 
 
 
 
 
 
 
 
 THIRD_PARTY_NOTICES.md 
 
 
 
 THIRD_PARTY_NOTICES.md 
 
 
 
 
 
 
 
 VERSION_CONTROL.md 
 
 
 
 VERSION_CONTROL.md 
 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 
 
 
 AffrescoUI 
 
 Any application, defined in one format and rendered natively. Its users reshape it live, just by asking an AI. 
 
 
 Vision · Applications · How it works · Quick start · Architecture · Lisp (Clojure) · Documentation 
 affrescoui-demo-final-web.mp4 In the demo, an image editor's assistant is asked for a 3D modeller's and a presentation app's features, a new
app is made from a name and a description, a home app gets a small change, and the Launcher shows them all. 
 
 AffrescoUI is a native UI engine for applications that keep changing while they run. An app is a program in AffrescoUI Lisp , a sandboxed dialect of Clojure , made of named definitions for its window, views,
state, behaviour, commands, keys, settings and text. The engine builds them into one document and draws it with C++
and OpenGL, with no browser engine or web view. If you write Clojure, you can already read and write these apps. Lisp
is the standard, but the document can also be written directly in JSON, and all the examples but one ship both. 
 People and AI agents can change a running app. Each change is checked against the app's permissions and previewed
when it needs approval. It then applies in place within milliseconds, with no rebuild or restart, and you keep your
place. 
 The vision 
 
 Most software is fixed when it ships, and every change waits for the next release. AffrescoUI apps keep evolving,
shaped by the people who use them. 
 Every app, from a to-do list to a professional design tool, is written in one format and drawn by one engine, so a
feature built for one app can move into another. You don't need to program to build one. Describe what you want and
an AI agent builds it with you, step by step, until a simple board is a full workbench. 
 You can reshape the apps you use, too. Ask in plain words ( "add a Blocked column" , "dim the lights at sunset" , "warn me when a streak breaks" ) or point at the part you mean, and you see the result live before you decide. You
keep it or undo it, even after later edits, and an agent's change waits for your approval unless you've allowed that
kind of change. Prototypes are tried the same way, in the running app with your work in place, so when one is right,
it's already the app. 
 A run of reviewed changes exports as a change set , a portable file that works like a plugin for anyone with the
same app. Whole features can move between apps too: the planetarium below uses the presentation editor's slide
sorter. A version of an app can be shared as one file as well, and every install is reviewed before it lands. The aim
is apps as complex as the professional tools people use every day, built and changed the same way. 
 Applications 
 
 Thirteen example apps live in examples/ . They aren't part of the library and have no native
code of their own: file access, the terminal and all the drawing come from the library. Each is a Lisp program
( examples/<app>/lisp/ ) with the same app in JSON beside it ( examples/<app>/json/ ), and you choose which one opens
in the Launcher's Settings. In Lisp, their text is in English, Spanish and French (Sign in: English, Italian and
right-to-left Arabic). Calamaio, the text editor you can reprogram from inside ,
is Lisp only. 
 Every app has the AI assistant in its bottom-right corner. Ask it for a change in plain words, or Point at the
part to change first, then review the proposal. 
 The Launcher is an AffrescoUI app too. It opens every example and your own apps, makes new ones (blank, from an
example or from a description), lists a catalogue of apps and features to install after review, and sets the AI that
every app's assistant uses. 
 
 Professional tools 
 
 Forge · an IDE Explorer, tabs and split editors, find and replace, quick open, a command palette, problems, output and a terminal, source control, a debugger and language servers, in dark, light and high-contrast themes. examples/forge , with --folder DIR to open a folder Tempera · an image editor Tools with flyouts and a context options bar, layers with masks, groups and adjustment layers, brushes, selections, history and a navigator, on a tiled image engine. Agents can only propose here, so every change is reviewed. examples/tempera 
 Sinopia · a presentation editor A ribbon with tabs and galleries, slide thumbnails in sections, a canvas with shapes, zoom and fit, speaker notes and undo. Other apps install its slide sorter. examples/sinopia Modello · a 3D modeller A lit 3D viewport with gizmos, an outliner, a properties editor, a timeline, search over every command and glTF import. Every scene edit is a revision you can review and undo. examples/modello 
 Quaderno · a code editor Files and folders, tabs, a minimap, a quick switcher over files, symbols and lines, Find in Files, a command palette and a console. examples/code-editor Orrery · a planetarium A 3D solar system, the sky from the ground, an orbit graph and a timeline of eclipses. Its strip of bodies is Sinopia's slide sorter, installed from that app. Built by an outsider from the public docs. examples/orrery 
 Everyday apps 
 
 Haven · a smart-home dashboard Rooms by floor, a floor plan, scenes, lights, climate, blinds and media, automations as a node graph with schedules, energy charts, security and notifications, on simulated devices. examples/haven Tempo · a music player Playlists, a 3,000-song library, albums and artists, a queue to reorder, now playing with a visualiser and lyrics, an equaliser and a mini player. The songs are simulated; the beat you hear was made for Tempo. examples/tempo 
 Streak · a habit tracker Daily habits with goals and schedules, scores, charts, a calendar, notes and reminders, all kept on disk. examples/streak Arcadia · a game launcher A library and a store with carousels, game pages, downloads, a wishlist and a cart. Built by an outsider from the public docs. examples/arcadia 
 Flow · a Kanban board Boards with swimlanes, a table and a timeline of every card, a card drawer, a burndown, drag and drop with a keyboard alternative, undo and a command palette. examples/flow Sign in · accounts Sign in and sign up, two-step codes, a password reset, a sample external provider, an account page and session expiry, all validated in the document. examples/sign-in 
 Open them from the Launcher ( ./build/affrescoui_launcher ), or run one directly with ./build/affrescoui_launcher examples/<folder>/lisp/index.screen.lisp . 
 How it works 
 
 %%{init: {"theme": "base", "flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 46, "padding": 14}, "themeVariables": {"fontFamily": "Helvetica, Arial, sans-serif", "fontSize": "14px", "lineColor": "#94A3B8", "primaryTextColor": "#0F172A", "edgeLabelBackground": "#FFFFFF"}}}%%
flowchart LR
 subgraph P["Who changes it"]
 direction TB
 you["<b>You</b><br/>the app's assistant"]
 ai["<b>AI agent</b><br/>Claude Code · MCP"]
 any["<b>Scripts & apps</b><br/>any socket client"]
 end

 subgraph V["Version control"]
 direction TB
 rules{"<b>Permission rules</b><br/>deny · ask · allow"}
 pr["<b>Proposal</b><br/>branch · live preview"]
 no["<b>Rejected</b><br/>nothing changes"]
 end

 subgraph E["Engine"]
 direction TB
 main[("<b>main</b><br/>SHA-256 commits")]
 rt["<b>Runtime</b><br/>reconcile in place"]
 gl["<b>Renderer</b><br/>C++23 · OpenGL"]
 end

 app(["<b>Your running app</b><br/>never restarts"])

 you & ai & any -- "revision" --> rules
 rules -- "allow" --> main
 rules -- "ask" --> pr
 rules -- "deny" --> no
 pr -- "you accept" --> main
 main --> rt --> gl --> app

 classDef peer fill:#FFFFFF,stroke:#CBD5E1,stroke-width:1px,color:#0F172A
 classDef gate fill:#FFFBEB,stroke:#D97706,stroke-width:1.5px,color:#78350F
 classDef wait fill:#FFFFFF,stroke:#D97706,stroke-width:1px,stroke-dasharray:4 3,color:#78350F
 classDef stop fill:#FFFFFF,stroke:#E11D48,stroke-width:1px,color:#9F1239
 classDef core fill:#EEF2FF,stroke:#6366F1,stroke-width:1.5px,color:#1E1B4B
 classDef out fill:#0F172A,stroke:#0F172A,color:#FFFFFF
 class you,ai,any peer
 class rules gate
 class pr wait
 class no stop
 class main,rt,gl core
 class app out
 style P fill:#F8FAFC,stroke:#E2E8F0,color:#64748B
 style V fill:#F8FAFC,stroke:#E2E8F0,color:#64748B
 style E fill:#F8FAFC,stroke:#E2E8F0,color:#64748B
 linkStyle 0,1,2 stroke:#94A3B8
 linkStyle 3 stroke:#16A34A,stroke-width:2px
 linkStyle 4 stroke:#D97706,stroke-width:1.5px
 linkStyle 5 stroke:#E11D48,stroke-width:1.5px
 linkStyle 6 stroke:#16A34A,stroke-width:2px
 linkStyle 7,8,9 stroke:#6366F1,stroke-width:2px 
 
 Loading 
 Anyone can propose a change. The host ( affrescoui_launcher ) draws the app and listens for peers on local
sockets, and peers on other machines connect through the document server. You ask the app's assistant, pointing at
a part if you like, and the AI you chose answers. An agent such as Claude Code can connect through the MCP server
instead, which works both ways: it gets your request with what you pointed at, and its revisions and replies come
back. Scripts connect too. Each change is a revision of compact edits, and its author is set by the
connection, never by what a peer claims. 
 Permission rules decide. deny refuses a change, ask sends it for review and allow applies it. Rules judge
what a change does , not how it's written, and budgets cap how much a peer can change. Flow's rules, for example,
let your own client change anything, ask before an agent changes behaviour, and protect the status bar from
everyone. 
 You review proposals. A proposal is a branch, like a pull request: the agent can keep refining it while you
preview it live and check its diff. Then you Accept it, choose Always allow (don't ask again for that part
of the screen), or Reject it with a reason. The accept edits mode applies changes that no rule covers, and plan lets agents only propose. An agent can change your app, but it can never approve its own changes. 
 Accepted changes become commits on main , with SHA-256 ids, the author and the approver. The app updates in
place, keeping focus and whatever you were typing. Any commit can be undone while keeping the changes made after it
(if a later change depends on it, you choose what happens), and any version can be restored
( VERSION_CONTROL.md ). 
 Agents can also use an app. Its commands are tools that an agent lists and runs in its own name, never yours, under
the app's run rules, and it can undo its runs ( VERSION_CONTROL.md ). 
 Quick start 
 
 You need CMake 3.25 or later and a C++23 compiler. CMake fetches the pinned dependencies
( cmake/dependencies.json ). 
 cmake -S . -B build && cmake --build build
./build/affrescoui_launcher # every app, your own apps and the AI settings 
 Note 
 The v2.0.0 downloads aren't code-signed yet, so the first
time you open one, macOS and Windows warn that they can't verify the developer. Signed builds will come in a later
release. Building from source avoids the warning and gives you a build optimised for your machine. 
 
 In the Launcher's Settings , pick the AI that every app's assistant uses: Claude Code or GitHub Copilot with your
own sign-in, or a local model through Ollama, LM Studio or llama.cpp (a key, if one is needed, stays in the system's
keychain). The assistants need nothing else. To connect an AI agent through MCP instead
( mcp/README.md ): 
 claude mcp add affrescoui -- python3 /path/to/AffrescoUI/mcp/affrescoui_mcp.py
claude --dangerously-load-development-channels server:affrescoui # requests are pushed into the session 
 Either way, open Flow and ask its assistant to "add a Blocked column between In progress and In review" . The change
comes back as a proposal: Accept it and the board updates in place, or choose Always allow to stop being asked
about that part of the screen. 
 ./build/affrescoui_launcher examples/haven/lisp/index.screen.lisp # any app, no C++ ./build/affrescoui_launcher examples/flow/lisp/index.screen.lisp --mode acceptEdits # agent changes apply unless a rule asks ./build/affrescoui_launcher examples/flow/lisp/index.screen.lisp --plugin my.json # start with a change set applied 
 CI builds and tests it on Linux and Windows and builds it on macOS, where it's developed; web/ builds
it for the browser. ctest --test-dir build runs the unit tests, every app's scenarios and the rendering check, which
compares each frame with a golden image, pixel for pixel ( tests/render/README.md ). 
 Architecture 
 
 AffrescoUI draws what it's told to. An app is a folder of documents (plus any native code that a program embedding
the library registers), and the engine knows nothing else about it. There are three layers, each built only on the
one below. Apps are folders of screen documents, data and assets, with nothing compiled for them. Themes ( modules/themes ) hold the kits of components (toolbars, menus, docks, dialogs) and each theme's design tokens, as
JSON built into the library. The engine , every other module, holds only mechanisms. When
