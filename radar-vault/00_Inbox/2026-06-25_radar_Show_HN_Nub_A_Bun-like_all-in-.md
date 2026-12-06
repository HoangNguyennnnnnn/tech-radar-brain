---
confidence: low
created: 2026-06-25
published: Wed, 24 Jun 2026 14:14:18 +0000
source: https://github.com/nubjs/nub
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: Nub – A Bun-like all-in-one toolkit for Node.js

> Nguồn: https://github.com/nubjs/nub · 📅 Wed, 24 Jun 2026 14:14:18 +0000

Branches Tags 

Open more actions menu 

Latest commit 

History 
2,238 Commits 
2,238 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .claude | .claude | .claude | | |
| .codex | .codex | .codex | | |
| .githooks | .githooks | .githooks | | |
| .github | .github | .github | | |
| benchmarks | benchmarks | benchmarks | | |
| crates | crates | crates | | |
| docker | docker | docker | | |
| docs | docs | docs | | |
| install | install | install | | |
| npm-ci | npm-ci | npm-ci | | |
| npm | npm | npm | | |
| runtime | runtime | runtime | | |
| scripts | scripts | scripts | | |
| setup-node | setup-node | setup-node | | |
| site | site | site | | |
| skills/ nub | skills/ nub | skills/ nub | | |
| stats/ download-counts | stats/ download-counts | stats/ download-counts | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| vendor | vendor | vendor | | |
| wiki | wiki | wiki | | |
| winget | winget | winget | | |
| .dockerignore | .dockerignore | .dockerignore | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| .gitmodules | .gitmodules | .gitmodules | | |
| .mcp.json | .mcp.json | .mcp.json | | |
| .npmrc | .npmrc | .npmrc | | |
| .vercelignore | .vercelignore | .vercelignore | | |
| .worktreeinclude | .worktreeinclude | .worktreeinclude | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CODEX.md | CODEX.md | CODEX.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| Cross.toml | Cross.toml | Cross.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| Makefile | Makefile | Makefile | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| external-tools.json | external-tools.json | external-tools.json | | |
| flake.lock | flake.lock | flake.lock | | |
| flake.nix | flake.nix | flake.nix | | |
| hawk.toml | hawk.toml | hawk.toml | | |
| install.ps1 | install.ps1 | install.ps1 | | |
| install.sh | install.sh | install.sh | | |
| lat.md | lat.md | lat.md | | |
| nub.lock | nub.lock | nub.lock | | |
| package.json | package.json | package.json | | |
| skills-lock.json | skills-lock.json | skills-lock.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Nub 

The all-in-one Node.js toolkit 

Docs • GitHub • 𝕏 

A Bun-like DX on top of stock node , written in Rust. 
nub index.ts # TypeScript-first Node.js runtime nub run dev # 24× faster pnpm run nubx prisma generate # 19× faster npx nub install # 18× faster pnpm install nub watch src/server.ts # native watch mode nub pm shim # built-in Corepack-style shims nub node install 26 # Node version manager nub upgrade # self update 
One tool to run your files and scripts, install dependencies, and manage Node itself. No new runtime, no vendor-specific API surface, no lock-in. 

| Nub | Instead of |
|---|---|
| nub | node , tsx , ts-node , dotenv-cli |
| nub run