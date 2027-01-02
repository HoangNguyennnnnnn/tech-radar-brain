---
confidence: low
created: 2027-01-02
published: '2026-12-31T10:15:46Z'
signal: stars 299
source: https://github.com/chayanforyou/OpenScanner
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# chayanforyou/OpenScanner

> Nguồn: https://github.com/chayanforyou/OpenScanner · 📅 2026-12-31T10:15:46Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
62 Commits 
62 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| androidApp | androidApp | androidApp | | |
| assets | assets | assets | | |
| buildSrc | buildSrc | buildSrc | | |
| gradle | gradle | gradle | | |
| iosApp | iosApp | iosApp | | |
| scripts | scripts | scripts | | |
| shared | shared | shared | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| build.gradle.kts | build.gradle.kts | build.gradle.kts | | |
| gradle.properties | gradle.properties | gradle.properties | | |
| gradlew | gradlew | gradlew | | |
| gradlew.bat | gradlew.bat | gradlew.bat | | |
| settings.gradle.kts | settings.gradle.kts | settings.gradle.kts | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

OpenScanner 

A free, open source alternative to paid scanner apps, for Android and iOS. No account. No ads. Your files stay on your phone. 

Point your camera at a page and OpenScanner does the rest: it finds the edges, straightens the page and makes it
easy to read. Save it, edit it or share it, all without an internet connection. 
Download 

Features 

Scan papers, ID cards and books. The camera finds the page and can take the photo for you 
Import photos and PDF files you already have 
Clean up pages with 11 filters, such as Magic Pro, No Shadow, B&W and Grayscale 
Copy text from a page, in 22 languages, English, Bangla, Hindi, Arabic and Chinese among them 
Convert to Word and keep editing on your computer 
Edit pages: sign, draw, erase, add or change text, and add a watermark 
Manage PDFs : merge, compress, reorder or extract pages, and turn them into images 
Stay organised with folders, tags, search and sorting 
Share as PDF, Word, images or one long image, or save to your gallery 
Light and dark themes that follow your phone 
Privacy 

Scanning, filters and text reading all happen on your phone 
The Android app never asks for internet access, so it cannot send your files anywhere 
No account and no tracking 
Build 

First get the code: 
git clone https://github.com/chayanforyou/OpenScanner.git
cd OpenScanner 
The first build downloads OpenCV and compiles Tesseract, so it takes a while. Later builds are much faster. 
Android 

Runs on Android 7.0 and newer. 
Install JDK 21 and Android Studio. 

In the SDK Manager, add NDK 28.2.13676358 and CMake 3.22.1. 

Connect your phone with USB debugging on. 

Run: 
./gradlew :androidApp:installDebug 

iOS 

Runs on iOS 18.2 and newer. You need a Mac. 
Install JDK 21, Xcode and the Android SDK. 
Open iosApp/iosApp.xcodeproj in Xcode. 
Under Signing & Capabilities, choose your own team. 
Select your iPhone or iPad and press Run. 
Built with 

Kotlin Multiplatform and Compose Multiplatform for the app 
OpenCV for finding and cleaning pages 
Tesseract for reading text 
License 

Copyright (C) 2027 Chayan Mistry 
OpenScanner is released under the GPL-3.0 License . 

About 
A free, open source alternative to paid scanner apps. Scan, clean up, edit and share documents on Android and iOS, fully offline. No account, no ads. 
Topics 
android compose-multiplatform document-scanner ios kotlin kotlin-multiplatform ocr offline opencv pdf pdf-scanner privacy tesseract 
Resources 
Readme 
GPL-3.0 license 
Activity 

Stars 
299 stars 
Watchers 
2 watching 
Forks 
47 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages