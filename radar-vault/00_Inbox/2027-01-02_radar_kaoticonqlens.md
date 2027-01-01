---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/kaoticon/qlens
published: "2026-12-31T11:42:16Z"
signal: stars 310
---

# kaoticon/qlens

> Nguồn: https://github.com/kaoticon/qlens · 📅 2026-12-31T11:42:16Z

⭐ 310 (repo tạo 2026-12-31) · Rust — QLens Community (qlens)

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .cargo | .cargo | .cargo | | |
| .config | .config | .config | | |
| .github | .github | .github | | |
| action | action | action | | |
| crates | crates | crates | | |
| docs | docs | docs | | |
| examples | examples | examples | | |
| scripts | scripts | scripts | | |
| site | site | site | | |
| .dockerignore | .dockerignore | .dockerignore | | |
| .env.example | .env.example | .env.example | | |
| .gitignore | .gitignore | .gitignore | | |
| .pre-commit-hooks.yaml | .pre-commit-hooks.yaml | .pre-commit-hooks.yaml | | |
| .python-version | .python-version | .python-version | | |
| AGENTS.md | AGENTS.md | AGENTS.md | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| Dockerfile | Dockerfile | Dockerfile | | |
| Dockerfile.scan | Dockerfile.scan | Dockerfile.scan | | |
| Dockerfile.scan.dockerignore | Dockerfile.scan.dockerignore | Dockerfile.scan.dockerignore | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| clippy.toml | clippy.toml | clippy.toml | | |
| deny.toml | deny.toml | deny.toml | | |
| docker-compose.yml | docker-compose.yml | docker-compose.yml | | |
| rust-toolchain.toml | rust-toolchain.toml | rust-toolchain.toml | | |
| rustfmt.toml | rustfmt.toml | rustfmt.toml | | |
| scanner-lint-baseline.json | scanner-lint-baseline.json | scanner-lint-baseline.json | | |
| scanner-lint.toml | scanner-lint.toml | scanner-lint.toml | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

QLens Community 

QLens › Build and usage 
QLens Community scans Python, Go, JavaScript and TypeScript source for weak cryptography and algorithms vulnerable to quantum attacks. It identifies direct cryptographic API calls, records source locations and observed arguments, and checks the policy in the loaded knowledge base (KB). Scans leave the source unchanged. 
Cryptographic vulnerability assessment and management 

A backup can use AES-256 for the data and still depend on RSA to protect the encryption key. An attacker who collects the encrypted backup and wrapped key today could recover the data later with a sufficiently powerful quantum computer. This is the “harvest now, decrypt later” risk. The backup and restore examples show why a review needs to cover both operations. 
For CISOs and application security teams, QLens Community helps answer three questions: 
What needs fixing now? Review policy violations with the service owner. Confirm that the code runs in production, identify the data or trust decision it protects and set a remediation deadline. For example, the community policy flags security uses of MD5 and SHA-1. Both are unsuitable where collision resistance matters. See RFC 6151 and NIST's hash guidance . 
Which systems should migrate first? Review quantum-vulnerable key transport, key agreement and signatures. Prioritize data that must remain confidential for years and devices that will trust a signing key throughout a long service life. Record the systems and partners that must upgrade together. NIST's migration guidance explains how to prioritize a cryptographic inventory. 
How do we verify progress? Track owners, deadlines and approved exceptions in your vulnerability management system. Rescan after changes, compare the evidence and report coverage gaps alongside outstanding findings. 
Compare QLens Community and QLens Pro 

Editions 

Language support 

| Language | Community | Pro |
|---|---|---|
| Python | ✓ | ✓ |
| Go | ✓ | ✓ |
| JavaScript | ✓ | ✓ |
| TypeScript | ✓ | ✓ |
| C / C++ | | ✓ |
| C# | | ✓ |
| Java | | ✓ |
| Kotlin | | ✓ |
| Rust | | ✓ |
| JVM / .NET bytecode | | ✓ | 
Analysis capabilities 

| Capability | Community | Pro |
|---|---|---|
| Direct API detection | ✓ | ✓ |
| Local argument analysis | ✓ | ✓ |
| Local object state tracking | ✓ | ✓ |
| Workspace-wide call graph | | ✓ |
| Cross-function dataflow | | ✓ |
| Cross-file analysis | | ✓ |
| Advanced type inference | | ✓ |
| Dependency summaries | | ✓ |
| Cross-language analysis | | ✓ |
| Binary and container analysis | | ✓ | 
Details 

