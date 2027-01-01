---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/achimala/superdream
published: "2027-01-01T05:02:37Z"
signal: stars 830
---

# achimala/superdream

> Nguồn: https://github.com/achimala/superdream · 📅 2027-01-01T05:02:37Z

⭐ 830 (repo tạo 2027-01-01) · Swift — An iOS emulator that gives classic games modern graphics.

Branches Tags 

Open more actions menu 

Latest commit 

History 
29 Commits 
29 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| LICENSES | LICENSES | LICENSES | | |
| assets/ Emerald | assets/ Emerald | assets/ Emerald | | |
| branding/ superdream | branding/ superdream | branding/ superdream | | |
| ios | ios | ios | | |
| notices | notices | notices | | |
| tools | tools | tools | | |
| website | website | website | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| DEPENDENCY_NOTICES.md | DEPENDENCY_NOTICES.md | DEPENDENCY_NOTICES.md | | |
| DEPENDENCY_REBUILD.md | DEPENDENCY_REBUILD.md | DEPENDENCY_REBUILD.md | | |
| FILE_LICENSES.json | FILE_LICENSES.json | FILE_LICENSES.json | | |
| LICENSE | LICENSE | LICENSE | | |
| LICENSING.md | LICENSING.md | LICENSING.md | | |
| README.md | README.md | README.md | | |
| REVISION | REVISION | REVISION | | |
| THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | | |
| TRADEMARKS.md | TRADEMARKS.md | TRADEMARKS.md | | |
| setup | setup | setup | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

superdream 

superdream is an iOS emulator that gives classic games modern graphics, starting with Pokémon Emerald . Your own ROM runs the game. Switch between the original screen and a 3D world with animated battles and touch menus. 
Built by @anshuc 
Install on your iPhone 

For now you’ll need iOS 18 or later and an Apple silicon Mac with Xcode 27.2, the Metal toolchain, Python 3.9+, CMake and XcodeGen. 
Download the source from GitHub using Code → Download ZIP and unzip it. Open Terminal in the folder containing setup and run 
./setup
open ios/superdream.xcodeproj 

In Xcode, select the superdream scheme. Under Signing & Capabilities for the app target, choose your team and a unique bundle identifier. 

Connect your iPhone, select it in Xcode and press Run . 

Play Emerald 

In Files on your iPhone, make sure your legally obtained English Emerald ROM is unzipped. 
Tap Import from Files or + and choose the .gba file. Your ROM and saves stay on your device. 
Leave the screen open. On unmetered Wi-Fi, superdream automatically downloads the matching graphics pack from GitHub when available. Tap Play Enhanced once it finishes. 
Play Classic starts with the original graphics and stops the download. To try again, press and hold the cartridge and choose Enhancements → Check GitHub . More ways to install and manage packs . 
Graphics updates download on unmetered Wi-Fi while you play and take effect on the next launch. Manage them in Enhancements → Download settings . For app updates, open Settings in the library. A badge appears when a new compatible release is available. Read the notes there and choose Get Update to open GitHub. Keep the app installed and use the same bundle identifier and signing team when rebuilding. 
Replace the placeholders 

The public pack includes 3D scenery and animations, with placeholder Pokémon and trainers. It contains no Nintendo models. Personal models are optional. 
To replace one Pokémon or many, press and hold the cartridge and choose Enhancements → Import models . Pick GLB files, a ZIP or a folder, or paste a link to a public GitHub repository. Check the matches and preview your models , then install your pack or save it to Files. 
Open Enhancements → Compare models to see the public and personal versions side by side. Some imported models keep a fixed pose. 
Make your own models or choose ones you have permission to use. Third-party models are for personal play at your own risk. 
Build scenery or port the renderer 

The Emerald world exporter builds maps, textures, props and lighting. Try the two-draw mesh sample without a ROM to check a renderer port. 
Other games and platforms 

Classic plays Game Boy, Game Boy Color and Game Boy Advance games. You can add new graphics to any GBA or GBC game by building support for it and a matching pack. I’ll add more over time. Anyone can open a pull request to share their own. 
The app currently runs on iOS. I’m planning other platforms, and I’ve heard the requests for Android. Tell me which platform you’d like next . 
Found a bug? 

Emerald is still early. Expect bugs and unfinished areas. Please file an issue with what you did, what went wrong, your iPhone model, iOS version and whether you used Classic, public graphics or personal models. Leave ROMs, saves and personal packs out of reports. 
For a new game, a port or another big change, please open an issue first so we can agree on a small first step. Focused fixes are welcome. 
Build help · Licenses · Third-party notices · Branding 
More options 

To try an original game, run ./setup sample . Copy both files to your iPhone. Import Sunseed.gba , then choose Enhancements → Import from Files and select Garden.prismpack . See pack instructions to make your own. 
For a simulator, run ./setup simulator instead of ./setup . See build help for signing and troubleshooting. 
Source checks and licensing Run python3 -B tools/check_source.py to check the files against the inventory . REVISION identifies the source snapshot. After reviewing changes, use --refresh to update existing digests. New files need an explicit license and source entry. Keep ROMs, saves, packs and signing credentials out of Git. 
The platform uses the MIT license. Enhancements and dependencies can have their own terms. Read the licenses , branding guide , dependency notices and rebuild instructions before redistributing a build. 

About 
An iOS emulator that gives classic games modern graphics. 
Resources 
Readme 
License 
Contributing 
Contributing 
Activity 

Stars 
828 stars 
Watchers 
7 watching 
Forks 
213 forks 

Report repository 

Contributors 

Languages
