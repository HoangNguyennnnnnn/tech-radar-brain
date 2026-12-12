---
confidence: low
created: 2026-08-25
published: Mon, 24 Aug 2026 18:24:59 +0000
source: https://github.com/getkern/kern
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: Kern – container and resource runtime in a 1.5 MB binary, no daemon

> Nguồn: https://github.com/getkern/kern · 📅 Mon, 24 Aug 2026 18:24:59 +0000

Branches Tags 

Open more actions menu 

Latest commit 

History 
2,531 Commits 
2,531 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .github | .github | .github | | |
| assets | assets | assets | | |
| bindings | bindings | bindings | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| images | images | images | | |
| packaging | packaging | packaging | | |
| pentest | pentest | pentest | | |
| scripts | scripts | scripts | | |
| tests | tests | tests | | |
| .gitignore | .gitignore | .gitignore | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| clippy.toml | clippy.toml | clippy.toml | | |
| deny.toml | deny.toml | deny.toml | | |
| install.ps1 | install.ps1 | install.ps1 | | |
| install.sh | install.sh | install.sh | | |
| rust-toolchain.toml | rust-toolchain.toml | rust-toolchain.toml | | |
| uninstall.ps1 | uninstall.ps1 | uninstall.ps1 | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

kern: fast, rootless container runtime and sandbox with MCP, no daemon and full NVIDIA GPU support. Runs untrusted code and AI agent tool calls under kernel-enforced isolation. 
A real, kernel-enforced container in a few milliseconds, out of one static binary with no daemon. 
MCP support for Claude Code, Cursor, Claude Desktop and LM Studio, through Kern Sandbox. 
0 RAM at rest · no daemon, no socket, nothing to start · one static binary 

Install and quickstart 

curl -fsSL https://raw.githubusercontent.com/getkern/kern/main/install.sh | sh 

irm https: // raw.githubusercontent.com / getkern / kern / main / install.ps1 | iex 
Then kern doctor . Each system in detail: docs/INSTALL.md . 
A container 

A shell in a real image: 
kern run -it alpine sh 
A web server, then open http://localhost:8088 : 
kern run -d --name hello -p 8088:80 nginx:alpine 
Code you don't trust, locked down: 
kern run --rm --security-profile untrusted --network none alpine echo hi 
What is running: 
kern ps 
--security-profile untrusted is the seccomp allowlist, --cap-drop ALL and --read-only in one
flag; --network none leaves the box loopback only. Your compose file: below . examples/ holds 11 examples, one per thing kern does. 
A sandbox 

kern sandbox run ' print(6 * 7) ' 
No network, a read-only root, every capability dropped: the posture the SDKs give an agent's code.
From Python: 
pip install -U kern-sandbox 
import kern_sandbox as kern print ( kern . run_code ( "print(6 * 7)" ). stdout ) # 42 
Node, a session that keeps state, GPUs and MCP: below . 
What kern is 

A rootless container runtime in one static binary, with no daemon. The same binary is the sandbox an
agent's code runs in, called from Python, Node or any MCP client. kern calls a container a box . 
Containers : its own container runtime, for any OCI image: kern run --rm alpine echo hi . 
A sandbox for code your AI agent or LLM wrote. It runs where it can't reach your files unless
you hand them over, with no network unless you ask. 
Your docker-compose.yml , unchanged , and the docker CLI, Testcontainers and VS Code
through kern compat docker , beside Docker or without it. 
Every service by name : compose up prints http://<service>.<project>.localhost . 
No daemon, and root is never required. Six namespaces, a read-only or overlay root, a seccomp
allowlist by default, cgroup v2 limits. 
A browser for AI agents : kern browser web starts Chromium in a kern container with its own
sandbox on, driven over CDP from Playwright or Puppeteer on this host's loopback; --desktop adds a live view in a web page, to watch your agent work or take over, behind a password made
for the box, plus a view-only link ( docs/BROWSER.md ). 
Full NVIDIA GPU support : --gpus all , --gpus 2 , --gpus device=0,1 ,
and compose's deploy.resources.reservations.devices , on Linux and WSL2. 
macOS : containers, compose, sandboxes, the Python SDK and kern-mcp run on a Mac, in a small
Linux VM the installer sets up; the Node SDK is Linux-only for now. A box reaches the Mac at host.kern.internal , so a sandbox can call a model server running on macOS, which uses the Mac's
GPU; no GPU is passed into the VM itself. 
The tools you expect : ps , logs , exec , stats , inspect , top , doctor . 
Kern Sandbox: run an agent's code from Python or Node 

