---
type: rss-capture
created: 2026-09-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/huangruiteng/loopx
---

# huangruiteng/loopx

> Nguồn: https://github.com/huangruiteng/loopx

Long-horizon agent control plane for durable, governed work across Codex, Claude Code, and other harnesses. 
 https://my.feishu.cn/wiki/DPdLwMajaiEmWHky7jhcPOtEnEf 
 LoopX 
 The open, provider-neutral, stateful control plane for long-horizon agents. 
 Runs on top of any agent harness — Codex App, Claude Code, Cursor, dsh, or your own — providing long-horizon state, semantic decisions, governance, recovery, and human-agent collaboration. Objectives, gates, todos, evidence, quota, and handoffs stay stable while the harness executes bounded turns. 
 
 
 Public website · Docs · Developer Book · Try LoopX · See real loops · How it works · User manual · 简体中文 
 把会干活的 Agent，接成可管理、可复盘、可持续改进的数字员工。 
 
 Open and provider-neutral, LoopX is a lightweight state kernel and local-first control plane for loop engineering. It runs on top of different agent harnesses rather than replacing them, providing the long-horizon state, semantic decisions about what happens next, governance, recovery, and human-agent collaboration that keep long-running work reviewable, restartable, and easier to hand off across turns, tools, and agents. 
 Loop engineering for long-horizon AI agents and peer agent teams. 
 Keep the loop moving. Keep the judgment human. 
 Learn LoopX 
 Developer Book - the curated bilingual path from control-plane foundations to project onboarding and developer contributions. 中文版 · English 
 Getting started - install, connect a project, and run your first governed loop. Guide 
 Docs - the full reference and operations site. LoopX Docs 
 Meet the Personal Agent Workspace 
 Keep long-horizon goals in one local-first workspace. Goals, attention, conversations, tasks, files, schedules, and recovery stay durable across days, restarts, and harnesses, so work that began last week resumes exactly where the last bounded turn stopped instead of living in chat memory. 
 The workspace gives you one place to: 
 see what needs you, what is running, what is being watched, and what is scheduled or stopped; 
 continue across Codex, Claude Code, direct-model, and other registered Agent sessions without losing Goal state or evidence; 
 review protected changes through typed preview, explicit confirmation, and receipts while LoopX state—not the browser—remains authoritative. 
 loopx dashboard loopx dashboard is the supported browser/PWA launch path. For a native window, the experimental source-built Tauri shell reuses the same loopback status and Chat services without becoming another state authority: 
 cd apps/desktop/loopx-control-plane
npm install
npm run dev Read the desktop shell guide . Closing the window stops only the service processes that the shell started; existing LoopX services and durable Goal state remain intact. Both entry points share the same loopback services and can be started in either order: loopx dashboard reuses an already-running LoopX Chat service instead of starting a second one. 
 Watch the full 32-second walkthrough · Read the workspace guide · Try the five-minute tour 
 
 Why LoopX 
 An agent can finish a task in one session. Long-running work is harder: objectives change, owner decisions appear, evidence goes stale, agents hand work to peers, and a scheduler can keep spending after no useful transition remains. Chat memory and a timer are not enough to govern that. 
 LoopX keeps the durable control state in one compact layer: 
 objective / issue / project
 │
 ▼
LoopX state: objective + gates + todos + scope + evidence + quota
 │
 ├─ human judgment needed? ── yes ─▶ ask a concrete question and wait
 │
 ├─ safe fallback available? ──────▶ run one bounded agent slice
 │
 ▼
Codex / Claude Code / Cursor / shell agent executes one turn
 │
 ▼
