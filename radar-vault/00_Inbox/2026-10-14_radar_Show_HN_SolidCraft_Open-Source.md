---
confidence: low
created: 2026-10-14
published: Tue, 13 Oct 2026 00:11:04 +0000
source: https://github.com/bherbruck/solidcraft
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: SolidCraft – Open-Source Parametric CAD in Rust (With MCP Support)

> Nguồn: https://github.com/bherbruck/solidcraft · 📅 Tue, 13 Oct 2026 00:11:04 +0000

Branches Tags 

Open more actions menu 

Latest commit 

History 
29,708 Commits 
29,708 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .agents/ skills | .agents/ skills | .agents/ skills | | |
| .cargo | .cargo | .cargo | | |
| .claude | .claude | .claude | | |
| .config | .config | .config | | |
| .github | .github | .github | | |
| apps | apps | apps | | |
| assets | assets | assets | | |
| attribution/ pending | attribution/ pending | attribution/ pending | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| packaging | packaging | packaging | | |
| python | python | python | | |
| scripts | scripts | scripts | | |
| skills | skills | skills | | |
| solidcore | solidcore | solidcore | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| typescript | typescript | typescript | | |
| vendor | vendor | vendor | | |
| xtask | xtask | xtask | | |
| .coderabbit.yaml | .coderabbit.yaml | .coderabbit.yaml | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| ATTRIBUTION.md | ATTRIBUTION.md | ATTRIBUTION.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| DISCLAIMER.md | DISCLAIMER.md | DISCLAIMER.md | | |
| LICENSE-APACHE | LICENSE-APACHE | LICENSE-APACHE | | |
| LICENSE-BRAND | LICENSE-BRAND | LICENSE-BRAND | | |
| LICENSE-MIT | LICENSE-MIT | LICENSE-MIT | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| ROADMAP.md | ROADMAP.md | ROADMAP.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| THIRD-PARTY-LICENSES.txt | THIRD-PARTY-LICENSES.txt | THIRD-PARTY-LICENSES.txt | | |
| clippy.toml | clippy.toml | clippy.toml | | |
| deny.toml | deny.toml | deny.toml | | |
| flake.lock | flake.lock | flake.lock | | |
| flake.nix | flake.nix | flake.nix | | |
| pixi.lock | pixi.lock | pixi.lock | | |
| pixi.toml | pixi.toml | pixi.toml | | |
| rust-toolchain.toml | rust-toolchain.toml | rust-toolchain.toml | | |
| rustfmt.toml | rustfmt.toml | rustfmt.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

SolidCraft 

An open-source parametric 3D CAD application built in pure Rust. Sketch, constrain, and build solids with a parametric feature timeline. Change a dimension
and watch your model rebuild. Run it on your desktop, in your browser, or let AI agents
model through the built-in MCP server. 

Website · Download · Try it in the browser · Documentation · Discord · SolidCore 

A Raspberry Pi 4 case from an empty design: a sketch dimensioned with the board's parameters, extrude, fillet, shell, the rim rounded in one pick, an M2.5 standoff patterned on the 58 × 49 mm hole rectangle, port cut-outs, vent slots, "Pi 4" engraved in DejaVu Sans Bold and a PETG material defined in the design, with its mass in Properties, then height 24 → 32 mm in Parameters and it all rebuilds. 6× playback with the idle pauses cut. Full video , recorded with the demo script . 
Download 

Windows: the installer . 
macOS: the disk image (Apple silicon and Intel). 
Linux: the AppImage , or a Snap package ( installation instructions , including ARM64). 
Web: try it in your browser , no install. 
ARM64 and 32-bit builds, portable zip, .deb, .rpm, Flatpak and the other packages are on the downloads page . The macOS app is signed with a Developer ID and notarized by
Apple. The Windows files are unsigned for now ( code signing and privacy ),
so SmartScreen may warn: choose More info , then Run anyway . On SolidCraft 0.11 to 0.14, download once by hand; see updating . 
What works 

