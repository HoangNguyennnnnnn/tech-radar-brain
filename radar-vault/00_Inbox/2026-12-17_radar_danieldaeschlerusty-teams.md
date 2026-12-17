---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/danieldaeschle/rusty-teams
---

# danieldaeschle/rusty-teams

> Nguồn: https://github.com/danieldaeschle/rusty-teams

A fast, native Microsoft Teams chat client. 
https://danieldaeschle.github.io/rusty-teams/ 
Rusty Teams 
A native Microsoft Teams client, written in Rust. Runs on Windows, Linux and macOS. Just sign in. 

Install · Features · How it works · Roadmap · Discord 

Note 
Unofficial, not affiliated with Microsoft. It uses the same web APIs as the Teams web app, which can change at any time. 

Install 
Download the build for your platform from Releases and sign in with your work account. 
Works in company tenants: just sign in with your work account. Nothing to register, it uses the Teams web app your account may already use. 
Starts from a local cache, then syncs live over the Teams realtime socket. 
Never sees your password. The Microsoft session stays in the sign-in browser profile; Google Calendar refresh tokens go to the OS keyring. 
Nightly builds of main are pre-releases tagged v<next version>-nightly.<date> . A nightly updates to newer nightlies and then to the next release. 
Features 
Chats and channels Pin order, chat folders, hidden teams, Muted and Meeting chats sections 
Channel posts as in Teams: one card per post, latest replies, inline reply, posts with a subject 
Channel tabs, Shared tab, per-channel notifications 
Read receipts, typing indicator, presence, own status and status message 
Activity feed for messages, @mentions and reactions 
Offline full-text search, Ctrl+K switcher 
Messages and composer Send, edit, delete, react, quote-reply, forward, save, pin, @mentions 
Images, files, link previews, GIFs, stickers, Adaptive Cards 
Rich text with Markdown shortcuts, emoji picker, 👍 -style shortcodes 
Scheduled send ( Ctrl+Shift+Enter ), drafts survive a restart 
Teams keyboard shortcuts, Ctrl+. lists them all 
Calls and meetings (still unstable) Expect dropped audio or video, failed joins and crashes. For an important call, keep Teams web or the official app at hand. 
1:1 and group calls, incoming call toast, missed calls in Activity 
Join meetings from their chat: lobby, roster, speaking indicator 
Video, screen sharing, background blur, live captions 
Organizer controls: admit, mute, pin, spotlight, remove 
Mini window while you read other chats 
Calendar Outlook calendar, optionally merged with Google Calendar accounts 
Agents (MCP) Local MCP server, off by default (Settings > MCP) 
Agents read the chats you allow and propose replies or reactions. You send them, agents never do. 
One-click setup for Claude Code, Codex CLI, Copilot CLI, VS Code and Cursor 
Hand a message to a coding-agent CLI from the message toolbar 
App Automatic updates on Windows, opt-in on Linux 
Guest orgs: switch between your home and guest tenants, with unread counts 
Single instance, tray icon 
After each call, a pseudonymized call report is saved to the app data folder call-reports (newest 30). Settings > Devices turns it off. 
Platforms 

