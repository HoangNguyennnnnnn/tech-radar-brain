---
type: rss-capture
created: 2026-07-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/openai/codex-security
published: "Tue, 28 Jul 2026 20:52:55 +0000"
---

# OpenAI just open-sourced Codex Security

> Nguồn: https://github.com/openai/codex-security · 📅 Tue, 28 Jul 2026 20:52:55 +0000

Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 openai / codex-security Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 48 
 Star 748 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 Latest commit 
 
 
 History 
 110 Commits 
 110 Commits 
 
 
 
 
 .github/ workflows 
 
 
 
 .github/ workflows 
 
 
 
 
 
 
 
 docker 
 
 
 
 docker 
 
 
 
 
 
 
 
 sdk/ typescript 
 
 
 
 sdk/ typescript 
 
 
 
 
 
 
 
 .dockerignore 
 
 
 
 .dockerignore 
 
 
 
 
 
 
 
 .gitattributes 
 
 
 
 .gitattributes 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 CONTRIBUTING.md 
 
 
 
 CONTRIBUTING.md 
 
 
 
 
 
 
 
 Dockerfile 
 
 
 
 Dockerfile 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 SECURITY.md 
 
 
 
 SECURITY.md 
 
 
 
 
 
 
 
 compose.yaml 
 
 
 
 compose.yaml 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 
 
 Codex Security 
 
 @openai/codex-security is a CLI and TypeScript SDK for finding, validating, and fixing security vulnerabilities in your code. Scan repositories, review changes, track findings over time, and run security checks in CI. 
 Documentation 
 Quick start 
 
 Requires Node.js 22 or later, Python 3.10 or later, and access to Codex Security. 
 npm install @openai/codex-security
npx codex-security login
npx codex-security scan . 
 For CI, set OPENAI_API_KEY instead of signing in. 
 If both a ChatGPT sign-in and an API key are available, interactive scans ask
which credential to use. CI and other noninteractive scans keep the existing
API-key precedence. Select a credential explicitly when needed: 
 npx codex-security scan . --auth chatgpt
npx codex-security scan . --auth api-key 
 To make your ChatGPT sign-in the automatic default, unset any configured API
keys: 
 unset OPENAI_API_KEY CODEX_API_KEY 
 Scan history is stored in the Codex Security workbench state directory. If that
directory cannot be written, set CODEX_SECURITY_STATE_DIR to a writable
directory outside the repository. 
 TypeScript SDK 
 
 import { CodexSecurity } from "@openai/codex-security" ; const security = new CodexSecurity ( ) ; const result = await security . run ( "." ) ; console . log ( result . reportPath ) ; await security . close ( ) ; 
 For installation, authentication, scan options, and CI setup, see the official documentation . 
 
 
 
 
 
 
 
 
 About 
 SDKs and CLI for Codex Security 
 Resources 
 Readme 
 Apache-2.0 license 
 Contributing 
 Contributing 
 Security policy 
 Security policy 
 Activity 
 Custom properties 
 Stars 
 748 stars 
 Watchers 
 1 watching 
 Forks 
 48 forks 
 Report repository 
 
 Used by 
 
 
 Contributors 
 
 
 Languages
