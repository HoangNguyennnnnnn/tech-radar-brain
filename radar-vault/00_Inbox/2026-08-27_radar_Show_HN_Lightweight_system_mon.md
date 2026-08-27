---
type: rss-capture
created: 2026-08-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/leodeim/vpsmon
published: "Tue, 25 Aug 2026 17:13:59 +0000"
---

# Show HN: Lightweight system monitor for Linux VPS written in Go

> Nguồn: https://github.com/leodeim/vpsmon · 📅 Tue, 25 Aug 2026 17:13:59 +0000

leodeim / vpsmon Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 1 
 Star 73 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 8 Commits 
 8 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 .github/ workflows 
 
 
 
 .github/ workflows 
 
 
 
 
 
 
 
 misc 
 
 
 
 misc 
 
 
 
 
 
 
 
 templates 
 
 
 
 templates 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 Dockerfile 
 
 
 
 Dockerfile 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 auth.go 
 
 
 
 auth.go 
 
 
 
 
 
 
 
 docker-compose.yml 
 
 
 
 docker-compose.yml 
 
 
 
 
 
 
 
 go.mod 
 
 
 
 go.mod 
 
 
 
 
 
 
 
 go.sum 
 
 
 
 go.sum 
 
 
 
 
 
 
 
 install.sh 
 
 
 
 install.sh 
 
 
 
 
 
 
 
 main.go 
 
 
 
 main.go 
 
 
 
 
 
 
 
 metrics.go 
 
 
 
 metrics.go 
 
 
 
 
 
 
 
 server.go 
 
 
 
 server.go 
 
 
 
 
 
 
 
 statfs_linux.go 
 
 
 
 statfs_linux.go 
 
 
 
 
 
 
 
 statfs_other.go 
 
 
 
 statfs_other.go 
 
 
 
 
 
 
 
 uninstall.sh 
 
 
 
 uninstall.sh 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 vpsmon 
 
 Lightweight system monitor for Linux VPS. Single Go binary, ~5MB RAM usage. 
 
 Monitors CPU, memory, swap, disk, network, uptime, and process count. Web UI with login, auto-refreshes every 5 seconds. 
 Installation 
 
 curl -sL https://raw.githubusercontent.com/leodeim/vpsmon/main/install.sh | sudo bash 
 Uninstallation 
 
 curl -sL https://raw.githubusercontent.com/leodeim/vpsmon/main/uninstall.sh | sudo bash 
 Environment Variables 
 
 Variable Default Description 
 MONITOR_ADDR :8088 Listen address 
 MONITOR_USER admin Web UI username 
 MONITOR_PASS_HASH (hash of changeme ) Web UI password (bcrypt hash) 
 
 
 
 
 
 
 
 
 About 
 Lightweight system monitor for Linux VPS 
 Topics 
 go golang linux monitoring vps 
 Resources 
 Readme 
 Activity 
 Stars 
 73 stars 
 Watchers 
 1 watching 
 Forks 
 1 fork 
 Report repository 
 
 Releases 
 
 
 
 Packages 
 
 
 Contributors 
 
 
 Languages
