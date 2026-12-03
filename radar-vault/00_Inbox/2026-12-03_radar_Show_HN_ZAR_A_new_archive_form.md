---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/brmmm3/zar-rs
published: "Mon, 30 Nov 2026 16:23:12 +0000"
---

# Show HN: ZAR – A new archive format with history, deduplication, encryption

> Nguồn: https://github.com/brmmm3/zar-rs · 📅 Mon, 30 Nov 2026 16:23:12 +0000

Branches Tags 
 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Latest commit 
 
 
 History 
 228 Commits 
 228 Commits 
 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 .agents/ skills 
 
 
 
 .agents/ skills 
 
 
 
 
 
 
 
 .cargo 
 
 
 
 .cargo 
 
 
 
 
 
 
 
 .github 
 
 
 
 .github 
 
 
 
 
 
 
 
 csharpzarlib 
 
 
 
 csharpzarlib 
 
 
 
 
 
 
 
 cxxzarlib 
 
 
 
 cxxzarlib 
 
 
 
 
 
 
 
 czarlib 
 
 
 
 czarlib 
 
 
 
 
 
 
 
 doc 
 
 
 
 doc 
 
 
 
 
 
 
 
 docs 
 
 
 
 docs 
 
 
 
 
 
 
 
 examples/ tcp-streaming 
 
 
 
 examples/ tcp-streaming 
 
 
 
 
 
 
 
 gozarlib 
 
 
 
 gozarlib 
 
 
 
 
 
 
 
 jzarlib-ffm 
 
 
 
 jzarlib-ffm 
 
 
 
 
 
 
 
 jzarlib-jni 
 
 
 
 jzarlib-jni 
 
 
 
 
 
 
 
 luazarlib 
 
 
 
 luazarlib 
 
 
 
 
 
 
 
 packaging 
 
 
 
 packaging 
 
 
 
 
 
 
 
 pyzarlib 
 
 
 
 pyzarlib 
 
 
 
 
 
 
 
 scripts 
 
 
 
 scripts 
 
 
 
 
 
 
 
 testdata 
 
 
 
 testdata 
 
 
 
 
 
 
 
 wasizarlib 
 
 
 
 wasizarlib 
 
 
 
 
 
 
 
 zarlib-cli 
 
 
 
 zarlib-cli 
 
 
 
 
 
 
 
 zarlib-gui 
 
 
 
 zarlib-gui 
 
 
 
 
 
 
 
 zarlib 
 
 
 
 zarlib 
 
 
 
 
 
 
 
 zarmcp 
 
 
 
 zarmcp 
 
 
 
 
 
 
 
 zarmount 
 
 
 
 zarmount 
 
 
 
 
 
 
 
 zcopy 
 
 
 
 zcopy 
 
 
 
 
 
 
 
 .gitattributes 
 
 
 
 .gitattributes 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 .markdownlint.json 
 
 
 
 .markdownlint.json 
 
 
 
 
 
 
 
 AGENTS.md 
 
 
 
 AGENTS.md 
 
 
 
 
 
 
 
 CHANGELOG.md 
 
 
 
 CHANGELOG.md 
 
 
 
 
 
 
 
 CONTRIBUTING.md 
 
 
 
 CONTRIBUTING.md 
 
 
 
 
 
 
 
 Cargo.lock 
 
 
 
 Cargo.lock 
 
 
 
 
 
 
 
 Cargo.toml 
 
 
 
 Cargo.toml 
 
 
 
 
 
 
 
 LICENSE-APACHE 
 
 
 
 LICENSE-APACHE 
 
 
 
 
 
 
 
 LICENSE-MIT 
 
 
 
 LICENSE-MIT 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 cargo_publish.sh 
 
 
 
 cargo_publish.sh 
 
 
 
 
 
 
 
 deploy-choco.ps1 
 
 
 
 deploy-choco.ps1 
 
 
 
 
 
 
 
 deploy-jzarlib-on-github.sh 
 
 
 
 deploy-jzarlib-on-github.sh 
 
 
 
 
 
 
 
 deploy-jzarlib-on-sonatype.sh 
 
 
 
 deploy-jzarlib-on-sonatype.sh 
 
 
 
 
 
 
 
 deploy-nuget.sh 
 
 
 
 deploy-nuget.sh 
 
 
 
 
 
 
 
 package-lock.json 
 
 
 
 package-lock.json 
 
 
 
 
 
 
 
 package.json 
 
 
 
 package.json 
 
 
 
 
 
 
 
 plantuml.server 
 
 
 
 plantuml.server 
 
 
 
 
 
 
 
 rumdl.toml 
 
 
 
 rumdl.toml 
 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 
 
 ZAR 
 
 
 ZAR is a modern replacement for tar/zip/7z with fast parallel zstd compression, instant random access, commit-based history, deduplication, FUSE mounting ( zarmount ) and streaming support. 
 It is written in Rust and includes a command-line tool ( zarc ), a desktop GUI ( zarg ), a reusable library ( zarlib ), language bindings, a network copy tool ( zcopy ), FUSE mounting ( zarmount ), and an MCP server ( zarmcp ). 
 See the changelog for recent project updates. See CONTRIBUTING.md for development setup, checks, and pull
