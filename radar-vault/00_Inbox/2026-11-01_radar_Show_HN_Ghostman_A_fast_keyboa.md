---
type: rss-capture
created: 2026-11-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/4yk5/Ghostman
published: "Fri, 30 Oct 2026 07:48:40 +0000"
---

# Show HN: Ghostman – A fast, keyboard-driven TUI API client and webhook inspector

> Nguồn: https://github.com/4yk5/Ghostman · 📅 Fri, 30 Oct 2026 07:48:40 +0000

Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 8 Commits 
 8 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 .github 
 
 
 
 .github 
 
 
 
 
 
 
 
 assets 
 
 
 
 assets 
 
 
 
 
 
 
 
 tests 
 
 
 
 tests 
 
 
 
 
 
 
 
 tools 
 
 
 
 tools 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 CONTRIBUTING.md 
 
 
 
 CONTRIBUTING.md 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 SECURITY.md 
 
 
 
 SECURITY.md 
 
 
 
 
 
 
 
 app.py 
 
 
 
 app.py 
 
 
 
 
 
 
 
 main.py 
 
 
 
 main.py 
 
 
 
 
 
 
 
 network.py 
 
 
 
 network.py 
 
 
 
 
 
 
 
 pyproject.toml 
 
 
 
 pyproject.toml 
 
 
 
 
 
 
 
 requirements.txt 
 
 
 
 requirements.txt 
 
 
 
 
 
 
 
 storage.py 
 
 
 
 storage.py 
 
 
 
 
 
 
 
 styles.tcss 
 
 
 
 styles.tcss 
 
 
 
 
 
 
 
 webhook_server.py 
 
 
 
 webhook_server.py 
 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 
 
 ____ _ _ 
 / ___| |__ ___ ___| |_ _ __ ___ __ _ _ __ 
 | | _| '_ \ / _ \/ __| __| '_ ` _ \ / _` | '_ \ 
 | |_| | | | | (_) \__ \ |_| | | | | | (_| | | | | 
 \____|_| |_|\___/|___/\__|_| |_| |_|\__,_|_| |_| 
 Ghostman 👻 
 
 A fast, keyboard-driven terminal API client and webhook inspector. No mandatory cloud accounts. No 1GB Electron bloat. 100% local-first. 
 
 
 💡 Why Ghostman? 
 
 Modern API clients (Postman, Insomnia) started as simple developer utilities, but evolved into heavy enterprise platforms: 
 ❌ Bloated Memory: Postman idles at 800MB – 1.5GB of RAM just sitting in the background. 👉 Ghostman runs on ~30MB of RAM. 
 ❌ Mandatory Cloud Lock-in: Forced account sign-ins, team workspaces, and cloud syncing for private test requests. 👉 Ghostman is 100% local-first. Your requests and collections stay as plain JSON/YAML on your disk ( ~/.ghostman/ ). 
 ❌ Sluggish Startup: 5 to 10 seconds of splash screens and loading spinners. 👉 Ghostman cold boots in ~150ms directly inside your terminal. 
 ❌ External Webhook Tunnels: Needing ngrok, webhook.site, or third-party accounts just to inspect a local webhook payload. 👉 Ghostman has a built-in webhook listener on port 9090 ( Ctrl + W ). 
 ❌ Mouse-Heavy Navigation: Constant clicking between dropdowns, sidebars, and nested dialogs. 👉 Keyboard-driven workflows. Send with Ctrl + S , save with Ctrl + K , new request with Ctrl + N . 
 📸 Interface Tour 
 
 1. High-Speed Telemetry & Formatted Responses 
 
 Instant latency tracking in milliseconds, HTTP status badges, payload size metrics, and syntax-highlighted JSON rendering: 
 
 2. Live Webhook Stream 
 
 Catch incoming HTTP callbacks from Stripe, GitHub, Shopify, or local microservices in real-time without leaving your terminal: 
 
 ⚡ Core Features 
 
 Full HTTP Method Suite: Seamlessly compose GET , POST , PUT , DELETE , and PATCH requests. 
 Performance Telemetry: DNS + TTFB latency in real-time to monitor endpoint bottlenecks. 
 Embedded Webhook Server: Spin up a local server on port 9090 with one shortcut to catch incoming hooks. 
 Zero Cloud Dependency: Save collections as plain files in .ghostman/ and commit them to Git. 
 Auto-Formatting: Automatically indents and formats JSON payloads with Rich syntax coloring. 
 Cyberpunk Dark Theme: Designed for readability in terminal environments with solid borders. 
 🚀 Quick Start 
 
 Installation 
 
 Option 1: Via pip (Recommended) 
 
 pip install ghostman
ghostman 
 Option 2: From Source 
 
 # 1. Clone the repository git clone https://github.com/4yk5/Ghostman.git cd Ghostman # 2. Install dependencies pip install -r requirements.txt # 3. Launch Ghostman python main.py 
 Windows tip: You can also run Ghostman by double-clicking run.bat in the project root! 
 ⌨️ Keyboard Shortcuts 
 
 Keybinding Action 
 Ctrl + S Send HTTP Request (Executes call and switches to Response view) 
 Ctrl + K Save Request (Saves current endpoint to collections) 
 Ctrl + N New Request (Resets input fields) 
 Ctrl + W Toggle Webhook Server (Starts / Stops listener on port 9090) 
 Tab / Shift + Tab Navigate between inputs, method selector, and tabs 
 Enter Select endpoint from sidebar / trigger button 
 Ctrl + Q Quit Ghostman 
 🛠️ Testing Webhooks Locally 
 
 Press Ctrl + W to start the listener on port 9090 . 
 Send a test webhook from another terminal: curl -X POST http://127.0.0.1:9090/webhook \
 -H " Content-Type: application/json " \
 -d ' {"event": "payment_succeeded", "amount": 4200} ' 
 
 Switch to the Live Webhooks tab to inspect headers, timestamp, and payload. 
 Click any captured webhook to load its payload directly into the editor. 
 🤝 Contributing 
 
 Contributions, feedback, and pull requests are very welcome! Feel free to open an issue for bug reports or feature requests. 
 📄 License 
 
 Released under the MIT License . 
 
 
 
 
 
 
 
 
 About 
 A fast, keyboard-driven TUI API client & webhook inspector. No cloud, no Electron, 100% local-first. 
 github.com/4yk5/Ghostman/releases/tag/v0.1.0 
 Topics 
 api-client cli developer-tools local-first postman-alternative python terminal textual tui webhooks 
 Resources 
 Readme 
 MIT license 
 Contributing 
 Contributing 
 Security policy 
 Security policy 
 Activity 
 
 Stars 
 66 stars 
 Watchers 
 0 watching 
 Forks 
 1 fork 
 
 
 Report repository 
 
 Releases 
 
 
 
 Packages 
 
 
 Used by 
 
 
 Contributors 
 
 
 Languages
