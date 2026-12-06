---
confidence: low
created: 2026-09-21
source: https://github.com/Open-Dev-Society/OpenStock
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Open-Dev-Society/OpenStock

> Nguồn: https://github.com/Open-Dev-Society/OpenStock

Branches Tags 

Open more actions menu 

Latest commit 

History 
278 Commits 
278 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| .idea | .idea | .idea | | |
| .well-known | .well-known | .well-known | | |
| __tests__ | __tests__ | __tests__ | | |
| app | app | app | | |
| components | components | components | | |
| data | data | data | | |
| database | database | database | | |
| hooks | hooks | hooks | | |
| i18n | i18n | i18n | | |
| lib | lib | lib | | |
| messages | messages | messages | | |
| public/ assets | public/ assets | public/ assets | | |
| scripts | scripts | scripts | | |
| types | types | types | | |
| .dockerignore | .dockerignore | .dockerignore | | |
| .env.example | .env.example | .env.example | | |
| .gitignore | .gitignore | .gitignore | | |
| API_DOCS.md | API_DOCS.md | API_DOCS.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| Dockerfile | Dockerfile | Dockerfile | | |
| LICENSE | LICENSE | LICENSE | | |
| MARKET_SUPPORT.md | MARKET_SUPPORT.md | MARKET_SUPPORT.md | | |
| README.md | README.md | README.md | | |
| components.json | components.json | components.json | | |
| docker-compose.yml | docker-compose.yml | docker-compose.yml | | |
| eslint.config.mjs | eslint.config.mjs | eslint.config.mjs | | |
| funding.json | funding.json | funding.json | | |
| middleware.ts | middleware.ts | middleware.ts | | |
| next.config.ts | next.config.ts | next.config.ts | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| postcss.config.mjs | postcss.config.mjs | postcss.config.mjs | | |
| railway.json | railway.json | railway.json | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| vercel.json | vercel.json | vercel.json | | |
| vite.config.ts | vite.config.ts | vite.config.ts | | |
| vitest.config.ts | vitest.config.ts | vitest.config.ts | | |
| wrangler.jsonc | wrangler.jsonc | wrangler.jsonc | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

SPONSORED BY 

Orbit . Free, open-source macOS screen recorder, screenshot tool and video editor: auto-zoom, smooth cursor, backgrounds, web recordings and AI agent recording. 

Open OpenStock · Changelog · Self-host it · Sponsor · Discord 

OpenStock 

Markets, minus the paywall. OpenStock is a free, open-source alternative to expensive market platforms: track prices, watch the whole market and dig into company insights. Use it at openstock-ods.vercel.app , or run your own copy with every feature. 
❤️ 13,000+ people use OpenStock for free. Help keep it that way: sponsor from $5 a month , or read how OpenStock is funded . 
Note 
OpenStock is community-built and not a brokerage. Market data may be delayed depending on the provider and your setup. Nothing here is financial advice. 

📋 Table of Contents 

🔋 Features 
⏱️ How fresh is the data 
⚙️ Tech stack 
🤸 Quick start 
🔐 Environment variables 
🐳 Self-hosting : Docker, prebuilt image, one-click deploys, Railway, Cloudflare Workers (experimental), Vercel 
🧱 Project structure 
📡 How it works 
🌍 Market support 
🧪 Scripts and tests 
🤝 Contributing 
🏆 Contributors 
🛡️ Security 
📜 License 
🌱 Open Dev Society manifesto 
🙏 Acknowledgements 
❤️ Sponsor OpenStock 
🔋 Features 