request guidance. 
 zarc is the command-line application. 
 zarg is the egui desktop archive manager. 
 zarlib is the reusable archive
format and operations library. 
 zcopy copies file trees between machines over the
network using compressed, optionally encrypted ZAR batches. It can update
missing or newer files on the destination or save a complete packed archive. 
 zarmcp provides local MCP tools for AI clients to
inspect, read, and manage archives, with read-only and tool-allowlist modes. 
 zarmount mounts ZAR archives as read-only
FUSE filesystems on Linux. 
 The Rust package names for zarc and zarg are zarlib-cli and zarlib-gui , respectively; the executable names remain unchanged. 
 Choose your path 
 
 New users: install , then follow the quick start to create, inspect, update, restore, and verify an
archive. Prefer a desktop interface? See the zarg guide . 
 Developers: start with the Rust API quick start ,
then explore the bindings , operation examples ,
and API documentation. For AI clients, see the MCP server . 
 Format implementers: see the format implementer path for framing, versioning, integrity, encryption, and compatibility. 
 Operators: use the backup and restore guidance ,
check limitations , and consult troubleshooting . 
 See ZAR in action 
 
 This recording uses a release build of zarc to archive the 525 MiB Linux
4.0.1 source tree, add an edited Makefile as a second commit, inspect the
history, and extract the original Makefile from the first commit. The final cmp verifies it against the original. The displayed timings are from this
one run and depend on the machine, storage, and cache state. 
 
 The release build of zarg can browse the same archive and select a commit: 
 
 What makes ZAR different 
 
 Feature ZAR zip tar.gz 7z 
 Fast parallel compression (zstd, block based) ✅ ❌ (deflate) ❌ (single-threaded gzip) ❌ (slow LZMA) 
 Random access to a single file ✅ ✅ ❌ (stream must be read) ⚠️ solid blocks 
 Commit-based updates and compaction ✅ ⚠️ append only ❌ ❌ 
 History retained until explicitly compacted or removed ✅ ❌ ❌ ❌ 
 Content deduplication (within one create/add) ✅ ❌ ❌ ⚠️ solid only 
 Modern authenticated encryption (AES-256-GCM / ChaCha20-Poly1305, Argon2id) ✅ ⚠️ weak ZipCrypto or AES ❌ needs wrapper ✅ AES-CBC 
 Encrypt data only, header only, or both; per-commit passwords ✅ ❌ ❌ ⚠️ 
 Per-block checksums and damage recovery ( check --recover ) ✅ ⚠️ CRC ❌ ⚠️ 
 Safe extraction (no path traversal, no-follow on Unix) ✅ varies varies varies 
 Library integrations: Python, C, C++, Go, Java, C#, Lua, WASI ✅ varies ❌ varies 
 Highlights: 
 Speed. Data is split into blocks compressed in parallel with Zstandard.
