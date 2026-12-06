---
confidence: low
created: 2026-08-29
source: https://github.com/cursor/plugins
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# cursor/plugins

> Nguồn: https://github.com/cursor/plugins

Branches Tags 

Open more actions menu 

Latest commit 

History 
916 Commits 
916 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| .cursor-plugin | .cursor-plugin | .cursor-plugin | | |
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| advisor | advisor | advisor | | |
| agent-compatibility | agent-compatibility | agent-compatibility | | |
| cli-for-agent | cli-for-agent | cli-for-agent | | |
| continual-learning | continual-learning | continual-learning | | |
| create-plugin | create-plugin | create-plugin | | |
| cursor-sdk | cursor-sdk | cursor-sdk | | |
| cursor-team-kit | cursor-team-kit | cursor-team-kit | | |
| docs-canvas | docs-canvas | docs-canvas | | |
| dyl-stack | dyl-stack | dyl-stack | | |
| grok-voice | grok-voice | grok-voice | | |
| harness/ pstack | harness/ pstack | harness/ pstack | | |
| orchestrate | orchestrate | orchestrate | | |
| origin-apps | origin-apps | origin-apps | | |
| pr-review-canvas | pr-review-canvas | pr-review-canvas | | |
| pstack | pstack | pstack | | |
| ralph-loop | ralph-loop | ralph-loop | | |
| schemas | schemas | schemas | | |
| scripts | scripts | scripts | | |
| teaching | teaching | teaching | | |
| thermos | thermos | thermos | | |
| third_party | third_party | third_party | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Cursor plugins 

Official Cursor plugins for popular developer tools, frameworks, and SaaS products. Each plugin is a standalone directory at the repository root with its own .cursor-plugin/plugin.json manifest. 
Plugins 

