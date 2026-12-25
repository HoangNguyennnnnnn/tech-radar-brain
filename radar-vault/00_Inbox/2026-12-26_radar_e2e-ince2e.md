---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/e2e-inc/e2e
---

# e2e-inc/e2e

> Nguồn: https://github.com/e2e-inc/e2e

e2e (e2e.com) is an open source testing framework for web, mobile and desktop. Use precise locators, plain-language steps, or mix both in one test. 
https://e2e.com 

e2e 
e2e is an end-to-end testing framework for web and mobile apps. Describe a goal in natural language and an agent drives the app to reach it. Check the result with locators and assertions in the same test. 
// tests/checkout.e2e.ts
import { test, expect } from 'e2e';

test('a member upgrades to Pro', async ({ agent, screen }) => {
await screen.navigate('/settings/billing');

await agent.act('upgrade the workspace to the Pro plan');
await agent.assert('the invoice preview shows a prorated amount');

await expect(screen.getByRole('status')).toContainText('Pro');
}); You can use Claude Code, Codex, GitHub Copilot or another subscription without a separate API key. Local models and API keys work too. 
When a coding agent sets up or migrates tests, it should keep your chosen or configured provider. If you haven't picked one, it should ask which login to use and wait for your answer before writing config or tests. Ask explicitly for locators only to skip agent setup. 
A release gate in CI 
A suite that gates a release must give the same result every time it runs on a commit. e2e can run that suite with no model call: 
Your coding agent writes tests with exact locators and assertions. They need no model and no key. On the web, they drive browsers directly over CDP. 
An agent.act step that a later assertion verifies records its actions. Commit the recordings in .e2e/cache/ and CI replays them with no model call. With npx e2e run --strict-cache , agent.act never calls a model: a step with no recording, an incomplete one, or one that no longer matches the app fails. 
expect(locator) calls no model. With the built-in agent, agent.assert , agent.waitFor , and agent.extract call the model on every run. 
See Caching for what replays and when. 
Quick start 
npx e2e init init asks for an engine, web or mobile, and a model provider, then writes a config and an example test. The quickstart covers the rest. 
To see a finished setup in your stack, open examples/ : Vite, Next.js, Astro, Angular, Expo, SwiftUI, Jetpack Compose, Kotlin Multiplatform, Flutter, and .NET MAUI, each a standalone project with a passing suite. 
MCP server 
npx e2e mcp is a Model Context Protocol server over stdio. It gives a coding agent such as Claude Code, Codex, or Cursor a live session on your app, on web, iOS, or Android: the agent sees the screen, acts on it, gets back the test line that repeats each action, and runs your suite. The server needs no model. 
{
"mcpServers": {
"e2e": { "command": "npx", "args": ["e2e", "mcp"] }
}
} See the MCP server docs for setup and every tool. 
Packages 
Core 

| Package | What it does |
|---|---|
| e2e | The SDK, runner, and CLI. |
| @e2e-dev/core | Drives a browser, a device, or a Mac app from your own program, with an optional agent and no test runner. e2e is built on it. |
| @e2e-dev/web | Drives Chromium, Firefox, and WebKit directly over CDP without Playwright. |
| @e2e-dev/mobile | iOS and Android engine: simulators and emulators through agent-device. |
| @e2e-dev/desktop | Desktop engine, experimental: native apps on macOS and Windows through its own Rust accessibility driver. |
| @e2e-dev/electron | Electron engine, experimental: an Electron app's windows through Chromium's accessibility tree. |
| @e2e-dev/decision | Decision-model executors for bounded semantic actions and assertions, and decisionFilter() , which leaves out the tests a pull request is unlikely to affect. |
| @e2e-dev/acp | Runs agent steps on your own coding agent (Claude Code or Codex) over the Agent Client Protocol. | 
The web engine downloads Chromium from Chrome for Testing and standalone Firefox and WebKit builds from downloads.e2e.com . See the web guide for supported platforms. 
Integrations 

| Package | What it does |
|---|---|
| @e2e-dev/browser-run | Cloudflare Browser Run hosted Chromium for the web engine. |
| @e2e-dev/kernel | Kernel hosted browsers for the web engine. |
| @e2e-dev/notte | Notte cloud browsers for the web engine, one session per test attempt. |
| @e2e-dev/lightpanda | Lightpanda, the open-source headless browser, started per run for the web engine. |
| @e2e-dev/moli | Local Moli browsers with on-demand layout and screenshots, started per worker slot for the web engine. |
| @e2e-dev/smol | smol machines browsers for the web engine: by default, each attempt branches a warm Chromium microVM. |
| @e2e-dev/testmu | TestMu AI (formerly LambdaTest) hosted Android emulators, iOS simulators, and real devices for the mobile engine, and hosted Chrome and Edge for the web engine. |
| @e2e-dev/e2b | E2B sandboxes: Android 16 for the mobile engine, and Chromium for the web engine. |
| @e2e-dev/browserstack | BrowserStack App Automate real Android and iOS devices for the mobile engine. |
| @e2e-dev/limrun | Limrun hosted iOS simulators and Android emulators for mobile tests. |
| @e2e-dev/argent-cloud | Argent Cloud hosted iOS simulators and Android emulators for the mobile engine. |
| @e2e-dev/revyl | Revyl hosted iOS simulators and Android emulators for the mobile engine, and Chrome for the web engine. |
| @e2e-dev/eas | Expo Simulators hosted iOS simulators and Android emulators for the mobile engine. |
| @e2e-dev/github | Reporter that posts results as a pull request comment. |
| @e2e-dev/html-reporter | Reporter that writes the run as one HTML page, with steps, screenshots, and video. | 
Community 
See Community packages for third-party integrations and how to add yours. 
Documentation 
e2e.com/docs . The e2e package ships every page, so coding agents can read them offline in node_modules/e2e/docs . 
Join us 
Join us in changing how software gets tested. We are hiring. 
Questions? Ask on Discord . Issues are for bugs and feature requests. 
Want to hack on e2e? See Contributing . We prefer an issue or a Discord discussion before a pull request. 
Security 
Please don't open public issues for security vulnerabilities. Follow SECURITY.md and report them to security@e2e.com . 
Telemetry 
The CLI sends anonymous usage data, such as which commands and engines run and where runs fail, but no test content, app content, or credentials. Opt out with npx e2e telemetry disable or E2E_TELEMETRY_DISABLED=1 . Telemetry lists every field. 
Status 
Note 
e2e is in active development on the way to 1.0. APIs and config can still change between minor releases.
