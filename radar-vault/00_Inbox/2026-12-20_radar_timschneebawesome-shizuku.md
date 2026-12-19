---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/timschneeb/awesome-shizuku
---

# timschneeb/awesome-shizuku

> Nguồn: https://github.com/timschneeb/awesome-shizuku

Curated list of awesome Android apps making use of Shizuku 
awesome-shizuku 
Languages 
English | 简体中文 | 繁體中文 | Português (Brasil) 

Shizuku allows normal apps to use system APIs directly with elevated privileges using ADB on non-rooted devices. This list compiles a few apps that are known to make use of Shizuku's capabilities. 
More details: https://shizuku.rikka.app/ 
Pull requests are welcome. See Contributing for hints. Closed-source apps are listed in a separate file. See below for details. 
Note 
To stay up-to-date with this list, you can check the daily changelogs . 

| App Store for Shizuku apps This list is now available as an open-source app store for Android called ShizuStore. Downloads and code source are available on GitHub. You can browse every Shizuku app by category, sort by recently added, GitHub star count, downloads or update date, and install or update APKs silently through Shizuku. APKs are downloaded straight from the official developer via GitHub, GitLab, F-Droid, and other sources. Also available on the web . | |
|---|---| 
Table of contents 
Apps Shizuku implementations 
AI agents 
Android Auto 
Android TV 
Audio 
Automation 
Communication 
Customization 
Development utilities 
Device Owner (DPM) 
Display management 
Entertainment 
File management 
Games 
Input methods 
Installer & app stores 
Miscellaneous 
Network 
Patching 
Power management 
Privacy 
Productivity 
Quick settings 
Software management 
Task manager 
Terminals 
Vendor-specific AYN 
Google Pixel 
Samsung OneUI 
MIUI 
Nothing Phone 
Other 

Closed-source apps 
Unlisted apps 

Development libraries Core 
Filesystem 
System 

Miscellaneous content 
Rish shell 
Annotations 
License 
Apps 
Shizuku implementations 
Note 
The official Shizuku app by RikkaApps has not been updated in over a year and is currently broken on Android 17. Below, you can find forks of Shizuku with new features and fixes. 
You should uninstall your current Shizuku version before installing any of the replacements below, otherwise, you may run into installation conflicts. 

