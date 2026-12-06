---
confidence: low
created: 2026-08-02
source: https://github.com/paritytech/polkadot-sdk
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# paritytech/polkadot-sdk

> Nguồn: https://github.com/paritytech/polkadot-sdk

Branches Tags 

Open more actions menu 

Latest commit 

History 
20,621 Commits 
20,621 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .config | .config | .config | | |
| .forklift | .forklift | .forklift | | |
| .github | .github | .github | | |
| .gitlab | .gitlab | .gitlab | | |
| bridges | bridges | bridges | | |
| cumulus | cumulus | cumulus | | |
| docker | docker | docker | | |
| docs | docs | docs | | |
| polkadot | polkadot | polkadot | | |
| prdoc | prdoc | prdoc | | |
| scripts | scripts | scripts | | |
| substrate | substrate | substrate | | |
| templates | templates | templates | | |
| umbrella | umbrella | umbrella | | |
| .gitignore | .gitignore | .gitignore | | |
| .markdownlintignore | .markdownlintignore | .markdownlintignore | | |
| .prdoc.toml | .prdoc.toml | .prdoc.toml | | |
| .rustfmt.toml | .rustfmt.toml | .rustfmt.toml | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Polkadot SDK 

The Polkadot SDK repository provides all the components needed to start building on the Polkadot network, a multi-chain blockchain platform that enables
different blockchains to interoperate and share information in a secure and scalable way. 

⚡ Quickstart 

If you want to get an example node running quickly you can execute the following getting started script: 
curl --proto '=https' --tlsv1.2 -sSf https://raw.githubusercontent.com/paritytech/polkadot-sdk/master/scripts/getting-started.sh | bash 
👩🏽‍💻 Building 

In order to build this project you need to install some dependencies, follow the instructions in this guide . 
🎯 Build targets 

When building full runtimes, the WASM builder takes care of all required configuration. For individual crates, however, there are a few caveats when targeting no_std . 
WASM 

Set RUSTFLAGS="--cfg substrate_runtime" when building for WASM. See the WASM build in the Polkadot SDK Documentation. 
PolkaVM 

PolkaVM builds require some riscv32 or riscv64 target architecture. See the CI example: RiscV-build . 
📚 Documentation 

Polkadot Documentation Portal 
🦀 rust-docs : Where we keep track of
the API docs of our Rust crates. Includes: Introduction to each component of the Polkadot SDK: Substrate, FRAME, Cumulus, and XCM 
Guides ,
namely how to build your first FRAME pallet 
Templates for starting a new project. 
External Resources 

Have a question? You can ask in the Polkadot SDK Developers Chat.
Messages from either of these channels are bridged to the other, so you can use whichever one you like. Telegram 
Matrix 
Discord 
Polkadot and Substrate StackExchange 

🚀 Releases 

The Polkadot SDK is released every three months as a Polkadot stableYYMM release. Each stable release is supported for
one year with patches. See the next upcoming versions in the Release
Registry and more docs in RELEASE.md . 
You can use psvm to update all dependencies to a specific
version without needing to manually select the correct version for each crate. 
🛠️ Tooling 

Polkadot SDK Version Manager :
A simple tool to manage and update the Polkadot SDK dependencies in any Cargo.toml file.
It will automatically update the Polkadot SDK dependencies to their correct crates.io version. 
🔐 Security 

The security policy and procedures can be found in docs/contributor/SECURITY.md . 
🤍 Contributing & Code of Conduct 

Ensure you follow our contribution guidelines . In every
interaction and contribution, this project adheres to the Contributor Covenant Code of
Conduct . 
👾 Ready to Contribute? 

Take a look at the issues labeled with mentor (or alternatively this page, created by one of the maintainers) label to get started!
We always recognize valuable contributions by proposing an on-chain tip to the Polkadot network as a token of our
appreciation. 
Polkadot Fellowship 

Development in this repo usually goes hand in hand with the fellowship organization. In short,
this repository provides all the SDK pieces needed to build both Polkadot and its parachains. But,
the actual Polkadot runtime lives in the fellowship/runtimes repository. Read more about the
fellowship, this separation, the RFC process here . 
History 

This repository is the amalgamation of 3 separate repositories that used to make up Polkadot SDK,
namely Substrate, Polkadot and Cumulus. Read more about the merge and its history here . 

About 
The Parity Polkadot Blockchain SDK 
polkadot.com/ 
Topics 
blockchain cumulus polkadot substrate 
Resources 
Readme 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 
Custom properties 

Stars 
2.8k stars 
Watchers 
81 watching 
Forks 
1.3k forks 

Report repository 

Releases 

Packages 

Used by 

Contributors 

Languages