write evidence + handoff + next todo ─▶ quota decides the next tick Agent runtimes execute the work. LoopX governs the state that lets engineering, research, discovery, and operations loops continue across runs. It is not another agent framework or a provider-specific orchestration runtime. 
 
 A useful mental model is an agent-native Kanban for long-running work . Cards carry identity, authority, evidence, and continuation. Moves are validated operators such as claim, gate, monitor, and writeback. The board is a projection; LoopX state remains the source of truth. 
 Registered agents are peers. Claims, leases, task boundaries, capabilities, and typed continuation decide who acts next; no durable leader identity is required. 
 LoopX is useful when you run: 
 multi-day engineering, research, benchmark, or experiment objectives; 
 issue and PR loops that must preserve scope, evidence, and review state; 
 recurring heartbeat or monitor work; 
 projects with owner, safety, publication, or private-data gates; 
 peer-agent teams where ownership, leases, and handoff matter; 
 creator, research, or operations workflows whose progress must remain legible to a non-engineering operator. 
 LoopX is not an autonomous production controller. Dangerous permissions, publishing, production writes, and final ownership stay with the human. 
 
 Evidence 
 These are not one-turn demos. The public OpenViking contribution sequence and the redacted, owner-run Auto ML showcase each span 200+ hours of elapsed loop lifetime across many bounded turns, decisions, and evidence updates. Elapsed lifetime is wall-clock project time. It is not 200 hours of continuous model execution or a claim of unattended production autonomy. Open each visual to inspect the public-safe graph, evidence branches, and decisions preserved across turns. 
 Open-Source Issue Fix 
 200+ hour public contribution arc: PR delivery and reusable fix knowledge evolve together. 
 LoopX's creator uses this path as an OpenViking contributor . The represented public contribution sequence spans more than 200 elapsed hours from its first PR creation to the latest represented review or update. The Issue-Fix capability keeps rolling repository context, revision-stamped fix knowledge, and reviewer-facing preferences separate; linked PRs plus current checkout source and tests remain authoritative. 
 Auto ML Experiment 
 Redacted owner-run showcase: a 200+ hour experiment arc keeps hypotheses, matched evidence, invalid lineages, running replicates, and promote/stop gates visible in one graph. 
 The redacted public-safe graph preserves decision lineage across that 200+ hour elapsed window. It is an owner-run showcase, not a claim of continuous compute, independent reproduction, a production result, or company or employer endorsement. The redacted image is not sufficient to reproduce the underlying experiment independently. 
 Auto Research 
 Reproducible public KNN demo: proposer, executor, and evaluator/promoter agents iterate in parallel while todo, quota, evidence, and targeted wake remain visible. 
 This screenshot comes from LoopX's built-in exact-KNN demo. The public task, editable and protected files, deterministic CPU evaluator, and dev/held-out commands all live in this repository. Follow the showcase walkthrough or the demo command path to reproduce the workflow; it is a demo result, not a production research claim. 
 Used In Real Projects 
 Independent user · >13h C++ accuracy run. The user reported that a multi-stage task stayed aligned, triggered public research, adopted a public code-memory tool , and improved final precision. Read the evidence boundary . 
 Independent user · 4d unattended run. The user reported four days without human intervention, useful ongoing work, and a periodic report surface. Read the redacted case . 
 Independent user · 7 merged PRs. A LoopX-attributed Engine refactor is visible in a public issue and seven merged PRs; attribution and the reported 1B+ token scale remain user reports. Inspect the case . 
 These are the three strongest current cases, not the full inventory. Browse the complete Showcase catalog for contributor cases, creator dogfooding, reproducible demos, and explicit evidence-strength labels. 
 More inspectable surfaces: 
 the public homepage for the product narrative, quick start, and long-running evidence; 
 the complete Showcase catalog and its bilingual hosted index ; 
 the cross-runtime implementation review demo ; 
 the public user manual . 
 
 Try LoopX 
 Requirements: Python 3.11+. Use an active Python environment whose console scripts are on PATH ; macOS and Linux use a POSIX shell, while native Windows uses PowerShell 7. Git is only needed for contributor clone/canary workflows. The package has no runtime dependencies outside the standard library. 
 Install from PyPI without cloning: 
 python3 -m pip install --upgrade loopx
