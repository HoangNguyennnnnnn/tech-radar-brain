---
type: rss-capture
created: 2026-07-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/apache/arrow-rs
---

# apache/arrow-rs

> Nguồn: https://github.com/apache/arrow-rs

Official Rust implementation of Apache Arrow 
 Native Rust implementation of Apache Arrow and Apache Parquet 
 Welcome to the Rust implementation of Apache Arrow , a popular in-memory columnar format and Apache Parquet , a popular columnar file format. 
 Community 
 We welcome participation from everyone and encourage you to join us, ask questions, help others, and get involved. All participation in the Apache Arrow project is governed by the Apache Software Foundation's code of conduct . 
 We use GitHub issues and pull requests for all technical discussions, reviews, new features, bug fixes and release coordination. This ensures that all communication is public and archived for future reference. 
 The dev@arrow.apache.org mailing list is the communication channel for the overall Apache Arrow community. Instructions for signing up and links to the archives can be found on the Arrow Community page. 
 Some community members also use the Arrow Rust Discord Server and the official ASF Slack server for informal discussions and coordination. This is a great place to meet other contributors and get guidance on where to contribute. However, all technical designs should also be recorded and formalized in GitHub issues, so that they are accessible to everyone. In Slack, find us in the #arrow-rust channel and feel free to ask for an invite via Discord, GitHub issues, or other means. 
 There is more information in the contributing guide and the security policy. 
 Repository Structure 
 This repository contains the following crates: 
 Crate Description Latest API Docs README 
 arrow Core functionality (memory layout, arrays, low level computations) docs.rs (README) 
 arrow-flight Support for Arrow-Flight IPC protocol docs.rs (README) 
 parquet Support for the Apache Parquet columnar file format docs.rs (README) 
 parquet_derive A crate for deriving RecordWriter/RecordReader for arbitrary, simple structs docs.rs (README) 
 The current development version the API documentation can be found here . 
 Note: previously the object_store crate was also part of this repository, but it has been moved to the arrow-rs-object-store repository 
 Release Versioning and Schedule 
 The Arrow Rust project releases approximately monthly and follows Semantic Versioning . 
 Due to available maintainer and testing bandwidth, arrow crates ( arrow , arrow-flight , etc.) are released on the same schedule with the same versions as the parquet and parquet_derive crates. 
 This crate releases every month. We release new major versions (with potentially breaking API changes) at most once a quarter, and release incremental minor versions in the intervening months. See ticket #5368 for more details. 
 To keep our maintenance burden down, we do regularly scheduled releases (major and minor) from the main branch. How we handle PRs with breaking API changes is described in the contributing guide. 
 Planned Release Schedule 
 Approximate Date Version Notes 
 June 2026 59.1.0 Minor, NO breaking API changes 
 July 2026 59.2.0 Minor, NO breaking API changes 
 August 2026 60.0.0 Major, potentially breaking API changes 
 Rust Version Compatibility Policy 
 arrow-rs and parquet are built and tested with stable Rust, and will keep a rolling MSRV (minimum supported Rust version) that can only be updated in major releases on an as needed basis (e.g. project dependencies bump their MSRV or a particular Rust feature is useful for us etc.). The new MSRV if selected will be at least 6 months old. The minor releases are guaranteed to have the same MSRV. 
 Note: If a Rust hotfix is released for the current MSRV, the MSRV will be updated to the specific minor version that includes all applicable hotfixes preceding other policies. 
 Guidelines for panic vs Result 
 In general, use panics for bad states that are unreachable, unrecoverable or harmful. For those caused by invalid user input, however, we prefer to report that invalidity gracefully as an error result instead of panicking. In general, invalid input should result in an Error as soon as possible. It is ok for code paths after validation to assume validation has already occurred and panic if not. See ticket #6737 for more nuances. 
 Deprecation Guidelines 
 Minor releases may deprecate, but not remove APIs. Deprecating APIs allows downstream Rust programs to still compile, but generate compiler warnings. This gives downstream crates time to migrate prior to API removal. 
 To deprecate an API: 
 Mark the API as deprecated using #[deprecated] and specify the exact arrow-rs version in which it was deprecated 
 Concisely describe the preferred API to help the user transition 
 The deprecated version is the next version which will be released (please consult the list above). To mark the API as deprecated, use the #[deprecated(since = "...", note = "...")] attribute. 
 For example 
 #[deprecated(since = "51.0.0", note = "Use `date_part` instead")] In general, deprecated APIs will remain in the codebase for at least two major releases after they were deprecated (typically between 6 - 9 months later). For example, an API deprecated in 51.3.0 can be removed in 54.0.0 (or later). Deprecated APIs may be removed earlier or later than these guidelines at the discretion of the maintainers. 
 Related Projects 
 There are several related crates in different repositories 
 Crate Description Documentation 
 object_store Object Storage (aws, azure, gcp, local, in-memory) interface (README) 
 datafusion In-memory query engine with SQL support (README) 
 ballista Distributed query execution (README) 
 parquet_opendal Use [ opendal ] for parquet Arrow IO (README) 
 Collectively, these crates support a wider array of functionality for analytic computations in Rust. 
 For example, you can write SQL queries or a DataFrame (using the datafusion crate) to read a parquet file (using the parquet crate), evaluate it in-memory using Arrow's columnar format (using the arrow crate), and send to another process (using the arrow-flight crate). 
 Generally speaking, the arrow crate offers functionality for using Arrow arrays, and datafusion offers most operations typically found in SQL, including join s and window functions. 
 You can find more details about each crate in their respective READMEs.
