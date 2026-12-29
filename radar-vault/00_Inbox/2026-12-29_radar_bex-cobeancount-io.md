---
type: rss-capture
created: 2026-12-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/bex-co/beancount-io
---

# bex-co/beancount-io

> Nguồn: https://github.com/bex-co/beancount-io

💰 Double-entry bookkeeping made easy — plain-text accounting for humans and AI agents. Polished iOS & Android app built with React Native + Expo. 
https://beancount.io 

Beancount.io 
Your money in plain text, forever. 
Beautiful reports, a phone app, a terminal CLI, and AI agents that can actually do your books. 
No lock-in. No database you can't read. Your ledger is a .bean file you own, diff, and back up with Git. 
Live demo · Quickstart · Agents · Self-host · Contribute 

Plain-text ledger in, reports you can explore out — open the live example , no sign-up. 
Pick your way in 

| 👀 Look first Click through reports on a real example ledger. No account, no install. Open the live demo → | ⌨️ Terminal One command installs bea ; it provisions its own engine. First transaction in 30s → | 🤖 Agent Skills for Claude Code and Codex, plus a remote MCP server. Hand your agent the books → |
|---|---|---| 
Try it in 30 seconds 
No install. No empty-ledger setup. Just record your first real transaction: 
Sign up at beancount.io/sign-up — already have an account? Log in . 
Open your ledger (create one if prompted — it takes seconds). 
Record a transaction — on the web open your ledger's Journal and add an entry; on mobile tap Add Transaction . Try a coffee run: Expenses:Dining 12.50 paid from Assets:Checking . 
See it land — check the journal, then watch the income statement and balance sheet update. 
That's the whole idea: double-entry books you can read as plain text, with reports, phone, terminal, and agents on top of the same ledger. 
Prefer the terminal? Same first transaction from the CLI You don't install Beancount yourself — one command installs bea , which provisions its engine for you. 
brew install bex-co/tap/bea # macOS / Linuxbrew
# or: uv tool install beancount-io # anywhere with uv + Python 3.12+ bea --no-input init books --currency USD --date 2026-08-01 \
--opening-balance "Assets:Checking 1000"
cd books
bea add transaction "Coffee" --date 2026-08-02 \
--posting "Expenses:Dining 12.50" --posting "Assets:Checking"
bea check && bea report balance-sheet Checking now holds 987.50 USD — validated, formatted, and readable as plain text. 
Then: record two or three real transactions · open the live demo and click through the balance sheet and account trees · automate with the CLI tutorial or point your coding agent at the skills . 
Already keep Beancount books? Bring them as they are: bea init --existing reads your ledger, writes an AGENTS.md that tells your coding agent its root, includes and plugins, and changes no ledger file. See bring an existing ledger . 
Who this is for 

| Plain-text purists Double-entry accounting in files that outlive any app, work with Git, and open in any editor. | Developers Script, query, and build on your finances from Python and the terminal instead of exporting CSVs from a SaaS. | Agent users Have Claude Code, Codex, or another coding agent import statements, reconcile accounts, and close the month — every write checked and confirm-gated. |
|---|---|---| 
Every surface, one ledger 

| You want to… | Use | Start |
|---|---|---|
| Work from the terminal or scripts | bea CLI and Python library | CLI tutorial · reference |
| See polished reports in a browser | Web dashboard | Live demo · dashboard/ |
| Track money on the go | iOS & Android apps | Mobile apps · mobile/ |
| Let an agent do your books | Agent skills and MCP | Agents and MCP |
| Self-host the whole stack | Backend cluster | Self-host | 
Your ledger stays the same plain-text file across all of them — hosted or local-first, with no hosted service required for CLI and skills workflows. 
Mobile apps 
Review your finances, add transactions, scan receipts, and edit ledger files from the native Beancount client. The same open ledger stays available from the web, terminal, Python, and agent workflows. 

