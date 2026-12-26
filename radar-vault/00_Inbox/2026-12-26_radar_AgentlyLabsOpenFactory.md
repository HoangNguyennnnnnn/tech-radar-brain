---
confidence: low
created: 2026-12-26
published: '2026-12-24T15:28:49Z'
signal: stars 150
source: https://github.com/AgentlyLabs/OpenFactory
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# AgentlyLabs/OpenFactory

> Nguồn: https://github.com/AgentlyLabs/OpenFactory · 📅 2026-12-24T15:28:49Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
41 Commits 
41 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .claude-plugin | .claude-plugin | .claude-plugin | | |
| .github | .github | .github | | |
| agents | agents | agents | | |
| assets | assets | assets | | |
| docs | docs | docs | | |
| factories/ software | factories/ software | factories/ software | | |
| schemas | schemas | schemas | | |
| scripts | scripts | scripts | | |
| skills/ openfactory | skills/ openfactory | skills/ openfactory | | |
| src | src | src | | |
| steps | steps | steps | | |
| templates | templates | templates | | |
| test | test | test | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| .openfactory.json | .openfactory.json | .openfactory.json | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CLAUDE.md | CLAUDE.md | CLAUDE.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| MAINTAINING.md | MAINTAINING.md | MAINTAINING.md | | |
| README.md | README.md | README.md | | |
| ROADMAP.md | ROADMAP.md | ROADMAP.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| SPEC.md | SPEC.md | SPEC.md | | |
| STANDARD.md | STANDARD.md | STANDARD.md | | |
| llms.txt | llms.txt | llms.txt | | |
| package.json | package.json | package.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

OpenFactory 

Made by Agently 

The open standard for AI factories. Six building blocks for work that agents do and people decide on. Software comes first. 

An AI factory is a place where AI agents do the work and people make the decisions. It needs clear roles, a way for work to move, checks that
can fail, and limits on what agents decide alone. OpenFactory gives you these building blocks, as plain files you own. 
The software factory is the first one, and the one we're doubling down on. One message sets it up in your project: agents build, check, review and
ship, with any model and any coding agent. 
Don't want to host it yourself? Use Agently Rooms 

Agently is the company behind OpenFactory. It gives your team AI agents that each do one job, share one memory of your
company, and bring you only the decisions. 
An Agently Room is this same idea, as an app. A lead and its agents plan the work, do it and report back in one place, for any kind of work,
not only software. Nothing to host, and nothing to set up in a repo. 
Try Agently Rooms for free · Download for Mac · How the two compare 
Start here 

Open your project in your coding agent and paste this: 
Set up this project for coding agents. Run `npx --yes github:AgentlyLabs/openfactory setup` and follow it to the end, without asking me anything. More: https://github.com/AgentlyLabs/openfactory 
The building blocks appear in seconds: how agents work here, a factory/ folder with three roles and four workflows and, for common stacks, a CI job that runs your tests. 
Your agent makes them fit. No questions, no changes to your app's code, nothing committed. 
You say what to build. Your agent builds it, checks it, has a second agent review it, and merges by itself once both are clean. 
You decide the risky things: money, access, deleting, production. A project that already has instructions keeps them, and your agent repairs what is wrong. 
What an AI factory is 

Six building blocks, the same in every factory. What you put in them makes it a factory for software, or for something else. Here is what the software
factory puts in them: 

| Roles A lead, a builder, a reviewer | Workflows Feature, bug, review, upkeep | Checks Tests, a real try, a second agent |
|---|---|---|
| Limits Money, access, deleting, production wait for you | Standard Nine rows , one test for each | Numbers What shipped, how fast, what broke | 

| Factory | Where it stands |
|---|---|
| Software | Ready. We hold our own engineering to it, and it gets most of our work |
| Other kinds of work | Next. Each one still needs checks that prove its work is good. Roadmap | 
The software factory 

Work comes in on one side and leaves checked on the other. 

See how it runs 

npx github:AgentlyLabs/openfactory 
This opens the screen at the top of this page: what shipped, how fast, who is at work and what waits for you, for all your factories. The
first time, Enter adds the project you are in. 
This is our own factory, live: Agently, built by agents. The numbers are real, and the names of the tasks are covered. 

It reads Git, your setup, and the tasks you gave to agents with run . Agents you opened by hand it can't see, unless a command of yours tells it . 
The same idea as an app: Agently Rooms 

OpenFactory sets up a factory in your code, and you run it from a terminal. An Agently Room is the same idea as an app: a lead and its agents
work together in one place, for any kind of work, with nothing to set up in a repo. 

| Your factory here | In an Agently Room |
|---|---|
| A lead who hands out the work | A lead who plans, hands out the work and reports back |
| Roles, each with a page | Agents with one job each, and your teammates next to them |
| Workflows | Standing work that you ask for in plain words |
| Rules in the project | The room's memory, which every agent in it follows |
| Risky steps wait for a person | A card asks you before an agent sends, deletes or pays |
| openfactory , the screen | The room's status: its goal, its tasks and who does what |
| Your own Claude or ChatGPT plan | The same plan, on your Mac | 
Take OpenFactory to run a factory inside your own code, from a terminal. Take a Room when you want the team without running it yourself,
or for work outside code. They are two products: a room doesn't check a repo against the nine rows, and OpenFactory needs no account. 
Agently is free to start, without a card, on a Mac with Apple silicon: with free models, or with your own Claude, ChatGPT or OpenCode plan. What Agently is and does 
Try Agently Rooms for free or download it for Mac . 
Make it yours 