kirizuku - ADB-only fork of Shizuku-Next focused on stealth, robust startup methods, and power efficiency: Loopback start without Wi-Fi or USB debugging, event-driven hiding, more ergonomic rish implementation, and low-overhead watchdog GPL-3.0 
Porter - Minimal, maintained Shizuku fork that gives apps ADB access with optional root, plus a compatibility companion for Shizuku-only apps Apache-2.0 
shevery ✨ - Material 3 fork with autostart, TCP mode, Dhizuku, module support and a built-in terminal with AI integration Apache-2.0 
Shizako - A catgirl-mascot edition of Shizuku, a drop-in replacement manager that official Shizuku-API apps connect to without modification (with similar features like shevery) Apache-2.0 
Shizuku (thedjchi's fork) - Fork of Shizuku with autostart, TCP mode and stealth mode (maintenance currently paused) Apache-2.0 
Shizuku Next - Maintained continuation of thedjchi's fork: automated pairing without typing, start method selection, watchdog, in-app shell terminal, app-ops/firewall manager and a Material 3 UI Apache-2.0 
ShizukuPlus - Shizuku fork with an extended API surface for developers, autostart, TCP mode, Dhizuku and more Apache-2.0 
Stellar - Another Shizuku implementation with autostart, TCP mode and a simple terminal (can run commands automatically on startup) MPL-2.0 
Xhizuku - Maintained Shizuku fork with Material 3 Expressive UI, ADB module runner, onboarding wizard, server monitor and built-in diagnostics Apache-2.0 
AI agents 
Aether - Localized, extensible general-purpose AI agent for Android, iOS and macOS, with optional Shizuku and Termux integration for direct device control. GPL-3.0 
Agent-VScreen - Gives any AI agent, on the phone, a computer or the cloud, its own background virtual display to launch and drive apps over CLI, MCP or HTTP, with on-device OCR, a take-over floating window and per-agent permissions MIT 
AndroidHarness - On-device coding agent that routes privileged commands through a Shizuku shell UID, with a Termux-prefixed Linux toolchain as fallback. MIT 
AutoXiao'er - On-device AI agent that visually operates Android apps, with scheduled, notification, and ClawBot task triggers. Supports both Shizuku and accessibility-based control. MIT 
ClawGUI - On-device GUI-agent runner deploying the full ClawGUI brain stack on one phone controlled via Shizuku. Apache-2.0 
DeepSeek Harness for Android - Packages the DeepSeek Harness agent runtime and 21 bundled skills into an APK with no Termux or root needed. Shizuku powers the privileged shell, app control and virtual-display automation; the app can also build and sign its own APK on-device. MIT 
Freefall - Native Android client for OpenAI Skydive with live voice, click-through screen annotations, and Shizuku-powered screen capture and touch input. Requires Skydive access. MIT 
Hermes Agent - Hermes Agent port for Android with a Shizuku privileged shell bridge for on-device actions. MIT 
OmniBot - On-device AI agent with terminal, web browsing, device control, and system integration GPL-3.0 
Open-AutoGLM-Android - Automates actions on your device using the AutoGLM vision language model GPL-3.0 
OpenCyvis - Open-source AI phone that sees your screen and operates apps from natural language tasks, works in the background Apache-2.0 
OpenDroid - Open-source autonomous on-device AI agent that plans and executes multi-step tasks via screen automation Apache-2.0 
OpenMinis - AI-powered agent with Linux shell, browser automation, and system control via Shizuku GPL-3.0 
Operit AI - The most powerful AI agent and AI chat software on Android. Can run commands using Shizuku LGPL-3.0 
rish-mcp - Exposes an Android device's Shizuku shell to AIs as an MCP run_shell tool over an outbound WebSocket relay — run shell commands from Claude or any MCP client with no VPN, ADB, or sshd MIT 
roubao - Open-source on-device AI phone automation assistant based on vision-language models that performs tasks via Shizuku system permissions, no PC needed. MIT (Source code) 
Ruto-GLM - Automation and Multitasking Framework using AutoGLM. Can create virtual screens that agents can run apps on and use multi-window Apache 2.0 
talon - Multi-platform agentic AI harness for Telegram/Discord/Teams/terminal with a Flutter companion app; Shizuku enables silent self-updates and elevated access. Apache-2.0 
Verdroid - On-device AI agent tuned for free OpenRouter/Kilo models, with Termux tools, Shizuku/rish shell access, accessibility control and ebook/PDF translation. GPL-3.0 
Virtual Screen - Gives an AI agent its own Android display to launch and operate apps on while you keep using the main screen, with an on-phone MCP server, PiP progress and take-over control PolyForm-Noncommercial-1.0.0 
Zafiro - Bring-your-own-key AI agent that reads the screen and controls the device through Shizuku, without root. MIT 
Android Auto 
AARE - Open-source phone-side Android Auto reimplementation with navigation, media and messaging; Shizuku routes car audio without root GPL-3.0 
Flywheel - Free and open source alternative to Android Auto aimed at de-googled phones, compatible with existing headunits; Shizuku is used for app embedding and call-audio capture. GPL-3.0 
Open Headunit - Turn an Android tablet or phone into an Android Auto receiver with wired USB, native wireless and dongle support; optionally uses Shizuku to pause Wi-Fi scans during wireless connections. AGPL-3.0 DiAuto - Fork of Open Headunit focused only on BYD cars AGPL-3.0 

UnknownAuto - Sideload and install Android Auto apps from unknown sources on-device, marking installs as Play-sourced via Shizuku MIT 
Android TV 
Applingo - Set one or more languages for any app and keep settings if dropped by the system. Manage language settings in batch easily with modern UI and Android TV support MIT 
flicky - An F-Droid client designed for Android TVs GPL-3.0 (Source code) 
fluffy - An file manager and archive viewer designed for Android TVs GPL-3.0 (Source code) 
RecentAppsTV - Recent Apps overlay for Android TV Propietary 
TVPilot - Remote-first system control and app management for Android TV / Google TV, with optional Shizuku-powered advanced actions Apache-2.0 
Audio 
allEQ - Rootless 10-band system equalizer that hooks the output mix audio session through Shizuku. GPL-3.0 
android-realtime-voice-isolation - On-device real-time voice isolation using Shizuku, GTCRN, and ONNX Runtime MIT 
Castix - Manages background playback restrictions and adds an AMOLED black-screen clock, with Shizuku, Dhizuku, root, LSPosed or accessibility backends. GPL-3.0 
centuryplay - Streams Android system audio to AirPlay 1/2 speakers; optional Shizuku mode provides silent-phone capture via AudioPolicy loopback and removes capture prompts. AGPL-3.0 
Codecobo - Customize Bluetooth audio codecs, sample rates, bit depths, channel modes, and LDAC/LHDC quality settings. Save and automatically restore per-device configurations on reconnect, using Shizuku for silent device association. MPL-2.0 
Echora - Android audio dashcam that uses Shizuku to keep a rolling audio buffer and export recent audio as WAV. Root mode recommended. MIT 
finevolume - Pixel-style volume panel with 120-step precision plus per-app and per-stream volume control, using a Shizuku high-precision audio proxy. Apache-2.0 
MicUp ✨ - Real-time microphone audio processing for Android MIT 
Mixer (1) - Per-app volume overlay intercepting hardware keys Proprietary 
RootlessJamesDSP - An implementation of the system-wide JamesDSP audio processing engine for non-rooted Android devices GPL-3.0 (Source code) 
Separate App Sound - Route selected apps to Bluetooth, AUX, or USB audio while keeping other apps on the phone speaker, with Phone First mode, per-app volume, and Quick Switcher. Proprietary 
SplitAudio - Keeps your music app on Bluetooth and routes every other app to the phone speaker (AudioPolicy UID mix through Shizuku, no root); videos in other apps no longer pause the music. Alpha, tested on Xiaomi 15 / HyperOS 3. MIT 
Spotify Ad Skipper - Watches Spotify notifications and auto-skips ads by restarting playback, using Shizuku to relaunch from background. Proprietary 
VirtuMic - Virtual microphone for Android that allows to spoof microphone audio input. MIT (Source code) 
Volume++ ✨ - Custom volume panel with per-app audio mixing via Shizuku or root MIT 
VolumeManager - Control each app's volume independently GPL-2.0 
wecho - An Android application for global audio effects processing GPL-3.0 
Automation 
Airplane Scheduler - Turns airplane mode on and off on a schedule so your phone goes quiet at night, with overnight ranges, optional Wi-Fi toggling GPL-3.0 (Source code) 
Argus - Tasker-class Android automation where an LLM compiles natural-language rules into a deterministic engine, with an optional Shizuku shell gateway. GPL-3.0 
AutoJs6 - JavaScript-based automation tool MPL-2.0 
AutoSlide - Auto-slide tool that auto-plays short videos and flips reading pages, with floating controls Apache-2.0 (Source code) 
flowpilot - Privacy-first offline automation engine running privileged system actions such as mobile data, airplane mode and dark theme through Shizuku. GPL-3.0 
IMD ✨ - Fork of Geto that hides developer options, ADB, accessibility services and Shizuku itself for restrictive apps like banking, then restores them GPL-3.0 
Latch - Privacy-first Tasker-style automation with local if/then rules, multi-action chains, optional Shizuku/root elevated actions, and no cloud. MIT 
Nothing_Modes - Automation app for Nothing phones (modes, routines, Glyph) that also runs on other Android devices with optional Shizuku GPL-3.0 
PhoneProfilesPlus - Allows automatic or one-click configuration of your device for specific life situations Apache-2.0 
Service-Keeper - Watches background, accessibility and notification-listener services and auto-restarts ones the system kills. GPL-3.0 
Tasker Settings - Helper app for Tasker Propietary 
vFlow ✨ - Visual automation tool that combines tapping, recognition, branching, and system actions into approachable workflows GPL-2.0 
Communication 
Aliucord-Manager - Discord modding tool OSL-3.0 
cally - Call recorder for stock Pixel 6+ devices that captures both call directions via a Shizuku shell-UID audio service, without root or unlocked bootloader. GPL-3.0 
CatShare - Send and receive files over Bluetooth MIT (Source code) 
ClipShare - Cross-platform clipboard sync for text, images, files and SMS; Shizuku keeps the Android clipboard listener running. GPL-3.0 (Source code) 
GhostMode - Makes the phone appear unavailable for incoming calls while keeping LTE/5G data active Apache-2.0 
KDE Connect (Shizuku) - Unofficial KDE Connect fork adding automatic background clipboard sync on Android 10+ via Shizuku and AIDL callbacks. GPL-2.0 
KettuManager - Discord modding tool. Continuation of the abandoned BunnyManager project OSL-3.0 
Lemmy Redirect - A simple app for automatically launching Lemmy links in your preferred Lemmy client. MIT (Source code) 
Mastodon Redirect - A simple app for automatically launching fediverse links in your preferred Mastodon client. MIT (Source code) Bluesky Redirect - Mastodon Redirect fork for automatically launching Bluesky links in your preferred Bluesky client MIT (Source code) 

Myna Call Recorder - Call recorder that works without root through an accessibility service. With Shizuku it can instead record both sides from the call audio itself. No internet permission. MIT 
revenge-manager - Discord modding tool. Another continuation of the abandoned Bunny-Manager project OSL-3.0 
ShizuCallRecorder ✨ - ShizuCallRecorder empowers ADB through Shizuku to record phone calls on non-rooted device! GPL-3.0 
TxtNet-Browser - An app that lets you browse the web over SMS GPL-3.0 
Voice SIP Agent - Turns an Android phone into a cellular-to-SIP gateway: bridges incoming and outgoing calls and their audio to a SIP account or PBX through Shizuku, without root GPL-2.0 
Customization 
Adaptive-Theme - Smart dark mode based on ambient light GPL-3.0 (Source code) 
AmbientMusicMod - Port of Now Playing from Pixels to other Android devices GPL-3.0 
android-perapp-language-selector - Force per-app language settings on Android 13+ without root, even for apps without built-in language options Apache-2.0 
Applingo - Set one or more languages for any app and keep settings if dropped by the system. Manage language settings in batch easily with modern UI and Android TV support MIT 
AutoDND - A simple tool to toggle DND automatically when using specified apps AGPL-3.0 (Source code) 
AutoRotate - Manage automatic rotation of different screens on Android phones GPL-3.0 
BlackOut - Turns grey dark-mode surfaces into true AMOLED black with per-app color rules and force-dark. Shizuku only enables force-dark; root and LSPosed are needed for full functionality Proprietary 
Capsulyric - Displays now-playing lyrics on the status bar and lock screen via Android Live Update and Xiaomi Super Island GPL-3.0 
CarrierVanityName - Carrier Vanity Name is a very simple app to change the carrier names on unrooted Android devices GPL-3.0 
XGesture - All-in-one gesture and one-hand navigation suite with edge panels, floating cursor, offline OCR ball, app freezer and freeform windows via Shizuku. AGPL-3.0 
CleanBar - 1-tap status bar and system icon hider to hide clock, battery, and icons, no root required MIT 
ColorBlendr ✨ - An application to modify Material You colors of your device GPL-3.0 
Commander - Keyboard-first command bar and notification hub; uses Shizuku for recent-app switching and privileged shell controls. MIT 
CustomAnimator - Customize animation speeds on a more fine-grained level GPL-3.0 (Source code) 
DarQ-Reborn - Per-app selectable force dark option for Android 10 and above Apache-2.0 
Dawn-Desktop-Addons - Some Android app widgets and live wallpapers GPL-3.0 
DevBay-Launcher - Developer-focused launcher with debug app sections, folders, gestures and Quick toggle chips for developer options, animations, fonts and wireless ADB via Shizuku. GPL-3.0 
Dragon-Launcher ✨ - Highly customizable, gestures based Android launcher focused on speed and efficiency GPL-3.0 (Source code) 
Droidbubble - Interactive Dynamic Island overlay around the camera cutout with media, notifications and charging indicators; Shizuku hides status-bar icons MIT 
DroidOS ✨ - Tiling window manager, Samsung DEX replacement, popup app launcher Proprietary 
duo-open - System-wide iPhone-Duo frosted-glass fold effect for book-style foldables, driven by the real hinge angle as an accessibility overlay or live wallpaper, with optional Shizuku. MIT 
DuoFold-Android - System-wide iPhone Duo-style fold illusion that reprojects the whole screen from device motion with OpenGL ES, powered by Shizuku. MIT 
EdgeGesture - Edge-gesture app built on accessibility plus Shizuku: edge swipes, back-tap, floating music and task panels, freeform and app-kill actions. AGPL-3.0 
essentials ✨ - Essential tools, mods and workarounds for Pixels. Also compatible with other devices MIT 
expressive-cutout - Offline Dynamic Island following Material Expressive design with notifications, live tiles, and Material You colors GPL-3.0 
Extendroid ✨ - Adds desktop-like multi-window support on Android for smartphones. GPL-3.0 
FreeformShell - Experimental freeform window-manager helper adding title bars, resize borders and display scaling through Shizuku system APIs. Apache-2.0 
gama - Can switch between OpenGL and Vulkan renderers by setting the debug.hwui.renderer system property MIT 
Google-Shortcuts-Launcher - Launcher app-drawer shortcut hub for Google app features; Shizuku launches otherwise inaccessible Google components. GPL-3.0 
GSplit ✨ - Split-screen and freeform multi-window presets with scheduling, boot autostart and overlays; an optional Shizuku ADB shell configures splits. Proprietary 
HyperBridge - Brings the native HyperIsland experience to HyperOS by bridging notifications into the camera cutout UI with themes and widgets Apache-2.0 
Jarngreipr - Launcher for dual-screen gaming devices. Uses Shizuku to map on of the touch screens to controller inputs MIT 
Language-Selector - Allows users to select individual app languages (Android 13+) Apache-2.0 
Lightspeed IAP 💰 - Offline gesture-driven workstation and control layer over OEM setups, using Shizuku for elevated navigation and seamless app switching. Proprietary 
LinkSheet - Restore the Android <12 Url-App-Link-Chooser with Material3 Modified MPL-2.0 
Lockscreen Widgets IAP 💰 - Display widgets on the lockscreen. Shizuku is only required on Android 13 and later MIT (Source code) 
LogCat Live Wallpaper - Live wallpaper that displays Logcat output on screen with customizable colors, fonts and scrolling; uses Shizuku or root for the full log. GPL-3.0 
Majician - Rootless Android system tweaks, device identity spoofer, battery state simulation, DPI controls, and global mock location MIT 
Mohnish Island - Dynamic Island-style live-activity pill for music, charging, calls, navigation and notifications; optional Shizuku hides system banners and enables silent-mode, brightness and call-hold controls MIT 
MultiLocale - A simple app that enables you to add additional (or "unsupported") languages to your device's locale settings, if the OEM (Xiaomi) doesn't let you MIT 
O.status - Minimal status-bar indicator for Wi-Fi, cellular and battery that uses optional Shizuku integration to match system icon colors. Proprietary 
OmniPrompt - A keyboard-first Android command palette that unifies app/device search, and system utilities into an overlay GPL-3.0 
Renoir - Material You theme designer that applies custom overlays through a Shizuku shell command. Proprietary 
SetEditPlus ✨ - Editor for Android System/Secure/Global settings tables with Shizuku/Root modes, change tracking and boot persistence. MIT 
sharemove - Hides apps from Android's share, 'Open with' and APK-installer chooser sheets by suspending or disabling components via Shizuku or root. GPL-3.0 
ShizukuShortcuts - Create launcher shortcuts for shell commands GPL-3.0 
ShizuTools ✨ - Contains some easy-to-use tools to go beyond the level of control allowed by Android System GPL-3.0 
Smart Dock - Transform your phone into a desktop environment with taskbar, recent apps, and start menu GPL-3.0 (Source code) 
Smart Edge - A highly customizable Android side panel inspired by OriginOS MIT (Source code) 
Smart Island - A lightweight Android overlay that turns notifications, calls, and media playback into a floating glanceable island GPL-3.0 
SmartspacerPlugins - Plugins for Smartspacer GPL-3.0 
SuperShade - Notification shade replacement that drives brightness, status bar expansion and power actions through Shizuku shell commands. Proprietary 
SwitchAI - Select, start and manage preferred AI digital assistants with widgets and Quick Settings tiles; Shizuku enables voice input for specific assistants GPL-3.0 
SysReadout-Launcher - Terminal-style launcher that turns the home screen into a live system monitor with pinned status rows, process/connection/DNS tables and an event log, reading system data through Shizuku. GPL-3.0 
System UI Tuner - View and modify hidden settings on Android devices MIT 
TapTap ✨ - Port of the double tap on the back of the device feature from Android 12 to any Android 7.0+ device GPL-3.0 
Tarnhelm ✨ - Clean up tracking from sharing links. Supports custom URL rewrite rules GPL-3.0 (Source code) 
Taskbar - Use a start menu to access apps. Shizuku can unlock additional features Apache-2.0 (Source code) 
WidgetsPro - CPU and battery widgets Proprietary 
YoukiDEX - A full desktop experience layer for Android GPL-3.0 
Development utilities 
80bee-app - Root-free on-device ADB/Fastboot toolbox: boot modes, DPI, DNS, debloater and sideload bypass via Shizuku, plus USB-OTG host mode. GPL-3.0 
ActivityLauncherShizukuPlugin - A Shizuku-based plugin for Activity Launcher that allows launching private (non-exported) activities. GPL-3.0 
ActivityManager ✨ - Launch hidden and unexported activities directly without root Apache-2.0 
adb-ble - macOS menu bar app that uses Bluetooth LE and Shizuku to read the clipboard in the background and toggle Wireless Debugging for one-click ADB. It also mounts phone storage in Finder, mirrors and controls the phone screen, and installs APKs from Finder. MIT 
ADB Captain - ADB toolkit that runs shell commands, app management and log access through Shizuku, with no root required. AGPL-3.0 
Android Code Studio - On-device IDE for building Gradle-based Android projects; Shizuku enables silent installation of the built APK. GPL-3.0 
AndroidAccounts - Dump package names of apps that have registered an account for a user. Proprietary 
Cosmic-IDE - IDE for JVM development. Uses Shizuku for an embedded shell GPL-3.0 
debuggable-app-data-backup - Backup/restore private app data of debuggable apps using Shizuku GPL-3.0 
DEVTools - All-in-one Android dev toolkit: terminals, sensor monitor, app/file managers plus a Shizuku shell helper. MIT 
DroidPerf - Real-time FPS and hardware telemetry overlay that measures true frame delivery from SurfaceFlinger; Shizuku is required for target FPS, frame times and shell-level app detection. Proprietary 
DSU-Sideloader - A simple app made to help users easily install GSIs via DSU's Android feature. Apache-2.0 
dualapp-mediastore-compatibility - Fixes MediaStore & File IO compatibility issues between HostProfile App and WorkProfile/DualApp/MultiApp. Proprietary 
FPS-Meter-Android - High-performance lightweight FPS monitoring overlay inspired by Samsung Perf Z for gaming and performance testing MIT 
FPSViewer - FPS viewer overlay with graph Proprietary 
FrameX-Android - Real-time performance overlay for Android MIT 
get_event - Read /dev/input/event* Proprietary 
IntentX - Explores installed apps and activities and crafts, tests and launches intents with normal, root or Shizuku access; saves intents as shortcuts. GPL-3.0 
LibChecker - An app to view libraries used in apps on your device. Uses Shizuku to determine the installation source of other apps. Apache-2.0 
LogFox ✨ - Yet another logcat reader for Android GPL-3.0 
LogSleuth - Powerful root-free logcat viewer and embeddable logging SDK with live streaming, search, filters, crash/ANR detection and session replay. Apache-2.0 
ManageSensors - Utilizes Shizuku to call AppOps APIs for fine-grained app permission control MIT 
panda-ide - Mobile-first Flutter IDE with code editor, PTY terminal, Git and VS Code extensions; a Shizuku bridge provides ADB-level shell for on-device flutter run. MIT 
roamer - Developer tool overriding SIM country ISO and carrier name via Shizuku, with optional per-app locale syncing. MIT 
RootActivityLauncher Paid 💰 - Launch/interact with (un)exported activities, services, and receivers. Supports Shizuku alongside root. GPL-3.0 (Source code) 
wireless-adb-switch - Widgets & quick settings tile to toggle wireless debugging (with KDE Connect integration) GPL-3.0 
Device owner (DPM) 
Déchaîner - Blocks adult content as Device Owner; Shizuku runs the dpm set-device-owner setup command. Apache-2.0 
Dhizuku - Shizuku-inspired app that allows sharing DeviceOwner permissions to third-party apps GPL-3.0 
harbor - Work-profile manager with optional Shizuku tools for automation Apache-2.0 (Source code) 
OwnDroid ✨ - Manage your device with Device owner privileges GPL-3.0 MDPC - Fork of OwnDroid with added features GPL-3.0 

Webview Kiosk - Turns a device into a locked-down kiosk web page with URL filtering, MDM, MQTT and UnifiedPush support; Shizuku or Dhizuku can provision device owner. AGPL-3.0 
Display management 
Adaptive-Hz - Automatically switches display refresh rate between 60Hz and 120Hz based on user interaction. Designed for Samsung devices without true adaptive refresh MIT 
akiHz - Lightweight refresh rate switcher with Quick Settings tile, automatic rate detection, and floating FPS monitor MIT 
android-display-extend ✨ - Display manager for physical and virtual displays with a built-in virtual touchscreen. Great for use with scrcpy --new-display on a PC GPL-3.0 
android-display-mirror ✨ - Screen mirroring hub with support for sharing screen content over AirPlay, Moonlight/Sunshine, and DisplayLink GPL-3.0 
BetterNightLight - Grants advanced control over Android's native Night Light: scheduling, boost phases and precise colour temperature through Shizuku or root secure-settings access. GPL-3.0 
deskcontrol - Turns your phone into a touchpad and keyboard for a single app running on a wired external display GPL-3.0 
Dextop ✨ - Desktop environment using Samsung DeX or Shizuku with multitasking and custom resolution GPL-3.0 
Fold_Switcher - Switch between various display folding states on foldable devices Apache-2.0 
GrayPause - Keeps your phone in grayscale and runs self-ending color breaks on a timer, with a Quick Settings tile, launcher shortcuts, countdown notifications and per-app color exceptions GPL-3.0 (Source code) 
Grayscaler - Keep your phone mostly monochrome, but allow apps like camera to be in color GPL-3.0 
magicdesk - Open-source Android 15+ workstation with native windows, external displays, desktops and Termux integration via Shizuku GPL-3.0 
OneHZ - Refresh-rate controller for Samsung and Xiaomi/Redmi/POCO displays with reusable multi-tier profiles, per-app rules, per-profile video mode and AOD brightness through Shizuku; no root or accessibility service. MIT 
PortalPad - Turns your phone into a trackpad, air mouse, and remote for external displays like AR glasses, monitors, and TVs MIT 
SecondScreen - Better screen mirroring for Android devices Apache-2.0 (Source code) 
Tideo Auto Brightness - Glass-box adaptive-brightness replacement with explainable decisions and circadian support. MIT 
XDesk - Runs Android apps or a Linux desktop on an external, car or wireless display, with the phone as touchpad and keyboard; based on Termux:X11, no root required. GPL-3.0 
Entertainment 
Aniyomi - Tachiyomi fork with anime support and plugin management using Shizuku. Apache-2.0 
BiliDownOut - Export videos downloaded from the Android version of Bilibili GPL-3.0 (Source code) 
Crosstune - Opens any music link in your preferred app with exact match, playlists and synced lyrics; one-tap setup via Shizuku GPL-3.0 
hlbmerge_flutter - Merge and export BiliBili cache files into MP4, supports mobile and computer client Apache-2.0 
Hush - Skips Spotify ad breaks by restarting Spotify in the background, with optional Spotify-only DNS filter; works via Wireless debugging or Shizuku GPL-3.0 
Mihon - Manga reader using Shizuku plugin management. Independent successor of Tachiyomi. Apache-2.0 Mihon/Tachiyomi has several other active forks, including TachiyomiSY and TachiyomiAZ 

File management 
Buge-Files - Material 3 Expressive file manager that installs APKs through Shizuku in addition to storage browsing and management. GPL-3.0 (Source code) 
Butler IAP 💰 - Fast, private file explorer for power users with tabs, trash bin, regex search, app manager, and root/Shizuku support GPL-3.0 
Continuum Explorer (Memories) - Desktop-class multimedia file manager for DeX, tablets and phones with media/PDF viewers, archives, network storage and game saves, using Shizuku for privileged file access. GPL-3.0 
FileExplorer - File manager for local, root, archives, network shares, cloud, vaults and storage analysis MIT 
fluffy - An file manager and archive viewer with Android TV support. Supports full file access using Shizuku, if enabled in settings GPL-3.0 (Source code) 
immich-cloud-media - Cloud media provider that surfaces a self-hosted Immich library in Android's system photo picker, configured via Shizuku or ADB. GPL-3.0 
KArchiver - Android file manager built around archives: browse storage, open and edit ZIP/TAR/7Z in place, search inside files and archives, with an optional Shizuku or root engine for restricted paths GPL-3.0 
MaterialFiles ✨ - Material Design file manager for Android GPL-3.0 Ordo - MaterialFiles fork with music and video players, an encrypted vault, storage analysis, a 30-day trash and on-device AI file commands; Shizuku or root for protected folders GPL-3.0 

MP-Manager ✨ - Dual-pane Material file manager focused on APKs as an open-source MT Manager alternative, with root and Shizuku privileged file management. GPL-3.0 Hexora - MP-Manager fork with archive browsing, built-in editor and APK tools, plus Shizuku support for elevated access GPL-3.0 

NFile - File manager with Android folder access using Shizuku GPL-3.0 ZenFile - NFile fork with built-in remote file server support GPL-3.0 

plain-app - Self-hosted web dashboard to manage files, media, contacts, SMS and calls from a browser, with Shizuku for privileged SMS deletion. AGPL-3.0 
RippleFiles - Expressive Material file manager with local and cloud storage plus Shizuku-gated Android/data access. MIT 
Root Files - Tabbed file manager with root and Shizuku access, archives, network shares and custom themes GPL-3.0 
ROSE - Modern file manager with Material 3 UI, archive support, recycle bin and Shizuku access to Android/data and Android/obb without root. GPL-3.0 
SDMaid-SE ✨ IAP 💰 - SD Maid 2/SE is Android's most thorough cleaning tool GPL-3.0 (Source code) 
sync-to-android-data - Syncs files in and out of restricted Android/data folders when target apps open or close MIT 
twig - Size-first dual-pane file manager (~7MB) for local, archives, FTP/SFTP/SMB/WebDAV/S3/restic/Jellyfin GPL-3.0 
UnscopeMyData - Moves app data in and out of scoped storage folders using Shizuku for elevated file access. GPL-3.0 
Voyager - Material Design 3 file browser for local storage, SFTP, FTP, SMB and WebDAV with an optional Shizuku session GPL-3.0 
XArchiver - File manager with built-in archive support MIT 
XClean - Rule-based cleaner with Normal, Shizuku and Root engines for clearing app junk. Proprietary 
XFiles - Offline file manager with root and Shizuku support for full filesystem access GPL-3.0 
ZhuFiler - Open-source Material You file manager with archive, editor, media playback, APK handling and Shizuku-backed privileged access. MIT 
Note 
See here more file managers (closed-source) 

Games 
ADOFAI-Key-Viewer-Mobile - Overlay key visualizer for ADOFAI and rhythm games; reads hardware input events through Shizuku getevent for ultra-low-latency touch visualization, KPS tracking and click counting. Proprietary 
AimBuddy - On-device aim assistant for Android games: real-time screen capture, object detection and target-tracking overlays; optional assisted input through Shizuku injectInputEvent. Proprietary 
Ascent - A tool for retrieving gacha history links from Mihoyo games AGPL-3.0 
BDroid_X - Browndust II Mod manager MIT 
Cinderbox-Companion - Companion app for Stardew Valley on Android with Steam Cloud save sync, game file download, and SMAPI mod management MIT 
CloudSync-Mobile - An app that allows you to sync your Stardew Valley saves across multiple devices GPL-3.0 
FramePulse - Non-root real-time FPS monitor, floating HUD, and benchmark recorder using Shizuku. MIT 
lac-tool - Manage maps, wallpapers, and screenshots for the game 'Los Angeles Crimes' GPL-3.0 
linkura-localify - Localization plugin for Link! Like! LoveLive! that translates game text via LLM GPL-3.0 
LOModInstaller - Mod manager for the game 'Last Origin' Proprietary 
MAA-Meow - Run MAA natively on Android for one-click Arknights daily tasks with foreground and background modes AGPL-3.0 
mt-en-applier - One-tap installer for the unofficial English patch of the Mushoku Tensei mobile game, copying files via Shizuku with no root or PC. Proprietary 
Nibnya - An Android NBT editor for Minecraft Bedrock, powered by Shizuku for /data access AGPL-3.0 
Okkei Patcher - Companion app for localizing the Android version of CHAOS;CHILD visual novel GPL-3.0 
pf-tool - Easily import and share Polyfield maps GPL-3.0 
pogoplusle - Skip the pairing dialog when connecting a Pokémon GO Plus Apache-2.0 
ShinGen - Genshin Impact Auto-Conversation Clicker MIT 
SolarLanDroid - FNF mod launcher for Android based on Solar Launcher. Manage mods, GameBanana deeplinks, and Material You UI; uses Shizuku for file access on Android 11+. GPL-3.0 
stalker - Save data viewer & editor for Shadow Fight 2 GPL-3.0 
SwiftSense - Gaming tuner that uses Shizuku to freeze background apps, disable packages and raise sensor sampling rates. GPL-3.0 
translatefgo - Fate/Grand Order game translation project MIT 
WaffleBoost - Free, open-source ADB game booster: 27 tweaks over wireless debugging, reverted when you stop playing. Optional Shizuku fallback (not yet tested on device). MIT 
Input methods 
8bitdo-xbox-bridge - Makes the 8BitDo Ultimate Wired Controller for Xbox work as a real system-wide gamepad on Android TV via the reverse-engineered GIP protocol and Shizuku uinput injection. MIT 
BiBi Keyboard - AI-powered voice input method keyboard; Shizuku or root keeps its floating-ball and volume-key background service alive. Apache-2.0 
ButtonSilencer - Blocks faulty headset and IEM remote buttons without disabling the phone's own buttons; Shizuku provides the privileged path for screen-off headset input protection. MIT 
C9 - Efficient grid-based cursor provided alongside a traditional cursor. Shizuku is only required on Android 11. Apache-2.0 
GameShift - Auto-switches the default home launcher when a game controller connects and restores it on disconnect, using Shizuku without root. Apache-2.0 
Joycon2Android - Connects Nintendo Switch 2 Joy-Con controllers over BLE and exposes them as system-wide virtual gamepads via a Shizuku UHID relay. GPL-3.0 
KeyMapper ✨ - An Android app that changes what the buttons do on your devices! GPL-3.0 (Source code) 
keysync - Play games using mouse and keyboard on Android device; keymapper for games Apache-2.0 
OpenMapper - Free open-source gamepad keymapper using Shizuku for touch injection with sub-millisecond latency; alternative to Mantis and Panda. PolyForm-Noncommercial-1.0.0 
pastiera - Android keyboard specialized for Physical Keyboard Devices. Uses Shizuku for trackpad gestures GPL-3.0 
Steam Controller for Android - Uses the Steam Controller 2026 as a real Android gamepad via Shizuku-backed Linux uinput; USB, dongle or BLE. MIT 
TitanPad - Converts the Titan2's Physical Keyboard's capacitive input into mouse and scroll gestures. Uses Shizuku for reading the trackpad input and setting up virtual HID devices Apache-2.0 
XtMapper - Keymapper for Android x86 GPL-3.0 
Installer & app stores 
APKUpdater - APKUpdater fork adding Shizuku-based silent installs next to its APKMirror, Aptoide, F-Droid and IzzyOnDroid sources. GPL-3.0 
AuroraDroid - FOSS F-Droid client with silent installs via Shizuku/root and automatic updates GPL-3.0 (Source code) 
AuroraStore - An open-source alternative to Google Play Store with privacy and modern design GPL-3.0 (Source code) 
BHub - Download, install and share mods easily Proprietary 
Droid-ify - Material F-Droid client GPL-3.0 (Source code) Omnify - Droid-ify fork that also installs apps from external sources, with a Shizuku installer and a Works with Shizuku discovery row. GPL-3.0 

ffupdater - FFUpdater: Updater for privacy-friendly browser GPL-3.0 (Source code) 
florid - Material3 F‑Droid Client GPL-3.0 
GitHub-Store - App store for GitHub releases with discovery function Apache-2.0 (Source code) 
instafel - Updater app for Instafel, an Instagram mod MIT 
InstallerX-Revived ✨ - Modern and functional Android app installer replacement GPL-3.0 
InstallWithOptions ✨ - Simple-ish app using Shizuku to install APKs on-device with advanced options MIT 
IzzyOnDroid - An unofficial client for IzzyOnDroid F-Droid Repository GPL-3.0 
KingInstaller - APK installer that spoofs the Play Store installer identity to bypass app-visibility restrictions, installing via intents, Shizuku or root GPL-3.0 
LocalAndroidStore - Private app catalog that installs signed GitHub and F-Droid releases, optionally through a Shizuku-owned install session. MIT 
multistore - Aggregates third-party app stores into one catalogue to search, compare, download, and update APKs GPL-3.0 
Neo-Store - An F-Droid client with modern UI and an arsenal of extra features GPL-3.0 (Source code) 
Obtainium - Get Android App Updates Directly From the Source GPL-3.0 Discoverium - Obtainium fork for discovering and installing apps from source, with Shizuku, Dhizuku and Sui install backends. GPL-3.0 
ObtainX - Obtainium fork with Material 3 UI redesign GPL-3.0 (Source code) 

Orion Store - App store for modded apps GPL-3.0 
PI - Package installer that allows overwriting the package requester and executor MIT 
SAI - Android split APKs installer GPL-3.0 (Source code) 
Shell Installer - Install APKs and split bundles with shell privileges via Shizuku, on-device Wireless ADB or root; installer-identity spoofing, security scan and ad neuter GPL-3.0 
ShizuCoreFetch - Shizuku-powered app manager with silent installs, updates, and batch operations GPL-3.0 
Shizuku Package Installer - A lightweight app installer replacement with split APK support Apache-2.0 
ShizuStore ✨ - App store for Shizuku apps. Based on this awesome-shizuku list and installs APKs straight from their upstream sources GPL-3.0 
tern - Obtainium-style updater that verifies package name, signing certificate and publisher checksums before installing via Shizuku, Dhizuku, root or the system installer on phones, tablets and TV. GPL-3.0 
universal-installer - Install and manage APK packages with split APK support, silent install via Shizuku, and VirusTotal malware scanning GPL-3.0 
Vyxel Apps IAP 💰 - GitHub-backed app store with signature verification and silent installs through Shizuku. AGPL-3.0 
yuki - Catalog and storefront for open-source Shizuku apps, crawled from GitHub MIT 
Miscellaneous 
abCheck - Device and system diagnostics with hardware info, tests, live monitors and battery tools; Shizuku unlocks additional read-only diagnostics Apache-2.0 
AppBooster - GUI for Android's builtin dex2oat utility, allowing DEX code of installed apps to be re-optimized Apache-2.0 
CaptureCap - Screen and audio recording and streaming app, no root required MIT 
Device Watch - Offline device monitor with widgets, per-app usage insights and a charging screensaver; optional Shizuku access reveals battery statistics, real CPU/GPU load and temperatures. GPL-3.0 
Fern - Material 3 live system monitor for CPU, RAM, storage, battery, thermal and network; Shizuku/root Advanced mode for real per-app CPU/RAM, thermals and force-stop. MIT 
FluxLinux - Run full Linux desktops on Android with 12 distros, PRoot/Chroot, XFCE4, X11 and PulseAudio; Shizuku applies the phantom-process fix GPL-3.0 
ghostlock-app - One-tap CVE-2026-43499 privilege-escalation app granting temporary uid 0 across many stock devices; Shizuku-required kernel profiles run through a shell Shizuku. Apache-2.0 
HiddenAlarmRevealer - Find the reason why the alarm icon is active in the status bar Proprietary 
IrisShot - Scrolling-screenshot tool for Android games that auto-scrolls and stitches long captures using MediaProjection or Shizuku-powered shell capture. Proprietary 
KeiOS - System utility console with a local MCP server, GitHub release tracking, privileged installs via Shizuku or root, and Blue Archive helper tools Apache-2.0 
kiosk-satellite - Home Assistant kiosk: voice satellite, synchronized music and photo screensaver, with Shizuku used for privileged APK updates and device bridging. Proprietary 
krude - All-in-one app and workflow launcher. Uses Shizuku for process killing and file management MIT 
Mafza - Emergency actions runner with one configurable profile, external emergency triggers, and a safe Dry Run mode Proprietary 
NekokoLPA2 - Cross-platform eSIM/eUICC manager; on Android it asks Shizuku to open the shell-only QRTR socket for Telephony/TMAPI profile operations MIT 
NotiFixer - Android utility to make notifications persistent/undismissable using Shizuku MIT 
OnStop2FinishAndRemoveTask - Automatically close selected apps when you exit them to save power and memory Apache-2.0 
overlay-translator ✨ - Real-time on-screen translator for games, visual novels, and manga with on-device/cloud OCR and floating overlay Apache-2.0 
PhoneDiagnosticTool - On-device phone diagnostics for CPU, GPU, battery, RAM, storage, sensors and display, with optional Shizuku/root elevated readings. MIT 
PoC-Deployer-System - Exploits CVE-2024-31317 for Zygote injection, integrating remote terminal and file transfer capabilities MIT 
Rainy Screenshot - Silent screenshots and screen recording through a Shizuku or Porter privileged shell instead of MediaProjection. Proprietary 
Screen Recorder - Screen recorder with internal audio capture routed through Shizuku. MIT 
silent-alarm - Earphone-first alarm clock that keeps alarms alive on aggressive OEM ROMs with a Shizuku or root watchdog that restarts the app. AGPL-3.0 
SimpleWear - A simple app for controlling your Android devices from your WearOS watch Apache-2.0 (Source code) 
telegram-rc - Remote control your device via Telegram messages BSD 3-Clause 
TinyKit - 39 KB toolbox of one-tap Shizuku tweaks: hide developer options, ad-blocking DNS, per-app camera/mic and background blocking, APK backup, cache cleaning, free hotspot and Shizuku start/stop. MIT 
VineOS - Android VM engine; Shizuku probes shell privileges for the no-root ADB and wireless debugging path. GPL-3.0 
Network 
ADNS - DNS-based ad blocker for Android MIT 
Bluetooth Bouncer - Per-device Bluetooth auto-connect control that stays paired; policy enforced via Shizuku. GPL-3.0 
bunnylock - Lock 2G/3G/4G/5G bands, RATs, frequencies and cells without root, picking the best backend available (Qualcomm, MediaTek, Pixel Tensor, Exynos, radio HAL) GPL-3.0 
CellReader Paid 💰 - Can read cell tower info on Android MIT (Source code) 
de1984 - App firewall without using an VPN; can also manage packages MIT 
delta ✨ - Hotspot manager using Shizuku BSD-3-Clause 
Dolphy-App - NFC, BLE, and IR multi-tool for wireless protocol research GPL-3.0 
EasySpot - An app that allows you to turn on your hotspot remotely via Bluetooth - think Apple Continuity, but for everyone GPL-3.0 
EtherTether - Ethernet tethering with a fixed IPv4 address of your choice (for example for link-local devices) or normal DHCP, for any USB-C Ethernet adapter; profiles, Quick Settings tile, widget and automatic start on plug-in Apache-2.0 OR GPL-3.0-or-later 
FindMyDevice - Secure & open-source alternative to Google's FindMyDevice service. GPL-3.0 
FireWall Blocks - Dual-mode firewall: blocks internet access using Shizuku or a standard local VPN interface or both. MIT 
hikari-adblock - No-root ad/tracker/malware blocker with local VPN DNS filter plus Shizuku iptables/nftables firewall modes GPL-3.0 
Hostman Root - Preview & edit the /etc/hosts file MIT 
hotspot_channel_setter - Lists and applies the Wi-Fi hotspot SoftAP 2.4/5 GHz channel via Shizuku or root and persists the choice across reboots. Proprietary 
MaybeEdgeScanner - Route-pairing network scanner probing TCP/TLS/HTTP targets, with optional Shizuku-assisted radio diagnostics. AGPL-3.0 
NaiveproxyForAndroid - A simple application to run Naiveproxy on Android MIT 
NetManager - Material cell-network monitor for 4G/5G NR with tower map, drive tests and speed tests; a Shizuku shell bridge unlocks extra network data. GPL-3.0 
NetSwitcher - Fast Wi-Fi, mobile-data and Ethernet switching via app, shortcut, widget or QS tile using Shizuku or root. Proprietary 
NetToggle - A lightweight Android Quick Settings tile to force 5G Only, 4G Only and preferred network modes using Root or Shizuku GPL-3.0 
Network Scanner - Offline, privacy-focused scanner that discovers devices on your local network with hostnames, open ports and device types, using Shizuku or root to read the ARP table so MAC addresses and vendors show on Android 10+ GPL-3.0 
NetworkSwitch - Android app for 4G/5G network mode switching GPL-3.0 
nobita - Records Bluetooth HCI traffic into Wireshark-compatible PCAPNG files on-device using Shizuku. Proprietary 
Quintz - Rootless Wi-Fi band locker and BSSID steering tool that pins Android to 5/6 GHz via Shizuku, with AP telemetry and an RF direction finder. MIT 
RKNHardering - Detects VPN/proxy circumvention tooling on-device using community-verified checks, with privileged probes via Shizuku or Root. AGPL-3.0 
ShizuWall ✨ - Open-source app firewall that doesn't depend on VPNs or root GPL-3.0 
Shizzi - Rootless Wi-Fi tethering bypass via Shizuku Proprietary 
sing-box - Universal proxy platform. Uses Shizuku for per-app proxying GPL-3.0 (Source code) 
Traffic Light - A persistent network speed tracker in your status bar GPL-3.0 (Source code) 
WG Tunnel - A FOSS Android client for WireGuard and AmneziaWG with auto-tunneling. MIT 
WiFi Portal - Applies captive-portal probe settings via Shizuku with backup, verify-before-write and regional presets. Proprietary 
wifi-password-manager - Simple app using Shizuku to manage & view saved Wi-Fi passwords MIT 
WiFiList Paid 💰 - View your saved WiFi passwords on Android 11 and later without root Proprietary (Source code) 
Patching 
LSPatch - A non-root Xposed framework extending from LSPosed GPL-3.0 
Morphe - User-friendly YouTube patcher based on Universal-ReVanced-Manager GPL-3.0 (Source code) 
NPatch ✨ - Rootless LSPosed-based Xposed framework that injects the Xposed API into target APKs GPL-3.0 
Universal-ReVanced-Manager - ReVanced patcher that has extra features the official manager doesn't have GPL-3.0 
Power management 
Amply - Easy control of charging limits. Temporarily allows one full charge, then automatically restores your protective charge limit GPL-3.0 
BatStats - Battery monitor with stats via Shizuku GPL-3.0 
Batt - A simple app that shows battery status information on Android 14 and later. GPL-3.0 
Battery - Battery health and hardware analysis; Shizuku provides the elevated shell for deep battery parameter reads. MIT 
Battery-Monitor - Track and log battery capacity and parameters over time using Shizuku GPL-3.0 
battery-stats-changer - Open source app to visually change battery data via Shizuku GPL-3.0 
BatteryWatch - Shows what drains your battery from batterystats, monitors charging (rate, capacity, overheating) and applies reversible fixes; with Shizuku it restricts and force-stops apps directly. No internet permission. MIT 
DozeTap - Screen timeout presets that grant WRITE_SECURE_SETTINGS in one tap through Shizuku. Apache-2.0 
EnforceDoze ✨ - Enable Doze mode immediately after screen off and turn off motion sensing to get best battery life GPL-3.0 (Source code) 
NoMoreBackground ✨ - A fire-and-forget program to stop Android apps from running in the background GPL-3.0 (Source code) 
PULSE // BATTERY - Overnight per-app alarm-wakeup report with verified one-tap standby restrict and revert, plus wake lock and alarm diagnostics, Doze controls and APK backup MIT 
RebootNya - Advanced reboot menu with Shizuku support Apache-2.0 
ScreenOff - Turn off your Android's screen without entering standby/sleep mode Proprietary 
ShizuPulse - Power and performance profile manager using Shizuku for battery saver, fixed performance mode, refresh rate, animation scales, cached-app freezer, and per-app game/standby controls. GPL-3.0 
sleep-timer - Sleep timer that can pause media, and turn off WIFI/Bluetooth/Display GPL-3.0 
Stop - Background app blocker that force-stops selected apps after you leave them via Shizuku, with new-install prompts and Play-safe updates GPL-3.0 
USB PD Bypass - Toggles USB PD battery-bypass mode at charge thresholds via Shizuku with self-healing recovery. Proprietary 
volt - Greenify successor: scored app hibernation with UnifiedPush wake-on-push via Shizuku GPL-3.0 
wakelogs - Analyzes display wakeups, CPU activity, alarms and device rest with Shizuku-based system diagnostics. GPL-3.0 
zukulock - Very lightweight app that locks the screen when launched. Helps reduce wear on the power button MIT 
Privacy 
Amarok-Hider - Hide your private files and Android apps with just one click Apache-2.0 (Source code) 
AntiForensic-Tools - An application designed to silently protect user data from powerful adversaries GPL-3.0 
anubis - App manager that freezes/unfreezes app groups based on VPN state via Shizuku pm disable, so frozen apps cannot detect or bypass the VPN. MIT 
AppLock ✨ - Lock sensitive apps with a PIN and optionally biometrics MIT 
AppOpsNext - Android 15+ AppOps manager with permission templates, batch changes, install history and diagnostics via Shizuku GPL-3.0 
AvarionX-Android-Antivirus - On-device antivirus with local malware/APK scanning, download monitoring and DNS filtering; Shizuku powers ransomware-style behaviour monitoring MPL-2.0 
Monica - Local-first Bitwarden/KeePass password vault with TOTP; Shizuku keeps autofill protection running in the background. GPL-3.0 
PhoneGuard - Guards an elderly relative's phone against apps that take over the screen; with Shizuku it force-stops or disables the offender and revokes its overlay and accessibility access. Remote rescue via encrypted ntfy. Alpha. MIT 
Privacify - Privacy control center: permission scanner, sensor-usage timeline and privacy score, with Root/Shizuku advanced hardware controls. Apache-2.0 
PrivacyFlip - Manage your device privacy based on lock/unlock state MIT (Source code) 
RedirectGuard - Intercepts unwanted ad redirects and deep links to prompt before opening external apps, terminating redirected processes with Shizuku Apache-2.0 
TempDeGoogle - Reversible Graphene-style privacy sandbox: freezes Google packages via Shizuku, blocks Google/telemetry traffic with a local VPN firewall, inspects app trackers, and isolates apps in a Work Profile MIT 
Productivity 
Blink - A persistent, highly customizable 20-20-20 rule eye-care timer that uses Shizuku to whitelist itself from Android's battery optimizations GPL-3.0 
ClipHistory - ClipHistory seamlessly saves the text you copy, so you can find and copy it again later. Works with any keyboard, with one-tap copy from Quick Settings and a super clean, highly customizable design. Passwords auto-delete if you want, and screenshots are blocked. Encrypted, private and 100% offline. MIT 
Cresto - To-do app with AI capture, calendar sync and reminders; its Quick Settings current-screen extraction captures the screen through Shizuku shell access. Apache-2.0 
Curbox ✨ - Tool to reduce screen addiction and view usage analytics GPL-3.0 (Source code) 
DetoxDroid - Digital Detoxing: Use your phone rather than letting your phone use you GPL-3.0 
HyperCopy - Clipboard-to-app jump tool watching copied links and opening them directly in the right app via Shizuku or LSPosed monitoring. Proprietary 
input-leaf - Android client for Input Leap/Deskflow: control your phone with your PC mouse and keyboard over LAN using Shizuku input injection, no root. Apache-2.0 
quickdash - Floating productivity dashboard with UPI/PayPal collection and chat shortcuts; a Shizuku bridge unlocks privileged system capabilities. GPL-3.0 
Sefirah - Windows-Android integration for clipboard, notification, file, SMS and call sync; Shizuku enables clipboard on Android 10+. GPL-3.0 
Quick settings 
AlwaysOnDisplayToggle - An Android quick setting to toggle Always on Display MIT (Source code) 
Better Internet Tiles - Bring back Wi-Fi and mobile data tiles on Android 12 or higher + a better-unified internet tile GPL-3.0 (Source code) 
DataSimTile - Tile to switch the default mobile data SIM Apache-2.0 
DisplayToggle - Provides quick settings tile and shortcuts to turn off the display without locking the screen or stopping foreground running apps MIT (Source code) 
DNS Toggle - Quick Settings tile for Private DNS toggling and configuration, with optional advanced automation. MIT (Source code) 
ManualRotate - Quick-settings tile switching portrait/landscape without rotating the phone; optional Shizuku override for apps that lock orientation. GPL-3.0 
Private DNS Quick Setting - QS tile for toggling the private DNS setting on or off GPL-3.0 (Source code) 
PrivateDNSAndroid - Quick settings tile to switch active private DNS server MIT 
Quick-Tile Settings - QS tiles for toggling USB debugging and switching private DNS hosts GPL-3.0 (Source code) 
SensorsOff - Enable/Disable device sensors via quick settings Apache-2.0 
Tooler - Quick Settings tiles for lock screen, private DNS, grayscale and charging, executed through Shizuku. MIT 
Software management 
ADB Application Manager Pro - All-in-one app and device manager for debloating, freezing, installing, backing up and tweaking hidden settings through Shizuku or ADB. GPL-3.0 
AppDualZuku - Manages multiple app instances in isolated or shared workspaces (managed profiles) using Shizuku, with an optional root backend. Proprietary 
AppManagerNG - Fork of AppManager to inspect, debloat, back up, freeze and control Android apps; works with Shizuku, ADB, Dhizuku or root. GPL-3.0 
Appslim - Android runtime analyzer profiling launch behavior, CPU/memory and Dex calls, then slimming apps through hooks, rules and Shizuku or root actions. Proprietary 
AppVaultX - High-performance app manager powered by Shizuku GPL-3.0 
Blocker - Enable/disable Android components such as activities, services, receivers, and providers Apache-2.0 
Buge App Manager - An app manager focusing on permission management GPL-3.0 
Canta ✨ - Uninstall any app without root LGPL-3.0 (Source code) 
CloneCat - Clone and manage apps across work profile, private space, dual apps, and secondary users with home screen shortcuts GPL-3.0 
CloneSpace - App cloner and isolated multi-user workspace powered by Shizuku that runs extra copies of apps in separate profiles without duplicating APKs or needing a PC. Apache-2.0 
Dexor - Ahead-of-time (AOT) bytecode compilation and dexopt runtime manager for Android applications MIT 
DisabledLauncher - Android app that disables unused apps while still allowing convenient access to them MIT 
DroidUtility - Non-root utility suite for debloating, system tweaks and privileged shell execution through Shizuku, aimed at mobile-only developers. MIT 
FreezeYou - Improve your device's speed and battery life by freezing crappy software manually or semi-automatically Apache-2.0 (Source code) 
Hail ✨ - Freeze, hide, or disable any app. Create and organize app groups that can be frozen with one click. GPL-3.0 (Source code) 
Insular - Complete FLOSS fork of Island Apache-2.0 (Source code) 
Inure App Manager 15-day trial IAP 💰 - Android app manager for both rooted and non-rooted devices GPL-3.0 (Source code) 
Island - Isolate and clone apps for privacy protection and parallel running Apache-2.0 (Source code) 
krude - All-in-one app and workflow launcher MIT 
Minimal Kernel Manager - Kernel manager and system monitor with battery stats, apply-on-boot and hidden-app support via Shizuku or root. GPL-3.0 
MMRL Root - Manage your Magisk module repository GPL-3.0 
Package Manager - A powerful app to manage both system and user apps GPL-3.0 (Source code) 
Thor - App manager with freeze and install capabilities. GPL-3.0 (Source code) 
UpgradeAll - Check updates for Android apps, Magisk modules and more! GPL-3.0 (Source code) 
User-Hopper - Create, start, stop and delete guest and secondary users on devices where the maker disabled multi-user support GPL-3.0 
VOID // APPS - Shizuku app manager: suspend, disable, debloat presets, permissions and AppOps, autostart, per-app network block, APK/XAPK installer and cleaner. Every change is read back from Android MIT 
Youki Users ✨ - Standalone Android multi-user manager to create, switch and delete user profiles with custom photos. GPL-3.0 
Task manager 
Android Monitor (Preview) - Task-Manager-style system monitor with live CPU, GPU, RAM, network and thermal graphs; Shizuku unlocks real CPU usage, the process list and End task. MIT 
KillMyApps - Background process killer to improve battery life and performance via Shizuku or root GPL-3.0 
memhogs - Which apps are eating your phone's memory. Per-app breakdown via Shizuku, helpers grouped under the app that owns them MIT 
MemorySnapshot - On-device Android memory observer: per-app/process PSS tracking, snapshot save and compare, with data gathered via Shizuku or root. Proprietary 
Pensum ✨ - Windows-style Task Manager for Android GPL-3.0 
Pulse - All-in-one toolbox built around a live task manager: CPU, memory, storage, network and temperature graphs, plus file explorer, silent installer, debloater, widgets and terminal GPL-3.0 
ProcessLens - Process observatory using Shizuku for ADB-level CPU, memory, thread, wake lock and per-app battery readings. MIT 
Recents - Launcher-agnostic replacement for the system Recents menu, with app-kill support via Shizuku GPL-3.0 
Running Services Monitor - Monitor running services on your Android device MIT (Source code) 
RvSystem Monitor - High-performance system monitor (Compose + Rust) with Shizuku-fed CPU and hardware insights GPL-3.0 
shappky ✨ - A simple app to boost performance by stopping background apps. GPL-3.0 Appzuku - Fork of shappky with scheduled cleanup, background restriction, kill history and Shizuku/root support GPL-3.0 
ReAppzuku - Fork of Appzuku to control and manage background applications GPL-3.0 

TaskManager ✨ - A Task Manager for Android. Killing processes requires root access. Apache-2.0 
Terminals 
aShell - A local ADB shell for Shizuku-powered Android devices GPL-3.0 aShell You - Material You Redesign of aShell app. GPL-3.0 

Haven - Terminal, SSH, VNC, RDP, SFTP & cloud storage client for Android AGPL-3.0 (Source code) 
Note 
Using rish , you can create a local ADB shell with any terminal emulator, such as Termux. 

Vendor-specific 
AYN 
Heimdall-AYN-Thor-Assistant - Lower-screen game assistant for the AYN Thor with profiles, macros, touch controls, maps and Shizuku-powered touch injection. Apache-2.0 
Thor SidePad - Turns the AYN Thor bottom screen into a virtual gamepad; Shizuku injects its presses as native controller input. MIT 
thor-pathfinder - AYN Thor dual-screen companion: swaps running apps between screens and maps button/combo shortcuts per game profile, using Shizuku to move windows to the other display. GPL-3.0 
thor-wayfinder - Moves apps between the two AYN Thor screens with back-button gestures CC-BY-NC-ND-4.0 
Thors-Lightning - Controller-driven dual-screen brightness control for the AYN Thor, with optional Shizuku-privileged input recording. MIT 
ThorVolumeLink - Synchronized volume control for the dual displays of the AYN Thor MIT 
Google Pixel 
Always On Display - Toggle Always on Display from the quick settings panel MIT (Source code) 
carrier-ims-for-pixel - Maintained Pixel IMS toolkit: tune VoLTE/VoWiFi/VoNR, 5G display and carrier config via Shizuku Apache-2.0 
hilight-studio - Pixel 11 HiLight LED controller for custom notification and status light effects MIT 
Pixel IMS (bkaganovich-stack's fork) - pixel-volte-patch fork with full Android 17 support: enables VoLTE/VoWiFi via Shizuku, keeps VoLTE on across reboots and re-applies saved settings after updates and carrier config resets; JSON export/import and NSA 5G diagnostics GPL-3.0 
Pixel-IMS-5G - Enable 5G standalone (5G SA) and VoNR on Google Pixel devices GPL-3.0 
pixel-volte-patch - Enable VoLTE on Pixel 6 & 7 with LG U+ GPL-3.0 
PixelCarrierSettings - Enable VoLTE for carriers in unsupported regions on Pixel devices GPL-3.0 
Root-My-Pixel - Root automation for Pixel devices via CVE-2026-43499 exploit Proprietary 
Smartspacer - Customizable widget, can upgrade the built-in 'At a glance' widget on Pixel devices using Shizuku GPL-3.0 
TensorIMS - IMS configuration tool for Tensor Pixel devices; Shizuku applies VoLTE, VoWiFi, VT and VoNR toggles. Apache-2.0 
TurboIMS - Enhanced IMS Configuration Tool for Google Pixel devices Apache-2.0 
Video Boost AO - Keeps Video Boost enabled on Pixel Pro cameras, re-enabling it every time the camera opens. Shizuku grants WRITE_SECURE_SETTINGS for the on-demand mode MIT 
Samsung OneUI 
4Zones - Restores four-zone window tiling on Samsung DeX and Android desktop mode with tap-to-snap and keyboard shortcuts Apache-2.0 
android-battery-health - Samsung battery health and cycle-count viewer with screen-reader-friendly layout via Shizuku. Proprietary 
duo-fold-live - Live hinge-driven iPhone-Duo fold animation for Galaxy Z Fold 8 with windowed glass, live cover previews and smooth display handoff, reading the true hinge angle via Shizuku. MIT 
Fold Taskbar Keeper - Keeps Samsung’s native taskbar available with third-party launchers on Galaxy Z Fold devices. Optional Shizuku mode detects Home earlier and checks for One UI Home after unlock. MIT 
Fonts - One UI 8 rootless font installer GPL-3.0 (Source code) 
galaxy-auto-brightness-offset - Samsung Galaxy adaptive-brightness offset for screens that feel too dark or too bright, including under privacy films: applies a fixed correction to the auto-brightness curve via Shizuku. Proprietary 
GOAT - Galaxy Optimization Advanced Tool: matches text size between Fold cover and main screens, per-app scale, locks refresh rate, force dark mode, turns off Doze and GOS, mutes the forced camera shutter, hides status bar icons. Korean/English. GPL-3.0 
pearity - Matches Samsung One UI system settings to iOS defaults one toggle at a time (three-state Android/Custom/iOS), writing secure settings via Shizuku or root. Proprietary 
Root-My-Galaxy ✨ - KSU installer for supported Samsung Galaxy firmware with CVE-2026-43499 Apache-2.0 
SamsungRegionOverride - Temporarily change the SIM region seen by Galaxy Store and other region-locked apps, no root, one-tap restore MIT 
SBatteryTweaks - Enable or disable fast charging mode on Samsung devices when the battery temperature reaches a certain point Proprietary 
ShutterMute - Disable the forced camera shutter sounds on Samsung devices that have their CSC set to certain countries with this restriction Proprietary 
SMTShell - Privilege escalation exploit (CVE-2019-16253) to system user access (UID 1000) on non-rooted devices running up to OneUI 5. Uses Shizuku for automation LGPL-2.1 
ZFold-Multi-DPI - Applies separate screen zoom and DPI presets for the cover and inner displays of Samsung Galaxy Z Fold devices Proprietary 
MIUI 
Aura - Custom RGB notification LED app for POCO X8 Pro with per-app, per-contact, and per-group colors and animations MIT 
CodecTweaker - Restores each earphone's selected Bluetooth codec and bitrate on Xiaomi HyperOS after reconnect. Shizuku helps onboard new earphones; accessibility automation is an optional fallback and is off by default. GPL-3.0 
FiveGSwitcher Paid 💰 - 5G shortcut switch for HyperOS/MIUI GPL-3.0 (Source code) 
FxxkMIUIAd - Turn off MIUI ads with minimal cost Apache-2.0 
HyperOS FCM Fix - Keeps Google Play services unrestricted on HyperOS so FCM push notifications arrive on time GPL-3.0 
HyperOS-MTZ-Studio - MTZ theme workspace for Xiaomi HyperOS; imports, composes, translates and applies themes, using Shizuku or Shevery for rootless theme application. Proprietary 
HyperOS3ScrollSetter - Restores scrolling wallpapers and disables forced darkening on HyperOS 3/4, applying secure settings and restarts through Shizuku.newProcess or a root module. GPL-3.0 
HyperOSUnfcker - Unlocks hidden performance, display, memory, battery, and visual settings on HyperOS/MIUI devices LGPL-3.0 
IslandRecorder - Xiaomi-focused screen recorder with Super Island controls GPL-3.0 
MixFlipTool - One-click configuration for Mix Flip's outer screen: Use any apps and restore system apps to default style GPL-3.0 
NavigationSwitcher - Enable 3-button navigation in rhythm games for MIUI / HyperOS Proprietary 
Nothing Phone 
buttonoo - Remaps the Nothing Essential Key to any press pattern; Shizuku enables the privileged input route. GPL-3.0 
GlyphBarty - Customizable Glyph visualizer for Nothing Phone with music sync, Quick Settings toggle, and charging status display MIT 
Recording-Light-Control - Recording Light Control gives precise control over the Nothing Phone (3)'s recording light Proprietary 
Other 
BooxUltimatum - Open-source suite for BOOX E Ink tablets: high-contrast home, sleep screens, instant pen ink, battery log and reversible tweaks, using Shizuku for privileged tweak tiers. GPL-3.0 
Calibrate-SoC - SoC tuner, monitor and benchmark suite for Android gaming handhelds with goal-seeking governor and live HUD. Apache-2.0 
Evolve_Launcher_v2 - Customizable home launcher for Meta Quest headsets with app organization, playtime tracking and Shizuku-powered clear data/cache actions. Proprietary 
flipx - Routes the home button to different launchers based on Anbernic RG Rotate hinge state Proprietary 
InkPalm+ - Side panel of recent apps plus per-app e-ink tuning, fonts and touch-button remapping for the Moaan InkPalm Plus; Shizuku covers whitelist and animation toggles Apache-2.0 
MindControl - Hardware button remapper and AOD toolkit for the iKKO MindOne that monitors physical keys through Shizuku getevent, with a root fallback. Proprietary 
panel-assistant - Home Assistant wall-panel dashboard with entity filtering, MQTT device controls and Shizuku/root-powered provisioning and verified installs. Apache-2.0 
RedTrigger - System-wide shoulder triggers for Nubia Red Magic phones MIT 
SuperBoox - Supernote-style swipe-in quick access panel for ONYX BOOX e-ink tablets with pinned notes and books, quick controls, clipboard history Proprietary 
Closed-source apps 
Closed-source apps have been moved into a separate sublist. You can view them here. 
Note 
Why are closed-source apps in a separate list? Shizuku gives apps high-level ADB access. For security reasons, this main directory only includes open-source and source-available apps, as anyone can check their code to make sure they aren't doing anything shady and compile them on their own machine. 
Fully closed-source apps require blind trust, so they are kept in a separate list. Almost all closed-source apps have already open-source counterparts that implement the same (if not even more) features anyways. 

Unlisted apps 
To keep the main list clean, all apps that have been deprecated or abandoned are stored on a separate page: ARCHIVED.md 
Note 
I'm also using an automated crawler that searches for new projects, making use of Shizuku across GitHub and several F-Droid repos. You can view the current auto-generated crawl report here . 

Development libraries 
Core 
Porter API - Android SDK for Porter, a maintained Shizuku fork, offering compatible Shizuku APIs with direct Porter support MIT 
Shizuku-API - Developer documentation for Shizuku and Sui, including examples Apache-2.0 
Shizuku-API-Flutter-Plugin - A Flutter plugin to interact with the Shizuku API. MIT 
Shizuku-Plugin (Flutter) - Shizuku API bindings for Flutter apps GPL-3.0 
Filesystem 
Ackpine - Android Coroutines-friendly Kotlin-first Package Installer extensions with Shizuku support Apache-2.0 
LintFile - A file operation library with Shizuku, root, and regular filesystem backends LGPL-2.1 
nextgenfs - Shizuku compatible android/data access from Xamarin - AIDL library MIT 
System 
droid-mcp - Android SDK giving local LLM/AI apps structured on-device access to phone data, plus shell-level control via Shizuku Apache-2.0 
libterm - Kotlin-first Android terminal session library with User, Root, Shizuku, and SSH backends behind one API Proprietary 
Priv Kit - Lightweight privileged-runtime library for Root, ADB, or Shizuku-backed Binder access in your own app Proprietary 
Miscellaneous content 
Command-line utilities 
AndroSH - No-Root Multi-Distro Linux on Android via Shizuku/ADB - Run Arch, Fedora, Alpine, Debian, Ubuntu, Kali, Void, Manjaro, OpenSUSE & Chimera with full system integration, proot isolation & Termux:X11 GUI GPL-3.0 
shizuku-termux - Start Shizuku from Termux with one command, or one tap in a 17 KB companion app. Works without a PC via Wireless debugging, adb tcpip or root, including on phones without Wireless debugging such as Huawei/EMUI MIT 
Flows for Automate 
Better Shizuku Starter - Check and automatically start Shizuku 13.6 on key events via wireless debugging with the free version of Automate. MIT 
Shizuku Keeper - Continuously run Shizuku 13.6 or ADB uninterrupted without root, Wi-Fi, or cables via USB debugging with Automate Premium. MIT Shizuku Keeper Lite - Check Shizuku 13.6 at regular intervals and automatically restart it via wireless debugging with the free version of Automate. MIT 

Annotations 
✨ - My personal recommendation: makes extensive use of Shizuku or is a unique/hidden gem 
Paid 💰 - Paid application 
IAP 💰 - Contains in-app purchases 
Ads - Contains ads 
Proprietary - Not licensed under a FOSS license. Applies to closed-source software or source-available projects. 
n-day trial - Payment required after n days 
Root - Requires Shizuku to run in Root mode 
License 
This list is licensed under the Creative Commons Attribution-ShareAlike 3.0 Unported License.
