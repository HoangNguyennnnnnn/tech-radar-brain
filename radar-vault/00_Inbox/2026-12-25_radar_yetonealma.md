---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/yetone/alma
published: "2026-12-24T12:09:19Z"
signal: stars 2208
---

# yetone/alma

> Nguồn: https://github.com/yetone/alma · 📅 2026-12-24T12:09:19Z

⭐ 2208 (repo tạo 2026-12-24) · Go — AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

Branches Tags 

Open more actions menu 

Latest commit 

History 
15,000 Commits 
15,000 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| .husky | .husky | .husky | | |
| android-native | android-native | android-native | | |
| bin | bin | bin | | |
| build | build | build | | |
| caltool | caltool | caltool | | |
| computer-use | computer-use | computer-use | | |
| design-assets | design-assets | design-assets | | |
| desktop-native | desktop-native | desktop-native | | |
| docker/ alma-server | docker/ alma-server | docker/ alma-server | | |
| docs | docs | docs | | |
| electron | electron | electron | | |
| eval | eval | eval | | |
| haptictool | haptictool | haptictool | | |
| ios-native | ios-native | ios-native | | |
| native/ macos-window | native/ macos-window | native/ macos-window | | |
| postmortem | postmortem | postmortem | | |
| public/ AppIcons | public/ AppIcons | public/ AppIcons | | |
| relay-server | relay-server | relay-server | | |
| scripts | scripts | scripts | | |
| server-go | server-go | server-go | | |
| shared | shared | shared | | |
| simtool | simtool | simtool | | |
| status | status | status | | |
| website | website | website | | |
| .editorconfig | .editorconfig | .editorconfig | | |
| .env.example | .env.example | .env.example | | |
| .eslintrc.cjs | .eslintrc.cjs | .eslintrc.cjs | | |
| .gitignore | .gitignore | .gitignore | | |
| .lintstagedrc.cjs | .lintstagedrc.cjs | .lintstagedrc.cjs | | |
| .npmrc | .npmrc | .npmrc | | |
| .pre-commit-config.yaml | .pre-commit-config.yaml | .pre-commit-config.yaml | | |
| .prettierrc | .prettierrc | .prettierrc | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| package.json | package.json | package.json | | |
| pnpm-lock.yaml | pnpm-lock.yaml | pnpm-lock.yaml | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| vitest.config.ts | vitest.config.ts | vitest.config.ts | | |
| vitest.native.config.ts | vitest.native.config.ts | vitest.native.config.ts | | |
| wrangler-docs.toml | wrangler-docs.toml | wrangler-docs.toml | | |
| wrangler.toml | wrangler.toml | wrangler.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Alma 

Alma is an AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android. It shows every Claude Code, Codex
and pi agent as a chat, tells you which one needs you, and lets you answer from
your desk or your phone. It also has its own agent with every major model
provider, skills, MCP, a built-in browser and local memory. 
Downloads and docs: alma.now 
Repository layout 

| Path | What it is |
|---|---|
| desktop-native/ | The desktop app: Go + Mygo (vendored and patched in third_party/mygo ), native windows on macOS, Windows and Linux |
| electron/ | alma-server , the headless Node.js backend the desktop app runs as a sidecar: REST + WebSocket API, SQLite (Drizzle), AI SDK providers, channels, relay and push |
| server-go/ | The Go port of alma-server ; it owns the port and runs the Node server as a child for what is not ported yet |
| ios-native/ | iOS / iPadOS app (Swift 6, SwiftUI) |
| android-native/ | Android app (Kotlin, Jetpack Compose) |
| relay-server/ | Deployment of the end-to-end encrypted relay that connects phones to a desktop |
| shared/ | Contracts the backend and the clients share: locales, the thread ledger spec, relay E2E, API types, themes |
| website/ | alma.now and its docs |
| postmortem/ | Incident write-ups. Read the related ones before changing an area | 
Building 

Requirements: Go (version in desktop-native/go.mod ), Node.js 22+, pnpm 10. 
pnpm install
pnpm build:server # bin/server.mjs, the alma-server bundle cd desktop-native && go run . # the desktop app; it starts alma-server on 23001+ 
Packaging: desktop-native/scripts/package.sh (see desktop-native/PACKAGING.md ). 
Mobile: 
cd ios-native && xcodegen generate && open Alma.xcodeproj cd android-native && ./gradlew :app:assembleDebug 
Tests 

cd desktop-native && go test ./... # desktop cd server-go && go test ./... # Go server pnpm exec vitest run # Node server and shared TypeScript pnpm typecheck cd android-native && ./gradlew :app:testDebugUnitTest 
Contributing 

See CONTRIBUTING.md . Report security issues privately as described in SECURITY.md . 
License 

MIT . Bundled third-party code keeps its own license: see desktop-native/THIRD_PARTY_NOTICES.md and the LICENSE files next to vendored code. 

About 
AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android 
alma.now 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
2.2k stars 
Watchers 
3 watching 
Forks 
374 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
