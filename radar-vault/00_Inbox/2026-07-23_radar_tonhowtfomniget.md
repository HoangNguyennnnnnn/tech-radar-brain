---
type: rss-capture
created: 2026-07-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/tonhowtf/omniget
---

# tonhowtf/omniget

> Nguồn: https://github.com/tonhowtf/omniget

Open-source desktop app for downloading, organizing and studying media. Native cross-platform (Tauri + Rust + Svelte). PDF/EPUB reader with focus mode, timestamped notes and spaced repetition. Media downloads via yt-dlp (1.800+ sites). Extensible plugin system. 
 
 OmniGet 
 Download Udemy courses, YouTube, music, books, and 1,800+ sites in one app. No terminal. 
 English | 中文 | Русский 
 
 OmniGet is a free, open source desktop app for Windows, macOS, and Linux. It downloads online courses (Udemy, Hotmart, Kiwify, Skool, Teachable, and more), video and audio from YouTube, TikTok, Instagram, Twitter/X, Reddit, and 1,800+ other sites, plus music and books. Everything plays inside the app. No command line, no Python, no setup, and your files stay on your computer. 
 Download for Windows, macOS, or Linux · See the one-click hotkey 
 
 Download and install 
 Pick your system, download the latest release, and open it. There is no installer to click through and no admin rights are needed. 
 Platform How to install 
 Windows 
 Download the .exe from Releases and double click it. It is portable, so it runs from anywhere. 
 macOS 
 Open the .dmg and drag OmniGet into your Applications folder. Read the first launch note below. 
 Linux 
 Run flatpak install wtf.tonho.omniget , or grab the bundle from Releases. 
 ⚠️ Please read this before the first launch 
 OmniGet is open source and is not signed with a paid certificate, so the first time you open it your system may warn you. This is expected, and the steps below clear it for good. Your files stay local either way. 
 macOS (this is the big one, the app will not open on the first try). macOS Gatekeeper blocks unsigned apps. After you move OmniGet to Applications, open Terminal and run these two lines: 
 xattr -cr /Applications/omniget.app
