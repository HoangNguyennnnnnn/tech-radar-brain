---
confidence: low
created: 2026-12-29
published: '2026-12-28T18:16:03Z'
signal: stars 212
source: https://github.com/every-app/openhawk
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# every-app/openhawk

> Nguồn: https://github.com/every-app/openhawk · 📅 2026-12-28T18:16:03Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| deploy/ alchemy | deploy/ alchemy | deploy/ alchemy | | |
| dev | dev | dev | | |
| docs | docs | docs | | |
| drizzle | drizzle | drizzle | | |
| patches | patches | patches | | |
| public | public | public | | |
| scripts | scripts | scripts | | |
| src | src | src | | |
| tests | tests | tests | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| .oxfmtrc.json | .oxfmtrc.json | .oxfmtrc.json | | |
| .oxlintrc.json | .oxlintrc.json | .oxlintrc.json | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | | |
| cloudflare.config.ts | cloudflare.config.ts | cloudflare.config.ts | | |
| components.json | components.json | components.json | | |
| config-values.gen.ts | config-values.gen.ts | config-values.gen.ts | | |
| drizzle.config.ts | drizzle.config.ts | drizzle.config.ts | | |
| drizzle.sqlite.config.ts | drizzle.sqlite.config.ts | drizzle.sqlite.config.ts | | |
| everyapp.config.ts | everyapp.config.ts | everyapp.config.ts | | |
| knip.jsonc | knip.jsonc | knip.jsonc | | |
| package.json | package.json | package.json | | |
| pnpm-lock.yaml | pnpm-lock.yaml | pnpm-lock.yaml | | |
| pnpm-workspace.yaml | pnpm-workspace.yaml | pnpm-workspace.yaml | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| vite.config.ts | vite.config.ts | vite.config.ts | | |
| vitest.config.ts | vitest.config.ts | vitest.config.ts | | |
| vitest.db.config.ts | vitest.db.config.ts | vitest.db.config.ts | | |
| vitest.live.config.ts | vitest.live.config.ts | vitest.live.config.ts | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

OpenHawk 

The PostHog alternative that's 10x cheaper, 10x easier to self-host, and 100% open source. 
Switch from PostHog by changing 2 lines. 
See page views, clicks and custom events. 
Build dashboards and query your data with SQL. 
Trace errors down to the line of code. 
Watch replays of real user sessions. 

See what works, and fix what doesn't. Connect your agent and ask: 
"Find where people drop off before they pay, and fix it." 
"Find what slows new users down, and make it quicker." 
"Find the pages where people get stuck, and make them simpler." 
It's 100% yours. 
Keep all your data in your own Cloudflare account. 
Change anything you want. OpenHawk is open source. 
What it costs 

At 5 million events a month, OpenHawk costs over 40x less than PostHog Cloud. 
OpenHawk costs less because it keeps your events in low-cost storage, not in a database that's always running. 

| Events a month | OpenHawk | PostHog Cloud |
|---|---|---|
| 1 million | $5 | $25 |
| 5 million | $14 | $733 |
| 10 million | $49 | $1,353 |
| 25 million | $98 | $2,798 |
| 50 million | $195 | $4,860 | 
Prices are estimates that include session recordings and errors. PostHog prices are for identified events. Anonymous events cost less. How we calculated these costs 
Install on EveryApp 

OpenHawk runs on EveryApp , which hosts open source apps in your own Cloudflare account. It handles sign-in, your team's access and MCP. 
To install OpenHawk, run these commands: 
npm install -g everyapp
everyapp setup --domain apps.yourcompany.com
everyapp install https://github.com/every-app/openhawk 
For help, follow the self-hosting guide . 
Switch from PostHog by changing 2 lines 

Keep your PostHog SDK and your tracking calls. Open the OpenHawk dashboard to get your token and address, then change 2 lines: 
- posthog.init("phc_<your PostHog token>", { - api_host: "https://us.i.posthog.com", + posthog.init("phc_<your OpenHawk token>", { + api_host: "https://openhawk.apps.yourcompany.com", defaults: "2025-11-30",
}); 
If your app is already live, migrate incrementally . You can run both side by side first, and returning visitors won't count as new people. 
Compatible with PostHog's SDKs and API 

Tested with posthog-js 1.457.14 and posthog-node 6.8.3. Pageviews and session replay are also tested with posthog-js 1.395.0. 

| PostHog feature | OpenHawk |
|---|---|
| Custom events | ✅ Supported |
| Pageviews | ✅ Supported |
| Autocapture (clicks, link clicks, input changes, form submits, rage clicks) | ✅ Supported |
| Identifying people | ✅ Supported |
| Aliases | ✅ Supported |
| Person profiles | ✅ Supported |
| Groups | ✅ Supported |
| Session replay | ✅ Supported |
| Console logs in replays | ✅ Supported |
| Error tracking | ✅ Supported |
| Exception autocapture | ✅ Supported |
| Source maps | ✅ Supported |
| AI events with costs | ✅ Supported |
| Dashboards | ✅ Supported |
| HawkQL on events | ✅ Supported |
| HawkQL on sessions | ✅ Supported |
| Agent tools (MCP) | ✅ Supported |
| Query API | ✅ Supported |
| Events API | ✅ Supported |
| Persons API | ✅ Supported |
| Groups API | ✅ Supported |
| Error tracking API | ✅ Supported |
| Session recordings API | ✅ Supported |
| Dashboards and insights API | ✅ Supported |
| Personal API keys | ✅ Supported | 
OpenHawk's API uses the same paths as PostHog's API. Use PostHog's API reference for the features that OpenHawk supports. The main differences are listed in Differences from PostHog . 
Docs 

Self-host OpenHawk on Cloudflare 
Self-host OpenHawk with PlanetScale 
Self-host OpenHawk without EveryApp 
Migrate from PostHog incrementally 
Connect an AI client 
Use the API 
Maintain OpenHawk 
See how OpenHawk works 
Develop OpenHawk 
Thanks to PostHog 

OpenHawk adapts parts of its event handling, error grouping and replay processing from PostHog , under the MIT license. See THIRD_PARTY_NOTICES.md . 
OpenHawk isn't affiliated with or endorsed by PostHog. 
License 

MIT 

About 
The PostHog alternative that's 10x cheaper, 10x easier to self-host, and 100% open source. 
Topics 
analytics cloudflare-workers error-tracking mcp posthog-alternative product-analytics self-hosted session-replay web-analytics 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 
Custom properties 

Stars 
212 stars 
Watchers 
0 watching 
Forks 
8 forks 

Report repository 

Releases 

Packages 

Contributors