loopx workflow-skills --install
loopx doctor Existing installs can use loopx update plan and loopx update apply ; LoopX keeps the detected pip, pipx, or archive owner instead of switching channels. 
 On native Windows PowerShell 7, use the same PyPI release without a POSIX compatibility layer: 
 py -3.11 -m pip install --upgrade loopx
loopx workflow-skills --install
loopx doctor Restart your agent host after first install so it reloads the workflow skills. See Installing LoopX for pipx , host command surfaces, native Windows checkout installation, upgrade, rollback, uninstall, and the archive fallback. 
 Then connect from your project root: 
 cd /path/to/your-project
loopx connect
loopx status If the project has not been initialized and connect tells you state is missing, use the guided path: 
 loopx start-goal --guided --project . --goal-text "Your long-running objective" LoopX should reuse existing state rather than overwrite it. Keep .loopx/ , .codex/goals/ , and .local/ ignored. 
 Start From Your Agent 
 Host Recommended start Loop driver 
 Codex App Ask the agent to connect this project to LoopX, run loopx doctor , preserve existing state, and report the current gate and next todo. Then use $loopx <complex task> or choose loopx from /skills . Codex App heartbeat automation, refreshed from quota should-run.scheduler_hint 
 Codex App over SSH loopx agent-onboard --agent-type codex-app-ssh --project . The returned visible /goal <task_body> 
 Codex CLI Start codex in the project, ask it to connect and diagnose LoopX, then use $loopx <complex task> or /skills . Visible /goal <task_body> ; no hidden headless execution by default 
 Claude Code Install the opt-in adapter, then run /loopx <task> followed by /loop . Native Claude Code /loop gated by LoopX 
 KunlunCode Run loopx-kunluncode connect --project . --goal-id <goal-id> --agent-id <registered-agent-id> , add a bounded todo, then run loopx-kunluncode run --project . . Native Goal Pro through app-server; LoopX writes completion and quota only after strict verification 
 OpenCode Install the static command facade; opt in to --with-goal-bridge for recurring goals. OpenCode command facade and explicit goal bridge 
 Pi Install the opt-in goal extension with loopx slash-commands --install --surface pi , then use /loopx <task> from a trusted Pi session. Visible Pi goal extension gated by LoopX quota ( loopx_goal_activate + agent_settled continuation) 
 ZCode Install the skill facade with loopx slash-commands --install --surface zcode , then invoke the $loopx skill (or /loopx <complex task> ) from a ZCode session in the project. The ZCode session's own turn loop; every continuation enters through quota should-run 
 Antigravity CLI (agy) Install the skill facade with loopx slash-commands --install --surface agy , then invoke the loopx skill (or /loopx <complex task> ) from an agy session in the project. The session's native /goal loop (audited until <!-- GOAL_COMPLETE --> ) with schedule self-wakes while the session lives; the facade instructs every turn/wake to re-enter through quota should-run — advisory pacing, not a host-enforced gate 
 DeepSeek Harness (dsh) Install the native DSH plugin , select the loopx skill, and describe the task. The dsh goal-mode adapter remains available for headless turns. Native same-session continuation and GoalBar, or headless dsh segments; both remain gated by LoopX authority 
 Cursor, shell, or custom runner Use the installer and loopx doctor ; connect manually or call LoopX from your runner. Your shell, scheduler, or runner 
 The exact, copy-ready setup messages and host recovery paths live in Getting Started . Host integrations can inspect the Codex App host command registry contract , the Codex CLI packaged install path , the Claude Code adapter , the KunlunCode native Goal adapter , or the DeepSeek Harness turn adapter . 
 See the 60-second DSH × LoopX Replan recording and reproducible fixture for the native path: install the plugin, select one skill, change a material constraint, and inspect the preserved decision trail. 
 For custom runners, start with the minimal custom runtime example ( python3 examples/custom-runtime-minimal-cli-turn-smoke.py ), then the full Embed LoopX in Your Agent Runner guide and the worker bridge install contract . The core tick is deliberately small: 
 loopx quota should-run # should this registered agent act now?
