---
confidence: low
created: 2026-10-27
source: https://github.com/coollabsio/coolify
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# coollabsio/coolify

> Nguồn: https://github.com/coollabsio/coolify

Branches Tags 

Open more actions menu 

Latest commit 

History 
19,223 Commits 
19,223 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .agents/ skills | .agents/ skills | .agents/ skills | | |
| .ai | .ai | .ai | | |
| .changes | .changes | .changes | | |
| .claude/ skills | .claude/ skills | .claude/ skills | | |
| .codex | .codex | .codex | | |
| .cursor | .cursor | .cursor | | |
| .dev | .dev | .dev | | |
| .github | .github | .github | | |
| .oss-scanner | .oss-scanner | .oss-scanner | | |
| app | app | app | | |
| bootstrap | bootstrap | bootstrap | | |
| changelogs | changelogs | changelogs | | |
| config | config | config | | |
| database | database | database | | |
| docker | docker | docker | | |
| docs | docs | docs | | |
| e2e | e2e | e2e | | |
| lang | lang | lang | | |
| marketing | marketing | marketing | | |
| other/ logos | other/ logos | other/ logos | | |
| public | public | public | | |
| resources | resources | resources | | |
| routes | routes | routes | | |
| scripts | scripts | scripts | | |
| storage | storage | storage | | |
| svgs | svgs | svgs | | |
| templates | templates | templates | | |
| tests | tests | tests | | |
| .coolify-logo | .coolify-logo | .coolify-logo | | |
| .dockerignore | .dockerignore | .dockerignore | | |
| .editorconfig | .editorconfig | .editorconfig | | |
| .env.development.example | .env.development.example | .env.development.example | | |
| .env.dusk.ci | .env.dusk.ci | .env.dusk.ci | | |
| .env.production | .env.production | .env.production | | |
| .env.testing | .env.testing | .env.testing | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| .mcp.json | .mcp.json | .mcp.json | | |
| .phpactor.json | .phpactor.json | .phpactor.json | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| DESIGN.md | DESIGN.md | DESIGN.md | | |
| DEVELOPMENT.md | DEVELOPMENT.md | DEVELOPMENT.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| RELEASE.md | RELEASE.md | RELEASE.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| SECURITY_ADVISORY.md | SECURITY_ADVISORY.md | SECURITY_ADVISORY.md | | |
| TECH_STACK.md | TECH_STACK.md | TECH_STACK.md | | |
| artisan | artisan | artisan | | |
| boost.json | boost.json | boost.json | | |
| bun.lock | bun.lock | bun.lock | | |
| composer.json | composer.json | composer.json | | |
| composer.lock | composer.lock | composer.lock | | |
| docker-compose-maxio.dev.yml | docker-compose-maxio.dev.yml | docker-compose-maxio.dev.yml | | |
| docker-compose.dev-multi.yml | docker-compose.dev-multi.yml | docker-compose.dev-multi.yml | | |
| docker-compose.dev-side-by-side.yml | docker-compose.dev-side-by-side.yml | docker-compose.dev-side-by-side.yml | | |
| docker-compose.dev.yml | docker-compose.dev.yml | docker-compose.dev.yml | | |
| docker-compose.prod.yml | docker-compose.prod.yml | docker-compose.prod.yml | | |
| docker-compose.yml | docker-compose.yml | docker-compose.yml | | |
| jean.json | jean.json | jean.json | | |
| openapi.json | openapi.json | openapi.json | | |
| openapi.yaml | openapi.yaml | openapi.yaml | | |
| opencode.json | opencode.json | opencode.json | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| phpunit.dusk.xml | phpunit.dusk.xml | phpunit.dusk.xml | | |
| phpunit.pgsql.xml | phpunit.pgsql.xml | phpunit.pgsql.xml | | |
| phpunit.xml | phpunit.xml | phpunit.xml | | |
| pint.json | pint.json | pint.json | | |
| postcss.config.cjs | postcss.config.cjs | postcss.config.cjs | | |
| rector.php | rector.php | rector.php | | |
| release.json | release.json | release.json | | |
| upstream.json | upstream.json | upstream.json | | |
| vite.config.js | vite.config.js | vite.config.js | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

What is Coolify? 

Coolify is an open-source, self-hostable platform for deploying any application, database, or service on your own servers. It is an alternative to Heroku, Netlify, and Vercel. 
It gives you the experience of a managed cloud platform while running on infrastructure you control. This could be a VPS, a bare-metal server, a Raspberry Pi, or even an old laptop running Linux. You only need an SSH connection. 
Your configurations stay on your servers. If you stop using Coolify, your running resources continue to work and remain manageable. 
Coolify is fully free and open source, as described in our philosophy , with an optional managed service, Coolify Cloud . Nothing is locked behind a paywall. 
Screenshots 

| Dashboard: projects and servers at a glance | Dashboard: projects and servers at a glance |
|---|---|
| Application configuration: deploy and configure any application | Application configuration: deploy and configure any application |
| Domains: custom domains with automatic HTTPS | Domains: custom domains with automatic HTTPS |
| Server metrics: real-time CPU and memory monitoring | Server metrics: real-time CPU and memory monitoring |
| Notifications: alerts via Discord, Telegram, Slack, and more | Notifications: alerts via Discord, Telegram, Slack, and more | 
Key features 

| Area | Highlights |
|---|---|
| Deploy | Any stack from GitHub, GitLab, Bitbucket, Gitea or a Docker image, via Railpack, Dockerfile or Compose, with auto-deploy, PR previews, webhooks, rolling updates & rollbacks |
| Databases & services | Deploy Postgres, MongoDB, Redis & more, plus 360+ one-click services |
| Networking | Reverse proxy with automatic HTTPS, custom domains & isolated Docker networks |
| Servers | Manage unlimited servers over SSH, or provision new ones from hosting providers |
| Monitor | Real-time metrics, logs, web terminal & health checks |
| Operations | Scheduled backups & tasks, environment variables & secrets, notifications |
| Teams & integrations | Teams with access control, plus a REST API, CLI & MCP server | 
This is just a highlight — there's much more. 
Get started 

Install Coolify on a supported server with one command: 
curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash 
Read the installation guide for requirements. You can also review the installation script before you run it. 
Choose your path — self-host or use Coolify Cloud 
Start with self-hosted 
Start with Coolify Cloud 
REST API 
CLI 
MCP server 
Resources 

Website 
Documentation 
Discord community 
Discussions 
Support 
Contribution guide 
Code of conduct 
Donations 

Coolify is free and open-source, with nothing locked behind a paywall, and we want to keep it that way. If Coolify is useful to you, please consider sponsoring to help fund its future development. 
Sponsor Coolify 
Thank you for your support! 
Huge Sponsors 

| Sponsor | Description |
|---|---|
| Ginernet | Hosting powerful servers in Spain |
| SerpAPI | Google Search API — Scrape Google and other search engines from our fast, easy, and complete API. |
| MVPS | Cheap VPS servers at the highest possible quality |
| ScreenshotOne | Screenshot API for devs |
| PrivateAlps | Cloud Services Provider, VPS, servers infrastructure for people who care about privacy and control |
| Seibert Group | Boost productivity company-wide with AI agents like Claude Code |
| Contabo | Cloud VPS & dedicated servers at unbeatable prices | 
Big Sponsors 

| Sponsor | Description |
|---|---|
| Vanaways | New vans for sale and lease across the UK |
| Cloudways | Managed cloud hosting platform by DigitalOcean |
| Ramnode | High Performance Cloud VPS Hosting |
| 23M | Your experts for high-availability hosting solutions! |
| Macarne | Best IP Transit & Carrier Ethernet Solutions for Simplified Network Connectivity |
| Hetzner | Server, cloud, hosting, and data center solutions |
| Logto | The better identity infrastructure for developers |
| Supadata | Scrape YouTube, web, and files. Get AI-ready, clean data for your next project. |
| Tolgee | The open source localization platform |
| ArcJet | Advanced web security and performance solutions |
| SupaGuide | Your comprehensive guide to Supabase |
| CodeRabbit | Cut Code Review Time & Bugs in Half |
| Convex | Convex is the open-source reactive database for web app developers. |
| GoldenVM | Premium virtual machine hosting solutions |
| Comit International | New York Times award–winning contractor! |
| Compai | The open source compliance automation platform that does everything you need to get compliant, fast. Open source alternative to Drata & Vanta. |
| Tigris | Modern S3 Alternative |
| Blacksmith | Infrastructure automation platform |
| JobsCollider | 30,000+ remote jobs for developers |
| Darweb | Design. Develop. Deliver. Specialized in 3D CPQ Solutions for eCommerce. |
| Hostinger | Web hosting and VPS solutions |
| Mobb | Secure Your AI-Generated Code to Unlock Dev Productivity |
| Ubicloud | Open source cloud infrastructure platform |
| PFGLabs | Build Real Projects with Golang |
| JuxtDigital | Digital PR & AI Authority Building Agency |
| SaasyKit | Complete SaaS starter kit for developers |
| American Cloud | US-based cloud infrastructure services |
| Greptile | The AI Code Reviewer |
| VPSDime | Cheap VPS Hosting - 4GB for $5/month |
| ISHosting | Hosting and VPS solutions |
| NodePlus.ai | AI that reads every system your business runs on |
| Groundmail | Email API and SMTP relay for the apps you deploy | 
Small Sponsors 

...and many more at GitHub Sponsors 
Star History 

About 
An open-source, self-hostable PaaS alternative to Vercel, Heroku & Netlify that lets you easily deploy static sites, databases, full-stack applications and 360+ one-click services on your own servers. 
coolify.io 
Topics 
coolify databases deployment docker docker-compose inertiajs laravel mariadb mysql nextjs nodejs php postgres redis self-hosted self-hosting server static-site svelte svelte5 
Resources 
Readme 
Apache-2.0 license 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 
Custom properties 

Stars 
67.9k stars 
Watchers 
215 watching 
Forks 
6.2k forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Used by 

Contributors 

Languages