Markets 
A dashboard for nine markets: US, India, Germany, Canada, Australia, Saudi Arabia, Poland, Crypto and Forex, with an index pulse and top stories, plus a heatmap and market leaders, or for Saudi Arabia and Poland today's movers and a quotes table priced from Yahoo Finance. 
Search every exchange Finnhub covers with ⌘K , and keep stocks open as browser-style tabs. 
Stock pages 
TradingView candles with drawing tools (trend lines, Fibonacci, shapes, text) and fullscreen. 
Pick indicators once (SMA, EMA, Bollinger Bands, VWAP, RSI, MACD, Stochastic, ATR) and they stay on every chart. 
Financials, technicals, the company profile and the dividend yield. 
Sentiment from Reddit, X, news and Polymarket (with an Adanos key). 
Recent news rated 1 to 10 for relevance, with what each story means for the stock (with an AlphAI key). 
Watchlist and alerts 
A starred watchlist of up to 50 stocks, plus up to 10 named lists of 50, saved to your account. File a stock into a list from any watchlist row or straight from search. 
Price alerts above or below a target, or when the price crosses its 20, 50, 100 or 200-day moving average, checked every 5 minutes and emailed to you (in realtime mode). 
A weekly, AI-written news digest by email every Monday. 
Accounts 
Email and password, plus Google and GitHub sign-in when configured; password reset and a profile page. 
Rate-limited sign-in, sign-up and password reset; resetting your password signs out your other devices. 
Languages and devices 
The app, sign-in pages and emails in English, Polish and Arabic (laid out right to left), from your browser's language or the Language menu in the sidebar. The public site is in English. 
Fits phones and tablets from 320px wide. 
Public pages 
A TradingView chart and the latest SEC filings for every S&P 500 and Nasdaq-100 company at /s/<ticker> , and plain comparison guides at /compare , with no account needed. 
Community 
A changelog that credits everyone who contributed, a Wall of love , and an update banner in the app. 
⏱️ How fresh is the data 

Charts come from TradingView: live for most markets, end of day for some. Quotes, watchlist prices and alerts come from Finnhub: 

| | Quotes | Price alerts | Cost |
|---|---|---|---|
| Community : openstock-ods.vercel.app | Every hour, shared by everyone | No | Free |
| OpenStock Cloud (coming soon) | Every 15 seconds | By email | $5 a month |
| Self-hosted | Every hour, or every 15 seconds with NEXT_PUBLIC_OPENSTOCK_DATA_MODE=realtime and your own Finnhub keys | By email, in realtime mode | Free | 
Saudi and Polish prices come from Yahoo Finance, delayed, on every deployment, because TradingView embeds block Tadawul and show Warsaw only end of day. 
⚙️ Tech stack 

| App | Next.js 15 (App Router), React 19, TypeScript, Tailwind CSS v4, shadcn/ui and Radix, next-intl (English, Polish, Arabic) |
|---|---|
| Accounts and data | Better Auth, MongoDB with Mongoose |
| Market data | Finnhub, TradingView widgets, Yahoo Finance (Saudi and Polish quotes), Adanos (sentiment), AlphAI (scored news) |
| Background jobs | Inngest |
| Email | Nodemailer (Gmail), Kit for the newsletter |
| AI | Gemini, MiniMax or Siray |
| Hosting | Vercel; a Docker image on GitHub Container Registry for self-hosting; Cloudflare Workers through vinext (experimental) | 
🤸 Quick start 

You need Node.js 22 LTS, a MongoDB database (a free Atlas cluster, or the Docker setup ) and a free Finnhub key. 
git clone https://github.com/Open-Dev-Society/OpenStock.git cd OpenStock
npm ci
cp .env.example .env # fill in MONGODB_URI, BETTER_AUTH_SECRET and FINNHUB_API_KEY node scripts/check-env.mjs # checks your .env npm run test:db # checks the MongoDB connection npm run dev # http://localhost:3000 
Welcome emails, price alerts and the weekly digest run as Inngest jobs. Locally, start Inngest's dev server alongside the app: npx inngest-cli@latest dev . 
For production: npm run build && npm start . 
🔐 Environment variables 

Every variable is listed with comments in .env.example . The ones that matter: 

