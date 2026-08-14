---
type: rss-capture
created: 2026-08-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/StamManif/mcp-stama
published: "Thu, 13 Aug 2026 22:26:25 +0000"
---

# Show HN: MCP-stama – An ultra-fast Rust MCP server with no dependencies

> Nguồn: https://github.com/StamManif/mcp-stama · 📅 Thu, 13 Aug 2026 22:26:25 +0000

StamManif / mcp-stama Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 0 
 Star 1 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 Latest commit 
 
 
 History 
 20 Commits 
 20 Commits 
 
 
 
 
 .github/ workflows 
 
 
 
 .github/ workflows 
 
 
 
 
 
 
 
 src 
 
 
 
 src 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 Cargo.lock 
 
 
 
 Cargo.lock 
 
 
 
 
 
 
 
 Cargo.toml 
 
 
 
 Cargo.toml 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 install.ps1 
 
 
 
 install.ps1 
 
 
 
 
 
 
 
 install.sh 
 
 
 
 install.sh 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 ⚡ mcp-stama 
 
 The Ultra-Fast Swiss Army Knife MCP Server for AI Coding Agents Blazingly fast, zero-dependency, single static Rust binary built for Cursor, Claude Desktop, and Windsurf. 
 
 ⚡ Why switch to mcp-stama ? Standard Node.js or Python MCP tools consume 200MB+ RAM and take 1–3 seconds just to wake up. mcp-stama runs natively in under 10MB RAM with sub-millisecond tool response times , keeping your AI agent fast and your computer cool. 
 🚀 Performance Comparison 
 
 Metric Legacy MCP Servers (Node / Python) ⚡ mcp-stama (Rust) 
 Cold Startup Time 1,500ms – 3,000ms < 2ms (Instant) 
 p50 Execution Latency 150ms – 800ms 300µs – 5ms (Sub-ms) 
 Memory Footprint (RSS) 180 MB – 350 MB < 10 MB 
 Dependencies 100+ node_modules / pip packages Zero external runtimes 
 Installation Requires Node.js / Python setup Single static binary 
 🔥 Built-in High-Performance Tools 
 
 Each tool in mcp-stama is engineered to give your AI agent deep local context without wasting prompt tokens or spawning heavy child processes: 
 🔎 fast_grep : Sub-millisecond file search and regex scanning using ignore::WalkBuilder . Respects .gitignore and .ignore automatically while skipping binary/hidden files. 
 📦 git_snapshot : Pure-Rust Git inspector powered natively by gix ( gitoxide ). Fetches HEAD commits, branch information, line deltas, and file status without calling the external git executable. 
 🐳 docker_watcher : Instant host and container diagnostics powered by bollard and sysinfo . Gives your AI instant visibility into running Docker containers, system memory, CPU cores, and mapped ports. 
 ⚡ auto-configurator : Includes --install-cursor and --install-claude flags to automatically inject mcp-stama into your editor settings in under 2 seconds. 
 🛡️ Pure Stdio JSON-RPC 2.0 : All diagnostic and logging outputs are routed strictly to stderr , keeping stdout 100% compliant for JSON-RPC frame protocol traffic. 
 ⚡ Quick Start 
 
 1. One-Command Installation 
 
 macOS / Linux: 
 
 curl -fsSL [https://raw.githubusercontent.com/StamManif/mcp-stama/main/install.sh](https://raw.githubusercontent.com/StamManif/mcp-stama/main/install.sh) | sh 
 Windows (PowerShell): 
 
 iwr - useb [ https : // raw.githubusercontent.com / StamManif / mcp - stama / main / install.ps1 ](https: // raw.githubusercontent.com / StamManif / mcp - stama / main / install.ps1) | iex 
 Via Cargo (Rust developers): 
 
 cargo install mcp-stama 
 2. Auto-Connect to Your AI Editor 
 
 Skip manual JSON editing! Let mcp-stama configure your AI client automatically: 
 Auto-configure for Claude Desktop: 
 
 MacOS/Linux 
 { command -v mcp-stama > /dev/null 2>&1 && mcp-stama || ~ /.local/bin/mcp-stama ; } --install-claude 
 Windows 
 & " $HOME \.mcp-stama\bin\mcp-stama.exe " --install-claude 
 Auto-configure for Cursor: 
 
 MacOS/Linux 
 { command -v mcp-stama > /dev/null 2>&1 && mcp-stama || ~ /.local/bin/mcp-stama ; } --install-cursor 
 Windows 
 & " $HOME \.mcp-stama\bin\mcp-stama.exe " --install-cursor 
 3. Manual Configuration (Optional) 
 
 If you prefer adding it manually to your settings file: 
 Cursor ( ~/.cursor/mcp.json ): 
 
 { "mcpServers" : { "mcp-stama" : { "command" : " mcp-stama " , "args" : []
 }
 }
} 
 Claude Desktop ( claude_desktop_config.json ): 
 
 { "mcpServers" : { "mcp-stama" : { "command" : " mcp-stama " , "args" : []
 }
 }
} 
 📊 Benchmarks 
 
 Run the embedded benchmark suite on your own machine at any time with mcp-stama --benchmark : 
 Tool Name Invocations p50 Latency p99 Latency Memory Footprint (RSS) 
 docker_watcher 100 327 µs 1.66 ms < 10 MB 
 git_snapshot 100 462 µs 1.36 ms < 10 MB 
 fast_grep 100 5.05 ms 8.72 ms < 10 MB 
 🛠️ Architecture 
 
 +-------------------------------+
 | AI Client (Cursor / Claude) |
 +---------------+---------------+
 |
 stdio (JSON-RPC)
 |
 +---------------v---------------+
 | StdioTransport |
 +---------------+---------------+
 |
 JsonRpcRequest / Response
 |
 +---------------v---------------+
 | ToolRegistry |
 +---------------+---------------+
 |
 +-----------------------+-----------------------+
 | | |
+--------v--------+ +--------v--------+ +--------v--------+
| fast_grep | | git_snapshot | | docker_watcher |
| (ignore/regex) | | (gix/rust) | | (bollard/sys) |
+-----------------+ +-----------------+ +-----------------+ 
 🛠️ Building from Source 
 
 # Clone the repository git clone [https://github.com/StamManif/mcp-stama.git](https://github.com/StamManif/mcp-stama.git) cd mcp-stama # Run test suite cargo test # Build release binary cargo build --release # Run internal micro-benchmarks ./target/release/mcp-stama --benchmark 
 📄 License 
 
 Licensed under the Apache License, Version 2.0 ( LICENSE or http://www.apache.org/licenses/LICENSE-2.0 ). 
 
 
 
 
 
 
 
 
 About 
 No description, website, or topics provided. 
 Resources 
 Readme 
 Apache-2.0 license 
 Activity 
 Stars 
 1 star 
 Watchers 
 0 watching 
 Forks 
 0 forks 
 Report repository 
 
 Releases 
 
 
 
 Packages 
 
 
 Contributors 
 
 
 Languages
