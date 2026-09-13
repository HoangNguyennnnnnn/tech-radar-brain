---
type: rss-capture
created: 2026-09-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/superradcompany/microsandbox
---

# superradcompany/microsandbox

> Nguồn: https://github.com/superradcompany/microsandbox

🧱 Easy fast local-first microVM runtime and library 
 https://docs.microsandbox.dev 
 
 
 
 ——   easy, fast, local microVMs for untrusted workloads   —— 
 
 
 
 
 Microsandbox runs untrusted workloads inside fast, local microVMs: AI agents, user code, plugins, CI jobs, dev environments, scrapers, and automation. 
 
 Hardware Isolation : Hardware-level isolation with microVM technology. 
 Cross Platform : Runs on Linux, macOS, and Windows. 
 OCI Compatible : Runs standard container images from Docker Hub, GHCR, or any OCI registry. 
 Docker-Like Workflows : Familiar image, command, shell, and volume workflows. 
 Instant Startup : Average boot times [1] under 100 milliseconds. 
 Embeddable : Spawn VMs right within your code. No setup server. No long-running daemon. 
 Secrets That Can't Leak : Unexploitable secret keys that never enter the VM. 
 Long-Running : Sandboxes can run in detached mode. Great for long-lived sessions. 
 Agent-Ready : Your agents can create their own sandboxes with our Agent Skills and MCP server . 
 
 Getting Started 
 Install the SDK 
 npm i microsandbox # 🟦 TypeScript cargo add microsandbox # 🦀 Rust uv add microsandbox # 🐍 Python go get github.com/superradcompany/microsandbox/sdk/go # 🐹 Go Install the CLI 
 Boot a microVM in a single command: 
 npx microsandbox run debian 
 Or install the msb command globally: 
 curl -fsSL https://install.microsandbox.dev | sh # 🍎 macOS / 🐧 Linux irm https://install.microsandbox.dev/windows | iex # 🪟 Windows We also support other package managers → 
 brew install superradcompany/tap/microsandbox npm i -g microsandbox uv tool install microsandbox cargo install microsandbox 
 Then you can run msb directly: 
 msb run debian 
 Requirements : 
 macOS : Apple Silicon. 
 Linux : KVM enabled. 
 Windows : WHP enabled. 
 Warning : Microsandbox is still beta software . Expect breaking changes, missing features, and rough edges. 
 
 SDK 
 The SDK lets you create and control sandboxes directly from your application. Sandbox.builder("...").create() boots a microVM as a child process. No infrastructure required. 
 Run Code in a Sandbox 
 import { Sandbox } from "microsandbox";

await using sandbox = await Sandbox.builder("my-sandbox")
 .image("python")
 .cpus(1)
 .memory(512)
 .create();

const output = await sandbox.exec("python", [
 "-c",
 "print('Hello from a microVM!')",
]);

console.log(output.stdout()); Rust Example → use microsandbox::Sandbox;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
 let sandbox = Sandbox::builder("my-sandbox")
 .image("python")
 .cpus(1)
 .memory(512)
 .create()
 .await?;

 let output = sandbox
 .exec("python", ["-c", "print('Hello from a microVM!')"])
 .await?;

 println!("{}", output.stdout()?);

 sandbox.stop().await?;

 Ok(())
} Python Example → import asyncio
from microsandbox import Sandbox

async def main():
 sandbox = await Sandbox.create(
 "my-sandbox",
 image="python",
 cpus=1,
 memory=512,
 )

 output = await sandbox.exec("python", ["-c", "print('Hello from a microVM!')"])

 print(output.stdout_text)

 await sandbox.stop()

asyncio.run(main()) Ruby Example → require "microsandbox"

sandbox = Microsandbox::Sandbox.create(
 "my-sandbox",
 image: "python",
 cpus: 1,
 memory: 512,
 network: {
 allowed_hosts: ["api.openai.com"],
 allowed_ports: [443]
 },
 secrets: [{
 env: "OPENAI_API_KEY",
 value: ENV.fetch("OPENAI_API_KEY"),
 allowed_host: "api.openai.com"
 }]
)

output = sandbox.exec("python", ["-c", "print('Hello from a microVM!')"])
puts output.stdout

sandbox.stop See the Ruby SDK guide for installation, lifecycle, networking, and backend details. 
 Go Example → package main

import (
 "context"
 "fmt"
 "log"

 microsandbox "github.com/superradcompany/microsandbox/sdk/go"
)