QLens Community covers local, single-file analysis for Python, Go, JavaScript and TypeScript. QLens Pro expands coverage to C/C++, C#, Java, Kotlin, Rust, JVM bytecode, .NET assemblies, container images and cross-file workspace analysis. Lintel compares repository scans across branches and connects AI coding agents through MCP, while Atrium monitors deployed IT infrastructure and tracks cryptographic migration campaigns. 

| Area | QLens Community ( qlens ) | QLens Pro |
|---|---|---|
| Source languages | Python, Go, JavaScript, TypeScript | Adds C, C++, C#, Java, Kotlin, Rust |
| Scan inputs | Source files and directories | Adds binaries, JVM bytecode, .NET CIL, container images, certificates, config files |
| Analysis scope | Direct API detection, local arguments, local object state | Adds workspace call graph, cross-function/cross-file/cross-language dataflow, compiler indexes, dependency summaries |
| Quantum exposure | Classifies identified algorithms and records uncertainty | Adds migration timelines, risk priorities, agility scores |
| Policy checks | Cryptographic hygiene rules (including MD5 and SHA-1) | Adds TLS, SSH, password storage, key exposure, post-quantum migration policies |
| Reports and exports | QLG JSON/NDJSON, inventory, explain, SARIF 2.1.0, CycloneDX CBOM | Adds combined scans and HTML, Markdown, CSV reports |
| CI gates | Compare scans and block by policy verdict | Adds custom rules and risk-priority deltas |
| Remediation | Manual guidance for supported findings | Adds previewable, verifiable source patches and MCP integration | 
For example, Community identifies the RSA operation that protects a backup key ; when callers are available, Pro also traces how the key moves between functions. 
Build 

Plain Cargo (host toolchain) 

With the pinned toolchain from rust-toolchain.toml , a C toolchain and optional cargo-nextest , build and test directly from the checkout root: 
cargo build --locked --release -p qlens-cli --bin qlens -p qlens-kb-tool --bin xtask
cargo nextest run --locked --workspace
cargo test --locked --workspace --doc
./target/release/qlens --help 
Docker builder (isolated volumes) 

Alternatively, use Docker with Compose, Git and Python 3.15.2 from this checkout. The worktree helper keeps dependencies and outputs in separate Docker volumes for each checkout. 
python3 -IB scripts/worktree.py run --rm builder cargo build --locked --release -p qlens-cli --bin qlens -p qlens-kb-tool --bin xtask
python3 -IB scripts/worktree.py run --rm builder cargo nextest run --locked --workspace
python3 -IB scripts/worktree.py run --rm builder cargo test --locked --workspace --doc
python3 -IB scripts/worktree.py run --rm builder /build/release/qlens --help 
Get the Community knowledge base 

QLens loads its cryptographic definitions and policies separately from the scanner. Choose one of the two paths below. Both use the scanner from the build above. Run the commands in the same Bash session from the qlens repository root. 
Build from source 

Get kaoticon/qlens-kb . Skip the clone if you already have a checkout. Review the revision you intend to trust and adjust the path to the directory containing manifest.yaml . 
git clone https://github.com/kaoticon/qlens-kb.git ../qlens-kb 
For local scans, QLens can read the definitions directly. To also build and check a reproducible schema 1 archive, use the packaging tool built in the Build step. 
Host toolchain: 
KB_SOURCE= " $( cd ../qlens-kb && pwd ) " KB_INPUT= " $KB_SOURCE " KB_ARGS=(--kb-source " $KB_INPUT " )
KB_BUILD= " $( mktemp -d ) " ./target/release/xtask kb-bundle --kb-dir " $KB_SOURCE " --out " $KB_BUILD /base.tar " ./target/release/xtask kb-verify --allow-unsigned " $KB_BUILD /base.tar " 
Docker builder: 
KB_SOURCE= " $( cd ../qlens-kb && pwd ) " KB_INPUT= " $KB_SOURCE " KB_ARGS=(--kb-source /kb)
KB_BUILD= " $( mktemp -d ) " python3 -IB scripts/worktree.py run --rm -T --user " $( id -u ) : $( id -g ) " \
-v " ${KB_SOURCE :? } :/kb:ro " -v " ${KB_BUILD :? } :/out " builder sh -ec ' /build/release/xtask kb-bundle --kb-dir /kb --out /out/base.tar /build/release/xtask kb-verify --allow-unsigned /out/base.tar ' 
The first scan uses --kb-source with this reviewed directory. The archive at $KB_BUILD/base.tar is unsigned. Before deploying it, compare independent builds and approve its complete file hash. See the KB verification guide and local build instructions . 
Download or install a pinned KB 