| Variable | Needed | What it's for |
|---|---|---|
| MONGODB_URI | Yes | Your MongoDB database |
| BETTER_AUTH_SECRET | Yes | Signs sessions. Generate it with openssl rand -hex 32 . Auth refuses to run in production without it |
| BETTER_AUTH_URL | Yes | The app's public URL, used for auth callbacks and links in emails |
| FINNHUB_API_KEY | Yes | Market data. Or put several free keys, comma-separated, in FINNHUB_API_KEYS : they're rotated, and each adds 60 requests a minute |
| NEXT_PUBLIC_OPENSTOCK_DATA_MODE | No | cached (hourly, the default) or realtime (every 15 seconds, with price alerts). Fixed when the app is built: rebuild after changing it |
| INNGEST_SIGNING_KEY , INNGEST_EVENT_KEY | In production | Background jobs: welcome emails, price alerts and the weekly digest |
| NODEMAILER_EMAIL , NODEMAILER_PASSWORD | No | Sending email through Gmail, with an app password. Without them, emails are skipped |
| GEMINI_API_KEY (or MiniMax or Siray) | No | AI-written welcome emails and the news digest |
| ADANOS_API_KEY | No | The sentiment card on stock pages |
| ALPHAI_API_KEY | No | The scored news card on stock pages |
| KIT_API_KEY , KIT_API_SECRET , KIT_WELCOME_FORM_ID | No | The weekly digest newsletter in Kit |
| GOOGLE_CLIENT_ID / _SECRET , GITHUB_CLIENT_ID / _SECRET | No | Social sign-in. Callbacks: /api/auth/callback/google and /github | 
NEXT_PUBLIC_FINNHUB_API_KEY still works as a name for the Finnhub key. No key is ever sent to the browser. 
🐳 Self-hosting 

Docker Compose 

Runs OpenStock and MongoDB together. MongoDB is only reachable inside the Docker network; it isn't published on your machine. 
Fill in .env (see above). For the bundled database, choose a password and use it in both places. Letters and digits are simplest; @ : / ? # must be percent-encoded in the URI. MONGO_ROOT_PASSWORD = change-me MONGODB_URI = mongodb://root:change-me@mongodb:27017/openstock?authSource=admin 

Start it: docker compose up -d --build 
Open http://localhost:3000 
The image build needs no secrets: every variable is read when the container starts, except NEXT_PUBLIC_OPENSTOCK_DATA_MODE , which Compose passes to the build from .env . Data lives in the mongo-data volume, and the MongoDB password is only applied when that volume is first created. 
Prebuilt image 

Every push to main publishes ghcr.io/open-dev-society/openstock for amd64 and arm64, tagged latest , sha-<commit> , and a version for each release (for example 2026.10.18 ). To use it, replace build: under openstock in docker-compose.yml with: 
image : ghcr.io/open-dev-society/openstock:latest 
then run docker compose pull && docker compose up -d . The prebuilt image runs in cached mode; build it yourself for realtime. 
One-click deploys 

Railway 

OpenStock ships a railway.json that builds the Dockerfile , checks health on /sign-in and restarts on failure. The template above sets everything up; to do it by hand: 
Create a project and add a MongoDB database ( + New → Database → MongoDB ). 
Add a service from this repository ( + New → GitHub Repo ). 
In the service's Variables , set: MONGODB_URI = ${ {MongoDB.MONGO_URL } } BETTER_AUTH_SECRET = ${ {secret(32) } } BETTER_AUTH_URL = https:// ${ {RAILWAY_PUBLIC_DOMAIN } } FINNHUB_API_KEY = your_finnhub_key GEMINI_API_KEY = your_gemini_api_key INNGEST_SIGNING_KEY = your_inngest_signing_key INNGEST_EVENT_KEY = your_inngest_event_key NODEMAILER_EMAIL = youraddress@gmail.com NODEMAILER_PASSWORD = your_gmail_app_password 

Under Settings → Networking , generate a public domain and redeploy. 
For background jobs, add your Railway domain as an app in the Inngest dashboard , pointing to https://<your-domain>/api/inngest . To turn on realtime mode, also set NEXT_PUBLIC_OPENSTOCK_DATA_MODE=realtime ; Railway passes it to the build. 
Cloudflare Workers (experimental) 