| | Windows | Linux | macOS |
|---|---|---|---|
| Download | .exe (x64, ARM64) | .tar.gz , AppImage, deb, rpm, Arch package, Flatpak | .app (Apple Silicon, macOS 14+) |
| Sign-in | Embedded WebView2 | Your browser, headless | Your browser, headless |
| Tray | Yes | StatusNotifierItem | Menu bar |
| Updates | Download in the background, restart when idle | Asks, when installed under ~/.local . Flatpak does not check | Opens the release page | 
Sign-in on Linux and macOS Uses your default browser if it is Chromium- or Firefox-based, else the first one installed: Chrome, Chromium, Edge, Brave, Helium, Vivaldi, Firefox, Zen, LibreWolf, Floorp. 
Settings > General > Teams session browser picks another one. 
The browser runs headless with its own profile and only shows a window when Teams asks you to sign in. 
--endpoint connects to a Chrome you started yourself. 
On macOS, if clicking Chrome in the Dock opens no window after Rusty Teams starts, quit both apps and run open --env TEAMS_CHROME_FIRST=1 -a "Rusty Teams" . For that run, Rusty Teams starts Google Chrome hidden before its own headless Chrome if Chrome is closed. This can restore personal tabs. The two profiles stay separate. 
Linux details Install: on first start the app offers to install itself to ~/.local/share/rusty-teams/teams and add a menu entry. Settings > General can install, replace or remove it. A deb, rpm, Flatpak, Nix or AppImage install brings its own menu entry, so the app neither offers nor shows the install there; a copy installed before can still be removed. 
Tray: any StatusNotifierItem host, also from the Flatpak: KDE Plasma natively, GNOME with the AppIndicator extension, a Quickshell bar on Hyprland. 
Window id: rusty-teams , for window manager rules. 
Screen sharing on Wayland: uses the desktop ScreenCast portal (KDE, GNOME, Hyprland). 
Runtime: calls need glib. 
Google Calendar Settings > Calendar accounts > Connect Google. 
Finish sign-in in the browser. If Google says the app is not verified, choose Advanced, then continue. 
Pick the home calendar and optional extra calendars to write new meetings to. 
Release builds include an OAuth client. To use your own, paste its client ID and secret on the same page. Local builds without a built-in client read TEAMS_GOOGLE_CLIENT_ID and TEAMS_GOOGLE_CLIENT_SECRET . 
How it works 
Rusty Teams signs you in through a hidden Teams web page and borrows that page's tokens for its API calls. 
┌─ Rusty Teams (Rust) ─────────────────────────────────────────────┐
│ │
│ app window: sidebar, conversation, composer, calls │
│ app-state session that the window reads and writes │
│ core sync engine and the draft model │
│ store SQLite cache and search │
│ calling signaling and libwebrtc │
│ graph Microsoft Graph │
│ chatsvc realtime, pins, folders, receipts │
│ session requests inside the Teams page │
│ mcp local MCP server │
│ │
└─────────────────────────────────┬────────────────────────────────┘
│
│ DevTools protocol (CDP)
▼
┌─ Hidden browser page on teams.cloud.microsoft, own profile ──────┐
│ │
│ Windows embedded WebView2 (crate webview) │
│ Linux, macOS your browser, headless (crate browser) │
│ │
└─────────────────────────────────┬────────────────────────────────┘
│
│ HTTPS, sent from Rust with the page's MSAL tokens
▼
┌───────┐ ┌────────────────────┐ ┌──────────┐ ┌────────────────┐
│ Graph │ │ Chat service (ic3) │ │ Presence │ │ Trouter socket │
└───────┘ └────────────────────┘ └──────────┘ └────────────────┘ Sign-in and tokens A hidden browser page loads Teams web with its own profile. On Windows this is WebView2, so single sign-on with the Windows account usually just works. On Linux, an identity broker on the session bus (Intune broker or Himmelblau) provides SSO, so device-based conditional access passes. 
If Teams asks for a login, the login window shows itself. Afterwards the page stays parked in the background. 
A small script ( crates/session/assets/fetch.js ) picks the matching token from the page's MSAL cache and refreshes it when needed. 
Rust sends the requests itself and keeps access tokens in memory only, never logged. The Microsoft session persists in the sign-in browser profile: its MSAL cache is on disk and its cache-key cookie is kept for 90 days ( crates/session/src/msal_key.rs ). TEAMS_PAGE_FETCH=1 sends everything through the page instead. 
The Trouter socket is opened from Rust too, so the page can stay parked during a call. 
Google Calendar refresh tokens use the OS keyring, keyed by account id; access tokens stay in memory. Existing plaintext Google tokens are removed from calendar metadata only after their keyring write succeeds. If the keyring is unavailable, the existing tokens remain in the private database and migration retries after restart. Inactive organizations keep their legacy plaintext tokens until that organization's calendar accounts are loaded. Connecting a Google account requires an available keyring. 
Data flow 
| Step | What happens |
|---|---|
| Start | The UI renders from the SQLite cache right away |
| Sync | core fetches chats and channels from Graph with delta queries, pins and folders from the chat service |
| Live | chatsvc keeps the Trouter socket open. An event only says "something changed", the content is then fetched fresh |
| Write | Sends, edits and reactions go out through Graph or the chat service, then the cache updates |
| Search | Local FTS5 index over cached messages | 
Crates 
| Crate | Job |
|---|---|
| app | GPUI desktop app, binary teams |
| app-state | Session the window reads and writes: chats, rows, call actions |
| app-call-model | Call window state: tiles, roster, stage, captions |
| app-ui-kit | Shared widgets: message text, layout, settings controls |
| app-base | Theme, formatting, diagnostics, images, updater |
| agents | Local coding-agent CLIs: profiles, actions, running a prompt |
| core | Sync engine, draft model, people ranking, cards |
| store | SQLite cache, migrations, search, image file cache |
| calling | Native calls: Teams signaling, SDP translation, libwebrtc audio and video |
| mcp | Local MCP server |
| graph | Typed Microsoft Graph client with batching and paging |
| chatsvc | Teams chat service: Trouter realtime, pins, folders, receipts |
| session | Transport trait, CDP session, in-page fetch |
| webview | Hidden WebView2 host (Windows only) |
| browser | Chrome lifecycle and watchdog for the CDP transport |
| cli | teams-probe , a read-only end-to-end check | 
Build from source 
cargo run --release -p app cargo run -p app -- --demo starts with demo data and no account. 
Build dependencies and scripts Linux needs clang 21+ (from apt.llvm.org if your distro ships an older one), mold and these libraries: 
sudo apt install clang mold sccache pkg-config libclang-dev libglib2.0-dev libfontconfig-dev \
libasound2-dev libpulse-dev libva-dev libxkbcommon-dev libxkbcommon-x11-dev libx11-dev \
libxcb1-dev libxext-dev libxfixes-dev libxdamage-dev libxrandr-dev libxcomposite-dev \
libwayland-dev libpipewire-0.3-dev 
| Task | Command |
|---|---|
| Tests | cargo test |
| Windows .exe from WSL or Linux | scripts/build-windows.sh crates/app teams |
| macOS .app for Apple Silicon (Xcode CLT only) | scripts/build-macos.sh crates/app teams |
| macOS .app for Intel Macs (Xcode CLT only) | MACOS_TARGET=x86_64-apple-darwin scripts/build-macos.sh crates/app teams |
| Linux packages in dist/release (deb and rpm need nfpm ) | packaging/linux/package.sh |
| Against Chrome on a debug port | cargo run -p app -- --endpoint http://127.0.0.1:9222 | 
Contributors 
Want to help? Start with CONTRIBUTING.md . AGENTS.md maps each area to its files. 
Maintainers 
Everyone who contributed 
License 
MIT 
Star History