loopx todo claim # who owns this slice?
loopx todo update # what changed?
loopx refresh-state # what should the next turn see?
loopx quota spend-slot # account for a completed, validated slice First-Run Feedback 
 If LoopX works for you, a one-minute public issue helps us learn what a real first run looks like. It is optional, contains no telemetry, and should not include logs, paths, credentials, internal project names, or goal contents: 
 First-run feedback 
 Usage story for longer runs 
 loopx first-run-report prints the same prefilled link locally without sending anything. 
 A successful connection has: 
 loopx doctor passing; 
 .loopx/registry.json and a projected active goal state; 
 loopx status showing the current objective, concrete user gate, and next agent todo; 
 a visible loop driver or an exact activation instruction; 
 local runtime state ignored rather than committed. 
 Clone-based install is only for contributors who want the live canary wrapper: 
 git clone https://github.com/huangruiteng/loopx ~/loopx
~/loopx/scripts/install-local.sh
loopx doctor 
 Capabilities 
 LoopX keeps the architecture explicit so the same governed outcome can survive a change of agent harness or external provider. The terms describe different boundaries rather than interchangeable kinds of plugin: 
 Boundary Meaning Go deeper 
 Kernel Owns durable goal, todo, gate, evidence, quota, recovery, and scheduling truth. Architecture 
 Capability Defines a stable, provider-neutral contract for producing one bounded, verifiable caller outcome from LoopX state. Capability catalog 
 Provider Calls an external system or local implementation and returns bounded observations, effect results, and readback. Provider responsibilities 
 Extension Packages and operates an optional provider through explicit install, readiness, enable, upgrade, disable, and rollback lifecycle. Extension lifecycle 
 Host declarations such as --available-capability shell describe observed execution support. They are runtime capacities in this product map, not product capabilities and not permission grants. The effective capability still applies its own policy and authority checks before proposing a transition. 
 Core Control-Plane Promises 
 The Kernel folds its mechanics into five questions. Each question delivers one product promise on top of any agent harness: objective → long-horizon state; next → semantic decisions; human judgment → human-agent collaboration; evidence → recovery; continuation → governance. 
 Question What LoopX keeps visible 
 What is the objective? The active goal, explicit scope, and current authority. 
 What happens next? Ordered user and agent todos, ownership, claims, and leases. 
 What needs human judgment? Concrete user gates instead of a vague "waiting for owner." 
 What evidence changed? Compact run history, validation, blockers, and accepted writeback. 
 May the loop continue? Quota, capabilities, safe fallback, scheduler hints, and stop conditions. 
 Control-Plane Surface 
 Surface What it does Start with 
 Goal state and status Tracks active state, todos, claims, gates, evidence, run history, and first-screen attention. loopx status , loopx diagnose , loopx review-packet 
 Quota and interaction contract Decides whether a turn should deliver, ask, wait, self-repair, or stay quiet. loopx quota should-run , quota allocation 
 Agent runtime bridges Keeps Codex App, Codex CLI, Claude Code, and generic workers aligned with the same guard. loopx heartbeat-prompt , loopx codex-cli-bootstrap-message , loopx worker-bridge 
 Operator surfaces Renders compact status without making the browser the state authority. loopx serve-status , dashboard 
 Session dash Starts a live single-page panel that tracks fleet progress: sessions, their goals, and each goal's status/todo progress, with result statistics; auto-refreshes in place. loopx dash , session dash design 
 External projections Projects todos and gates into collaboration surfaces while LoopX remains authoritative. loopx lark-kanban , Lark Kanban adapter 
 Domain capabilities Packages repeatable work lanes such as issue fixing, content operations, value connector planning, ML experiment advice, benchmark evidence, and Explore. loopx issue-fix , loopx content-ops , loopx value-connectors , loopx ml-experiment , loopx benchmark , Explore 
 Experimental context learning Lets named registered agents trial provider-neutral Reward Memory through ignored, default-off project configuration. OpenViking is one provider option, not a global dependency. loopx reward-memory experiment-status , Reward Memory architecture 
 Governance patterns Captures reusable routing, gate, evidence, projection, and planning shapes. interaction patterns , state model 
 The shipped primitives include lifetime goals, concrete user gates, audited safe fallbacks, peer todo ownership, quota and steering, compact run history, evidence-backed handoff, a read-first management surface, project-level value signals, and public/private boundary checks. 
 Product Capability Paths 
 Capabilities turn those generic primitives into outcome-owned work lanes. Start from the outcome, then inspect the current registered implementation and its write boundary: 
 You need to... Capability Start with 
 Turn a public issue into a reviewable, evidence-backed change Issue Fix loopx capability show issue-fix --format json 
 Qualify the exact final diff before delivery Change Quality loopx capability show change-quality-qualification --format json 
 Preserve a changing stack of already reviewed branches Integration Branch loopx capability show integration-branch-reconcile --format json 
 Explore uncertain research without losing hypotheses and findings Explore loopx capability show explore --format json 
 Rebase decisions on current evidence and verified outcomes Decision Context loopx capability show decision-context --format json 
 Produce scheduled or progress-triggered reports with receipts Periodic Report loopx capability show periodic-report --format json 
 Run loopx capability list --format json for the authoritative catalog in the installed release. A capability detail reports its user value, maturity, provider readiness, entry commands, write boundaries, protocols, and durable validation. Browse the human-readable capability index to choose by outcome; use Extensions and Capabilities when installing or building a provider. 
 Runtime Responsibilities 
 Role Responsibility 
 Agent Plans, analyzes, uses tools, and performs one bounded action through a host/runtime. 
 Provider Calls external systems and returns observations, effect results, and readback. 
 Capability Defines the caller outcome, normalizes provider output, validates it, and proposes a typed transition. 
 Kernel Owns durable todos, gates, monitors, accepted writeback, quota, recovery, and scheduling. 
 The execution path is Agent -> Capability -> Provider ; the control path returns Provider readback -> Capability transition -> Kernel . An extension is how an optional provider is packaged and managed, not another control-plane owner. See Architecture and Extensions and Capabilities . 
 Advanced Paths 
 The first useful loop does not require every optional surface. Add these only when the work needs them. 
 Inspect the current goal's read-only capability catalog before enabling an advanced path: 
 loopx configure-goal --goal-id <goal-id> Without --execute , this reports current/default state, fit, boundaries, and copyable commands without changing project state. 
 Presets and Auto Research 
 Safe presets cover daily triage, changelog drafts, and PR watching. The one-command research path coordinates proposer, executor, and evaluator/promoter roles while keeping quota and evidence visible. See the beginner preset guide and Auto Research demo path . 
 loopx preset list
