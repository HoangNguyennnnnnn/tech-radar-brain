---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/davynaut/mcp-compat
published: "2026-12-25T13:49:27Z"
signal: stars 185
---

# davynaut/mcp-compat

> Nguồn: https://github.com/davynaut/mcp-compat · 📅 2026-12-25T13:49:27Z

⭐ 185 (repo tạo 2026-12-25) · JavaScript — Test MCP bundles on Windows, macOS and Linux. A CLI and GitHub Action for packaging checks, stdio negotiation and tool discovery.

Use this GitHub action with your project 
Add this Action to an existing workflow or create a new one 
View on Marketplace 

Branches Tags 

Open more actions menu 

Latest commit 

History 
68 Commits 
68 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| dist | dist | dist | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| scripts | scripts | scripts | | |
| src | src | src | | |
| test | test | test | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| THIRD_PARTY.md | THIRD_PARTY.md | THIRD_PARTY.md | | |
| action.cjs | action.cjs | action.cjs | | |
| action.yml | action.yml | action.yml | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

MCP Compat 

Check MCP bundles before release. Catch startup failures, test tool responses and detect breaking changes. 
Watch the Azure MCP repair (24s, MP4) · Screenshots and results 
CLI 

Requires Node.js 22 or later. 
npm install -g mcp-bundle-checker
mcp-compat check server.mcpb 
Checks are static by default. For trusted bundles, use --run to start the server, --tool-tests tests.json to verify responses and --fix to restore missing Unix launcher permissions. 
GitHub Action 

- uses : davynaut/mcp-compat@v0.4.0 with : bundle : server.mcpb 
Guide · Test results · npm · MIT 

About 
Test MCP bundles on Windows, macOS and Linux. A CLI and GitHub Action for packaging checks, stdio negotiation and tool discovery. 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Activity 

Stars 
185 stars 
Watchers 
2 watching 
Forks 
18 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
