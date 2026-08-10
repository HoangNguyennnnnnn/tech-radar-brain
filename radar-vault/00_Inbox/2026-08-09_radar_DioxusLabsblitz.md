---
type: rss-capture
created: 2026-08-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/DioxusLabs/blitz
---

# DioxusLabs/blitz

> Nguồn: https://github.com/DioxusLabs/blitz

A radically modular HTML/CSS rendering engine 
 
 A radically modular HTML/CSS rendering engine 
 
 Talk to us in: the #native channel in the Dioxus Discord 
 Status 
 Blitz is currently in a pre-alpha state. It already has a very capable renderer, but there are also still many bugs and missing features. We are actively working on bringing it into a usable state but we would not yet recommend building apps with it. 
 Check out the roadmap issue for more details. 
 Screenshot 
 
 Note: This repo contains a new version of Blitz (v0.2+) which uses Stylo. The source code for the old version (v0.1) is still available on the legacy branch but is not under active development. 
 Trying it out 
 Clone this repo 
 Run our "browser" package: cargo run --release --package browser 
 Or run an example: small TODO app 
 cargo run --release --package todomvc markdown renderer 
 cargo run --release --package readme ./README.md integration with raw WGPU rendering 
 cargo run --release --package wgpu_texture 
 Other examples are available in the examples/ folder. 
 Goals 
 Blitz is designed to render HTML and CSS - we don't want to support the entirety of browser features (or at least we want to make all such "extra" features opt-in). In our opinion, the browser is bloated for the basic use case of rendering HTML/CSS. 
 We do intend to support: 
 Modern HTML layout (flexbox, grid, table, block, inline, absolute/fixed, etc). 
 Advanced CSS (complex selectors, media queries, css variables) 
 HTML Form controls 
 Accessibility using AccessKit 
 Extensibility via custom widgets 
 Notably we don't provide features like webrtc, websockets, bluetooth, localstorage, etc. In a native app, much of this functionality can be fulfilled using regular Rust crates and doesn't need to be coupled with the renderer. 
 We don't yet have Blitz bindings for other languages (JavaScript, Python, etc) but would accept contributions along those lines. 
 Architecture 
 Blitz consists of a core DOM abstraction; several modular pieces which provide additional functionality like networking, rendering, windows, and state management; and two high-level wrappers that support rendering either a Dioxus application or HTML with a simplified API. 
 These pieces can be combined together to make a cohesive web engine. 
 High-level "wrapper" crates 
 blitz - An HTML/markdown frontend that can render an HTML string. This is useful for previewing HTML and/or markdown files but currently lacks interactivity. 
 Uses: blitz-dom , blitz-html , blitz-shell , blitz-renderer-vello 
 dioxus-native - A Dioxus frontend that can render a Dioxus VirtualDom. This has full interactivity support via Dioxus's event handling. 
 Uses: blitz-dom , dioxus-core , blitz-shell , blitz-renderer-vello 
 Both wrappers can optionally use blitz-net to fetch sub-resources. 
 Using the git verison of Dioxus Native 
 The latest development version of the Dioxus Native lives in this repository. As Dioxus Native is under rapid development it can be useful to use this version to get access to the latest features and bug fixes sooner than they are available in an official release. 
 To use the git version of dioxus-native : 
 Remove your dependency on the dioxus crate entirely. 
 Add dioxus-native = { git = "https://github.com/DioxusLabs/blitz", rev = "e64a3d8", features = ["prelude"] } 
 (replace e64a3d8 with the git commit id of the version you want to use) 
 In your rust code change all instances of use dioxus::prelude::* to use dioxus_native::prelude::* . 
 If you need to access additonal functionality from the dioxus crate that is not exported from the Dioxus Native prelude then you can import it from the individual sub-crates ( dioxus-html , dioxus-signals , dioxus-router , etc) instead. 
 The git versions of Dioxus Native still depend on the stable v0.7.x version of Dioxus from crates.io , so any additional libraries that you are using ( dioxus-sdk , dioxus-components , dioxus-free-icons , etc) should still work. 
 Modular Components 
 Core crates 
 blitz-dom - The core DOM abstraction that includes style resolution, layout and event handling (but not parsing, rendering or system integration). 
 Uses: Stylo (CSS parsing/resolution), Taffy (box-level layout), Parley (text layout) 
 blitz-traits - Minimal base crate containing types and traits to allow the other crates to interoperate without depending on each other 
 Additional crates 
 blitz-net - Networking that can fetch resources over http, from the file-system or from encoded data URIs. 
 Uses: reqwest (HTTP client) 
 blitz-paint - Translates a blitz-dom tree into anyrender draw commands. 
 Uses: anyrender (2D drawing abstraction) 
 blitz-html - Adds HTML parsing to blitz-dom 
 Uses: html5ever (HTML parsing) and xml5ever (XHTML parsing) 
 blitz-shell - A shell that allows Blitz to render to a window (integrates a Winit event loop, AccessKit, Muda etc). 
 Uses: winit (windowing/input), accesskit (accessibility), muda (system menus) 
 The AnyRender rendering abstraction now lives in it's repository over at https://github.com/dioxuslabs/anyrender 
 License 
 This project is dual licensed under the Apache 2.0 and MIT licenses. 
 The stylo_taffy crate is ADDITIONALLY licensed under MPL 2.0 (so it is triple licensed under Apache 2.0, MIT, and MPL 2.0 licenses) for easier interop with the Servo project. 
 Unless you explicitly state otherwise, any contribution intentionally submitted for inclusion in Blitz by you, shall be dual licensed as Apache 2.0 and MIT (and MPL 2.0 if submitted to the stylo_taffy crate), without any additional terms or conditions.