codesign --force --deep --sign - /Applications/omniget.app Then open OmniGet normally. You only do this once. 
 Windows. SmartScreen may show a blue warning on the first run. Click More info , then Run anyway . This is standard for open source apps without a paid code signing certificate. 
 Free and open source under GPL-3.0. Updates run quietly in the background. The bundled tools (yt-dlp and FFmpeg) install themselves, and yt-dlp is verified by SHA256 before it runs. Plugins install on first launch and update themselves too, with nothing for you to configure. 
 One keypress, and it is downloading 
 This is the part people fall in love with. Copy any link, a YouTube video, a tweet, a Discord message, a track, a magnet, then press the global hotkey Ctrl+Shift+D ( Cmd+Shift+D on macOS). OmniGet reads your clipboard and downloads it in the background. You do not even open the window. 
 
 It works from anywhere on your system. Browsing, chatting, reading, it does not matter which app is in front. Copy, press, done. The file lands in your folder and the queue handles the rest. If you would rather see a preview first, just paste the link into the omnibox on the home screen, glance at the quality options, and click download. 
 The problem this solves 
 You already have yt-dlp open in a terminal. You found a course downloader script that breaks on every site update. You have a separate app for music, and none of them talk to each other. Every download becomes three tools and a copy paste. 
 OmniGet does all of it in one window. Paste a course link, a YouTube link, a TikTok, a magnet, a podcast, and it figures out the rest. The file lands in your folder, and it plays right there in the app. 
 It is the only open source app that downloads a full Udemy or Hotmart course, video and audio from 1,800+ sites, and your music library, in one place, without the command line. It earned thousands of GitHub stars in its first months because that combination did not exist anywhere else. 
 What OmniGet downloads 
 Paste a link. OmniGet detects the site, shows a preview with quality options, and downloads. If yt-dlp supports a site, OmniGet downloads from it, which is roughly a thousand more than the table below. 
 Category Platforms 
 Online courses Hotmart, Udemy, Kiwify, Gumroad, Teachable, Kajabi, Skool, Wondrium, Thinkific, Rocketseat 
 Video and audio YouTube, Instagram, TikTok, Twitter/X, Reddit, Twitch, Pinterest, Vimeo, Bluesky, Bilibili 
 Bilibili (deep) Sign in for 4K, HDR, Dolby Vision, Hi-Res lossless, Dolby Atmos. Danmaku (XML/ASS/JSON), NFO for Kodi and Jellyfin, 11 URL types (UGC, 番剧, 课程, 收藏夹, UP主, 每周必看, 稍后再看, 历史记录, b23.tv ) 
 Asian platforms Douyin (抖音), Xiaohongshu (小红书), Kuaishou (快手), Youku (优酷), iQiyi (爱奇艺), Tencent Video, Mango TV 
 Image galleries DeviantArt, Pixiv, ArtStation, Flickr, Tumblr, Imgur albums, Kemono, Newgrounds, image boards 
 Files and transfer .torrent and magnet links, plus direct P2P transfer between two computers with a short code 
 Things people search for, and OmniGet does: 
 Download a full online course , every lesson and attached PDF, then watch it inside the app and resume where you stopped. 
 Download a YouTube video or whole playlist , pick the quality, or grab audio only as MP3, M4A, Opus, FLAC, or WAV. 
 Download TikTok, Instagram, Twitter/X, Reddit posts, reels, stories, carousels, and galleries. 
 Batch download a list of links from a text file, or an entire creator profile. 
 Download only part of a video by setting a start and end time. 
 Download subtitles in any language, embed them, or generate them with Whisper when none exist. 
 Skip sponsors with SponsorBlock, and auto embed metadata and thumbnails. 
 Follow a channel and auto download new uploads, with a tray notification. 
 Download Bilibili at maximum quality , sign in once and unlock 4K, HDR, Hi-Res lossless audio and Dolby Atmos. 
 Downloads are reliable, not a guessing game. Speed and ETA come straight from the downloader instead of being faked from a percentage, so they stay correct even when the file size is unknown or the stream is live. A stall is shown as a stall, not a frozen "3 seconds left". The queue resumes interrupted downloads and retries with backoff. 
 It also plays everything inside 
 This is the part people do not expect. OmniGet is not just where you download. It is where you watch, read, and listen. 
 Open a course and actually watch it 
 Download the whole course (Hotmart, Udemy, Kiwify, Skool, Teachable, Kajabi, Wondrium, Thinkific) and watch it without leaving the app. Resume at the second you stopped. Take notes that jump to that moment when you click them. Read the attached PDFs side by side. 
 
 Course player, notes pinned to timestamps, attachments in the same window. 
 Read books, real ones 
 Drop a folder of PDFs and EPUBs. OmniGet pulls covers from them, fetches titles and authors, and opens each one in a built-in reader with highlights, bookmarks, a focus mode, and a paper feel theme for the eyes. CBZ comics and TXT or HTML too. 
 
 Reader with highlights, notes panel, and focus mode. 
 Music, the way you remember it 
 Point OmniGet at your music folder and it shows your tracks the way iTunes used to: albums with covers, artists with discographies, a queue that behaves. 
 Plays MP3, FLAC, M4A, OGG, Opus, anything you already have. 
 Pulls synced lyrics so they scroll along with the song. 
 Connects to Spotify, SoundCloud, YouTube Music, Qobuz, and Last.fm , so your playlists and likes sit next to your local files. 
 Equalizer with presets, dark theme variants per album cover, an activity dashboard with your top tracks, and a Discord presence that shows what you are playing. 
 
 Local library, synced lyrics, streaming sources, one player. 
 Settings that stay out of your way 
 Settings are grouped and quiet. Common choices are right there, the deep options live one tap away, and a search box finds anything across every category and highlights it for you. 
 
 Grouped sidebar, one clear list, each section opens its own page. 
 
 Output, quality, subtitles, and the rest, with a short hint under every control. 
 Plugins that install themselves 
 OmniGet ships with its full set of plugins (courses, study, Telegram, convert, and more) and they set themselves up on first launch. They also update on their own when a new version is released, so you never chase a download. Turn any of them on or off from the sidebar, and uninstall the ones you do not want. What you remove stays removed. 
 
 Plugins and bundled tools, managed for you, shown as a clear table. 
 The small things that add up 
 Quietly there when you need them. 
 Subtitle Workshop that opens SRT, VTT, and ASS, with timing tools, two point sync, find and replace, a one click auto fix, AI translate and AI grammar fix, and a waveform with shot change markers. 
 Pomodoro focus timer that pauses your video when the session ends. 
 Notes app with bidirectional links, a daily journal, and a knowledge graph. 
 Progress dashboard with a streak counter, daily goals, and a year style heatmap. 
 FFmpeg converter for local files, no internet required. 
 Telegram chat browser that lets you save photos, videos, and files from any chat. 
 Browser extension (Chrome and Firefox) that hands the current page to OmniGet with one click. 
 Global hotkey ( Ctrl+Shift+D , or Cmd+Shift+D on macOS) that downloads whatever URL is in your clipboard. 
 9 languages and 14 themes , including Catppuccin, Dracula, One Dark Pro, and three e-ink variants. 
 Frequently asked questions 
 Is OmniGet free? Yes. Free and open source under GPL-3.0, with no account, no ads, and no paid tier. 
 Do I need the terminal or Python? No. OmniGet is a normal desktop app. Download it, open it, paste a link. yt-dlp and FFmpeg are bundled and update themselves. The only time you may touch Terminal is the one time macOS first launch step above. 
 The app will not open on macOS, what do I do? Run the two Terminal commands in the first launch note . Gatekeeper blocks unsigned open source apps, and those lines clear the flag. You do it once. 
 Is this just a yt-dlp GUI? It uses yt-dlp under the hood for the 1,800+ generic sites, with native extractors for the big platforms, plus a real interface, a queue, a library, and built-in players on top. So yes, and a lot more than a GUI. 
 Can it download a full Udemy or Hotmart course? Yes. You log in once on the platform, pick the course, and OmniGet downloads every lesson and attachment, then plays them back with timestamped notes. 
 Which sites are supported? Online courses, YouTube, TikTok, Instagram, Twitter/X, Reddit, Twitch, Vimeo, Bilibili, Pinterest, Bluesky, major Asian platforms, image galleries, torrents and magnets, plus around 1,800 more through yt-dlp. 
 Does it work on Windows, macOS, and Linux? Yes, all three. Windows is a portable .exe , macOS is a .dmg , Linux is a Flatpak or bundle. 
 Can I keep everything in one folder (true portable mode, e.g. on a USB stick)? Yes. Create an empty file named portable.txt (or .portable ) next to the .exe and relaunch. OmniGet then stores settings, the database, cookies, plugins, caches, and the bundled yt-dlp/FFmpeg in a data folder beside the executable — nothing is written to AppData\Roaming or other user folders. Without that file, the app uses the standard per-user data directory. 
 Can it download audio only, or just a clip? Yes. Extract audio as MP3, M4A, Opus, FLAC, or WAV, or set a start and end time to download only the part you need. 
 Are my downloads private? Yes. Everything runs locally and your files never leave your computer. There is no telemetry on what you download. 
 Can it download Bilibili in 4K, HDR, or Hi-Res lossless? Yes, with a Bilibili account signed in. OmniGet talks to the official Bilibili API and respects exactly what your 大会员 (premium) subscription unlocks. Without signing in, downloads still work through yt-dlp at standard quality. 
 Build from source 
 For developers. If you just want to use OmniGet, grab a release . 
 git clone https://github.com/tonhowtf/omniget.git
cd omniget
pnpm install
pnpm tauri dev Requires Rust , Node.js 18+, and pnpm . 
 Linux build dependencies sudo apt-get install -y libwebkit2gtk-4.1-dev build-essential curl wget file libxdo-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev patchelf Production build: pnpm tauri build . 
 Contribute 
 Found a bug or have a feature idea? Open an issue . Pull requests are welcome, see CONTRIBUTING.md . 
 OmniGet is translated on Weblate . Pick a language, translate in your browser, and Weblate opens a pull request automatically. 
 Developing plugins 
 OmniGet's Courses, Telegram, and Convert features are all plugins — Rust dynamic libraries built on omniget-plugin-sdk — and third-party plugins are welcome. The Plugin Development Guide covers the architecture, a quick start from the plugin template , the manifest and host API, honest notes on ABI stability, and how to get listed in the plugin registry . 
 Notice to platform owners 
 If you represent a listed platform and have concerns, email tonhowtf@gmail.com from a company address. The platform comes off the list right away. 
 Legal 
 OmniGet is meant for personal use. Respect copyright and each platform's terms of service. You are responsible for what you download. 
 License 
 GPL-3.0 . The OmniGet name, logo, and Loop mascot are project trademarks not covered by the code license.