Early but usable for simple parts: 75 of 76 public reference parts match their analytic or
FreeCAD-computed volume, area, centre of mass and bounding box ( oracle ); the
other is a tracked bug. 
Sketches and constraints: lines, arcs, splines, text and more, solved by our own constraint solver, with parameter-driven dimensions. 
Features: extrude, revolve, sweep, loft, fillet, chamfer, shell, draft, holes, threads, patterns, mirror, split and combine on an editable parametric timeline. 
Parameters and configurations with unit-aware expressions. 
Assemblies with joints, motion studies, contact sets, interference and mass properties. 
Sheet metal with flanges, hems, fold/unfold and flat patterns. Choose how two edge flanges
meet at a corner: Butt , Partial overlap or Full overlap . 
Plastic enclosure features. 
Files: STEP, IGES, 3MF, STL, OBJ and glTF in and out where supported, URDF export, .sc designs ( .solidcraft files from earlier releases still open). 
Desktop app, browser app, headless CLI and MCP server , all running the same commands. 
The full list is in docs/capabilities.md and docs/features.md ;
status and plans are in ROADMAP.md . See also what people built , 3D mouse support and the architecture . 
Build from source 

cargo run --release -p solidcraft -- --sample # desktop app with a sample part cargo run --release -p solidcraft-cli -- commands # the command registry cargo run --release -p solidcraft-cli -- run examples/bracket.json --out bracket.step
cargo xtask ci # fmt, clippy, tests, icons, assets, layers, wasm 
More commands, the Windows cross-build and the browser build are in docs/building.md . 
AI agents (MCP) 

solidcraft-cli mcp is a Model Context Protocol server. Headless it
runs its own design session, or with --connect it drives the running app so you can watch.
Claude Code: claude mcp add solidcraft -- solidcraft-cli mcp . If a terminal doesn't find solidcraft-cli (older Windows installers don't put it on PATH ), give its full path (by default "C:\\Program Files\\SolidCraft\\solidcraft-cli.exe" ). Tools, access rules and an example session: docs/mcp.md . 
Scripts 

A script is a JSON list of the same commands the UI runs, executed with solidcraft-cli run .
Format and example: docs/scripts.md . Pages can also be driven through the browser command API . 
Plugins (experimental desktop runtime) 

Plugins add separately distributed behaviour without compiling that behaviour into SolidCraft.
The initial runtime loads WebAssembly components , explicitly requested by the user. Merely
installing a folder, enabling it in Preferences, or opening a design never executes plugin code.
The interface is experimental: WIT package craft:plugin@0.2.0 , capability commands@0.2 (plugins built for 0.1 still run). While
it is 0.x a minor version may break the one before it; the host refuses a plugin that needs a
capability it does not have, in plain words. Review a plugin again after an update. The desktop app and headless CLI use the same commands. Browser
execution, automatic downloads and updates, custom panels, and plugin-defined parametric feature
types are future work. 
Install and inspect 

A package is a folder named after its id, containing plugin.json and a .wasm component.
Preferences > Plugins lists packages under the per-user data folder: %LOCALAPPDATA%/SolidCraft/plugins on Windows, ~/Library/Application Support/SolidCraft/plugins on macOS, and ${XDG_DATA_HOME:-~/.local/share}/solidcraft/plugins on Linux. Show in folder opens this location.
You can also inspect and explicitly run a package in another folder. Nothing is downloaded by the host. 
A minimal manifest looks like this. Plugin packages and examples are maintained outside this
repository, as specified in the plugin RFC . 
{ "id" : " example-box " , "name" : " Example box " , "version" : " 0.1.0 " , "description" : " Create an ordinary editable box from dimensions. " , "capabilities" : [ " commands@0.1 " ], "runtime" : { "module" : " plugin.wasm " , "entries" : [ " make " ], "commands" : [ " solid.box " ], "limits" : { "fuel" : 10000000 , "memory_mib" : 64 , "deadline_ms" : 5000 }
}
} 
Run plugin.inspect with {"path":"/path/to/example-box"} through the CLI's JSON scripts, MCP execute , or the desktop control channel's engine.execute . It reads the manifest and component
without executing them, returning the declared commands, limits and an approval SHA-256 hash.
Review the author, code and declared rights before using that hash. Inspection does not approve a
package. Existing metadata-only packages remain listable but cannot run until they declare a runtime. 
Run explicitly 

