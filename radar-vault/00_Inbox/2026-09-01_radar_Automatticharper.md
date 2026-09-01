---
type: rss-capture
created: 2026-09-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Automattic/harper
---

# Automattic/harper

> Nguồn: https://github.com/Automattic/harper

Offline, privacy-first grammar checker. Fast, open-source, Rust-powered 
 https://writewithharper.com 
 Harper 
 
 
 Harper is an English grammar checker designed to be just right. I created it after years of dealing with the shortcomings of the competition. 
 Grammarly was too expensive and too overbearing. Its suggestions lacked context, and were often just plain wrong . Not to mention: it's a privacy nightmare. Everything you write with Grammarly is sent to their servers. Their privacy policy claims they don't sell the data, but that doesn't mean they don't use it to train large language models and god knows what else. Not only that, but the round-trip-time of the network request makes revising your work all the more tedious. 
 LanguageTool is great, if you have gigabytes of RAM to spare and are willing to download the ~16GB n-gram dataset. Besides the memory requirements, I found LanguageTool too slow: it would take several seconds to lint even a moderate-size document. 
 That's why I created Harper: it is the grammar checker that fits my needs. Not only does it take milliseconds to lint a document, take less than 1/50th of LanguageTool's memory footprint, but it is also completely private. 
 Harper is even small enough to load via WebAssembly. 
 Language Support 
 Harper currently only supports English, but the core is extensible to support other languages, so we welcome contributions that allow for other language support. 
 Performance Issues 
 We consider long lint times bugs. If you encounter any significant performance issues, please create an issue on the topic. 
 If you find a fix to any performance issue, we would appreciate the contribution. Just please make sure to read our contribution guidelines first. 
 Links 
 Frequently Asked Questions 
 Obsidian Documentation 
 harper-ls Documentation 
 Supported Editors' Documentation Visual Studio Code 
 Neovim 
 Helix 
 Emacs 
 Zed 
 
 harper.js Documentation 
 Official Discord Server 
 Huge Thanks 
 This project would not be possible without the hard work from those who contribute . 
 Harper's logo was designed by Lukas Werner .