In one Linux Core i7 benchmark of the 525 MiB Linux 4.0.1 source tree, hot-cache unencrypted ZAR creation
took 0.98–1.03 s and full extraction took 0.89–0.91 s. The same run produced a
smaller 7z archive, but 7z creation took 26.86–27.61 s. Results depend on
hardware, data, settings, and cache state. See how to run benchmarks and
the benchmark overview for reports and charts.
The archive benchmark workflow currently runs on Windows and Linux; each run uploads its generated reports
and charts from the doc/benchmarks/ folder as workflow artifacts. 
 ZIP, 7z, RAR, ISO, TAR, and gzip extraction/import. Pass a .zip , .7z , .rar , .iso , .tar , .tar.gz , .tgz , or standalone .gz file to zarc extract to write its
contents directly; regular files are written in parallel. Standalone gzip
extraction removes the .gz suffix from the output filename. These formats
can also be passed to create or add, where their contents are imported under
their paths in the new ZAR commit. This works through zarlib , zarc , zarg , and the language bindings. Encrypted ZIP/7z/RAR archives and
ZIP/7z/RAR links are not supported. Multi-volume RAR archives and RAR
special entries are rejected. ISO images use their ISO 9660 filesystem
(Rock Ridge preferred, then Joliet, then primary); ISO links and special entries
are rejected, and UDF-only images are not supported. ISO import is limited
to 100,000 entries, 16 MiB of directory metadata, and 64 directory levels.
TAR symbolic links are preserved where the host supports
them; hard links are imported as regular files. TAR paths with harmless . components are normalized; parent traversal and special entries are rejected.
Source archive timestamps are not retained; timestamp options record the
staged files' import-time filesystem timestamps instead. 7z entries using COPY, LZMA/LZMA2, BZip2, PPMD,
DEFLATE, Brotli, LZ4, or Zstandard are supported. 
 Batch archive conversion. zarc convert FOLDER converts supported
archive files directly inside a folder into separate .zar files, with an
optional fnmatch filename filter and a separate output folder. 
 Commit-based history. add records new versions, while remove records
tombstones. Historical states remain available until commits are removed or
compacted with join . Mutations stage a replacement archive; joining can
rewrite compressed data. 
 History inspection and undo. zarc info and zarc references show
cross-commit references; the GUI has a reference viewer. remove-commits removes selected commits while retaining at least one, subject to dependency
validation for readable history. The GUI also supports undo for unsaved edits. 
 Search without extraction. Grep archive contents in parallel with
filename filters, regular expressions, and optional context using zarc grep , zarg Find,
or the Python API . 
 Desktop workflows. zarg supports drag-and-drop, selected-file
extraction, archive testing and benchmarking, and file-manager context
actions for creating, opening, extracting, and testing archives. 
 Configurable defaults. zarc.json supplies per-command defaults from
the current directory or user configuration directory. Command-line options
override these settings, and --no-config disables them. 
 Custom archive metadata. Store arbitrary key/value pairs alongside the
archive history, independently of per-file permissions and timestamps. Use zarc meta to list, set, or remove values; each update appends a
metadata-only commit. 
 Security by design. Authenticated encryption with flexible scope,
commit-specific passwords, bounded KDF parameters, strict canonical UTF-8
archive paths, and extraction that cannot escape the destination. 
 Integrity. Every frame is checksummed, check verifies the entire
archive, and recovery scans past damaged regions. Extraction can recheck
block checksums automatically, always, or never. 
 One core, many front ends. CLI, GUI, language bindings, and a
server-side WASI component share the same Rust implementation and behavior. 
 Network copy. zcopy transfers files missing from the destination or
newer by modification time, or sends a complete packed archive. Encryption
is optional; without a password the connection is not authenticated. 
 Archive structure and history 
 
 An archive contains a container header followed by one or more commits. Each
commit carries data blocks and a header describing its changes; offset fields
connect the commits. This simplified diagram shows their physical order: 
 ZAR archive
┌──────────────────┐
│ Container header │
├──────────────────┤
│ Commit 1 │ data blocks + header (file additions)
├──────────────────┤
│ Commit 2 │ data blocks + header (updates or additions)
├──────────────────┤
│ Commit 3 │ header (removals or metadata)
└──────────────────┘ 
 Current contents are the files you see when the commit changes are