When available, choose a schema 1 base asset from kaoticon/qlens-kb Releases . Use its HTTPS asset URL in KB_URL . GitHub source archives contain source files. Obtain the approved SHA-256 of the complete base archive through a separate trusted channel. Set QLENS_KB_SHA256 to sha256: followed by the 64 lowercase hexadecimal digits. 
KB_DOWNLOAD= " $( mktemp -d ) " KB_INPUT= " ${KB_DOWNLOAD :? } /base.tar " curl --fail --location --proto ' =https ' --proto-redir ' =https ' --output " $KB_INPUT " " ${KB_URL :? } " 
For a local build , skip the download and set KB_INPUT="$KB_BUILD/base.tar" . Verify the approved file before scanning. 
Host toolchain: 
KB_ARGS=(--kb " $KB_INPUT " --kb-trust pinned --kb-sha256 " ${QLENS_KB_SHA256 :? } " )
./target/release/qlens kb verify " $KB_INPUT " --kb-trust pinned --kb-sha256 " $QLENS_KB_SHA256 " 
Docker builder: 
KB_ARGS=(--kb /kb --kb-trust pinned --kb-sha256 " ${QLENS_KB_SHA256 :? } " )
python3 -IB scripts/worktree.py run --rm -T --user " $( id -u ) : $( id -g ) " -v " $KB_INPUT :/kb:ro " builder \
/build/release/qlens kb verify /kb --kb-trust pinned --kb-sha256 " $QLENS_KB_SHA256 " 
Stop on any error. Each scan checks the same pin again. A file hash supplied alongside the download cannot independently authorize it. The default pinned mode accepts an approved file digest and verifies any signatures present. Explicit QLENS_KB_TRUST=signed requires a keyless Sigstore publisher signature matching QLENS_KB_TRUST_ISSUER / QLENS_KB_TRUST_SUBJECT and also requires an ML-DSA-87 co-signature whenever QLENS_KB_PQ_TRUSTED_KEYS lists SPKI PEM paths. Neither mode permits a partial or invalid signature. 
Operator trust variables read from the process environment ( QLENS_KB_TRUST_ISSUER , QLENS_KB_TRUST_SUBJECT , QLENS_KB_PQ_TRUSTED_KEYS , QLENS_RELEASE_TRUST_ISSUER , QLENS_RELEASE_TRUST_SUBJECT , QLENS_RELEASE_PQ_TRUSTED_KEYS , and QLENS_SIGSTORE_TRUSTED_ROOT ; defaults live in crates/qlens-trust/trust.env ) are documented in .env.example . Inspect active settings with qlens config . 
First scan 

After choosing a KB , write reports outside the checkout. Define run_qlens_community using the same path (host or Docker) you selected above; for Docker, the KB is mounted read-only at /kb and outputs at /out . The examples deliberately include disallowed algorithms, so the final gate should exit with status 1. 
OUTPUTS= " $( mktemp -d ) " # Host toolchain: OUT_DIR= " $OUTPUTS " run_qlens_community () {
./target/release/qlens " $@ " } # Or Docker builder (uncomment to replace the two definitions above): # OUT_DIR=/out # run_qlens_community() { # python3 -IB scripts/worktree.py run --rm -T --user "$(id -u):$(id -g)" \ # -v "${KB_INPUT:?}:/kb:ro" -v "${OUTPUTS:?}:/out" \ # builder /build/release/qlens "$@" # } run_qlens_community kb info " ${KB_ARGS[@]} " run_qlens_community scan examples " ${KB_ARGS[@]} " --out " $OUT_DIR /report.json " run_qlens_community validate --in " $OUT_DIR /report.json " run_qlens_community inventory --in " $OUT_DIR /report.json " run_qlens_community gate --in " $OUT_DIR /report.json " --fail-on disallowed 
Read the findings 

The legacy code intentionally uses weak algorithms. The migration examples illustrate individual protocol changes that require both endpoints to upgrade. 
shor_broken identifies a public-key algorithm that a sufficiently powerful quantum computer could break. For AES, grover_reduced indicates a theoretical speedup in key search. See the UK NCSC analysis of quantum risk to AES . 

| Scenario | Evidence in the report | Decision for the owner |
|---|---|---|
| Backup key transport | RSA-OAEP encryption is shor_broken . | Prioritize archives with long retention periods. Review how existing keys and copies of old backups are protected. |
| Device enrollment | X25519 key agreement is shor_broken . | Plan a coordinated change to the gateway and device handshake. |
| Firmware updates | ECDSA signing and verification are two shor_broken operations. | Plan how deployed devices will accept a new signature scheme before changing the release signer. |
| Snapshot recovery | AES-GCM decryption is grover_reduced . | Check the key length and how the key is protected. This classification alone does not establish a policy violation. |
| Vendor download verification | MD5 and SHA-1 each receive a disallowed verdict. | Replace both digest formats in the authenticated manifest and update the verifier. |
| Updated manifest | SHA-256 replaces both disallowed hashes. | Verify that old manifest formats are rejected and the manifest itself is authenticated. |
| Updated enrollment | The ML-KEM key load is pq_safe . | This describes the identified algorithm. Review the whole protocol, including peer authentication and key derivation. | 
Find quantum exposure in a passing scan 

Scan just the quantum examples . There are no disallowed hygiene violations, while the bundled nist-ir-8547 policy flags quantum-vulnerable usages as needs_review or deprecated , so gate --fail-on disallowed returns 2 ( gate: unknown ). To list the four public-key operations that need migration review, join each usage to its source location with jq on the host. 
run_qlens_community scan examples/quantum " ${KB_ARGS[@]} " --out " $OUT_DIR /quantum.json " run_qlens_community gate --in " $OUT_DIR /quantum.json " --fail-on disallowed
jq -r ' INDEX(.sites[]; .id) as $sites | .usages[] | select(.quantum.status == "shor_broken") | $sites[.site] as $site | [$site.file, $site.range.start.line, .operation, .algorithm.value, .id] | @tsv ' " $OUTPUTS /quantum.json " 
Use an ID from the last column with run_qlens_community explain ID --in "$OUT_DIR/quantum.json" --format json to inspect the evidence. Review diagnostics and unknowns separately. 
Verify a remediation 

Compare the legacy download verifier with the updated version under the same policy. The first scan finds two disallowed digests. The second finds only SHA-256. Check the updated scan directly because a diff gate considers new verdicts. 
run_qlens_community scan examples/legacy/manifest.py " ${KB_ARGS[@]} " --out " $OUT_DIR /before.json " run_qlens_community scan examples/migration/manifest.py " ${KB_ARGS[@]} " --out " $OUT_DIR /after.json " run_qlens_community diff --base " $OUT_DIR /before.json " --head " $OUT_DIR /after.json " --out " $OUT_DIR /changes.json " run_qlens_community gate --in " $OUT_DIR /after.json " --fail-on disallowed 
To scan your own files with the host build, pass the source path directly to scan ; with Docker, mount the source directory read-only and supply its container path to scan . Keep reports outside the scan root and private. They may include file paths, excerpts and identifying evidence. 
Commands and data 

The following commands assume the qlens executable is on your path and KB_SOURCE points to the reviewed checkout . For a pinned archive , set QLENS_KB to its local path, export QLENS_KB , QLENS_KB_TRUST=pinned and QLENS_KB_SHA256 , and omit each --kb-source "$KB_SOURCE" argument. 
Discovery skips hidden paths and symlinks and respects project ignore files. qlens config shows the effective filters and budgets from crates/qlens-driver/scan.env , the test and example rules from crates/qlens-frontend-common/test-paths.env , and which settings the operator overrode. Byte or file limits cause incomplete coverage. The scan ID accounts for these omissions and the effective classification rules. 
qlens kb info --kb-source " $KB_SOURCE " qlens scan examples --kb-source " $KB_SOURCE " --out report.qlg.json
qlens validate --in report.qlg.json
qlens inventory --in report.qlg.json --view calls --format json
qlens convert --in report.qlg.json --format ndjson --out report.ndjson
qlens assess --in report.ndjson --kb-source " $KB_SOURCE " --out assessed.qlg.json
qlens export sarif --in report.qlg.json --out report.sarif.json --loss-report sarif-loss.json
qlens export cbom --in report.qlg.json --out report.cdx.json --loss-report cbom-loss.json
qlens gate --in report.qlg.json --fail-on disallowed 
qlens export <sarif|cbom> accepts a saved scan document ( --in ), writes to standard output unless --out is given, and optionally records conversion loss entries as JSON via --loss-report . sarif emits OASIS SARIF 2.1.0; cbom currently defaults to CycloneDX 1.6 CBOM. 
Every QLens command uses the same process exit codes: 

| Code | Meaning | Produced by |
|---|---|---|
| 0 | Success, or the gate passed | every command |
| 1 | Policy violation at or above the threshold (or unknown with --fail-on-unknown ) | gate , scan --fail-on , policy gate presets |
| 2 | Gate could not decide: unresolved evidence or incomplete coverage | gate , scan --fail-on |
| 3 | Runtime error: I/O, invalid input file, failed verification or internal error | every command |
| 64 | Usage error: invalid arguments or conflicting settings ( EX_USAGE ) | argument parsing and configuration checks | 
--fail-on-unknown maps exit code 2 to 1. To inspect saved evidence for a usage, pass its inventory ID to qlens explain ID --in report.qlg.json . 
For a meaningful diff, scan both revisions with the same tool and KB versions. A site ID depends on the enclosing function, statement shape and the occurrence of that shape within the function. Use the API call’s callee field to identify the invoked function. The site’s symbol names its enclosing function. 
To install an offline copy, set the approved trust mode and digest in the process environment. Use qlens kb import FILE --out LOCAL_FILE with a new destination. Set QLENS_KB to that path and keep the same trust settings. Use qlens kb info to inspect the selected archives, expected and observed digests and signature status. 
An installation that supplies QLENS_KB_PACKAGE can select its managed KB automatically. The package manager supplies the absolute path of a trusted settings file outside the scan target. An explicit source or archive takes precedence. A missing, corrupt or incompatible selection stops the scan. Restore the approved package or select a verified archive explicitly. 
See the scan Action and pre-commit hook for read-only automation, policy gates and offline checks. 
KB packaging 

The base and its optional supplements use KB schema 1 . The base works on its own. A supplement can add documents or extend existing ones. It identifies the publisher, pins its dependencies in order and records the expected hash of each document it extends. 
To package a supplement with xtask on your path, supply the exact base it extends. This example uses the unsigned local build . Set LAYER_SOURCE to the supplement source directory and LAYER_BUNDLE to a new archive path outside the checkout. 
BASE_BUNDLE= " $KB_BUILD /base.tar " xtask kb-bundle --kb-dir " $LAYER_SOURCE " --base " $BASE_BUNDLE " \
--allow-unsigned --out " $LAYER_BUNDLE " 
To check a reviewed supplement, supply the signed base and layer paths, the approved publisher namespace and the independent transport digest. A successful comparison prints [] . Add --export DIRECTORY to write the validated effective documents to a new directory. 
xtask kb-compare --base " $BASE_BUNDLE " --extension " $LAYER_BUNDLE " \
--digest " $LAYER_SHA256 " --namespace " $PUBLISHER " 
Architecture and scope 

See the Architecture documentation for the crate layout and scan pipeline , QLG 1.0 format and knowledge base boundary . 
The frontends parse files and resolve imports. Analysis applies KB models to local calls and records the available evidence. A separate policy evaluator checks the supported rules. Missing models, dynamic values and unsupported inputs can leave coverage incomplete. Review diagnostics before interpreting results. 
QLG 1.0 preserves facts, evidence, assessments and guidance. JSON and ordered NDJSON represent the same report. The scan Action requires separately pinned, verified release assets. See Contributing , Code of Conduct , Security , and NOTICE for contribution, reporting, and third-party schema attribution details. 

About 
QLens Community (qlens) 
Resources 
Readme 
License 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
310 stars 
Watchers 
29 watching 
Forks 
79 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
