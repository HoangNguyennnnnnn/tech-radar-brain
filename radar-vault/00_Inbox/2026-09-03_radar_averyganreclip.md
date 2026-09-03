---
type: rss-capture
created: 2026-09-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/averygan/reclip
---

# averygan/reclip

> Nguồn: https://github.com/averygan/reclip

Download videos from almost any website. Lightweight, self-hosted media downloader with a clean web UI. 
 ReClip 
 A self-hosted, open-source video and audio downloader with a clean web UI. Paste links from YouTube, TikTok, Instagram, Twitter/X, and 1000+ other sites — download as MP4 or MP3. 
 
 https://github.com/user-attachments/assets/419d3e50-c933-444b-8cab-a9724986ba05 
 
 Features 
 Download videos from 1000+ supported sites (via yt-dlp ) 
 MP4 video or MP3 audio extraction 
 Quality/resolution picker 
 Bulk downloads — paste multiple URLs at once 
 Automatic URL deduplication 
 Clean, responsive UI — no frameworks, no build step 
 Single Python file backend (~150 lines) 
 Quick Start 
 brew install yt-dlp ffmpeg # or apt install ffmpeg && pip install yt-dlp
git clone https://github.com/averygan/reclip.git
cd reclip
./reclip.sh Open http://localhost:8899 . 
 Or with Docker: 
 docker build -t reclip . && docker run -p 8899:8899 reclip Usage 
 Paste one or more video URLs into the input box 
 Choose MP4 (video) or MP3 (audio) 
 Click Fetch to load video info and thumbnails 
 Select quality/resolution if available 
 Click Download on individual videos, or Download All 
 Supported Sites 
 Anything yt-dlp supports , including: 
 YouTube, TikTok, Instagram, Twitter/X, Reddit, Facebook, Vimeo, Twitch, Dailymotion, SoundCloud, Loom, Streamable, Pinterest, Tumblr, Threads, LinkedIn, and many more. 
 Stack 
 Backend: Python + Flask (~150 lines) 
 Frontend: Vanilla HTML/CSS/JS (single file, no build step) 
 Download engine: yt-dlp + ffmpeg 
 Dependencies: 2 (Flask, yt-dlp) 
 Disclaimer 
 This tool is intended for personal use only. Please respect copyright laws and the terms of service of the platforms you download from. The developers are not responsible for any misuse of this tool. 
 License 
 MIT