applied in order through the latest commit. Retained history lets you
inspect or extract an earlier state, even after a later commit updates or
removes a file. Compaction with join combines a chosen contiguous range
of commits into one, keeping the state at the end of that range but discarding
the individual intermediate states within it. Custom archive-level key/value
metadata is also stored in commits; later values replace earlier ones, and
removals hide earlier values. Metadata updates append a commit with no file
changes rather than rewriting existing commits. This is separate from optional
per-entry metadata such as permissions and timestamps. 
 Example: a file changes over time 
 
 Run these commands in a new, empty directory. The shown commit IDs are for this
fresh archive; use zarc info to find the IDs in an existing archive. 
 printf ' draft\n ' > notes.txt printf ' obsolete\n ' > old.txt
zarc create history.zar notes.txt old.txt # commit 00000001 printf ' final\n ' > notes.txt
zarc add history.zar notes.txt # commit 00000002 zarc remove history.zar old.txt # commit 00000003 zarc info history.zar # show all three commits zarc list history.zar # current contents: notes.txt zarc extract history.zar --to 00000001 -o before # draft and old.txt 
 After Current contents What history retains 
 create notes.txt = draft , plus old.txt The initial state in commit 1 
 add notes.txt = final , plus old.txt The draft in commit 1 and the update in commit 2 
 remove notes.txt = final Both earlier states, including old.txt ; removal records a deletion rather than erasing its earlier data 
 remove changes the archive, not the original files on disk. Now compact all
three commits: 
 zarc join history.zar --from 00000001 --to 00000003
zarc info history.zar # one new joined commit zarc list history.zar # still just notes.txt 
 The joined archive still contains notes.txt with final , but the original
three commit IDs and the earlier draft and old.txt states from that range
are no longer available through that archive. Joining can rewrite data and may
reduce size, but does not guarantee a smaller archive. Commits outside a joined
range remain in place. Keep a separate copy before joining if you need the
individual historical states. See the CLI guide for command details and encrypted-archive limitations. 
 Benchmarks 
 
 The Linux Core i7 benchmark report measured the 525.1 MiB Linux 4.0.1 source tree on 2026-11-20 using an Intel
Core i7-10700 and SSD storage. These are unencrypted, hot-cache results; each
time range covers two runs. The full report also includes encrypted and
cold-cache results. 
 Format Archive size Compression Full extraction Extract 3 files 
 ZAR 115.3 MiB 0.98–1.03 s 0.89–0.91 s 0.108–0.118 s 
 ZIP 150.3 MiB 11.86–11.90 s 4.23–4.35 s 0.007–0.008 s 
 7z 81.1 MiB 26.86–27.61 s 6.11–6.15 s 3.794–3.806 s 
 tar 562.7 MiB 0.63–0.65 s 0.95–0.98 s 0.069–0.070 s 
 tar.gz 122.2 MiB 12.99–13.14 s 2.30–2.39 s 2.251–2.286 s 
 Tar is an uncompressed baseline. Encryption methods differ: the ZIP test uses
legacy ZipCrypto, while tar and tar.gz use an OpenSSL encryption wrapper.
Results depend on the hardware, data, settings, and cache state; see the full report for
throughput, verification limitations, tool settings, and methodology. 
 More recent dataset reports, each with a linked chart, are available for: 
 Dataset Linux, Core i7-10700 Windows, Core Ultra 7 265HX 
 Linux 4.0.1 source Report Report 
 Linux 6.1.1 Report Report 
 Duplicate icon tree Report Report 
 Icons Report Report 
 Small archive Report Report 
 For example, on the duplicate icon tree the Linux report measures a 23.6 MiB
ZAR versus a 43.1 MiB 7z archive, with unencrypted hot-cache creation taking
0.15–0.17 s and 5.38–5.48 s respectively. Windows results are affected by
the system configuration, including antivirus scanning. The comparison runner
caches completed runs in .benchmark_cache for resumption and removes the
cache after report generation completes. See python scripts/benchmark_archivers.py --help for current options and the benchmark overview for methodology and safety
precautions. 
 Limitations 
 
 zarc extract restores symlinks and devices only when explicitly requested.
Device creation may require privileges, and symlink targets must remain
within the extraction root. 
 create and add can record entry modification times with --modification-time ( --mt ), creation times with --creation-time ( --ct ), and access times with --access-time ( --at ). Creation- or
access-time recording fails if a stored entr