OpenStock can also run on Cloudflare Workers through vinext . The hosted site still runs on Vercel; Workers is for self-hosters who want it. 
Set the runtime variables as Worker secrets ( npx wrangler secret put MONGODB_URI , and the same for BETTER_AUTH_SECRET , BETTER_AUTH_URL , FINNHUB_API_KEY , the email, Inngest and AI keys). BETTER_AUTH_URL is your Worker's URL. NEXT_PUBLIC_* values are read at build time, so set them before building. 
Allow Cloudflare's addresses in your database's network access (on Atlas, 0.0.0.0/0 with a strong password). 
Add https://<your-worker>/api/auth/callback/google and .../github to your OAuth apps if you use social sign-in, and point Inngest at https://<your-worker>/api/inngest . 
Build and deploy: npm run build:vinext && npm run deploy:vinext . npm run dev:vinext runs it locally on port 3001. 
Each request on Workers opens its own MongoDB connection and closes it when the response is done; Node, Docker and Vercel keep one shared connection. 
Vercel 

Import the repository, set the variables above for Production, and connect Inngest (its Vercel integration sets both keys). vercel.json pins functions to Mumbai ( bom1 ), next to the hosted database; change it to the region nearest yours. 
🧱 Project structure 

app/
(marketing)/ public pages: landing, about, help, api-docs, sponsor, love, changelog, terms, /s/[ticker], /compare
(auth)/ sign-in, sign-up, forgot-password, reset-password
(root)/ the signed-in app: dashboard, watchlist, stocks/[symbol], profile
api/ auth/[...all] (Better Auth), inngest (background jobs), quotes (live prices)
components/ shell/ (sidebar, tabs), stocks/, watchlist/, landing/, marketing/, sponsors/, forms/, ui/ (shadcn)
database/ MongoDB connection and models (watchlist, named lists, alert)
lib/
actions/ server actions: auth, profile, watchlist, named lists, alerts, Finnhub, Yahoo, sentiment, scored news
better-auth/ auth setup (connects to MongoDB on first use, so builds need no database)
inngest/ background jobs and AI prompts
nodemailer/ email sending and templates
markets.ts the dashboard's markets market-data.ts cached vs realtime
changelog.ts releases and contributor credits sponsors.ts sponsors and tiers
rate-limit.ts MongoDB-backed limits for auth and live quotes
i18n/, messages/ next-intl setup and the English, Polish and Arabic strings
middleware.ts public marketing, /s and /compare pages; app pages redirect to sign-in
scripts/ check-env.mjs, test-db.mjs, and one-off maintenance scripts
__tests__/ Vitest tests 
📡 How it works 

Finnhub : search, quotes, company profiles and news. Responses are cached and shared (for an hour, or 15 seconds in realtime mode), with timeouts and a key pool, so a slow upstream never hangs a page. 

TradingView : the chart, heatmap, financials, technicals and profile widgets. 

Yahoo Finance : delayed quotes for Saudi Arabia and Poland on the dashboard, stock pages and watchlist. 

Adanos (optional): the sentiment card. 

AlphAI (optional): the scored news card. 

Better Auth with MongoDB : accounts and sessions. Pages and server actions check the session on the server; the middleware only redirects signed-out visitors. 

Inngest runs the background jobs: 

| Job | When |
|---|---|
| AI-personalised welcome email | On sign-up |
| Price alert check | Every 5 minutes, in realtime mode |
| Weekly news digest (a Kit broadcast) | Mondays at 09:00 UTC | 

Email : Nodemailer (Gmail) sends welcome, alert and password-reset emails; Kit sends the weekly digest. 

🌍 Market support 