loopx preset show daily-triage Preset inspection is read-only. For a connected recurring goal, loopx ready-score --goal-id <goal-id> --agent-id <agent-id> reports whether the loop is ready to run repeatedly. 
 Governed Turns 
 LoopX can generate one pure, bounded turn decision from a validated receipt, fresh quota state, and a provider-neutral budget. The current Codex CLI quickstart and activation contract are documented in LoopX Turn for Codex CLI . 
 Explore Graph and Harness 
 Explore is supported, optional, and default-off. It works best when a task has a measurable offline evaluation, baseline, treatment, and guardrails; it is not a substitute for production approval. Start with the Explore capability and its Lark presentation mapping . 
 Review Agent Work 
 Use loopx review-packet for a compact owner-facing view of decisions, evidence, validation, and unresolved gates. The intelligent management surface describes the operator model; the project-level reward model describes conservative value signals across output quantity, quality, token cost, and user attention cost. 
 For one concrete peer workflow, see the cross-runtime implementation review demo : Claude implements and Codex reviews while LoopX keeps ownership, evidence, quota, and handoff explicit. 
 App and Projection Paths 
 Local read-first UI: dashboard guide 
 Public product overview: public homepage 
 Documentation portal: hosted docs 
 Feishu/Lark projection: Lark Kanban adapter 
 Generic host integration: integration guide 
 Custom multi-agent runner: minimal custom runtime example , then custom runner integration 
 Optional projections make state easier to inspect; they do not become the source of truth. 
 Operating and Recovery 
 Start daily inspection with: 
 loopx status