Explore the mobile product tour or run the Expo app locally. 
Agents and MCP 
Beancount.io is built for the agent era: your ledger is text an agent can read, and every write is validated and reversible. 
Coding-agent skills (local ledger) — sixteen beancount-* workflows for Claude Code and Codex: scaffold a ledger, record everyday entries, receipts from a photo or PDF, payroll runs, investment trades and property events, import bank exports, PDF statements and payment-processor payouts without duplicates, reconcile against statements, migrate from Mint/Monarch/QuickBooks, query finances in plain language (including profit by client or project), explain balance-sheet movements, prepare supported accrual drafts, track invoices and bills with the payments against them, and run a confirm-gated month-end close (for business books, with the agings, taxes and payroll owed and owner draws an accountant asks for). Install the skills ( native Windows : Windows PowerShell 5.1) → ask your first question → first-month guide → migration guide ; already in Beancount? bring an existing ledger . Unified suite distribution and OpenClaw/Hermes installation record the current publication and host compatibility limits. 
MCP server — point any MCP client at a deployment to query and edit a ledger from an agent. Also listed on the official MCP Registry as io.beancount/beancount (OAuth sign-in). 
MCP connection details {
"mcpServers": {
"beancount": {
"type": "http",
"url": "https://your-deployment/api-gateway/mcp",
"headers": { "Authorization": "Bearer [REDACTED]" }
}
}
} Tools cover BQL queries, file reads and edits, entry and receipt insertion, account renames, moving entries between files, statement parsing, bank import, and more. URI-addressed resources and accounting prompts support spending reports, month-end close, reconciliation and import categorization — e.g. /mcp__beancount__close-month in Claude Code. Use tools/list , resources/templates/list , and prompts/list against your deployment for its current catalog. File edits, directive appends, and bank imports preview with dry_run , every call re-authorizes, and failures return a machine code plus the next call to make. Per-host notes for Claude, Claude Code, ChatGPT, Cursor, Copilot, OpenClaw, and Hermes Agent: MCP docs ; contract: ADR 0007 . 
OAuth needs only the URL in Claude, Claude Code, ChatGPT, Codex, VS Code, and the Grok Build terminal app ( grok ). Cursor, now the Grok Build desktop app, also needs a client id, "auth": { "CLIENT_ID": "cursor" } beside url , and Cline needs cline : setup for each client . 
How it compares 

| | Beancount.io | Plain Beancount + Fava | Spreadsheet / SaaS finance app |
|---|---|---|---|
| Your data | Plain-text .bean files you own | Plain-text .bean files you own | Locked in a database / their cloud |
| Reports | Web, mobile, CLI, and Python reports | Web reports (Fava) | Built-in, but not programmable |
| On your phone | Native iOS & Android apps | Browser only | Native app, tied to the service |
| AI agents | CLI, skills, and MCP built in | Do it yourself | No agent access |
| Self-host | Yes — hosted, local-only, or your server | Yes, manual | No |
| Cost / license | Free, MIT | Free, open source | Subscription | 
Beancount.io stands on Beancount and Fava rather than replacing them — existing ledgers keep working. Full credits: ACKNOWLEDGEMENTS.md . 
Self-host 
Hosted, local-only, or your own infrastructure — same ledger either way. 

