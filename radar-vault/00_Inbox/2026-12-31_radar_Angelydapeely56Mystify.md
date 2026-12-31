---
confidence: low
created: 2026-12-31
published: '2026-12-24T15:17:01Z'
signal: stars 770
source: https://github.com/Angelydapeely56/Mystify
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Angelydapeely56/Mystify

> Nguồn: https://github.com/Angelydapeely56/Mystify · 📅 2026-12-24T15:17:01Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
313 Commits 
313 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude/ skills | .claude/ skills | .claude/ skills | | |
| .github | .github | .github | | |
| assets | assets | assets | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| packaging/ linux | packaging/ linux | packaging/ linux | | |
| scripts | scripts | scripts | | |
| themes | themes | themes | | |
| vendor | vendor | vendor | | |
| .gitignore | .gitignore | .gitignore | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| RELEASE_NOTES.md | RELEASE_NOTES.md | RELEASE_NOTES.md | | |
| THIRD_PARTY_LICENSES.md | THIRD_PARTY_LICENSES.md | THIRD_PARTY_LICENSES.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Mystify 

A fast, native Spotify client for Windows — GPU-rendered in Rust with no Electron or Chromium. 

Download for Windows · Overview · Features · What's new · Customize & Build · Build from source 

About Mystify 

Mystify is an independent desktop client for your Spotify library and local music collection, written from the ground up in Rust. Instead of wrapping a web browser in Electron or Chromium, Mystify draws its interface directly on the GPU using a custom wgpu UI toolkit ( rust-glass ). That keeps startup quick, scrolling responsive, and memory and VRAM usage low — even while you leave it open all day alongside games or heavy creative apps. 
Everything you expect from a daily music player lives in one native window: your playlists and local audio files, word-by-word synced lyrics, a 6/12-band equalizer with a live spectrum, Friend Activity, a followed-artist What's New feed, local listening stats, and casting to network speakers. You can pin your library beside an album, unpin it to auto-hide on hover, resize the side panel, switch between translucent Liquid Glass and the flat Mystify layout, or shrink down to a compact mini player while you work. 
Caution 
Security warning — never run PowerShell commands from strangers: Automated malware bots on GitHub regularly reply to issues and pull requests pretending to be developers with fake PowerShell "installers" or "fixes". Mystify has no PowerShell installer or setup script. Only trust official downloads and replies from @Angelydapeely56 and @Livasky on GitHub Releases . 

Getting Started 

Download Mystify-*-Setup.exe (Windows installer) or Mystify-*-Portable.exe (standalone, no install required) from GitHub Releases . 
(Optional) Windows builds are currently unsigned. You can verify your download against SHA256SUMS.txt on the release page: Get-FileHash - Algorithm SHA256 - LiteralPath ' .\Mystify-0.10.0-Setup.exe ' 

Launch Mystify, sign in with your Spotify account, and pick This computer in Devices to play audio natively. (Features like Lossless/FLAC audio require a compatible Spotify Premium plan.) 
Support development: Mystify is free and open-source, and every feature stays free for everyone. If you use Mystify daily and want to help support development, you can sponsor on GitHub or leave a voluntary tip on Ko-fi: 

Core Features 

Native Performance & Offline Playback 

Built directly on the GPU: Written in Rust with wgpu , zero browser processes, fast cached startup, and hardware-accelerated layout and blur shaders. 
Light on RAM and VRAM: Large cached tracks stream from disk instead of sitting in memory, offscreen cover textures release automatically when minimized or sent to the system tray, and background repaints throttle down while the window is unfocused. 
Automatic offline mode & downloads: Mystify detects connectivity drops automatically and switches to your offline playlist downloads and local music files without needing a restart. 
Full local music integration: Scan local folders (MP3, FLAC, OGG, WAV, M4A), play them alongside Spotify tracks, drag them onto Liked Songs , and manage liked local tracks right inside your library. 
Layouts, Liquid Glass & Themes 

Switch freely between Liquid Glass (frosted translucent surfaces, subtle moving album backgrounds, and optional Desktop behind the glass translucency) and the flat Mystify layout. In Settings → Appearance , you can tune Glass blur and Glass opacity sliders natively, turn on Dynamic accent from cover art so controls match the album playing, schedule automatic day/night themes, or browse built-in looks in the Theme Gallery (including light and dark presets). 

| Flat Mystify layout — clean panels, customizable accent colors, and full CSS/JS theming | Theme Gallery — ready-made presets, copy/paste sharing, and live-reloading custom themes |
|---|---| 
Audio Engine, Equalizer & Casting 

Mystify uses its own Rust audio pipeline for gapless playback, loudness normalization, Lossless/FLAC streaming (Premium), and smart crossfade (up to 12 seconds, automatically avoiding overlaps between consecutive album tracks). 

6-band & 12-band Equalizer + Pitch & Key Shifter: Switch between Basic and Pro bands, load presets, apply sound effects, watch the live FFT frequency spectrum from either Settings → Audio or Full-Screen Mode ( F11 ), and shift pitch/key in real time ( -12 to +12 semitones) with an interactive 12-key piano and Camelot notation. 
Per-device audio profiles: Mystify remembers separate volume, normalization, and EQ settings for each output device (headphones, speakers, DACs), and can auto-pause when a device disconnects. 
Smarter queue & shuffle: Right-click Shuffle to pick Random , Balanced (spreads out artists), Fresh (prefers tracks you haven't heard recently), or Smart shuffle . Turn on Keep queue when changing song in Settings → Audio → Everyday listening to hold onto manually queued songs when switching playlists or tracks. 
Multi-room & device casting: Control Mystify remotely over Spotify Connect , or cast straight from the Devices picker to Google Cast , Sonos (with speaker groups and artwork), and DLNA/UPnP receivers on your local network. Mystify streams 192 kbps MP3 to Sonos and DLNA/UPnP receivers. Compatible local MP3s play unchanged. Samsung D-series TVs need a complete, seekable file, so playback can take longer to start. 

Synced Lyrics, Discovery & Listening Stats 

Lyrics are fetched concurrently from Spotify, LyricsPlus, BiniLyrics, and an LRCLIB search fallback so more of your library has timing data. Word-by-word highlighting tracks lead lines alongside overlapping vocals and supporting backing vocals, with romanization for Japanese, Korean, and Chinese tracks and a per-song timing offset saved via the clock button (applied in the mini player too). 

| Synced lyrics — word-by-word highlighting, overlapping vocals, romanization, and per-song timing offset | Customizable Home — reorder or hide shelves, filter Liked Songs by genre/mood chips, and browse What's New |
|---|---| 
What's New feed: Click the sparkles button in the header to see recent albums, singles, and EPs from artists you follow, filtered by All , Albums , or Singles & EPs . 
Discover Weekly customization: Use Spotify's genre and mood pills above the tracklist to refresh your recommendations. Click the selected pill again, or choose All , to return to the weekly mix. Choices appear when Spotify offers them for your playlist. 
Quick discover & Friend Activity: Sample new music quickly with Quick discover and follow what friends are listening to in the side panel. 
Discover Weekly dismissals: Hover a song and click X to hide it from that playlist in Mystify. Hidden songs stay hidden for your account on this computer, including during playlist playback. Use Restore hidden songs above the list to bring them back. Hiding does not sync dislikes to Spotify. 
Private local listening history: Press Ctrl+H to inspect your play history and listening stats (up to 100,000 plays). History stays strictly on your machine in %LOCALAPPDATA%\mystify\listening\ and can be paused or cleared anytime under Settings → General . 
Everyday Workflow & Shortcuts 

Drag single songs or multi-selections onto sidebar playlists, Liked Songs , or the Queue; click a liked track's heart to add or remove it across multiple playlists at once; click any cover art to open a zoomable lightbox (up to 300% zoom with drag-to-pan); use Play once or Snooze song (1/7/30 days) from track menus; and rely on native multi-monitor DPI scaling and touchscreen support. 

| Shortcut | Action | Shortcut | Action |
|---|---|---|---|
| Ctrl+K | Global search | L / Q | Toggle Lyrics / Queue panel |
| Ctrl+F | Filter inside playlist or Settings | Ctrl+Shift+M | Toggle compact mini player |
| Ctrl+J | Jump to currently playing track | F11 | Toggle Full-Screen Mode |
| Ctrl+H | Listening history & stats | Ctrl+Z | Undo track removal (within 30 s) | 
What's New in 0.10.0 

High-Hz Liquid Glass rendering & video fixes (Issue #176): Quality-aware Liquid Glass capture and reach reduction at Reduced/Low graphics settings, multi-monitor refresh-rate detection, and clean NV12 stride and dynamic canvas dimension handling. 
Smaller binary, lower RAM/VRAM & Storage UI: OS-specific wgpu backends, unified rustls TLS (removing native-tls and blocking HTTP), compressed embedded locales and fonts ( ~1.85 MB smaller release binary), on-demand system font loading, tighter cover art/page/track caches, lazy-loaded listening history, plus a Storage & Cache breakdown with per-category Clear buttons and a Cover cache limit picker under Settings → System . 
Settings redesign & optional Discord Rich Presence (Issue #177): Collapsible Settings subsections (auto-expanded when searching), an optional pure-Rust Discord Rich Presence toggle under Settings → General (off by default, clears on pause/close), and a Square cover shape option. 
Spicetify-class Extension & Theme Platform: New Mystify.player ( setCoverVideo , setCoverImage , clearCoverOverride , setStatusBadge ), Mystify.lyrics.registerProvider , and native Mystify.pages Custom Pages APIs; URL installer, @updateURL update checks, Browse Community link, hot-reload polling, Slider/Color extension settings, and an Extension Console & Inspector ; Theme Studio @scheme color scheme switcher, declarative @setting controls, WCAG contrast ratio indicator, and official TypeScript definitions ( docs/mystify.d.ts ). 
Read RELEASE_NOTES.md for the full version history. 
Customize & Build 

Mystify is built to be extended and restyled without touching Rust, and structured cleanly if you want to contribute to the app itself: 

| Guide | What it covers |
|---|---|
| Extension Developer Guide | Build one-file JavaScript extensions running in Mystify's sandboxed QuickJS runtime. Add toolbar buttons, context menus, keyboard shortcuts, settings panels, modals, playlist tools, and webhooks using Mystify.* APIs (plus Spicetify compatibility). Drop any .js file onto the window to install. |
| Theme & Scripting Guide | Author custom .css themes with variables, fonts, custom wallpapers, and panel/player-bar repositioning, plus optional