| name | Plugin | Author | Category | description (from marketplace) |
|---|---|---|---|---|
| teaching | Teaching | Cursor | Utilities | Skill mapping, practice plans, and learning retrospectives. |
| continual-learning | Continual Learning | Eric Zakariasson | Developer Tools | Incremental transcript-driven memory updates for AGENTS.md using high-signal bullet points only. |
| cursor-team-kit | Cursor Team Kit | Eric Zakariasson | Developer Tools | Internal team workflows for CI, code review, shipping, local automation, and verification. |
| thermos | Thermos | Cursor | Developer Tools | Thermo-nuclear branch review: deep security/correctness audits, harsh code-quality rubrics, parallel subagents, thermos orchestration, and optional merge-ready PR flows. |
| create-plugin | Create Plugin | Cursor | Developer Tools | Scaffold and validate new agent plugins. |
| ralph-loop | Ralph Loop | Cursor | Developer Tools | Iterative self-referential AI loops using the Ralph Wiggum technique. |
| agent-compatibility | Agent Compatibility | Cursor | Developer Tools | CLI-backed repo compatibility scans plus agents that audit startup, validation, and docs against reality. |
| cli-for-agent | CLI for Agents | Eric Zakariasson | Developer Tools | Patterns for designing CLIs that coding agents can run reliably: flags, help with examples, pipelines, errors, idempotency, dry-run. |
| pr-review-canvas | PR Review Canvas | Cursor | Developer Tools | Render PR diffs as review canvases grouped by importance. |
| docs-canvas | Docs Canvas | Cursor | Developer Tools | Render documentation as a navigable canvas. |
| cursor-sdk | Cursor SDK | Cursor | Developer Tools | Build apps, scripts, and automations with the TypeScript SDK. |
| origin-apps | Origin Apps | Cursor | Developer Tools | Skills for building on the Cursor Origin API. Fetch the live spec first, then follow the Origin rules for credentials, scopes, webhooks, paging, and errors. Includes a skill that plans the port of an existing GitHub App. |
| orchestrate | Orchestrate | Cursor | Developer Tools | Fan large tasks out across parallel cloud agents with planners, workers, verifiers, and structured handoffs. |
| pstack | pstack | Lauren Tan | Developer Tools | if you want to go fast, go deep first. pstack helps you write less, but higher quality code. rigorous agent workflows you can parallelize with confidence. |
| dyl-stack | dyl-stack | Dylan Gattey | Developer Tools | Dylan's agent style on top of pstack: root causes over symptom patches, The Algorithm before design, terse verified delivery, a PR review that fits in a paste, and Figma-to-UI with a visual judge. |
| advisor | Advisor | Cursor | Developer Tools | Consult a stronger model before major decisions, when stuck, and before declaring done. |
| grok-voice | Grok Voice | Eric Zakariasson | Developer Tools | Add Grok voice to an app: realtime speech-to-speech, speech-to-text dictation, text-to-speech read-aloud, and a log-driven fix loop for voice sessions. |
| gmail | Gmail | Cursor | Productivity | Search, read, draft, and manage email. |
| google-drive | Google Drive | Cursor | Productivity | Search, read, create, and share files. |
| google-calendar | Google Calendar | Cursor | Productivity | Search events and schedule meetings. |
| google-docs | Google Docs | Cursor | Productivity | Read, create, and edit documents. |
| google-sheets | Google Sheets | Cursor | Productivity | Read, write, and append spreadsheet data. |
| google-slides | Google Slides | Cursor | Productivity | Create, edit, and render presentations. |
| google-ads | Google Ads | Cursor | Integrations | Report on campaigns, research keywords, and make previewed changes. |
| google-analytics | Google Analytics | Cursor | Integrations | Run GA4 reports and manage property configuration. |
| google-search-console | Google Search Console | Cursor | Integrations | Query search performance, inspect URLs, and manage sitemaps. |
| gong | Gong | Cursor | Integrations | Pull account summaries, deal insights, and call briefs. |
| salesforce | Salesforce (Custom) | Cursor | Integrations | Query, create, and update records in your org. |
| playwright | Playwright | Cursor | Integrations | Navigate, click, screenshot, and test in a real browser. |
| github | GitHub | Cursor | Integrations | Manage repos, issues, pull requests, and Actions. |
| ashby | Ashby | Cursor | Integrations | Search candidates, prep interviews, and manage pipeline tasks. |
| hubspot | HubSpot | Cursor | Integrations | Search and update contacts, companies, deals, and tickets. |
| intercom | Intercom | Cursor | Integrations | Search conversations, contacts, and Help Center articles. |
| zoom | Zoom | Cursor | Integrations | Search meetings, pull transcripts, and work with Zoom Docs. |
| x | X | Cursor | Integrations | Search posts, read timelines, pull trends, explore Spaces and communities, manage lists and bookmarks, access X Chat, schedule X calls, and manage livestreams. |
| clay | Clay | Cursor | Integrations | Enrich people and companies, run AI research agents. |
| circleback | Circleback | Cursor | Integrations | Search meetings, transcripts, action items, and emails. |
| docusign | Docusign | Cursor | Integrations | Manage envelopes, templates, workflows, and agreements. |
| navan | Navan | Cursor | Integrations | Query expenses, travel bookings, policies, and cards. |
| profound | Profound | Cursor | Integrations | Track AI visibility, sentiment, and citations. |
| juicebox | Juicebox | Cursor | Integrations | Query recruiting analytics, shortlists, and sourcing agents. |
| outreach | Outreach | Cursor | Integrations | Search sequences, prospects, and Kaia meetings. |
| amplemarket | Amplemarket | Cursor | Integrations | Search people and companies, enrich leads, run sequences. |
| klaviyo | Klaviyo | Cursor | Integrations | Manage profiles, segments, campaigns, and flows. |
| customer-io | Customer.io | Cursor | Integrations | Build campaigns, manage segments, and query people. |
| mailerlite | MailerLite | Cursor | Integrations | Manage subscribers, groups, campaigns, and automations. |
| brevo | Brevo | Cursor | Integrations | Manage contacts, email and SMS campaigns, and CRM deals. |
| typeform | Typeform | Cursor | Integrations | Build forms, analyze responses, and manage contacts. |
| jotform | Jotform | Cursor | Integrations | Create and edit forms, then read submissions. |
| semrush | Semrush | Cursor | Integrations | Research keywords, backlinks, traffic, and competitors. |
| ahrefs | Ahrefs | Cursor | Integrations | Research keywords, backlinks, rankings, and site health. |
| godaddy | GoDaddy | Cursor | Integrations | Brainstorm domain names and check availability. |
| upwork | Upwork | Cursor | Integrations | Search talent, post jobs, and manage contracts. |
| workable | Workable | Cursor | Integrations | Search candidates, move pipelines, and manage HR records. |
| brex | Brex | Cursor | Integrations | Query expenses, receipts, bills, cards, and travel. |
| todoist | Todoist | Cursor | Integrations | Create, find, and complete tasks and projects. |
| calendly | Calendly | Cursor | Integrations | Check availability and book, cancel, or reschedule. |
| smartsheet | Smartsheet | Cursor | Integrations | Query and update sheets, rows, and workspaces. |
| wrike | Wrike | Cursor | Integrations | Search projects, create tasks, and post comments. |
| coda | Coda | Cursor | Integrations | Search docs, read pages, and update tables. |
| guru | Guru | Cursor | Integrations | Search company knowledge and draft verified answers. |
| fireflies | Fireflies | Cursor | Integrations | Search meeting transcripts, summaries, and action items. |
| otter | Otter.ai | Cursor | Integrations | Search meeting history and pull full transcripts. |
| fathom | Fathom | Cursor | Integrations | Search meetings and pull transcripts and summaries. |
| craft | Craft | Cursor | Integrations | Search, create, and update documents and daily notes. |
| mem | Mem | Cursor | Integrations | Capture, search, and organize notes and collections. |
| readwise | Readwise | Cursor | Integrations | Search highlights and Reader documents, save articles. |
| similarweb | Similarweb | Cursor | Integrations | Analyze website traffic, audiences, and competitors. |
| xero | Xero | Cursor | Integrations | Read invoices, contacts, payments, bank transactions, and financial reports. |
| x-ads | X Ads | Cursor | Integrations | Manage ad campaigns, create ads, track conversions, and pull performance stats. |
| meta-ads | Meta Ads | Cursor | Integrations | Manage campaigns, ads, audiences, and catalogs, and pull performance insights. |
| attio | Attio | Cursor | Integrations | Search and update CRM records, lists, notes, and tasks. |
| hunter | Hunter | Cursor | Integrations | Find and verify emails, discover companies, and save leads. |
| stable | Stable | Cursor | Integrations | Find mail, read scanned documents, and call Stable API endpoints. |
| gamma | Gamma | Cursor | Integrations | Generate presentations, documents, and webpages. |
| teams | Teams | Cursor | Productivity | Search, read, and send Microsoft Teams chats and channel messages. |
| sharepoint | SharePoint | Cursor | Productivity | Search and read Microsoft SharePoint sites, document libraries, files, and lists. |
| power-bi | Power BI | Cursor | Integrations | Browse Microsoft Power BI workspaces and render report pages. |
| finance | Finance | Cursor | Integrations | Securely connect your accounts so Grok can help with questions about your spending, subscriptions, balances, and investments. |
| webull | Webull | Cursor | Integrations | View accounts, positions, orders, watchlists, and market data. |
| sp-global | S&P Global | Cursor | Integrations | Query S&P Capital IQ financials, prices, and transcripts. |
| interactive-brokers | Interactive Brokers | Cursor | Integrations | Review positions, balances, P&L, and draft trade instructions. |
| meltwater | Meltwater | Cursor | Integrations | Search media and social mentions and pull analytics. |
| daloopa | Daloopa | Cursor | Integrations | Pull source-linked fundamentals, KPIs, filings, and prices. |
| pitchbook | PitchBook | Cursor | Integrations | Research private companies, deals, investors, and funds. |
| excalidraw | Excalidraw | Cursor | Integrations | Draw and export hand-drawn diagrams from chat. |
| google-cloud-bigquery | Google Cloud BigQuery | Cursor | Integrations | Explore datasets and tables and run SQL queries. |
| statsig | Statsig | Cursor | Integrations | Inspect and manage feature gates, experiments, dynamic configs, and metrics. |
| robinhood | Robinhood | Cursor | Integrations | View portfolios, positions, orders, watchlists, and market data, and trade in a Robinhood Agentic account. |
| coinbase | Coinbase | Cursor | Integrations | Check balances, get quotes, and preview or place trades. |
| etoro-trading | eToro Trading | Cursor | Integrations | View your eToro portfolio, balances, positions, and watchlists, research instruments and traders, and prepare and place trades. |
| x-money | X Money | Cursor | Integrations | Use your X Money Card, send money to users on X, manage your finances, view your balance and browse through your transaction history. |
| shopify-store | Shopify | Cursor | Integrations | Connect your Shopify store so Grok can answer questions about products, orders, customers, inventory, and sales. |
| quickbooks-online | Intuit QuickBooks | Cursor | Finance and Legal | QuickBooks works with Grok Bot to help you manage your business finances, get paid faster and keep key business tasks moving with bots that run on your schedule. See how your business is doing with profit and loss, cash flow, balance sheet, and accounts receivable and payable aging reports, plus sales by customer and product. Compare your profit, revenue, and expenses against similar businesses in your region. Create, send, and follow up on invoices and estimates, set up recurring invoices, and send payment links (US and Canada). Manage customers, products, and employees, review payslips, and preview your next payroll run. Import transactions from a CSV straight into QuickBooks, and get answers about QuickBooks Capital financing. |
| workday | Workday | Cursor | Integrations | Look up workers, organizations, time off, payroll, and recruiting data in Workday. |
| whatsapp-business | WhatsApp Business | Cursor | Integrations | Send messages and manage templates, contacts, and phone numbers in WhatsApp Business. |
| zoho-crm | Zoho CRM | Cursor | Integrations | Work with leads, contacts, accounts, deals, and other Zoho CRM records. |
| zoho-desk | Zoho Desk | Cursor | Integrations | Work with tickets, contacts, tasks, and knowledge base articles in Zoho Desk. |
| zoho-books | Zoho Books | Cursor | Integrations | Work with contacts, invoices, estimates, and items in Zoho Books. |
| business-central | Microsoft Dynamics 365 Business Central | Cursor | Integrations | Work with customers, vendors, items, sales and purchase documents, and the general ledger in Business Central. |
| sap-s4hana-cloud | SAP S/4HANA Cloud | Cursor | Integrations | Work with business partners, products, sales and purchase orders, supplier invoices, and journal entry items in SAP S/4HANA Cloud. |
| square | Square | Cursor | Integrations | Work with payments, orders, catalog, customers, and invoices. |
| tailscale | Tailscale | Cursor | Integrations | Let Grok Bot reach MCP servers on your private Tailscale network: connect your own tailnet, or your team's company tailnets turned on by a team admin, with each member using their own device. |
| highlevel | HighLevel | Cursor | Integrations | Work with contacts, conversations, opportunities, calendars, and payments. |
| finary | Finary | Cursor | Integrations | Read your net worth, accounts, holdings, spending, and budgets. |
| tiktok-for-business | TikTok for Business | Cursor | Integrations | Manage TikTok ad campaigns, ad groups, ads, audiences, creatives, and reports. |
| gusto | Gusto | Cursor | Integrations | Work with payroll, employees, contractors, time off, and reports. |
| gopuff | Gopuff | Cursor | Integrations | Shop Gopuff from Grok Bot through Gopuff's official MCP server. Sign in with your Gopuff account; Gopuff handles the sign-in, and your searches, carts, and orders go to Gopuff under that account, so any order you place is charged and delivered like a normal Gopuff order. |
| databricks-genie | Databricks Genie | Cursor | Integrations | Ask Databricks Genie questions about your workspace's data in plain language. |
| lark | Lark | Cursor | Integrations | Search, create, and update Lark Suite docs, and read Lark messages and groups. |
| lark-base | Lark Base | Cursor | Integrations | Read and update tables, fields, views, and records in Lark Base. |
| feishu | Feishu | Cursor | Integrations | Search, create, and update Feishu docs, and read Feishu messages and groups. |
| vanta | Vanta | Cursor | Integrations | Query and remediate compliance tests, controls, frameworks, risks, and vulnerabilities in Vanta. |
| ringcentral-phone | RingCentral Phone | Cursor | Integrations | Read call activity, AI call notes, SMS, voicemail, and fax, and send SMS. |
| ringcentral-chat | RingCentral Chat | Cursor | Integrations | Read team chats and posts, send messages, and manage teams, tasks, and notes. |
| servicenow | ServiceNow | Cursor | Integrations | Call the tools your admin publishes on a ServiceNow instance. |
| rippling | Rippling | Cursor | Integrations | Look up people, time off, and company policy in Rippling, and file time-off requests and draft hires. |
| onepay | OnePay | Cursor | Integrations | Access your OnePay accounts: balances, transactions, credit, Pay Later, investments, crypto, and rewards. |
| questrade | Questrade | Cursor | Integrations | Read your Questrade portfolio, get live market data, and discuss potential trades. |
| tesla | Tesla | Cursor | Integrations | Read your Tesla cars and energy sites, and send commands you confirm. |
| uber-courier | Uber Courier | Cursor | Integrations | Get a price, book, track, and cancel a package delivery on your Uber account. |
| fitmetrics | FitMetrics | Cursor | Integrations | Review Trainerize clients and check-ins, and update macros, messages, and programs. |
| mixpanel | Mixpanel | Cursor | Integrations | Query events, funnels, flows, and retention in Mixpanel, and manage dashboards, cohorts, experiments, and feature flags. |
| metricool | Metricool | Cursor | Integrations | Plan and publish social posts, pull metrics and reports, and manage inbox, reviews, and ads across your Metricool brands. |
| eight-sleep | Eight Sleep | Cursor | Integrations | Connect your Eight Sleep account to see your sleep scores, stages and heart metrics, check your Pod's status and temperature settings, and manage your alarms and your side of the Pod, with your approval for each change. |
| netsuite | NetSuite | Cursor | Integrations | Work with records, reports, saved searches, and SuiteQL queries in NetSuite. |
| front | Front | Cursor | Integrations | Search conversations, draft and send replies, and manage tags, tasks, and inboxes. |
| paypal | PayPal | Cursor | Integrations | Work with invoices, orders, refunds, subscriptions, disputes, and transactions in PayPal. |
| engine | Engine | Cursor | Integrations | Search and book hotels, shorten or cancel stays, and check support cases in Engine. |
| squarespace | Squarespace | Cursor | Integrations | Brainstorm business names and check domain availability, pricing, and checkout links on Squarespace. |
| runta | Runta | Cursor | Integrations | Create and run persistent agent runtimes, publish ports, and manage egress, checkpoints, and images in Runta. |
| hospitable | Hospitable | Cursor | Integrations | Manage short-term rental properties, reservations, calendars, guest messages, tasks, payouts, and owner statements in Hospitable. |
| close | Close | Cursor | Integrations | Search and update leads, contacts, opportunities, tasks, and conversations in Close. |
| factset | FactSet | Cursor | Integrations | Query FactSet fundamentals, prices, estimates, ownership, and company data. |
| redo | Redo | Cursor | Integrations | Look up orders and customers, create and process returns, work support tickets, review marketing campaigns and automations, manage fulfillment and inventory, and build analytics reports in Redo. |
| strava | Strava | Cursor | Integrations | Connect your Strava account so Grok can read your activities, stats, and athlete profile to answer questions about your training. You'll share your profile and activity data, including private activities. Access is read-only, and you can disconnect anytime from Strava's My Apps settings. |
| expensify | Expensify | Cursor | Integrations | Connect your Expensify account so Grok can search your expenses, reports, receipts, and invoices to answer questions about your spending. You'll share the Expensify data your account can already see. Access is read-only, and you can revoke it anytime. |
| rillet | Rillet | Cursor | Integrations | Query financial reports and manage customers, invoices, bills, contracts, and vendors in Rillet. |
| item | Item | Cursor | Integrations | Search, create, and update CRM contacts, companies, and custom objects, run saved views, manage lists, notes, and tasks, and ask the Item assistant about your customer data. |
| hq | HQ | Cursor | Integrations | Read and capture company knowledge, projects, policies, files, and skills, message teammates and bots, and call governed integrations in HQ by Indigo. |
| createos | CreateOS | Cursor | Integrations | Deploy and manage projects, environments, deployments, domains, logs, cron jobs, security scans, templates, and sandboxes on NodeOps CreateOS. |
| fiscal-ai | Fiscal.ai | Cursor | Integrations | Pull source-linked financials, filings, ratios, prices, segments, KPIs, ownership, fund letters, and news from Fiscal.ai. |
| lmty | LMTY | Cursor | Integrations | Read tracked competitors, competitive intelligence reports, change logs, evidence, social mentions, and market feeds for your products, and browse LMTY's public Markets, event timelines, and company, product, and person profiles. |
| sabre-developer-hub | Sabre Developer Hub | Cursor | Integrations | Search and read Sabre Developer Hub documentation, OpenAPI specs, and Sabre-published agent skills for travel APIs, SDKs, and product collections. |
| freshbooks | FreshBooks | Cursor | Finance and Legal | Manage invoices, clients, expenses, bills, time tracking, and accounting reports. |
| campfire | Campfire | Cursor | Finance and Legal | Pull financial statements, ledgers, AR/AP, revenue recognition, and close status, and ask Ember about your books. |
| easyship | Easyship | Cursor | Integrations | Compare courier rates, create shipments, buy labels, book pickups, track parcels, and read shipping analytics across 550+ couriers. |
| folk | folk | Cursor | Integrations | Search and update people, companies, deals, notes, tasks, and interactions, enrich contacts, and run email campaigns in folk. |
| shopback | ShopBack | Cursor | Integrations | Search ShopBack merchants and in-store brands, read offers and cashback terms, find products by name or photo, search hotels and flights, and create tracked shopping trips. |
| ploid | Ploid | Cursor | Integrations | Search people, run source-reviewed research on one person, and build verified lists of people and decision-makers from Ploid's people index. |
| reddit | Reddit | Cursor | Integrations | Search and read Reddit posts, comments, communities, and profiles. |
| lemlist | lemlist | Cursor | Integrations | Create multichannel outreach campaigns, build and preview sequences, add and enrich leads, manage CRM contacts, work inbox replies, read campaign stats, and check deliverability and DNS health in lemlist. |
| apero | Apero | Cursor | Integrations | Connect agents to Apero, the restaurant reservation platform built for Québec, through Apero's official MCP server. |
| bill | BILL | Cursor | Finance and Legal | Work with bills, vendors, invoices, customers, and payments in BILL. |
| publer | Publer | Cursor | Integrations | Create, schedule, and publish social media posts, manage drafts, ideas, labels, and media, and review analytics and competitor performance in Publer. |
| artlist | Artlist | Artlist | Integrations | Generate images, videos, music, and voice-overs with AI, and find licensed music and sound effects in the Artlist catalog. |
| capital-one-shopping | Capital One Shopping | Cursor | Integrations | Check Capital One Shopping Rewards rates and coupon codes for online stores, compare rewards across retailers, browse featured deals, and view your rewards balance and shopping trip status (US only). |
| scalable-capital | Scalable Capital | Cursor | Integrations | View your Scalable Capital portfolios, holdings, cash, savings, and market data, manage watchlists, alerts, and groups, and preview or place trades and savings plans. |
| orion-sleep | Orion Sleep | Cursor | Integrations | Control your Orion Sleep System temperature, schedule, and settings. Set yourself away, add a guest, and even read your sleep insights. |
| webex | Webex | Cursor | Integrations | Search and manage Webex meetings, summaries, transcripts, messages, files, call insights, and Vidcast videos through Cisco's Webex Suite MCP server. |
| esky | eSky | Cursor | Integrations | Get travel information from eSky, the online travel agency, such as the destination countries eSky covers. |
| newegg | Newegg | Cursor | Integrations | Browse Newegg deals on computer hardware and electronics, with item names, images, and prices. |
| vonage | Vonage | Cursor | Integrations | Search the Vonage developer docs and get API references, SDK details, code samples, tutorials, and troubleshooting help for Vonage APIs. |
| wego | Wego | Cursor | Integrations | Search and compare live flights and hotels on Wego, find airports and cities, look up public holidays, and get checkout links to book. |
| binance | Binance | Cursor | Integrations | Read live Binance market data, such as futures price tickers. |
| glassnode | Glassnode | Cursor | Integrations | Look up the crypto assets Glassnode covers and its on-chain and market data for Bitcoin, Ethereum, and more. |
| seatgeek | SeatGeek | Cursor | Integrations | Search SeatGeek for concerts, sports, and other live events, with dates, venues, and starting ticket prices. |
| luxury-escapes | Luxury Escapes | Cursor | Integrations | Search Luxury Escapes hotel offers by name, with guest ratings and links to the offer on Luxury Escapes. |
| wolfram | Wolfram | Cursor | Integrations | Get computed answers from Wolfram\|Alpha, run Wolfram Language code, and search Wolfram documentation. |
| dewa | DEWA | Cursor | Integrations | Read the latest news from Dubai Electricity and Water Authority (DEWA). |
| morpho | Morpho | Cursor | Integrations | Read live Morpho vault, market, position, and docs data, and prepare unsigned transactions for your own wallet to sign. Never signs or sends. |
| redocly | Redocly | Cursor | Integrations | Write, lint, and document APIs with Redocly. Skills for Redocly CLI, lint rules, and Redocly docs projects, plus live search across the Redocly docs. |
| airtasker | Airtasker | Cursor | Integrations | Browse the Airtasker marketplace, post tasks, and accept offers. |
| tactiq | Tactiq | Cursor | Integrations | Search your Tactiq meetings and read their summaries, action items, and transcripts. |
| phrase | Phrase | Cursor | Integrations | Work with the Phrase language platform for translation, terminology, and quality checks. |
| stack-overflow | Stack Overflow | Cursor | Integrations | Search trusted answers and knowledge from your company's Stack Overflow Internal site. |
| alchemy | Alchemy | Cursor | Integrations | Read token prices, NFTs, transfers, and other blockchain data across 100+ chains, and manage your Alchemy apps. |
| expo | Expo | Cursor | Integrations | Develop, verify, deploy, and monitor mobile apps with Expo and React Native. |
| canny | Canny | Cursor | Integrations | See what customers ask for in Canny, what each request is worth, and what to build next. |
| assemblyai | AssemblyAI | Cursor | Integrations | Transcribe audio and video, identify speakers, and summarize, translate, or redact transcripts with AssemblyAI. |
| quantum-metric | Quantum Metric | Cursor | Integrations | Analyze funnels, errors, friction, and session replays in Quantum Metric to fix digital experience issues. |
| taskade | Taskade | Cursor | Integrations | Work with your Taskade projects, tasks, AI agents, automations, and Taskade Genesis apps. |
| axiom | Axiom | Cursor | Integrations | Search logs, query metrics, follow traces, and build dashboards and alerts in Axiom. |
| plivo | Plivo | Cursor | Integrations | Send SMS and WhatsApp messages, make calls, and manage phone numbers on your Plivo account. |
| pinata | Pinata | Cursor | Integrations | Upload, share, and manage files on Pinata. |
| artificial-analysis | Artificial Analysis | Cursor | Integrations | Compare AI models and API providers on intelligence, price, speed, and latency with Artificial Analysis benchmarks. |
| magic-hour | Magic Hour | Cursor | Integrations | Create and edit images and video with Magic Hour, such as text-to-image, image-to-video, face swap, and lip sync. |
| pixverse | PixVerse | Cursor | Integrations | Create and edit videos and images with PixVerse through conversation. |
| ipinfo | IPinfo | Cursor | Integrations | Look up IP address geolocation, network ownership, and VPN, proxy, and Tor detection with IPinfo. |
| deliverect | Deliverect | Cursor | Integrations | Ask about your restaurant's sales, orders, menus, and opening hours across locations and channels in Deliverect. |
| paperform | Paperform | Cursor | Integrations | Create Paperform forms that take payments, bookings, and signatures, and analyze the results. |
| raindrop | Raindrop.io | Cursor | Integrations | Search, save, and organize your bookmarks in Raindrop.io. |
| rocketreach | RocketReach | Cursor | Integrations | Find people and companies, get verified emails and phone numbers, and enrich accounts with RocketReach. |
| pollo | Pollo AI | Cursor | Integrations | Generate and edit images and video with leading models through one Pollo AI sign-in, with credit estimates. |
| tolstoy | Tolstoy | Cursor | Integrations | Create images and videos from your store's products, manage your media library, and read store analytics with Tolstoy. |
| fish-audio | Fish Audio | Cursor | Integrations | Generate lifelike speech, clone voices, and transcribe audio with Fish Audio. |
| gleap | Gleap | Cursor | Integrations | Triage Gleap support tickets, reply to customers, manage contacts and CRM pipelines, and write help center articles. |
| shipbook | Shipbook | Cursor | Integrations | Investigate app issues with Shipbook's classified errors and log search. |
| process-street | Process Street | Cursor | Integrations | Work with Process Street workflows, workflow runs, tasks, users, and data sets. |
| oobit | Oobit | Cursor | Integrations | Pay online with single-use Oobit virtual cards, confirming each purchase in chat. |
| tomba | Tomba | Cursor | Integrations | Find, verify, and enrich B2B email contacts with Tomba. |
| fair-value-calculator | Fair Value Calculator | Cursor | Integrations | Look up fair value, quality scores, and buy rules for 40,000+ stocks, screen them, and check your portfolio. |
| emailit | Emailit | Cursor | Integrations | Send email, verify domains, and manage campaigns and webhooks in Emailit. |
| formaloo | Formaloo | Cursor | Integrations | Build and manage Formaloo forms, submissions, apps, and integrations. |
| templated | Templated | Cursor | Integrations | Render images, PDFs, and MP4 videos from your Templated templates. |
| redirhub | RedirHub | Cursor | Integrations | Set up domain redirects, branded short links, and dynamic QR codes, and fix domain DNS with RedirHub. |
| convirza | Convirza | Cursor | Integrations | Work with Convirza call tracking, conversation analytics, phone numbers, SMS outreach, and AI voice agent reviews. |
| leadspicker | Leadspicker | Cursor | Integrations | Find B2B prospects in Leadspicker, build prospect lists, and draft outreach sequences without sending them. |
| jepto | Jepto | Cursor | Integrations | Ask about live Google Ads, GA4, Search Console, Meta Ads, and Google Business Profile data for your Jepto clients. |
| shortsintel | ShortsIntel | Cursor | Integrations | Research short-form video and ads on TikTok, Instagram Reels, YouTube Shorts, and Facebook with ShortsIntel. |
| italic | Italic | Cursor | Integrations | Search, recap, and save your Italic voice notes, and review what your workflows drafted. |
| evaboot | Evaboot | Cursor | Integrations | Build LinkedIn Sales Navigator searches, export leads, find and verify emails, and push results to your CRM with Evaboot. |
| windsor-ai | Windsor.ai | Cursor | Integrations | Report on and manage Google, Meta, TikTok, LinkedIn, and Microsoft ads and Instagram through Windsor.ai. |
| adplug | AdPlug | Cursor | Integrations | Check Google, LinkedIn, Microsoft, and Meta ad campaigns, flag what needs attention, and make changes you approve with AdPlug. |
| the-drive-ai | The Drive AI | Cursor | Integrations | Find, read, and reorganize files across Google Drive, OneDrive, SharePoint, and Dropbox, with changes previewed and undoable. |
| easypdf | easyPDF | Cursor | Integrations | Edit, compress, merge, split, translate, and convert PDF files with easyPDF. |
| keboola | Keboola | Cursor | Integrations | Explore and query your Keboola projects, build SQL transformations and flows, and debug failed jobs. |
| phare | Phare | Cursor | Integrations | Check and manage your Phare uptime monitors, incidents, maintenance windows, and status pages. |
| grain | Grain | Cursor | Integrations | Search your Grain meeting recordings and transcripts for cited answers, follow-ups, and meeting prep. |
| facturadirecta | FacturaDirecta | Cursor | Integrations | Manage invoicing and accounting for freelancers and small businesses in Spain in your FacturaDirecta account. |
| ambrook | Ambrook | Cursor | Integrations | Read your Ambrook transactions, invoices, bills, and financial reports. |
| insertchat | InsertChat | Cursor | Integrations | Review the calls and chats your InsertChat AI receptionist and chatbot handled, look up leads, and train your assistant. |
| zarla | Zarla | Cursor | Integrations | Build, edit, and publish websites hosted by Zarla. |
| dadan | Dadan | Cursor | Integrations | Record, edit, transcribe, translate, and share videos with Dadan. |
| contextqa | ContextQA | Cursor | Integrations | Author, run, and debug ContextQA test cases. |
| subbly | Subbly | Cursor | Integrations | Manage products, subscriptions, customers, orders, and coupons in your Subbly store. |
| mailslurp | MailSlurp | Cursor | Integrations | Send, receive, and test email and SMS with MailSlurp. |
| buzzfy | Buzzfy | Cursor | Integrations | Audit your Instagram account, find what goes viral in your niche, answer comments and DMs, and schedule posts with Buzzfy. |
| signal-house | Signal House | Cursor | Integrations | Send and track business SMS and MMS, manage phone numbers, and register 10DLC brands and campaigns in Signal House. |
| linqsender | LinqSender | Cursor | Integrations | Check your LinqSender LinkedIn campaigns, read results and replies, and prepare new campaigns. |
| submagic | Submagic | Cursor | Integrations | Edit videos with Submagic's AI editor, add captions, cut short clips, and publish to your socials. |
| creative-claw | Creative Claw | Cursor | Integrations | Generate and edit on-brand images, videos, speech, and branded graphics with Creative Claw. |
| paidsync | PaidSync.ai | Cursor | Integrations | Manage your Google, Meta, LinkedIn, and TikTok ads with the PaidSync.ai agent. |
| dealmachine | DealMachine | Cursor | Integrations | Search properties, research owners, and build real estate lead lists with DealMachine. |
| Author values match each plugin’s plugin.json author.name (Cursor lists plugins@cursor.com in the manifest). | | | | | 
Repository structure 

This is a multi-plugin marketplace repository. The root .cursor-plugin/marketplace.json lists all plugins, and each plugin has its own manifest: 
plugins/
├── .cursor-plugin/
│ └── marketplace.json # Marketplace manifest (lists all plugins)
├── plugin-name/
│ ├── .cursor-plugin/
│ │ └── plugin.json # Per-plugin manifest
│ ├── skills/ # Agent skills (SKILL.md with frontmatter)
│ ├── rules/ # Cursor rules (.mdc files)
│ ├── mcp.json # MCP server definitions
│ ├── README.md
│ ├── CHANGELOG.md
│ └── LICENSE
└── ... 
License 

MIT 

About 
Cursor plugin specification and official plugins 
Resources 
Readme 
Activity 
Custom properties 

Stars 
22.0k stars 
Watchers 
99 watching 
Forks 
2.8k forks 

Report repository 

Releases 

Packages 

Used by 

Contributors 

Languages