| bex PaaS — one click Provisions Postgres, Gitea on a persistent disk, the API, and the dashboard from the root Blueprint. First build can take 20–40 minutes; see deploy/bex . | Your own server or laptop deploy/docker/ — persistent single-server install with automatic TLS. deploy/docker-mac/ — the full stack locally on macOS. |
|---|---| 
FAQ 
Is my financial data private? Yes. Your ledger is a plain-text file. Local CLI and skills workflows never require the hosted service; if you self-host, everything runs on your server. You choose where the file lives. 
How is this different from plain Beancount or Fava? Beancount.io builds on both (Fava ships inside the CLI). It adds native mobile apps, a one-install CLI, hosted or self-hosted collaboration, and first-class agent workflows — while your .bean files remain standard Beancount that Fava and other tools can still read. 
Can I migrate from Mint, Monarch, or QuickBooks? Yes — the migration guide converts an export and keeps importing without duplicating transfers. 
Do I have to self-host? No. Use the hosted service at beancount.io , run everything locally with the CLI, or self-host on one server with deploy/docker/ . Same ledger either way. 
Run from source 
There is no root package to install; each package owns its dependencies and checks. 
Web dashboard, mobile app, and CLI from this checkout Web dashboard (Node.js 22, Yarn 4 via Corepack, plus a Beancount.io API endpoint): 
cd dashboard && corepack enable && yarn install --immutable
cp .env.example .env && yarn dev # http://localhost:5173 See the dashboard setup guide . Containers instead? deploy/docker-mac/ runs the full stack locally on macOS; deploy/docker/ is the persistent single-server install. 
Mobile app (Node.js 20.19.4+, Yarn Classic): 
cd mobile && yarn install && yarn start See the mobile development guide . 
CLI from this checkout: 
cd cli && uv sync --all-groups && uv run bea --help bea upgrade updates through whichever package manager installed it. Full command tree, automation contract, and exit codes: CLI reference and generated command reference . 
Quality bar (run before opening a PR) 
| Package | Check |
|---|---|
| Dashboard | cd dashboard && yarn format:check && yarn lint && yarn test && yarn build |
| Mobile | cd mobile && yarn format:check && yarn lint && yarn typecheck && yarn test:unit |
| CLI | cd cli && make check-all |
| Skills | python3 scripts/skills/ci-check.py | 
Every active package has path-filtered CI, and a repository-wide secret scan gates every push and pull request. Run scripts/lint-deadcode.sh from the repository root to check for unused files and symbols ( scripts/fix-deadcode.sh applies removals; review the diff and rerun full checks). 
For contributors: what's in this monorepo 
| Package | What it is |
|---|---|
| dashboard/ | Active web client: ledgers, journal, reports, Monaco editor, imports, collaboration, AI assistant (React 19 + TanStack Start + Apollo) |
| mobile/ | Active iOS & Android client (Expo + React Native + Apollo) |
| cli/ | Active bea CLI and Python tooling ( releases ) |
| skills/ | One Beancount.io ledger suite with sixteen beancount-* workflows; install the versioned beancount-io plugin or the complete source collection. |
| backend-cluster/ | Active backend: GraphQL/REST gateway, ledger service, and IDL | 
The dashboard and mobile app are clients for the Beancount.io API served by backend-cluster/ — hosted, or self-run. Skills have two audiences: Beancount users get skills/ ; repository contributors get .agents/skills/ (see .agents/AGENTS.md ). The root .claude/skills links to .agents/skills so Claude Code and Codex share the internal workflows. 
Contributing 
Contributions are welcome across product UI, accounting workflows, accessibility, translations, tests, Python tooling, and agent skills. Start with the contributing guide , browse open issues and the public adoption roadmap , and keep changes focused on one package when possible. 
Read our code of conduct before participating. Report vulnerabilities privately through the security policy . 
If Beancount.io is the kind of open, programmable finance software you want to see more of, star the repository and help more developers find it. 
Community 
Website: beancount.io 
Chat: Telegram 
Mobile: App Store · Google Play 
Issues: github.com/bex-co/beancount-io/issues 
Acknowledgements 
Beancount.io stands on Beancount and Fava — the vendored fava package inside cli/src/fava ships as bundled subprocess resources in the single beancount-io distribution, and the rest of the plain-text accounting stack ( beanquery , beangulp , rustledger ) is used as unmodified upstream dependencies. Full credits and license compliance: ACKNOWLEDGEMENTS.md . 
License 
MIT © Beancount.io applies by default. The customer skill suite under skills/ uses MIT No Attribution (MIT-0) , including its instructions, references, and fixtures. Upstream projects remain under their own licenses.