| Market | Charts (TradingView embeds) | Quotes, watchlist prices, alerts (Finnhub free) |
|---|---|---|
| 🇺🇸 United States | Live | Yes |
| Crypto (Binance pairs) | Live | Yes |
| Forex | Live | No |
| 🇨🇦 Canada, 🇦🇺 Australia | Delayed | No |
| 🇸🇦 Saudi Arabia (Tadawul) | Blocked; delayed Yahoo Finance quotes instead | No |
| 🇵🇱 Poland (GPW Warsaw) | End of day; delayed Yahoo Finance quotes on the dashboard | No |
| 🇮🇳 India (BSE; .NS symbols chart on BSE), 🇩🇪 Germany | End of day | No |
| London, Tokyo, Hong Kong, Korea and others | Candles blocked; financials, technicals and profile work | No | 
The full table, and why some markets are limited, is in MARKET_SUPPORT.md . 
🧪 Scripts and tests 

| Command | What it does |
|---|---|
| npm run dev | Development server (Turbopack) |
| npm run build , npm start | Production build and server |
| npm test | Vitest tests ( npm run test:watch to keep watching) |
| npm run lint | ESLint |
| npx tsc --noEmit | Type check. Builds skip type errors, so run this before opening a PR |
| npm run test:db | Checks the MongoDB connection |
| node scripts/check-env.mjs | Checks your .env | 
🤝 Contributing 

You belong here. Whether you're a student, a self-taught dev or a seasoned engineer, contributions are welcome. 
Pick a good first issue , or open an issue to talk about an idea or a bug first. 
Fork the repo, branch from main , then npm ci and cp .env.example .env . 
Keep the pull request focused: a test for new logic, a screenshot for UI changes. 
Before you open it, run npm test , npx tsc --noEmit and npm run lint . 
Every merged pull request, and every issue that leads to a fix, is credited on the changelog and below. Be kind, guide beginners, no gatekeeping: that's the Open Dev Society way. Participation is covered by the Code of Conduct . 
🏆 Contributors 

OpenStock is built by everyone below: the people who wrote the code and the people whose issues led to a fix. Every release, and who made it happen, is on the changelog . 
@ravixalgorithm founded and maintains OpenStock, and built it from the ground up: authentication, UI design, API and AI integration, and deployment. 

| ravixalgorithm Maintainer · 54 PRs | keshav-005 7 PRs | ahmaddirar-ios 3 PRs | gugamorato-svg 3 PRs | octo-patch 3 PRs | pawisoon 3 PRs |
|---|---|---|---|---|---|
| akoweicollinxx 2 PRs | alexander-schneider 1 PR | BambaSatoru 1 PR | Bortlesboat 1 PR | chinnsenn 1 PR | Chukwuebuka-2003 1 PR |
| cosark 1 PR | cosmind-rusu 1 PR | CrixusWen 1 PR | dajiaohuang 1 PR | ettoreciolli 1 PR | fuxicodex 1 PR |
| inshu5757 1 PR | kuishou68 1 PR | makeev 1 PR | mhatipog 1 PR | mjmcg 1 PR | Mubashirrrr 1 PR |
| muskanbandta23 1 PR | nb-src 1 PR | NicolasBohn 1 PR | parmeetkxur 1 PR | samki6576 1 PR | TPTBusiness 1 PR |
| Yi-111-a 1 PR | nexitpl 6 issues | soarkit 6 issues | a-lacruz 1 issue | aaronwork1205 1 issue | brainistry10 1 issue |
| cn-zeus-jp 1 issue | danieldanielecki 1 issue | Greatz08 1 issue | juipeter-pixel 1 issue | k2alzhang 1 issue | khajaG321 1 issue |
| kumetin 1 issue | maplelaef0320 1 issue | maxsyst 1 issue | raclure 1 issue | saschabrockel 1 issue | soonfatt 1 issue |
| Terry0930 1 issue | | | | | | 
Also thanks to Priyanshuu00007 , who designed the OpenStock logo and visual identity, and koevoet1221 , who fixed the MongoDB Docker build. Their GitHub accounts are no longer available, so they aren't linked above. 
Want to be here? Pick a good first issue or report a bug you hit. 
🛡️ Security 

Found a vulnerability? Please don't open a public issue. Report it privately on GitHub ; we'll work on a fix with you and credit you. 
📜 License 