loopx history --goal-id your-project-goal
loopx quota should-run --goal-id your-project-goal Automatic turns must check quota first and append spend only after validated writeback. Quiet skips, preflight failures, and dry-run previews do not spend. When a user gate blocks one lane, a separately audited safe fallback may continue, but it must not bypass the gate. 
 Peer agents use loopx todo claim before delivery and loopx todo update after validation so ownership and evidence remain visible. 
 Scheduler cadence follows quota should-run.scheduler_hint ; installed Codex App automations acknowledge the current hint through the returned ack_hint.cli_args . Collision recovery, monitor semantics, self-repair, and the exact operator commands are maintained in Getting Started , Quota Allocation , and Long-Task Cadence Policy . 
 Before publishing public docs or examples: 
 loopx check \
 --scan-path README.md \
 --scan-path docs/ \
 --scan-path examples/ Current Technical Directions 
 LoopX has three active strategic programs plus an architecture and research incubator. These are direction signals, not delivery promises; main , released artifacts, and stable reference contracts remain the source of shipped truth. 
 Long-Horizon Benchmarks and Evidence: reproducible capability evidence and controlled mechanism research across complementary benchmark environments. Direction tracker 
 Operator Surface and IM Integration: an operator workspace, session records, and bounded collaboration surfaces, currently incubating on a dedicated integration branch with @maxliux5 as implementation lead. Direction tracker 
 Shared Goal Authority and Cross-host Coordination: provider-neutral coordination for explicitly shared goals, with NoKV as an unpromoted provider candidate rather than a new control-plane authority. Direction tracker 
 Architecture and Research Incubator: Effect Program hardening, TypeScript parity migration, hierarchical stride, research exploration, human attention, artifact lifecycle, and memory utility work at explicitly different maturity levels. Direction tracker 
 Read the canonical Technical Directions map for stages, promotion gates, contributor-safe cuts, and ownership boundaries. Use the pinned GitHub Discussion for community discussion. Core control-plane reliability continues as the shared foundation beneath these programs. 
 Advanced Documentation 
 Start with the path that matches your current task. Use the hosted documentation portal for the published docs site; the documentation index remains the complete source map. This list stays selective; each category index owns its deeper documents and versioned protocols. 
 Use and Operate 
 Getting Started : install, connect, diagnose, daily workflow, heartbeats, dashboard, development, and commands. 
 User Manual : public onboarding, concepts, FAQ, and selected cases. 
 Operations : goal continuation, todo, cadence, attention, and authority workflows. 
 Quota Allocation and Heartbeat Automation Prompt : scheduler eligibility, spend, and scheduled continuation. 
 Dashboard and Status Data Contract : operator-facing state and projection contracts. 
 Release Readiness : install/update paths, compatibility gates, release notes, and safe-to-depend-on surfaces. 
 Understand the Control Plane 
 Architecture : lifetime-goal invariant and kernel. 
 State Interaction Model : actors, stores, interaction contract, and writeback. 
 Concepts : reusable routing, gate, evidence, projection, and planning patterns. 
 Product Foundations : Loop Engineering principles, project-level reward, and reward-style replanning. 
 Product Vision : the broader Loop Agent direction. 
 Integrate and Extend 
 Integration Guide 
 Minimal Custom Runtime Example 
 Custom Agent Runner Integration 
 Integrations : runtime, host, collaboration, and external-system adapters, including worker bridge and Lark. 
 Extensions and Capabilities 
 Build and Review LoopX 
 Developer Guide : contributor workflows, benchmark development, documentation layout, and quality gates. 
 Reference and Protocols : stable contracts and versioned implementation protocols, including host command and reward memory architecture. 
 Control-Plane Developer Course : nine Chinese, code-led lectures. 
 Testing and Quality : validation layers and risk-based checks. 
 Public/Private Boundary : safe fixtures, examples, evidence, and publication. 
 Inspect Outcomes 
 Showcase Catalog : public-safe cases and evidence labels. 
 Research and Evidence : benchmark investigations and source-backed findings. 
 Update Notes : public-safe progress notes. 
 Project and Community 
 Current Technical Directions 
 Project Governance 
 Contributing and Contributor Tasks 
 Authors and Contributors 
 Project History 
 Name and Marks 
 Brand Guide for External Use : how projects and companies may reference LoopX, its integrations, and its artwork 
 ADOPTERS : voluntary self-attested adoption directory 
 Ecosystem Adoption - integrations, sampling, and derivatives we observe and track 
 Partner Projects 
 LoopX welcomes collaboration with other open-source projects to build the long-running agent ecosystem. Our confirmed partners include: 
 OpenViking - Self-evolving context database for AI agents 
 NoKV - AI native distributed file system 
 
 Community and Feedback 
 LoopX is already running real long-running agent goals and is under active development. The most useful feedback comes from real long-running agent projects: where the control plane helped, where it felt heavy, and which gates or handoffs disappeared from view. 
 Use GitHub Issues for reproducible bugs, install problems, and feature requests. 
 Open PRs for docs fixes, showcase writeups, and small public-safe examples. 
 Join the Discord community , or use Lark or WeChat below. 
 See Support for channel routing, service boundaries, and official publication sources. 
 
 Lark: scan to join directly 
 WeChat: huangrt00 · mention LoopX in the friend request 
 Contributing 
 External contributors should start with Contributor Tasks for public, claimable work and Contributing for setup, validation, and boundary rules. Project roles and public history are recorded in Governance , Authors and Contributors , and Project History . 
 LoopX keeps local active state separate from the public repository. Do not commit .loopx/ , .codex/goals/ , live ACTIVE_GOAL_STATE.md , raw benchmark traces, credentials, private logs, or operator artifacts. 
 Current Status 
 The v0.4.x line is a usable local control plane for long-running agent work and is entering broader adoption. It is not a full agent platform, an agent runtime, or an autonomous production controller. 
 Today LoopX ships a durable state kernel for goals, typed todos and decision scopes, peer claims and leases, evidence and writeback, quota-aware scheduling, and cross-turn continuation. Guided start, recurring heartbeat, isolated Codex CLI turns, evidence-backed Issue-Fix admission, optional Explore and auto research paths, public validation canaries, and a read-first multi-project dashboard build on that shared control state. 
 Support levels remain explicit. The state and CLI contracts are the stable center; several host integrations and advanced paths are optional, default-off, or experimental. LoopX does not grant credentials, approve destructive or production actions, publish on a user's behalf without authorization, or turn an unverified run into evidence of success. 
 Current investment is organized through the Technical Directions map : long-horizon benchmark evidence, operator surface and IM integration, shared-goal cross-host coordination, and an explicitly staged architecture and research incubator. 
 Star History 
 
 Generated every six hours from GitHub's official stargazer timestamps using a repository-authorized workflow. A snapshot is published only when the fetched rows match GitHub's current star count; GitHub's image cache may delay refreshes. 
 License 
 Apache License 2.0 beginning with v0.4.8 . See LICENSE and NOTICE . Releases through v0.4.7 remain under their original MIT terms; the historical text and notice are preserved in LICENSE-MIT . The licensing policy explains the version, contribution, patent-grant, and open-core boundaries.
