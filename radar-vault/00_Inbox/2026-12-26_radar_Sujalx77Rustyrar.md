---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Sujalx77/Rustyrar
published: "2026-12-20T07:32:49Z"
signal: stars 922
---

# Sujalx77/Rustyrar

> Nguồn: https://github.com/Sujalx77/Rustyrar · 📅 2026-12-20T07:32:49Z

⭐ 922 (repo tạo 2026-12-20) · Rust · chủ đề: 7zip, desktop-app, desktop-tools, gpui, rar-files, rust — Fast, memory-safe, multi-threaded desktop archive manager built in Rust and Tauri v2

Branches Tags 

Open more actions menu 

Latest commit 

History 
49 Commits 
49 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| crates | crates | crates | | |
| design-system/ rustyrar | design-system/ rustyrar | design-system/ rustyrar | | |
| desktop | desktop | desktop | | |
| docs | docs | docs | | |
| macos | macos | macos | | |
| scripts | scripts | scripts | | |
| website | website | website | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

RustyRAR 

A fast, memory-safe archive manager for Windows and Linux. Written in Rust. Build the native Linux app . 

Download 

| | Windows x64 |
|---|---|
| Installer (Recommended) | RustyRAR-v0.3.1-windows-x64-setup.exe |
| Portable Bundle | RustyRAR-v0.3.1-windows-x64.zip |
| GUI Binary Only | rustyrar-desktop.exe |
| CLI Binary Only | rustyrar.exe | 
All releases · SHA-256 checksums 

Important 
RustyRAR is published only here on GitHub Releases . The installer runs per-user without requiring administrator privileges, adds Start Menu shortcuts, registers "Open with RustyRAR" in Windows Explorer, and supports in-app one-click updates . 

| 8+ archive formats ZIP, RAR, 7Z, TAR, GZ, ZST | 1 MB buffered ZIP I/O + Rayon & multi-threaded Zstd | AES-256 encrypted archives create & extract safely | 0 ads, popups, or telemetry free and open source |
|---|---|---|---| 
Standalone Extraction Box 

Right-click any archive in Windows Explorer and choose Extract Here , Extract to Folder , or Compress with RustyRAR to launch a compact, WinRAR-style progress box without opening the full window — complete with Elapsed time , Time left (ETA) , live Speed , Background , Pause / Resume , and Cancel . 

Why RustyRAR 

Clean, non-freezing UI. Compression, extraction, previews, and integrity checks run off the UI thread with instant Pause / Resume and cooperative Cancel . 
Built-in one-click updates. RustyRAR checks GitHub Releases silently on startup, notifies you in the title bar when a new version is available, and updates itself in-place from Settings -> Updates . 
Supported archives only. The disk browser hides unrelated files (images, videos, etc.) so folders stay focused on archives you can open and extract. 
Quick Look preview. Inspect text, source code, images, or binary hex dumps right inside an archive before extracting. 
Drag and drop both ways. Drop archives to open them, drop files/folders to compress them, or drag selected archive entries straight out to Windows Explorer. 
Zip-Slip protection. Every extracted path is strictly sanitized against .. , drive letters, UNC paths, NUL bytes, Windows reserved device names, and escaping symlinks. 
Native Windows shell integration. Reversible per-user (HKCU) right-click menu entries ( Open with RustyRAR , Extract Here , Extract to Folder , Compress with RustyRAR ) plus registration inside Windows' native Open with... dialog. 
Supported Formats 

| Format | Browse & Preview | Extract | Create | AES-256 Encryption |
|---|---|---|---|---|
| .zip | Yes | Yes | Yes | Create & Extract |
| .7z | Yes | Yes | Yes | Create & Extract |
| .rar | Yes | Yes | Extract-only* | Extract |
| .tar | Yes | Yes | Yes | - |
| .tar.gz / .tgz | Yes | Yes | Yes | - |
| .tar.zst / .tzst | Yes | Yes | Yes | - |
| .gz | Yes | Yes | Yes | - |
| .zst | Yes | Yes | Yes | - | 
*RAR creation uses a proprietary format; use .7z or .zip when creating archives. 
Desktop vs CLI 

Both executables share the same Rust engine ( rustyrar-core ): 
rustyrar-desktop.exe — Visual desktop explorer, preview pane, drag-and-drop, standalone extraction box, themes (Light / Dark / Soft Gray), and built-in updater. 
rustyrar.exe — Fast, zero-dependency terminal CLI for scripts and automation. 
rustyrar.exe list bundle.zip rustyrar.exe create backup.zip .\folder -- level maximum -- password " secret " rustyrar.exe extract bundle.7z -- to - folder rustyrar.exe extract bundle.rar -- here rustyrar.exe test bundle.zip 
Workspace Layout 

crates/rustyrar-core Standalone Rust archive, encryption & security engine
crates/rustyrar-cli Standalone command-line tool (rustyrar.exe)
desktop/ Tauri v2 + React + TypeScript + Tailwind + shadcn/ui + GSAP GUI
scripts/ NSIS Windows installer & HKCU context menu scripts
design-system/ Color, spacing, and typography tokens
docs/ Brand guidelines 
Building from Source 

Linux 

The native desktop app uses eframe on Wayland or X11. It has its own Cargo
workspace. Build it from the repository root with stable Rust, a C/C++ toolchain,
pkg-config and the development files for bzip2 and xkbcommon. At runtime use
an OpenGL driver and xdg-desktop-portal with a file chooser backend (e.g.
xdg-desktop-portal-kde on Plasma). Windows Explorer integration and the Windows
installer updater are unavailable on Linux. 
cargo build --release --locked --manifest-path crates/rustyrar-native/Cargo.toml
cargo build --release --locked -p rustyrar-cli
crates/rustyrar-native/target/release/rustyrar-desktop 
For optional desktop integration, ensure ~/.local/bin is on your desktop
session's PATH. These commands add a launcher and an Open With entry. 
install -Dm755 crates/rustyrar-native/target/release/rustyrar-desktop ~ /.local/bin/rustyrar-desktop
install -Dm755 target/release/rustyrar ~ /.local/bin/rustyrar
install -Dm644 desktop/src-tauri/icons/128x128.png ~ /.local/share/icons/hicolor/128x128/apps/dev.rustyrar.app.png
install -Dm644 scripts/dev.rustyrar.app.desktop ~ /.local/share/applications/dev.rustyrar.app.desktop
update-desktop-database ~ /.local/share/applications 
Run the core tests and, in a graphical session, the native ZIP round-trip test.
The latter opens and closes two progress windows. 
cargo test --locked -p rustyrar-core -p rustyrar-cli
cargo test --release --locked --manifest-path crates/rustyrar-native/Cargo.toml --test linux -- --ignored 
Windows (Tauri) 

Requires Windows 10/11, Rust (stable), Node.js, and optionally NSIS 3.x for the installer: 
cd desktop
npm install
npm run build
cd ..
cargo test -- workspace
cargo build -- release - p rustyrar - cli - p rustyrar - desktop
makensis scripts\installer.nsi 
Builds made with the GNU toolchain ( x86_64-pc-windows-gnu ) may need libwinpthread-1.dll . The installer script detects this and bundles the DLL.
Copy it from the bin folder of the MinGW toolchain you built with to target\release first, or pass its full path: 
makensis " /DWINPTHREAD_DLL=C:\msys64\ucrt64\bin\libwinpthread-1.dll " scripts\installer.nsi 
Star History 

Privacy 

RustyRAR runs 100% offline with zero accounts, analytics, or telemetry. It connects online only to check github.com/Sujalx77/Rustyrar/releases/latest for updates (and to download the official installer when you click Update now ). 
Acknowledgements 

UI structure, spacing rhythm, and surface tokens are inspired by Arke . Built with Rust, Tauri v2, React, Tailwind CSS, shadcn/ui, GSAP, zip , flate2 , tar , sevenz-rust , zstd , unrar , and rayon . 
Author & License 

Author: Sujalx7 
License: MIT 

About 
Fast, memory-safe, multi-threaded desktop archive manager built in Rust and Tauri v2 
sujalx77.github.io/Rustyrar/ 
Topics 
7zip desktop-app desktop-tools gpui rar-files rust windows 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
922 stars 
Watchers 
8 watching 
Forks 
65 forks 

Report repository 

Releases 

Packages 

Used by 

Contributors 

Languages