In a terminal: 
python3 -m venv .venv && . .venv/bin/activate 
pip install -U kern-sandbox 
Then in a Python file: 
import kern_sandbox as kern r = kern . run_code ( "print(sum(range(100)))" ) print ( r . stdout , r . fault ) # 4950 None 
Your code runs in a container of its own, for one call or for a whole session, and a timeout or an
out-of-memory comes back as a typed fault . On Linux, pip brings kern with it, and so does npm install kern-sandbox for Node. 
On a GPU. gpus="all" (or "2" , or "device=0,1" ) hands the sandbox NVIDIA cards, with the
host's driver: 
r = kern . run_code ( "import ctypes; cuda = ctypes.CDLL('libcuda.so.1'); n = ctypes.c_int() \n " "cuda.cuInit(0); cuda.cuDeviceGetCount(ctypes.byref(n)); print(n.value)" , gpus = "all" ,
) print ( r . stdout ) # 2, on a host with two NVIDIA cards 
The same from a terminal: 
kern box --rm --gpus all --image nvidia/cuda:12.9.0-base-ubuntu24.04 -- nvidia-smi -L 

These three and three more, ready to copy: the Python SDK , the same for Node . 
MCP server for Claude Code, Cursor, Claude Desktop and LM Studio. The same block goes in claude_desktop_config.json , in Cursor's or LM Studio's mcp.json , or in .mcp.json at your
project root for Claude Code: 
{ "mcpServers" : { "kern" : { "command" : " uvx " , "args" : [ " --from " , " kern-sandbox " , " kern-mcp " ] }
}
} 
Every option: docs/MCP.md . 
Kern Browser: a browser for AI agents, in a kern container, with a live view 

Your AI agent browses real websites, opening pages, clicking, filling in forms, logging in and
reading what comes back, in a Chromium that runs in a kern container, isolated from your machine.
The agent drives it over CDP (Playwright, Puppeteer, any CDP client); you watch it
live, or take over, in a web page (noVNC) with --desktop . 

kern browser web # Chromium in a box; prints its DevTools URL on this host's loopback kern browser web2 --desktop # plus a visible desktop in a web page, behind a password kern browser ls # the browsers, their URLs, and those that ended kern browser rm web web2 
From Python ( pip install kern-sandbox ; Node: browser() from kern-sandbox ): 
from kern_sandbox import browser from playwright . sync_api import sync_playwright b = browser ( "web" ) with sync_playwright () as pw : page = pw . chromium . connect_over_cdp ( b . cdp_url ). contexts [ 0 ]. new_page () page . goto ( "https://example.com" ) page . screenshot ( path = "example.png" ) b . close () 
Two boundaries for a page. Chromium runs with its own sandbox on, inside a kern box: each
renderer has its own user, pid and network namespace and Chromium's seccomp filter. The box has no
capabilities, a read-only root, a 2 GiB memory cap ( --memory ) and a task cap ( --pids-limit ). 
Any CDP client drives it: Playwright, Puppeteer, or your agent's own. --json prints the URLs. 
Watch it, or take over with --desktop : see Kern Browser live view below. 
Logins that last. --profile NAME keeps cookies across browsers; --profile-readonly lets
many browsers start from one profile without writing it back. 
The network you choose. --egress-allow HOST keeps it to the hosts you name, --network none turns it off, --ca FILE trusts your certificate authority. 
Nothing left behind. A browser the SDK started is removed when your program ends, even on
SIGKILL; --close-with PID does the same from the command line. 
Measured rootless on Linux: ready in 149-173 ms; a page, a DOM read and a screenshot over CDP
in 328 ms; 240 MB for one page with the desktop. 
You stay in control. The agent browses as a person would, one page at a time, in a plain
Chromium as Debian ships it: kern adds nothing that hides automation, changes the browser's
fingerprint, solves CAPTCHAs or rotates IP addresses. Without --desktop it runs headless and its
user agent says HeadlessChrome ; the site sees your own connection. You
decide what the agent does, watch every page it opens with --desktop , take over at any moment,
and confirm logins and payments yourself. Use it on sites whose terms and robots.txt allow
automated browsing, as you would Playwright or Selenium. 
The image is kern's own ( ghcr.io/getkern/kern-browser , amd64 and arm64), pulled on first use. 
Kern Browser live view: watch your agent, or take over 

kern browser web --desktop # prints Desktop (full) and View only, each with its own password kern browser web2 --desktop --desktop-ttl 30m # both links stop working after 30 minutes kern browser rm web web2 
The same browser your agent drives over CDP, on a virtual display, shown in a web page on this
host's loopback. Open the Desktop link to see every page the agent opens and to click, type or
log in yourself, for a login or a payment only you should confirm. Open the View only link
to watch without being able to touch it: the box's VNC server refuses its input. 
A password per box, per link. The full page and the view-only page each have their own; the
page relays the desktop only for the whole password. 
Links that expire. --desktop-ttl 30m ends both links after that long, and closes one that is
open; the browser keeps running for your agent. 
HTTPS on a name of its own after kern proxy trust , instead of a port on 127.0.0.1. 
From the SDK: browser("web", desktop=True) returns desktop_url and desktop_view_url ( desktopUrl , desktopViewUrl in Node). 
Measured: 240 MB for one page with the desktop on; WebGL and video work, in software. 
Everything else: docs/BROWSER.md . 
Kern Container: run a whole stack, your docker-compose.yml unchanged 

