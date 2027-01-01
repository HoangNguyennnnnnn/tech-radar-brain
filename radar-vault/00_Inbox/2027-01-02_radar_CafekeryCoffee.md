---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Cafekery/Coffee
published: "2026-12-31T02:13:48Z"
signal: stars 239
---

# Cafekery/Coffee

> Nguồn: https://github.com/Cafekery/Coffee · 📅 2026-12-31T02:13:48Z

⭐ 239 (repo tạo 2026-12-31) · Rust — A Rust UI framework for macOS and iOS

Branches Tags 

Open more actions menu 

Latest commit 

History 
5 Commits 
5 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .docs | .docs | .docs | | |
| .github | .github | .github | | |
| crates | crates | crates | | |
| examples | examples | examples | | |
| scripts | scripts | scripts | | |
| web | web | web | | |
| .gitignore | .gitignore | .gitignore | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Coffee is a Rust UI framework with no third-party dependencies. It draws with Metal on macOS and iOS, and with WebGL2 in the browser. 
Start 

cargo install instant-coffee
rustup toolchain install nightly
rustup component add rustc-codegen-cranelift-preview --toolchain nightly
coffee new myapp && cd myapp
coffee dev 
The package is instant-coffee . The command, and the name in your code, is coffee : 
use coffee :: * ; struct Counter { clicks : u32 , } impl View for Counter { fn render ( & mut self , _cx : & mut Cx ) -> Node { col ( ) . size_full ( ) . items_center ( ) . justify_center ( ) . child ( button ( text ( format ! ( "Clicked {} times" , self . clicks ) ) ) . on_click ( | this : & mut Counter , _ , _| this . clicks += 1 ) , ) } } coffee :: app! ( |cx| { let counter = cx . new ( Counter { clicks : 0 } ) ; cx . window ( Window :: new ( "Counter" ) . size ( 800 , 600 ) , counter ) ; } ) ; 
coffee dev patches the running app every time you save. 
Docs 

Start here 
Guide : how an app is built, and the build, drive and verify loop 
Reference : every public API and the coffee command 
Recipes : working code for common screens 
iOS , web and shipping 
Found a bug? 

Open an issue . We don't take pull requests: a clear bug report is what helps, and we write the fix. 
License 

Coffee is protected by the Coffee License , which extends the PolyForm Perimeter License 1.0.1 . 
Made by Noah and Jace. 

About 
A Rust UI framework for macOS and iOS 
instant.coffee 
Resources 
Readme 
License 
Activity 
Custom properties 

Stars 
239 stars 
Watchers 
0 watching 
Forks 
6 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