OpenStock is and will remain free and open for everyone. It's licensed under AGPL-3.0 : if you modify, redistribute or deploy it (including as a web service), you must release your source code under the same license and credit the original authors. 
🌱 Open Dev Society manifesto 

We live in a world where knowledge is hidden behind paywalls. Where tools are locked in subscriptions. Where information is twisted by bias. Where newcomers are told they’re not “good enough” to build. 
We believe there’s a better way. 
Our belief: technology should belong to everyone. Knowledge should be open, free and accessible. Communities should welcome newcomers with trust, not gatekeeping. 
Our mission: build free, open-source projects that make a real difference: tools professionals and students can use without barriers, knowledge platforms where learning is free forever, communities where every beginner is guided, not judged, and resources that run on trust, not profit. 
Our promise: we will never lock knowledge. We will never charge for access. We will never trade trust for money. We run on transparency, donations and the strength of our community. 
Our call: if you’ve ever felt you didn’t belong, struggled to find free resources, or wanted to build something meaningful, you belong here. 
Because the future belongs to those who build it openly. 
🙏 Acknowledgements 

Finnhub for accessible market data, and TradingView for embeddable charts and widgets 
Adanos for sentiment data 
AlphAI for scored financial news 
shadcn/ui, Radix UI, Tailwind CSS and the Next.js community 
Inngest for dependable background jobs, and Better Auth for simple, secure authentication 
Adrian Hajdin (JavaScript Mastery) , whose Stock Market App tutorial was where OpenStock started 
Built openly, for everyone, forever free. © Open Dev Society. 
❤️ Sponsor OpenStock 

OpenStock is free, open source and used by 13,000+ registered people . Keeping it that way costs money every month: hosting, the database, market data keys, AI and email, and the hours that go into reviewing pull requests and shipping fixes. 
How OpenStock is funded 
OpenStock Cloud will pay for hosting. Cloud ($5 a month, coming soon) adds live quotes and email price alerts. Its subscribers will cover the servers, database and market data the hosted app needs, so the free site stays online without depending on donations. 
Sponsors keep the community moving. Sponsorships pay for the time behind OpenStock: reviewing community pull requests, fixing bugs and shipping features at the pace 13,000+ people expect, with the core free for everyone. Self-hosting stays free, with every feature. 
Pick a tier. Each link opens GitHub Sponsors with the amount already selected. Cancel any time. 

| Tier | Monthly | What you get |
|---|---|---|
| Backer | $5 | Your name in this README |
| Supporter | $25 | Name and avatar on the sponsor wall and the sponsor page |
| Company | $100 | Your logo in the footer of every public page, in this README and on the sponsor page |
| Partner | $500 | One of three sponsor slots in the app sidebar, seen by 13,000+ registered users, plus your logo on the landing page | 
Rather give once? Make a one-time gift . Want an invoice or a custom partnership? Talk with us . Everything, including where the money goes, is on the sponsor page . 
Sponsorships are paid through GitHub Sponsors to @ravixalgorithm (Ravi Pratap Singh, founder of Open Dev Society). 
Can't sponsor right now? Pick a good first issue , star the repo, or share OpenStock with someone who pays too much for a terminal. 
Current sponsors are shown at the top of this README : Proxy-Seller · Swiftproxy · IPStar · Orbit Previously backed by: Atlas Cloud · Siray.ai (2026) · RapidProxy (2026) 

About 
OpenStock is an open-source alternative to expensive market platforms. Track real-time prices, set personalized alerts, and explore detailed company insights — built openly, for everyone, forever free. 
openstock-ods.vercel.app 
Topics 
coderabbit inngest nextjs shadcn-ui stock-market tailwindcss 
Resources 
Readme 
AGPL-3.0 license 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Activity 
Custom properties 

Stars 
22.4k stars 
Watchers 
104 watching 
Forks 
2.8k forks 

Report repository 

Releases 

Sponsor this project 

Contributors 

Languages