---
type: rss-capture
created: 2026-09-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/linebender/fearless_simd
---

# linebender/fearless_simd

> Nguồn: https://github.com/linebender/fearless_simd

Fearless SIMD 
 Safer and easier SIMD 
 
 
 
 Full details of how to use Fearless SIMD can be found in the core package's README . The optional #[simd] attribute is provided by the separately versioned fearless_simd_macros companion package ; the core package does not depend on it. 
 Motivation 
 This crate provides a way to use SIMD safely, both via intrinsics and safe abstractions, while containing remarkably little unsafe code itself. The blog post A plan for SIMD contains the high level motivations, goal, and summary for Fearless SIMD. The blog post Safe SIMD in Rust, even on the inside describes the design and how the safety is achieved. 
 Repository Structure 
 This repository contains two packages published to crates.io : 
 fearless_simd : The zero-dependency core library, including the examples. 
 fearless_simd_macros : A separately versioned companion crate providing the optional #[simd] procedural macro. 
 The remaining packages are development tools and tests: 
 fearless_simd_gen : A code generator, used to generate the low signal-to-noise parts of the Fearless SIMD crate. 
 fearless_simd_tests : Tests of functionality in Fearless SIMD, to validate that all implementations give the same and correct results. 
 fearless_simd_dev_macros : Procedural macros used in fearless_simd_tests to generate versions of each test for each SIMD level supported on the current machine. 
 History 
 A much earlier version of this crate experimented with an approach that tried to accomplish safety in safe Rust as of 2018, using types that witnessed the SIMD capability of the CPU. There is a blog post, Towards fearless SIMD , that wrote up the experiment. That approach couldn't quite be made to work, but was an interesting exploration at the time. A practical development along roughly similar lines is the pulp crate. 
 For more discussion about this crate, see Towards fearless SIMD, 7 years later . 
 Credits 
 This crate was inspired by pulp , std::simd , among others in the Rust ecosystem, though makes many decisions differently. It benefited from conversations with Luca Versari, though he is not responsible for any of the mistakes or bad decisions. 
 Minimum supported Rust Version (MSRV) 
 This version of Fearless SIMD has been verified to compile with Rust 1.89 and later. 
 Future versions of Fearless SIMD might increase the Rust version requirement. This will be accompanied by a minor version bump. 
 If you require a fixed MSRV, we recommend using Cargo's MSRV-aware resolver which will not select a version that fails to build. We will provide security backports to older Rust versions released within the last 3 years. 
 Community 
 
 Discussion of Fearless SIMD development happens in the Linebender Zulip , specifically in #simd . All public content can be read without logging in. 
 License 
 Licensed under either of 
 Apache License, Version 2.0 ( LICENSE-APACHE or http://www.apache.org/licenses/LICENSE-2.0 ) 
 MIT license ( LICENSE-MIT or http://opensource.org/licenses/MIT ) 
 at your option. 
 Contribution 
 Contributions are welcome by pull request. The Rust code of conduct applies. Please feel free to add your name to the AUTHORS file in any substantive pull request. 
 Unless you explicitly state otherwise, any contribution intentionally submitted for inclusion in the work by you, as defined in the Apache-2.0 license, shall be licensed as above, without any additional terms or conditions.
