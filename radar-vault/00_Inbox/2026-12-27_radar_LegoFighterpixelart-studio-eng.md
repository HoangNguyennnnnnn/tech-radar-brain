---
confidence: low
created: 2026-12-27
published: '2026-12-25T11:59:33Z'
signal: stars 137
source: https://github.com/LegoFighter/pixelart-studio-engine
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# LegoFighter/pixelart-studio-engine

> Nguồn: https://github.com/LegoFighter/pixelart-studio-engine · 📅 2026-12-25T11:59:33Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
11 Commits 
11 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| ci | ci | ci | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| packaging | packaging | packaging | | |
| plugins | plugins | plugins | | |
| scripts | scripts | scripts | | |
| tools | tools | tools | | |
| vendor/ lua-src | vendor/ lua-src | vendor/ lua-src | | |
| .gitignore | .gitignore | .gitignore | | |
| ARCHITECTURE.md | ARCHITECTURE.md | ARCHITECTURE.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| PROVENANCE.txt | PROVENANCE.txt | PROVENANCE.txt | | |
| README.md | README.md | README.md | | |
| THIRD-PARTY.md | THIRD-PARTY.md | THIRD-PARTY.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

pixelart.studio Engine 

The harness for pixel art. You say what you want to play, your own coding AI writes the game in Lua over MCP, and the Engine
runs it, shows both of you what it looks like, and packs it for Linux, Windows and the web. No model is built in, and the
desktop app needs no account. 

Try it without building anything: the online editor runs in the browser with a free account, a packed version is on the site, and so are games made with it . The Engine is young: things change, and some do not work yet. 
Build and start it 

You need a current stable Rust (the dependencies ask for 1.95 at least), a C compiler (for Lua), and on Linux the headers
of ALSA and pkg-config: 
sudo apt install build-essential pkg-config libasound2-dev # Debian, Ubuntu
sudo dnf install gcc pkgconf-pkg-config alsa-lib-devel # Fedora 
Then, in a checkout of this repository: 
cargo run --release -p pxs-editor # the app
cargo run --release -p pxs-player -- examples/cablecar-otter # one of our games, without the app 
Linux (x86_64 and ARM64) is where we build and use it. scripts/build-linux.sh makes a package. 
Windows (x86_64) we build on Linux with mingw-w64: scripts/build-windows.sh . 
macOS : scripts/build-macos.sh is written for a Mac with Xcode's command line tools, but it has not been run on one
yet. Tell us how it goes. 
Connect your AI 

Open the app, start a game and press Connect your AI . For the Claude app the Engine opens an installer, for Cursor a
link; for Claude Code and Codex it shows a line to copy. Any other MCP client can start the Engine's program with --mcp as a local server. It reaches the game that is open in the app, on your computer only. 
Guides 

docs/lua.md : everything a game can use, for you and for your AI 
docs/decks.md : the slides that say what a game is 
docs/preview.md : the moving picture on a game's title page 
ARCHITECTURE.md : how the Engine is built 
plugins/README.md : plugins that take an export somewhere, and how to write one 
Take part 

People who make games with the Engine meet on Discord and on Reddit . If you want to build a game with others, all at the same time and each
with their own AI, look at Team Up . 
Issues and pull requests are welcome; CONTRIBUTING.md is short. For something that should not be public,
such as a security hole, write to support@pixelart.studio . 
Licence 

Everything here that is ours is free, under The Unlicense : use it, copy it, change it, pass it on, sell it. The
parts of others keep their own licences; THIRD-PARTY.md names them. 

About 
Open-source pixel art game engine: your own AI writes the game over MCP, the Engine runs it and packs it for Linux, Windows and the web. 
pixelart.studio 
Topics 
game-engine gamedev lua mcp pixel-art rust wasm 
Resources 
Readme 
Unlicense 
Contributing 
Contributing 
Activity 

Stars 
137 stars 
Watchers 
0 watching 
Forks 
12 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages