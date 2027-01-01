---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/pstpn/bloody
published: "2026-12-31T18:14:40Z"
signal: stars 364
---

# pstpn/bloody

> Nguồn: https://github.com/pstpn/bloody · 📅 2026-12-31T18:14:40Z

⭐ 364 (repo tạo 2026-12-31) · Python — bloody: a small, fast macOS terminal written in Blood

Branches Tags 

Open more actions menu 

Latest commit 

History 
32 Commits 
32 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| assets | assets | assets | | |
| docs | docs | docs | | |
| scripts | scripts | scripts | | |
| .editorconfig | .editorconfig | .editorconfig | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| main.blood | main.blood | main.blood | | |
| package.blood | package.blood | package.blood | | |
| package.lock | package.lock | package.lock | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

bloody 

A small, fast terminal for macOS, written in Blood . 
One window, tabs, no network stack. vt parses, pty spawns, ui draws with Metal. The
whole app is one file. 

Features 

| Scrollback search | Quick-select hints |
|---|---|
| Cmd+F, match highlights and a counter, Enter / Cmd+G and Shift+Cmd+G to step, Cmd+V in the field, Esc to close | Cmd+Shift+H labels URLs and git SHAs, press the letter to copy |
| Tabs | Two themes |
| Cmd+T, Cmd+W, Cmd+Shift+[ / ], click to switch; one pty and scrollback per tab | blood (dark) and bone (light), selected in the config file | 
Install 

scripts/bundle.sh # builds and ad-hoc signs dist/bloody.app rm -rf /Applications/bloody.app && cp -R dist/bloody.app /Applications 
The bundle has to be signed after the binary is copied into it: the linker signature on the bare
executable is not a valid bundle signature, and Finder refuses to launch an unsigned bundle. scripts/bundle.sh does this. A locally built app is not notarised, so if Gatekeeper ever
complains, right-click the app and choose Open. 
Or run it straight from a build: 
export PATH= " $HOME /.blood/bin: $PATH " blood build bloody.main -o bloody --release --opt 3 --lto thin
./bloody 
Use 

| Input | Action |
|---|---|
| typing, arrows, function keys, Ctrl/Alt chords | sent to the shell; typing scrolls back to the bottom |
| mouse wheel | scroll the scrollback |
| left drag | select text |
| window focus | the cursor turns hollow and stops blinking |
| Cmd+C | copy the selection |
| Cmd+V | paste |
| Cmd+Q | quit |
| Cmd+T | new tab |
| Cmd+W | close the tab; the window closes with the last tab |
| Cmd+Shift+[ / ] | previous / next tab; tabs are clickable too |
| Cmd+Shift+H | quick-select: label URLs and SHAs, press the letter to copy |
| Cmd+A | select the whole buffer |
| Cmd+K | clear the screen |
| Cmd+F | find in the scrollback: Enter or Cmd+G next match, Shift+Cmd+G previous, Esc closes |
| Cmd+V in the find field | paste into the query |
| middle click | paste |
| resize the window | the shell is resized with it | 
The shell is $SHELL , or /bin/zsh . TERM=xterm-256color , COLORTERM=truecolor . 
Config 

~/.config/bloody/bloody.conf , one key = value per line, # starts a comment. On first launch
the file is written with every key commented out at its default, so it is there to edit. Every
key is optional, and an unknown key or a bad value is ignored. 
font = Menlo # any installed monospace family font-size = 13 padding-x = 18 # sets both axes; a later padding-y overrides the vertical one padding-y = 18 cursor = block # block | bar | underline blink = true scrollback = 10000 # lines theme = blood # blood (dark) | bone (light) 
Dev modes: 
bloody --shot out.png [scrolled | unfocused | blinkoff | search | tabs | hints] # render a fixed screen offscreen, write a PNG bloody --bench file [rounds] # parser + grid throughput on a file of terminal output 
Benchmarks 