kern is a container runtime of its own. It pulls, builds and runs OCI images by itself: it does
not need Docker or Podman installed , runs no daemon, and never needs root. Your compose file and
your images work as they are. 
# compose.yaml services : web : image : nginx:alpine ports : ["8080:80"] cache : image : redis:7-alpine 
kern compose up -d # in the folder of the file kern compose ps # what runs, and what each service publishes kern compose down 
No Docker, no Podman, no daemon. Images come from Docker Hub, GHCR or any OCI registry
( kern login for private ones), and each container is a box that runs as your user. Nothing
stays running between commands. If Docker is installed, kern runs beside it and neither touches
the other's containers. 
Real compose files, as written : 247 of 259 real docker-compose.yml files from public
repositories are accepted, and Docker refuses the same 12. kern reads depends_on with its
conditions, healthcheck , volumes , secrets , env_file and the .env , profiles , extends , include , restart: , deploy.resources.limits and network aliases. A key it does
not read is refused or reported, never dropped in silence. 
Every service by name. Services reach each other by name, each in a network namespace of its
own, as under Docker; networks: keeps apart the services you separate. compose up prints http://<service>.<project>.localhost for each published port, with nothing to install. 
HTTPS on the same names. Run kern proxy trust once and they answer at https://<service>.<project>.localhost:8443/ (on 443 where your user may bind it, with no port on
a Mac), trusted by Chrome and Firefox. The certificate authority is your own, can sign only names
under localhost , and kern proxy untrust removes it everywhere it was put. 
GPUs : --gpus all on the command line, compose's deploy.resources.reservations.devices in a file, on Linux and WSL2. 
Build and publish : kern build reads your Dockerfile (with BuildKit's RUN --mount for
secrets, SSH and caches, and --platform linux/amd64,linux/arm64 ), kern push sends the image to
a registry. 
Your scripts and tools keep working : kern compat docker -- npm run dev makes docker and docker compose mean kern inside that command, and Testcontainers, docker-py and Dev Containers
drive kern through a socket of your user. There is no /var/run/docker.sock . 
At boot : kern compose systemd writes a unit that starts the stack, without a login when
lingering is on. 
The commands you know : ps , logs , exec , stats , top , inspect , stop , rm . 
What maps, what does not, and where the differences bite: docs/DOCKER-COMPAT.md . 
Speed and footprint 

| one isolated /bin/true | kern is |
|---|---|
| one container, against docker run --rm | 80x faster |
| 200 at once, against docker run --rm | 130x faster |
| one container, against rootless runc | 3.6x faster | 

| | kern | Docker | Podman |
|---|---|---|---|
| Daemon | no | yes ( dockerd + containerd ) | no |
| Resident memory, nothing running | 0 | 154 to 160 MB | 0 |
| Root required | never | opt-in to avoid it | never | 
Same machine, same workload, same day, rounded down, with the image already local. A first run
includes the registry pull, which dominates: about 11 s for alpine:3.19 on this link against 3.6 ms
to start the box. The method and every runtime: BENCHMARKS.md ; on your machine: kern bench --image alpine:3.19 . 
Security 

Namespaces, a pivot_root , dangerous capabilities dropped before exec, an always-on seccomp allowlist that keeps kern's 37 escape syscalls denied, cgroup v2 limits and a deny-by-default /dev . Where a boundary is cooperative rather than kernel-enforced, SECURITY.md says
so and names the bypass. docs/CVE-POSTURE.md runs 25 published container-runtime escapes against this
tree, one at a time, and pentest/ asserts the boundaries against the kernel. 
Report a vulnerability privately via GitHub Security Advisories or hello@getkern.dev . 
Roadmap 

In development: a VM tier and a desktop app for kern. Under consideration: a desktop for computer
use, kern in a Kubernetes pod, snapshots. Details: ROADMAP.md . 
Documentation 

| Document | What is in it |
|---|---|
| docs/INSTALL.md · docs/FAQ.md | installing, and the questions people ask |
| docs/THREAT_MODEL.md · docs/CVE-POSTURE.md | the threat model, and every published container-runtime escape reproduced against this tree |
| docs/CONFIG.md · docs/EGRESS.md | the kern.toml schema, and egress |
| docs/OPENSANDBOX.md | kern compat opensandbox : OpenSandbox's SDKs and CLI on kern boxes |
| CHANGELOG.md | what changed in each release | 
Contributing 

Issues and pull requests are welcome. CONTRIBUTING.md has the workflow and the
gates; contributions are covered by the CLA . 
Maintainer 

Alessandro Polito, @realexhub . 
License 

Apache-2.0. See LICENSE and TRADEMARK.md . 

About 
a fast, rootless container runtime and sandbox, no daemon 
getkern.dev 
Topics 
ai-agents cgroups code-execution code-interpreter container-runtime containers daemonless docker docker-alternative linux linux-namespaces oci oci-runtime overlayfs podman rootless rust sandbox seccomp virtualization 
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
501 stars 
Watchers 
3 watching 
Forks 
15 forks 

Report repository 

Releases 

Contributors 

Languages