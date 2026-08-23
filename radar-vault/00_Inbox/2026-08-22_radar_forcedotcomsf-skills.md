---
type: rss-capture
created: 2026-08-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/forcedotcom/sf-skills
---

# forcedotcom/sf-skills

> Nguồn: https://github.com/forcedotcom/sf-skills

Salesforce's curated collection of agent skills for building applications. Optimized for Agentforce Vibes, compatible with all AI tools. 
 Salesforce Skills Library 
 This repository provides a curated collection of Salesforce agent skills for building applications. It includes skills for Agentforce agents, Lightning apps, Flow, Apex, SOQL, Lightning Web Components (LWC), UI bundles, objects and fields, permission sets, and related areas. 
 The skills are contributed by Salesforce and the broader community. It’s optimized for Agentforce Vibes and can be used with any AI tool that supports skills. 
 ⚠️ Expect frequent changes. The Salesforce skills library is evolving rapidly as we refine patterns and incorporate feedback. Skills may be renamed, restructured, or removed between releases — they do not follow the same stability guarantees as GA platform APIs. If you’ve forked or synced the repository, be prepared for upstream changes that may conflict with local modifications. This repository is always the source of truth. 
 🗂️ Structure 
 sf-skills/
├── skills/ # Directory-based executable workflows
│ ├── platform-apex-generate/
│ ├── platform-custom-object-generate/
│ ├── automation-flow-generate/
│ └── ...
├── samples/ # Synced sample apps (e.g. from npm)
│ └── ui-bundle-template-app-react-sample-b2e/
│ └── ...
├── scripts/
│ └── ...
└── README.md 🚀 Usage 
 Tool Usage 
 Agentforce Vibes Skills are auto-installed and auto-updated 
 OpenCode, Claude Code, Codex, Cursor, more npx skills add forcedotcom/sf-skills 
 📦 Samples 
 The samples/ folder contains synced sample apps. For example, samples/ui-bundle-template-app-react-sample-b2e/ tracks the npm package @salesforce/ui-bundle-template-app-react-sample-b2e (nightly and on manual trigger via GitHub Actions). 
 To run the same sync locally from the repository root: 
 npm install
npm run sync-react-b2e-sample The GitHub Action runs the same commands and opens a pull request when the npm package version changes. For more information, see samples/README.md . 
 🛠️ Agent Skills 
 Agent Skills package executable workflows, scripts, and reference material into self-contained directories. This repository follows the open Agent Skills specification and can be used with OpenCode, Claude Code, Codex, Cursor, and other tools that support skills. 
 Directory Structure 
 Each skill is a folder that can include: 
 SKILL.md (required): Instructions and YAML front matter. 
 scripts/ (optional): Executable scripts (For example, Python, Bash, or JavaScript). 
 references/ (optional): Extra reference documentation. 
 assets/ (optional): Templates, schemas, and lookup data 
 🤝 Contributing 
 See Contributing . 
 💬 Feedback 
 Open an issue in this repository 
 Open a pull request with suggested changes 
 Use GitHub Discussions or the pull request thread for broader conversation 
 Project Governance & Support 
 License 
 Code of Conduct 
 Contributing 
 Security