func main() {
 ctx := context.Background()

 // Downloads the microsandbox runtime to ~/.microsandbox/ on first run.
 if err := microsandbox.EnsureInstalled(ctx); err != nil {
 log.Fatal(err)
 }

 sandbox, err := microsandbox.CreateSandbox(ctx, "my-sandbox",
 microsandbox.WithImage("python"),
 microsandbox.WithCPUs(1),
 microsandbox.WithMemory(512),
 )
 if err != nil {
 log.Fatal(err)
 }
 defer sandbox.Stop(ctx)

 output, err := sandbox.Exec(ctx, "python", []string{"-c", "print('Hello from a microVM!')"})
 if err != nil {
 log.Fatal(err)
 }

 fmt.Println(output.Stdout())
} The first call to create() pulls the image if it isn't cached locally, so it may take longer depending on your connection. Subsequent runs reuse the cache. 
 
 
 
 CLI 
 The msb CLI provides a complete interface for managing sandboxes, images, and volumes. 
 Run a Command 
 msb run python -- python3 -c "print('Hello from a microVM!')" Named Sandboxes 
 # Create and start a named sandbox
msb create --name app python # Execute commands
msb exec app -- python -c "import this"
msb exec app -- curl https://example.com # Lifecycle
msb stop app
msb start app
msb rm app Image Management 
 msb pull python # Pull an image
msb image ls # List cached images
msb image rm python # Remove an image Configuration File 
 msb run --conf sandbox.yaml -- octocat # sandbox.yaml
image: python:3.12
network:
 allow:
 - api.github.com
scripts:
 octocat: |
 python - <<'PY'
 import urllib.request

 request = urllib.request.Request(
 "https://api.github.com/octocat",
 headers={"User-Agent": "microsandbox-example"},
 )
 with urllib.request.urlopen(request) as response:
 print(response.read().decode())
 PY Install & Uninstall Sandboxes 
 msb install ubuntu # Install ubuntu sandbox as 'ubuntu' command
ubuntu # Opens Ubuntu in a microVM
msb uninstall ubuntu # Uninstall the ubuntu sandbox Status & Inspection 
 msb ls # List all sandboxes
msb ps app # Show sandbox status
msb inspect app # Detailed sandbox info
msb metrics app # Live CPU/memory/network stats Tip 
 
 Run: 
 · msb --help for quick help menu. 
 · msb --tree for complete command hierarchy and descriptions. 
 · msb <command> --tree for a specific command tree. 
 
 
 
 
 Examples 
 Practical ways to put microsandbox to work: 
 • Docker in a Sandbox : Run Docker without touching the host daemon. 
 • OpenCode : Give a coding agent an isolated project workspace. 
 • Playwright : Run headless browser jobs inside a microVM. 
 • Warm Workers : Snapshot a toolchain and launch clean workers. 
 • Migration Rehearsal : Test a database migration, then restore the baseline. 
 • GitHub Actions Runner : Run each self-hosted job in a disposable microVM. 
 • Documents to PDF : Convert untrusted documents in a fresh offline worker. 
 
 
 
 Community Showcase 
 Agent frameworks & runtimes 
 • Eve by Vercel : Agent framework that ships microsandbox as a sandbox backend. 
 • Agentic Coding Quickstart by U.S. GSA : From zero to a running AI coding agent with USAi in minutes. 
 • Condukt and Once by Tuist : Elixir agentic engine, and cacheable actions that run in fresh sandboxes. 
 • langchain-microsandbox by kenwoodjw : Microsandbox integration for LangChain Deep Agents. 
 • Smithers by Smithers : Agent workflows with full observability, rewind, fork, and replay. 
 • wrap by Tobi Lütke : Run coding agents and project commands in isolated Arch Linux microVMs. 
 • Agent VM by Wiren Board : Run AI agents in safe VMs scoped to a local folder. 
 Tools & infrastructure 
 • h5i by h5i : Secure, auditable browser for AI agents, written in pure Rust. 
 • Devsy by Devsy : Deploy devcontainers onto any cloud, Kubernetes cluster, or Docker host. 
 • OpenWork by Different AI : Open-source Claude Cowork alternative with a microsandbox image. 
 Guides & showcases 
 • Awesome Microsandbox by ya-luotao : Curated list of SDKs, integrations, tools, and resources. 
 • msb-omarchy by ya-luotao : Omarchy desktop with graphics inside a microVM on Apple Silicon. 
 
 
 
 AI Agents 
 Agent Skills 
 Teach any AI coding agent how to use microsandbox by installing the Agent Skills . Works with Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, and more. 
 npx skills add superradcompany/skills MCP Server 
 Connect any MCP-compatible agent to microsandbox with the MCP server . Provides structured tool calls for sandbox lifecycle, command execution, filesystem access, volumes, and monitoring. 
 # Claude Code
claude mcp add --transport stdio microsandbox -- npx -y microsandbox-mcp 
 Documentation 
 For guides, API references, and examples, visit the microsandbox documentation . 
 
 Contributing 
 Interested in contributing to microsandbox ? Check out our CONTRIBUTING.md for guidelines and DEVELOPMENT.md for build, test, and release instructions. 
 
 License 
 This project is licensed under the Apache License 2.0 . 
 
 Acknowledgements 
 Special thanks to all our contributors, testers, and community members who help make microsandbox better every day! We'd like to thank the following projects and communities that made microsandbox possible: libkrun and smoltcp 
 
 
 
 
 Boot time refers to guest boot on an M1 machine. ↩︎
