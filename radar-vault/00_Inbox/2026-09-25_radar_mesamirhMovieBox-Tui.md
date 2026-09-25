---
type: rss-capture
created: 2026-09-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/mesamirh/MovieBox-Tui
---

# mesamirh/MovieBox-Tui

> Nguồn: https://github.com/mesamirh/MovieBox-Tui

Terminal interface to find, download, and stream movies, TV shows, and live TV using local media players. 
 https://mesamirh.github.io/MovieBox-Tui/ 
 MovieBox-TUI 
 Terminal interface to find, download, and stream movies, TV shows, and live TV using local media players. 
 English • বাংলা • हिन्दी • Español 
 
 
 moviebox-tui-walkthrough.webm 
 Features 
 On Demand Streaming : Stream movies, TV series, anime, and Asian dramas across multiple native providers and community Stremio addons. 
 Live TV & IPTV : Import custom M3U playlist URLs to search channels, browse categories, and stream live television. 
 Quality & Resolution Selection : Choose preferred stream resolutions ( 1080p , 720p , 480p ) directly from the details screen. 
 Hardware Accelerated Playback : Plays directly in your preferred local media player with automatic authentication and cookie forwarding. 
 Multi Segment Downloader : Download individual episodes or full seasons concurrently with HTTP range pause and resume support. 
 Automatic Subtitles : Searches and synchronizes subtitles in your preferred language automatically. 
 Interactive Terminal UI : Full keyboard and mouse support with vim navigation and command auto suggestions. 
 Visual Posters & Themes : Renders cover art directly in your terminal, with 9 built-in themes and automatic light and dark detection. 
 Library & Progress Tracking : Star favorites, track watch history, and resume playback where you left off. 
 Cross Platform & Private : Runs natively on macOS, Linux, Windows, and Android (Termux) with zero telemetry or data collection. 
 Prerequisites 
 Supported Media Players 
 Requires at least one supported media player installed on your system: 
 Desktop (macOS, Linux, Windows): mpv , VLC , or IINA (macOS) . 
 Android (Termux): Any external video player ( VLC , Just Player, or MX Player). 
 Terminal Graphics (Posters) 
 Poster rendering automatically adapts to your terminal environment: 
 Graphics-capable terminals: Displays high-resolution movie and series posters natively. 
 Standard terminals: Displays clean, structured text placeholders automatically. 
 Optional Dependencies 
 yt-dlp & ffmpeg : Required only when downloading DASH streams from the MovieBox provider. All other providers download directly through the built-in HTTP engine. 
 Installation 
 macOS and Linux 
 Open Terminal and run: 
 curl -fsSL https://raw.githubusercontent.com/mesamirh/MovieBox-Tui/main/install.sh | bash Or via Homebrew (macOS): 
 brew tap mesamirh/moviebox-tui https://github.com/mesamirh/MovieBox-Tui
brew install moviebox-tui Note 
 If Homebrew prompts for tap verification on initial install, run brew trust mesamirh/moviebox-tui . 
 
 Windows 
 Via Scoop: 
 scoop bucket add moviebox https://github.com/mesamirh/MovieBox-Tui
scoop install moviebox-tui Or automated PowerShell script: 
 irm https://raw.githubusercontent.com/mesamirh/MovieBox-Tui/main/install.ps1 | iex Android (Termux) 
 Open Termux and run: 
 pkg update && pkg install -y curl tar termux-tools termux-am
curl -fsSL https://raw.githubusercontent.com/mesamirh/MovieBox-Tui/main/install.sh | bash
termux-setup-storage Important 
 Video playback on Android launches through your installed external media player (such as VLC, Just Player, or MX Player). 
 
 Cargo and Source Build From crates.io : 
 cargo install moviebox-tui --locked From source: 
 git clone https://github.com/mesamirh/MovieBox-Tui.git
cd MovieBox-Tui
cargo build --release --locked Verify Release Integrity sha256sum -c SHA256SUMS --ignore-missing
gh attestation verify <archive-file> -R mesamirh/MovieBox-Tui Uninstallation Automated Installer (macOS, Linux, Windows, Android) 
 Simply re-run your original install command ( curl ... | bash or irm ... | iex ). When MovieBox-TUI is already installed, the installer automatically detects it and displays an interactive menu: 
 MovieBox-TUI is already installed.
What would you like to do?
 1) Reinstall / Update to latest version
 2) Uninstall
 3) Cancel Enter 2 to completely remove MovieBox-TUI. 
 Package Managers 
 brew uninstall moviebox-tui # Homebrew (macOS)
scoop uninstall moviebox-tui # Scoop (Windows)
cargo uninstall moviebox-tui # Cargo Quick Start 
 moviebox-tui Type any title to search, press Enter to play. 
 Press ? inside the TUI for shortcuts, or type /settings for preferences. 
 Documentation 
 Comprehensive guides and architectural references are available at mesamirh.github.io/MovieBox-Tui or in the docs/ directory: 
 Guide Description 
 Keyboard & Controls Keybindings, vim navigation, search, and shortcuts 
 Configuration Settings, theme customization, and configuration options 
 Content Providers Native scrapers (MovieBox, Dramachi, BDIX) and stream extractors 
 Stremio Addons Community addon installation, manifest URLs, and stream resolution 
 Hardware Players Player detection, launch options, and hardware acceleration 
 Live TV & IPTV M3U playlist import, channel search, and live streaming 
 Batch Downloads Multi segment HTTP range downloads with pause and resume 
 Contributing 
 Contributions are welcome. Review CONTRIBUTING.md before submitting pull requests. 
 Report bugs or submit feature requests through GitHub Issues . 
 Optional Support 
 If you would like to support ongoing development directly: 
 Network / Asset Address 
 USDT (TRC20) TL4yW73qmbKZpBWwbEFgjBpwVkPDFTkJgV 
 Bitcoin (BTC) 3MEAtqtRWrQBhnaMi3Zuf5nt2efNUS2LUQ 
 Ethereum / EVM 0x7ea20d5fa29d87f33195f5a3b211ff94038d794c 
 Solana (SOL) 6ctm5WFv73MNywoCKAz3xK72yizSspHa72rFNygooU6 
 Privacy 
 MovieBox-TUI contains zero telemetry, analytics, or user tracking. All search history, bookmarks, and configuration files remain strictly on your local filesystem. 
 License 
 Licensed under either MIT or Apache-2.0 . 
 Disclaimer 
 This project does not host or store any media. It is an independent client for playing publicly available streams. Users are responsible for complying with the laws of their country.