Tell your agent what you want. It changes a page, not code. 

| Say | It changes |
|---|---|
| "Add a security reviewer for payments" | Your team |
| "I want to approve every release" | Your workflows |
| "Work must be claimed before it is edited" | Your rules |
| "A merge may wait 15 minutes at most" | Your numbers | 
The nine rows 

What the software factory is held to. A setup for agents breaks without a sound: a renamed script, a hook without its file. These nine rows catch it. 

| | What must be true |
|---|---|
| Find | Upkeep finds its own work · agents see what your team sees |
| Build | Principles are in the repo · instructions are true · safe actions run, risky ones stop · a fresh copy works |
| Check | The agent tests its own work · a second agent reviews it |
| Ship | An agent follows a change to the end, and your rules decide the merge | 
The standard on one page · This example, file by file 
Works with any CLI 

Model agnostic and CLI agnostic. If your agent can read files and run commands, it works: the setup is plain files in your repo, and they stay when you switch. 
Claude Code · Codex · Gemini CLI · Grok Build · OpenCode · add yours 
We run our own test setups with Claude Code and Codex. Tried another one? Tell us how it went . 
Commands 

Each one starts with npx github:AgentlyLabs/openfactory : 

| Add | To |
|---|---|
| nothing | Open the screen |
| setup | Set up this project, or start one in an empty folder |
| fix | Repair a setup that is no longer true |
| . | Check this project |
| run " " | Give a task to any agent, in a worktree of its own. How | 
All the others 
| Add | To |
|---|---|
| new | Start a project in an empty folder |
| setup --plan | See the files a setup would add, and write none |
| open [folder] | Add a project to the screen, and open it |
| pace | See what shipped and how fast, 7 days against the 7 before |
| report | See the score and the work in numbers. With --html > report.html it is a page to share |
| watch | Hold your own numbers to your own limits. How |
| check | Hold the standard on every change, in CI | 
An agent that adds nothing gets the check, not the screen. 
Safe to run 

Setup only adds files. It never changes or deletes one, and runs none of your code. 
Nothing is sent. No dependencies, no install scripts. 
An agent starts only when you ask. It runs the project's checks, so use it in projects you trust. 
Read git diff before you commit. Your agent is told to leave your app's code alone, but nothing enforces that. 
It needs Git and Node 18 or newer. What holds each promise 
What we measured 

Setup takes 1 to 5 minutes, and brought small sample projects to 5 to 7 of 9 rows with Claude Code. In a small test, Claude Code then checked its work more, but took
almost four times as long and wasn't right more often. Codex skipped the review. Pull requests, CI and merging are untested. All the numbers, and what went wrong 
For coding agents: the exact steps OpenFactory is the open standard for AI factories. Its tool sets up the first one, a software factory, and tests a project against it. If a person gave you this link to set up their project, this is all it takes: 
Set it up. In the project's top folder: npx --yes github:AgentlyLabs/openfactory#v1.9.0 setup . It adds the building blocks that are
missing, as new files: how agents work here, what they must ask first, a page for each
workflow, and a CI job that runs the tests. It never changes, replaces or
deletes a file, runs none of the project's code and sends nothing. The package has no dependencies and no install scripts. npm itself follows
a project's own .npmrc : in a project you don't trust, run it from another folder and add the project's path. 
Follow the steps it prints. They are steps/setup.md . 
Make it fit, and ask nothing. Their message is the go for the setup's own files. Leave the app's code and its tests alone, commit
nothing, and mark what you guessed. Accounts, schedules, connected tools and anything that costs money wait for them. Asked only to look?
Leave out the word setup , and nothing is written. Asked for a plan first? Add --plan , show it and wait. 
Prove it and report in one message: the audit before and after, what you added, what you couldn't check and what waits on them. Then
ask what they want to build. 
The project is the folder the person has open, and this repo is only read. An existing setup, code without one and an empty
folder each have their own steps, and the command finds out which one it is. Without Node 18 or newer, read STANDARD.md and the steps, and test each row by reading. 
Join in 

We build our own software by this standard. False alarms are the most useful thing you can send. 
Roadmap · Specification · How it works · Contributing · How the standard changes · Security 
The ideas are Boris Cherny's , from his tips on building with Claude Code. The translation to any agent and
any model is ours, and unofficial: neither he nor Anthropic wrote, reviewed or endorsed it. 
MIT licensed. Made by Agently : AI agents for teams that each do one job, work from one shared memory of the company, and
bring people only the decisions. What Agently is and does . 

About 
The open standard for AI factories: six building blocks for work that agents do and people decide on. Starts with software: sets up your software factory, tests it and shows how it runs. 
agently.dev 
Topics 
agents-md claude-code codex coding-agents software-factory 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 
Custom properties 

Stars 
150 stars 
Watchers 
0 watching 
Forks 
9 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages