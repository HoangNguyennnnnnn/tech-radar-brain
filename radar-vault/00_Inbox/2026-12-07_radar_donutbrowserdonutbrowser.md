---
type: rss-capture
created: 2026-12-07
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/donutbrowser/donutbrowser
---

# donutbrowser/donutbrowser

> Nguồn: https://github.com/donutbrowser/donutbrowser

The Most Private Anti-Detect Browser 🍩 
https://donutbrowser.com 
Donut Browser 
The open source anti-detect browser for macOS, Windows and Linux. 
Unlimited browser profiles, each with its own fingerprint, cookies and proxy. 

Install · Features · Automation · Privacy · Docs · Website 

Websites link accounts that come from the same device, and then one ban can take all of them. In Donut Browser, each account runs in its own profile, and each profile shows websites a different device. The fingerprints come from Wayfern , a Chromium fork that sets them in the engine, with no scripts on the page. 
Install 

| OS | Package | x64 | ARM64 |
|---|---|---|---|
| macOS | DMG | | Apple Silicon |
| Windows | Installer | setup.exe | |
| Windows | Portable | zip | |
| Linux | deb | amd64 | arm64 |
| Linux | rpm | x86_64 | aarch64 |
| Linux | AppImage | amd64 | aarch64 |
| Linux | Flatpak | x86_64 | |
| Linux | Snap | amd64 | | 
Version 0.37.0. Verify a download with SHA256SUMS.txt . 
Or use a package manager: 
brew install --cask donut # macOS
curl -fsSL https://donutbrowser.com/install.sh | sh # Linux: apt or dnf repository
nix run github:donutbrowser/donutbrowser#release-start Tip 
Nightly builds of main are in the releases . 

AppImage does not start If the AppImage segfaults on launch, install libfuse2 ( sudo apt install libfuse2 , yay -S libfuse2 or sudo dnf install fuse-libs ), or run it without FUSE: 
APPIMAGE_EXTRACT_AND_RUN=1 ./Donut_x.x.x_amd64.AppImage If that gives an EGL display error, add WEBKIT_DISABLE_DMABUF_RENDERER=1 or GDK_BACKEND=x11 to the command. If it still fails, use the deb or rpm package. 
Flatpak and Snap Each is built from the deb and tested in its sandbox by the Linux Packages workflow. 
flatpak install --user Donut_*_x86_64.flatpak
sudo snap install --dangerous Donut_*_amd64.snap The Snap leaves the microphone, the camera and the keyring (used by profile import) disconnected until you run sudo snap connect donutbrowser:audio-record , donutbrowser:camera or donutbrowser:password-manager-service . The Flatpak cannot change the default browser, so select Donut in your system settings. 
Windows portable The portable version keeps its profiles, logins and settings in the data folder next to Donut.exe , and updates itself like the installed app. An update does not change data , cache or logs . 
Portable copies of v0.35.5 and older cannot update themselves. To update one, quit Donut and run this in PowerShell with the path of your portable folder: 
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/donutbrowser/donutbrowser/main/scripts/update-portable.ps1))) -Path "D:\Donut-Portable" Or download update-portable.ps1 , right-click it and select Run with PowerShell . It asks for the folder. 
Features 
Each recording below shows the app itself. 

| A fingerprint for each profile Each profile shows websites a different device. A profile can report macOS, Windows or Linux on any computer. | A proxy or VPN for each profile HTTP, HTTPS, HTTP over TLS, SOCKS4, SOCKS5 and Shadowsocks proxies. WireGuard files and VLESS, VMess, Trojan and Hysteria2 links. Only that profile uses the route. [All types and options](https://donutbrowser.com/docs/proxies). |
|---|---|
| A check before each launch Donut compares the timezone and language of the proxy exit with the fingerprint and stops a mismatch. | Many profiles at the same time The Synchronizer repeats each click and keystroke of one profile in the profiles that follow it. |
| Playwright, Puppeteer and Selenium Start a profile from the local REST API, then connect to it over the Chrome DevTools Protocol (CDP). | AI agents Connect Claude, Cursor, Codex or another MCP client, or give a task to the built-in agent. You see each step and can take over. | 

| Area | What you get |
|---|---|
| Profiles | Unlimited local profiles, groups, tags, statuses, templates, bulk create, and a trash that keeps a deleted profile for 30 days |
| Fingerprints | Set in the Chromium engine by Wayfern , with an optional macOS, Windows or Linux identity on any computer |
| Network | A proxy or VPN for each profile, a connection check with exit IP, country, latency and UDP, and a setting that blocks a launch with no proxy or VPN |
| Ad blocking | A DNS blocklist for each profile that stops ads, trackers and malware domains |
| Accounts | Cookie import and export, 2FA codes kept with the profile, and extension groups shared by many profiles |
| Import | Bring cookies, logins and extensions from Chrome, Edge, Brave or another Chromium browser |
| Default browser | Each link from another app asks which profile opens it |
| Sync and teams | Optional sync of profiles, proxies and groups between devices, through Donut cloud or your own server, and team profiles that lock while a member uses them |
| Keyboard | A command palette on Ctrl / ⌘ K , a shortcut for each page, and search by field such as tag:work |
| Languages | English, German, Spanish, French, Japanese, Korean, Portuguese, Russian, Turkish, Vietnamese and Chinese | 
Automation and AI agents 
The local REST API on 127.0.0.1:10108 lists, creates and configures profiles. With a paid plan it also starts and stops them, and each started profile gives a CDP endpoint: 
import { chromium } from "playwright";

const browser = await chromium.connectOverCDP("http://127.0.0.1:9222"); // the port of the profile
const page = browser.contexts()[0].pages()[0];
await page.goto("https://example.com"); AI agents connect over the Model Context Protocol (MCP). Donut shows what each agent does, lets it ask you a question, and lets you take over a profile and give it back. 
Note 
Profile management through the API is free. Browser automation, remote MCP and the built-in agent need a paid plan. 

Guides: quickstart , Playwright with Wayfern , MCP . Clients for the REST API: Python and Node.js . 
Privacy 
No account is necessary. Profiles, cookies, logins and history stay on your computer. 
The app sends no telemetry and no analytics. 
A profile can have a password, which encrypts it on disk, or be ephemeral, which leaves no data when it closes. 
Sync is optional. With an end-to-end password, the server stores only ciphertext. 
You can host the sync server yourself with Docker, free of charge. 
The source is open under AGPL-3.0. 
Contributing 
Donut Browser is built by the people who use it, and plenty of the most useful help involves no code at all. 
Tell other people about Donut. Word of mouth is how most users find the project, so talking about it is a real contribution. 
Report bugs and request features in GitHub Issues . 
Answer questions in GitHub Discussions . 
Fix and improve translations in src/i18n/locales . 
Write code. Start with CONTRIBUTING.md . 
Star the repo so more people see it. 
Star History 
Contributors 
Contact 
For urgent questions or security vulnerability reports, email contact@donutbrowser.com . 
License 
This project is licensed under the AGPL-3.0 License. See the LICENSE file for details.
