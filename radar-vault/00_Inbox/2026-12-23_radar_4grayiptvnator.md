---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/4gray/iptvnator
---

# 4gray/iptvnator

> Nguồn: https://github.com/4gray/iptvnator

📺 Cross-platform IPTV player application with multiple features, such as support of m3u and m3u8 playlists, favorites, TV guide, TV archive/catchup and more. 
https://4gray.github.io/iptvnator/ 
IPTVnator 

A free, open-source IPTV player for macOS, Windows, Linux and the browser. Bring your M3U playlists, Xtream Codes account or Stalker portal to watch live TV, browse movies and series, and pick up where you left off. 
Download · Website · Getting started · Gallery 

Important 
IPTVnator is a player : it does not provide or sell subscriptions, channels, playlists or other media. Screenshots show demonstration content. Download only from the official website or GitHub Releases . Learn about unofficial websites . 

Download 
Get the latest stable desktop release from the download page or GitHub Releases . 

| macOS | Windows | Linux |
|---|---|---|
| Apple Silicon / Intel | Installer / portable | AppImage, deb, rpm and more | 
For package-manager commands, experimental Linux Embedded MPV support and nightly builds, see Installation . 
Features 
Your sources together: local or remote M3U/M3U8 playlists, Xtream Codes, and Stalker / Ministra portals. 
Live TV: channel groups, search and favorites, with a multi-channel programme guide for M3U and Xtream. XMLTV imports and catch-up run on desktop. 
Movies and series: posters, seasons, watch history and resume positions; optional TMDB metadata with your own API key. 
Playback options: built-in web players, external MPV/VLC/IINA and experimental Embedded MPV on desktop. 
Watch later: desktop downloads for movies and episodes, plus continue-watching and favorites across sources. 
Make it yours: light and dark themes, 21 language options, keyboard shortcuts and a command palette ( Ctrl/Cmd+K ). 
Use your screen: desktop apps, a self-hosted PWA and a phone remote for the desktop player. 
Full feature list and platform limits · Keyboard shortcuts · All screenshots 
Self-hosted PWA 
Run the browser app and its backend together with Docker: 
docker compose -f docker/docker-compose.yml up --build -d Open http://localhost:4333 . No separate backend container is needed. You can also run a server from the desktop app . Connected clients can share sources. Favorites, Recently Viewed and supported watch progress each have their own synchronization opt-in. A household can add profiles, so each person keeps their own favorites, history and progress; a kids profile keeps the parental lock on. 
The PWA does not include M3U XMLTV, Embedded MPV, managed external-player launching, the download manager or Electron remote-control features. See Docker setup and client connections for configuration, reverse proxies, playback troubleshooting and platform limits. 
Smart TV 
LG webOS and Samsung Tizen 
LG webOS and Samsung Tizen share a dedicated, experimental TV client for M3U, Xtream Codes and Stalker / Ministra sources. It connects to your sources without a separate server; Stalker portals on Samsung TVs, phone setup and the shared source library use a compatible IPTVnator web backend. Developer Mode works without root. 
LG webOS installation 
Samsung Tizen installation and signing 
LG webOS with Homebrew Channel 
On an already-rooted LG, open Homebrew Channel → Settings → Add repository and add either or both URLs once: 

| Channel | Repository URL | App to select |
|---|---|---|
| Stable | https://4gray.github.io/iptvnator/webos/repo.json | IPTVnator TV |
| Nightly | https://4gray.github.io/iptvnator/webos/nightly/repo.json | IPTVnator TV Nightly | 
Return to the app list, select the app and choose Install → Launch . Reopen Homebrew Channel and select Update on that app for new builds. Nightly follows the latest successfully published build from master and may contain bugs. You can keep Stable installed. Each app has its own local settings and playlists, so set up your sources separately. 
You are responsible for changes to your TV. Read the installation precautions and version checks before installing. 
Connecting your sources 
Add sources from your phone by scanning a QR code, or connect the TV to your self-hosted IPTVnator source library. Favorites, history and resume positions currently stay on the TV. 
See the TV README for compatibility, phone setup, source synchronization and screenshots. 
Fire TV / Android TV shell (experimental) 
The Android shell bundles the same PWA used in the browser with an embedded backend. It's designed primarily for Fire TV Stick and Android TV devices with a D-pad remote. You can try it on tablets. Compact phone screens still need layout work. 
The Build TV shell APK workflow can publish a GitHub release, marked as a pre-release by default. For APK builds, installation and remote controls, see the Android shell guide . 
Enigma2 receivers 
Dreaminator is a standalone IPTV plugin and browser-based playlist manager for Enigma2 receivers. Organize channels in a browser and watch with the receiver's remote. Tested on the Dreambox DM520 and Vu+ Uno 4K SE. 
Dreaminator on GitHub · Dreaminator on the IPTVnator blog 
Help and development 
User guides — sources, EPG, playback, downloads and updates. 
Troubleshooting — macOS and Linux startup fixes. 
Build and develop — Node/pnpm setup, local Electron/PWA runs and diagnostics. 
Developer and agent documentation — subsystem contracts; AGENTS.md and the agent workflow cover contribution rules. 
Report a bug or join Telegram / Bluesky . 
Support the project 
Support development through GitHub Sponsors , Ko-fi , or a star on GitHub. 
Contributors 

Show contributors 
License and trademark 
The source code is MIT licensed . The IPTVnator name and logo are unregistered trademarks of the project owner and are not covered by that license. Forks and redistributions, including app-store submissions, must use a different name and their own icon. See TRADEMARK.md .