Measured on this machine: macOS 27.0.1, Apple M3 Pro, default settings, the same 24 MB
ANSI-coloured file, median of 3–5 runs. Reproduce with BENCH_FILE=... python3 scripts/bench.py . 

| Terminal | Output throughput | Launch to window | Memory at rest | App size |
|---|---|---|---|---|
| bloody 0.1 | 90 MB/s | 222 ms | 141 MB | 2.5 MB |
| Ghostty 1.4.0 | 114 MB/s | 322 ms | 163 MB | 69 MB |
| Alacritty 0.17.0 | 99 MB/s | 235 ms | 74 MB | 14.6 MB |
| kitty 0.51.1 | 84 MB/s | 493 ms | 180 MB | 388 MB |
| WezTerm 20240203 | 42 MB/s | 274 ms | 59 MB | 266 MB |
| Terminal.app | 19 MB/s | 411 ms | 42 MB | 7.6 MB |
| iTerm2 3.7.2 | 10 MB/s | 647 ms | 94 MB | 200 MB | 
Output throughput — cat of a 24 MB ANSI-coloured file into the terminal, wall-clock
until all bytes are consumed through the pty (backpressure included). End-to-end parser plus
render loop; bloody --bench measures the bare vt parser at 360 MB/s. 
Launch to window — process spawn to first on-screen window (CoreGraphics window list poll
every 1.5 ms), median of 3 runs; excludes shell prompt. 
Memory at rest — footprint phys_footprint of the main process with one idle shell after
3.5 s. 
App size — total size of the .app bundle. 
Runs were taken while the machine was busy (load average 4–10), so absolute numbers move with
load; the ratios hold. See docs/analysis.md for methodology and published
third-party numbers. 
How it works 

shell ──pty──▶ vt.Terminal.feed ──▶ vt.Snapshot ──▶ ui.Scene ──▶ Metal
▲ │
└── ui.Window.poll ┘ (blocks on the pty fd, no timers) 
The UI thread registers the pty descriptor with the window host ( ui.Window.watch_fd ) and
blocks in ui.Window.poll . There are no threads, no mutexes and no timers: a wake-up is a
readable pty, an input event or a resize. 
Output is drained into a 256 KiB buffer and fed to vt in batches; a flood retries the pty
before yielding, and frames are coalesced to at most one per 16 ms while output is arriving. 
Painting is a flat list of paint_rect (backgrounds, selection, cursor, underlines) and paint_text (one call per styled run) on a single clipped root group. No per-cell nodes. 
Idle frames are not drawn: scene.prefer(.Instant) , a frame only when the grid is dirty and
the 16 ms pacing window has passed. 
Layout 

| Path | What |
|---|---|
| main.blood | the whole app: window, pty, input, renderer, --shot , --bench |
| package.blood | deps: ui , vt , pty , ui.tokens |
| docs/analysis.md | the analogues, the comparison, what bloody takes from each |
| docs/plan.md | what v0 has, what comes next, what stays out |
| scripts/bundle.sh | builds dist/bloody.app |
| scripts/bench.py | benchmark harness for the terminals in the table |
| .github/workflows/ci.yml | check, lint, test on every push |
| .github/workflows/bundle.yml | builds and signs dist/bloody.app on a tag or manually |
| CONTRIBUTING.md | how to build, test and send a change |
| CHANGELOG.md | release notes |
| LICENSE | MIT | 
Development 

export PATH= " $HOME /.blood/bin: $PATH " blood check && blood lint && blood test blood build bloody.main -o bloody --release --opt 3 --lto thin 
Blood 0.0.28 is pinned in CI: curl -fsSL https://blood-lang.org/install.sh | sh -s -- --version 0.0.28 . 
Contributing 

Bug reports, fixes and focused features are welcome. See CONTRIBUTING.md and the Code of Conduct .
Security issues should go through SECURITY.md , not public issues. 
License 

MIT. See LICENSE . 

About 
bloody: a small, fast macOS terminal written in Blood 
Resources 
Readme 
MIT license 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
364 stars 
Watchers 
0 watching 
Forks 
0 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