After reviewing the inspected package, execute: 
{ "command" : " plugin.run " , "params" : { "path" : " /path/to/example-box " , "approval" : " <exact approval hash returned by plugin.inspect> " , "entry" : " make " , "params" : { "length" : 20 , "width" : 10 , "height" : 3 }
}
} 
For example, save that command in a JSON array and use solidcraft-cli run commands.json .
For the running desktop app, send it as the command and params of a standalone engine.execute request (see control protocol ). The native host runs
it on a worker and keeps the window responsive. Stop or a design change discards the pending
result; the host does not automatically rerun external code. Desktop batches and scripts must send plugin.run separately. Headless CLI scripts may include it as a normal command. 
The hash binds both the exact manifest bytes and the component bytes , so an updated package
requires a fresh inspection and permission review. It is a content identity, not a signature or an
author's reputation. Agent chat asks before executing external plugin code. MCP and the control
channel keep their existing file scopes: allow the package folder explicitly where needed. Naming
a package never grants access to another folder. 
User resource ceilings 

The invocation defaults remain 10,000,000 fuel, 64 MiB of guest memory and 5000 ms .
The default host ceilings remain 100,000,000,000 fuel and 128 MiB . A package can declare
larger fuel, memory, command host-call or guest compute time budgets, but execution is refused until you explicitly raise the host
ceilings and approve that exact package content. plugin.inspect is inert and reports the
requested limits, current host_limits , within_host_limits and any limits_error even when
a request is too large. 
In the native GUI, open Preferences > Plugins , enter Max plugin fuel , Max plugin memory (MiB) , Max plugin host calls and Max plugin guest time (ms) ,
then choose Apply or OK . Enter also accepts the values; Cancel reverts changes since the last Apply and Restore defaults resets this page.
The settings persist in your user preferences and do not travel with saved designs. 
For standalone CLI or headless MCP sessions, create a UTF-8 JSON file, for example plugin-limits.json containing: 
{ "max_fuel" : 200000000000 , "max_memory_mib" : 512 , "max_host_calls" : 2000 , "max_deadline_ms" : 120000 } 
Pass it explicitly when starting the process: 
solidcraft-cli --plugin-limits plugin-limits.json run inspect-plugin.json --results
solidcraft-cli --plugin-limits plugin-limits.json mcp --headless --allow-path /path/to/plugins 
Missing fields use the original host ceilings. Connected desktop sessions use the GUI's
preferences; CLI settings cannot override them. Positive integer fuel, host-call and guest
deadline millisecond values up to u64::MAX are accepted without rounding. Guest memory is limited to 4096 MiB by the current Wasm32 ABI;
that technical boundary requires a different runtime ABI to change. These settings do not change
a package's declared budget, executes it, adds permissions, or retries a failed invocation.
Review its manifest and component, obtain the content approval hash, and explicitly invoke it.
A changed manifest budget requires a fresh approval hash. Keep the selected ceilings within your
machine's available resources; they are limits on guest execution, not total SolidCraft memory
or native CAD work. The guest compute deadline pauses during native host work. Its command
ceiling defaults to 30 seconds, and the command host-call ceiling defaults to 256;
larger approved requests need these ceilings raised. Existing requests still default to
256 calls and 5 seconds of guest compute. 
Standalone CLI runs and headless MCP use the plugins installed for the desktop app; approvals
given there last for the run. Add --keep-plugin-approvals to keep them between runs, shared
with the desktop app, so a plugin is installed and approved once, and --plugins-dir DIR to use
a separate set of plugins and approvals, for example in CI. List kept approvals with solidcraft-cli --keep-plugin-approvals exec plugin.grants and take one back with solidcraft-cli --keep-plugin-approvals exec plugin.revoke '{"id":"PLUGIN_ID"}' ( Headless use ). 
Permissions, results and saved designs 

A plugin can call any command in the MCP catalog whose exact id its manifest lists. Commands that
reach past the open design are grouped: file (saving, exporting, importing, inserting from files,
libraries), doc (opening or switching designs), app (settings, window, diagnostics) and plugin (inspecting or running plugins). Each group is refused unless the manifest requests it in runtime.permissions.command_groups and the user grants it; this version has no grant UI yet.
Filesystem calls require matching manifest permissions and approved folder grants. The clock
requires its manifest permission; otherwise it returns a fixed epoch. No WASI, socket or process
API is linked. A design container reserves plugins/<plugin-id>/ for a plugin's own data, kept
and saved back untouched when the plugin is missing; plugins cannot read or write it until the storage capability arrives.
Inspection commands can disclose model data, so review them as permissions too. In particular, the optional model.mesh permission exposes the requested body's evaluated vertices and triangles in its owning
component's coordinates (millimetres), with explicit transfer limits. It performs no conversion. 
Edits run against an isolated copy of the design. Only a successful call is adopted, as one Undo
step . A trap, exhausted fuel, memory limit, invalid result or refused host call discards the
transaction, preserving the previous design and undo/redo history. The host validates produced
native features before accepting them. A plugin that catches a refused host call cannot commit an
earlier partial edit. CPU-heavy guest loops are bounded by fuel and a deadline; the guide explains
the separate cost of compiling a component and executing a granted native command. 
The result is ordinary native features: they save, undo, redo and rebuild without the plugin.
Removing the package disables future invocations; it does not remove the features already created.
Changing the plugin's own parameters means another invocation in this first version; there is no
plugin-owned timeline evaluation hook yet. Turn an installed plugin off in Preferences > Plugins
to refuse subsequent desktop calls. Disabling it or changing resource ceilings during a pending
call prevents adoption. CLI
processes have their own session policy and do not read the desktop app's preferences. 
See the runtime and author guide for the complete manifest, supported
command boundary, limits, build options, tests and current restrictions.
For step-by-step package checks and expected results, see the English test guide . The existing parametric plugin design remains a separate future phase. 
Contributing 

Help is welcome. CONTRIBUTING.md covers how to build and test, the code map,
the clean-room and licence rules, and where help is wanted most. Open work is in GitHub issues ; chat is on Discord . 
Sponsors 

SolidCraft's continuous integration runs on Blacksmith , which
sponsors its CI minutes. 
Disclaimer 

The files in this repository are provided as is, without warranty, liability or indemnity, and
Tangency Labs and the contributors accept no responsibility for any harmful or unlawful use of
them: read DISCLAIMER.md . 
Licence 

MIT OR Apache-2.0, at your option. Developed under the clean-room contribution rules ; third-party code and assets retain their
documented licences and attribution. 
That includes the user interface code: the UI kit, the theme's design tokens, the look's glyphs,
themes and icon code. SolidCraft's branding and artwork are licensed separately, under LICENSE-BRAND : the SolidCraft name, logo, app icon and brand kit, and the
interface icon artwork (the SVG masters in crates/look/icons/design/svg ). Use them freely as part
of SolidCraft. Using them in another program or product needs the maintainers' written permission
first. ATTRIBUTION.md lists the licence of every asset file. 
SolidCraft is independent. Behaviour is designed from public documentation, general CAD
conventions and user feedback. Reference tests use analytic values and open-source tools.
SolidCraft is not affiliated with, sponsored by or endorsed by Autodesk, Dassault Systèmes, PTC,
Siemens or any other CAD vendor. Fusion, AutoCAD, Inventor, SolidWorks, CATIA, Onshape, Creo, Blender and
Tinkercad are trademarks of their respective owners, named only to describe compatibility
(see NOTICE ). 

About 
SolidCraft: an open-source parametric 3D CAD application built in pure Rust. Desktop, web, and automation through MCP. 
solidcraft.io 
Topics 
3d-modeling brep cad egui mcp parametric-cad rust step wasm 
Resources 
Readme 

Contributing 
Contributing 
Security policy 
Security policy 
Activity 
Custom properties 

Stars 
20.1k stars 
Watchers 
127 watching 
Forks 
2.9k forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Used by 

Contributors 

Languages