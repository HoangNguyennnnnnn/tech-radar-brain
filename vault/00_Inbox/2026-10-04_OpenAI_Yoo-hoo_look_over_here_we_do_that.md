---
type: web-capture
created: 2026-10-04
tags:
- type/web-capture
status: draft
confidence: low
source: https://www.theregister.com/security/2026/06/23/openai-yoo-hoo-look-over-here-we-do-that-security-stuff-too/5259842
wiki_status: ingested
ingested_at: '2026-11-10'
ingested_hash: 257690df3740a77031d4cadf210734ed52e20a8c
---

# OpenAI: Yoo-hoo, look over here, we do that security stuff too!

> Nguồn: https://www.theregister.com/security/2026/06/23/openai-yoo-hoo-look-over-here-we-do-that-security-stuff-too/5259842

Security 
 
 
 OpenAI: Yoo-hoo, look over here, we do that security stuff too! 
 A plethora of pwn-prevention, including a 'Patch The Planet' pledge 
 Jessica Lyons Jessica Lyons 
 
 
 Published tue 23 Jun 2026 // 00:34 UTC 
 
 
 
 OpenAI announced a flurry of cybersecurity-related AI news on Monday, releasing an improved version of GPT‑5.5‑Cyber, its most advanced vulnerability-finding model, along with an expanded partner program for cybersecurity vendors, an update to its Codex Security scanner⁠, and an initiative to “Patch the Planet” – or at least 30 high-profile open source projects. 
 The announcements come as Anthropic’s Mythos mess keeps getting more complicated , with national security concerns clouding defenders’ abilities to use that AI company’s most advanced models to find and fix vulnerabilities – or perhaps it’s just politics as usual. 
 They also coincide with a general feeling of FUD around AI cyberattacks and the impending vulnpocalype . The Reg’s vultures will keep out collective eyes on all of this. 
 REG AD 
 
 First off: GPT‑5.5‑Cyber. After releasing a preview version of the model to a select group of “trusted defenders,” OpenAI on Monday released an update that it says makes the model even better at finding – and also fixing – bugs in code. 
 REG AD 
 
 “It is our strongest model yet for finding and helping patch software vulnerabilities, while retaining GPT‑5.5’s general-purpose intelligence and ability to work across long, complex tasks,” the AI shop said . “The model can sustain deeper analysis across large codebases: identifying security-relevant components, tracing whether vulnerable code is reachable, validating likely issues in controlled environments, developing and testing patches, and preparing evidence for human review.” 
 MORE CONTEXT 
 OpenAI locks GPT-5.5-Cyber behind velvet rope despite slamming Anthropic for doing exactly that 
 
 UK banks offered access to OpenAI’s GPT-5.5 amid exclusion from Anthropic’s Glasswing expansion 
 
 Feds freaked over Fable 5 after simple 'fix this code' prompt, not jailbreak, says researcher 
 
 OpenAI's agent chained decade-old DoS attacks to crash web servers in seconds 
 
 
 
 OpenAI said it evaluated the update and 5.5 preview using a few different benchmarks: CyberGym, which test how well AI systems can reproduce known vulnerabilities; ExploitGym, which determines how well models can turn known vulnerabilities into working exploits that achieve unauthorized code execution; and SEC-bench Pro, which measures AI systems’ long-horizon vulnerability discovery and proof-of-concept generation capabilities. 
 The updated version 5.5 outperformed the preview model in all three tests, we’re told. 
 On CyberGym, the updated GPT‑5.5‑Cyber reached 85.6 percent success, compared with 81.8 percent for GPT‑5.5. On ExploitGym, it outperformed the earlier model 39.5 percent versus 25.95 percent. And on SEC-bench Pro, GPT‑5.5‑Cyber hit 69.8 percent, compared with 63.1 percent for GPT‑5.5. 
 Plus, OpenAI assures everyone that it’s had “ongoing dialogue” with the US government, including about its latest model plus upcoming releases, so hopefully that insulates the company against any surprise export controls. 
 OpenAI also expanded its partner program. The OpenAI Daybreak Cyber Partner Program currently has about 30 security-vendor and service-provider partners, and only these select firms get to use the updated GPT‑5.5‑Cyber model. OpenAI says it plans to add more organizations to the elite group “in the coming months.” 
 FOSS flaw-finding 
 Also on Monday, OpenAI announced Patch the Planet , an initiative to help open source project maintainers find and patch vulnerabilities. This initiative, co-founded with Trail of Bits and launched in collaboration with HackerOne and AI-powered bug hunting outfit Calif, provides participating open source projects with ChatGPT Pro, conditional access to its Codex Security scanner, and API credits for core development, maintainer automation, and release workflows. 
 REG AD 
 
 “Maintainers define their priorities, preferences, and established disclosure processes,” according to OpenAI. “Patch the Planet security researchers then manage the work end to end - validating and deduplicating both vulnerabilities and patches before they reach maintainers, significantly reducing the burden on maintainers and speeding up remediation.” 
 Trail of Bits reports that in the first week alone, Patch the Planet uncovered hundreds of bugs , and generated 64 pull requests with 51 issues filed across 19 projects. 
 The 19 projects Patch the Planet assists includes cURL, NATS, pyca, Sigstore, aiohttp, the Go project, freenginx, Python and python.org, urllib3, PyPI, SimpleX, Valkey, and RustCrypto. 
 More than 30 projects have joined so far, and project maintainers can apply to join the initiative. 
 Some of the initiative’s highlights from the week include using GPT-5.5-Cyber to build a full-scale fuzzing lab in under a day – an effort we’re told would have take human fuzzing experts two or three weeks to do manually. 
 Patch the Planet also used Codex to build a CVE variant analysis pipeline. This also took less than a day to complete. 
 Speaking of Codex: OpenAI on Monday released a Codex Security plugin⁠ that the company says “enables out-of-the-box defensive security workflows,” allowing developers to integrate Codex into their workflows and CI/CD pipelines. 
 The scanner, which was released as a research preview in March, has so far scanned more than 30 million commits across more than 30,000 codebases, according to OpenAI. Of these, human reviewers have manually marked about 70,000 findings as fixed, and AIs have auto-determined that more than 500,000 findings are fixed. 
 REG AD 
 
 In addition to performing automated scans and reviewing code changes, the new plugin can “triage and validate existing findings from scanners, advisories, bug-bounty reports, or ticketing systems, then automate patch generation at scale to quickly close a backlog of vulnerabilities,” OpenAI said. 
 After it completes a scan, the AI coding agent can export reports to existing vulnerability management systems or integrate into tools with SARIF files and CodeQL queries. “The plugin makes these capabilities much more accessible to support automated pipelines with Codex CLI or integrate into developer workflows in the Codex app,” according to OpenAI. ® 
 
 ai and ml ai open source security openai 
 
 
 
 REG AD 
 
 
 
 
 
 
 
 
 
 Clever database, but can it run Doom? 
 Reg hack learns the meaning of 'Be careful what you wish for' 
 
 
 
 
 Palantir's fondness for French food cooked up tech's latest fad – forward-deployed engineers 
 Embedded consultants who get you up to speed on new tech in a hurry aren’t new, but they meet the AI moment 
 
 
 
 
 The VMware exit is a protection upgrade 
 PARTNER CONTENT: VergeIO says an exit is also an opportunity 
 
 
 
 
 
 
 Google hearts Apple's Swift so much it's pumping out server-side support 
 After a decade of false starts, Swift is showing backend appeal 
 
 
 
 
 
 OpenAI apes AWS Marketplace while Anthropic remains stubbornly Microsoftian 
 By including Baseten in its marketplace, OpenAI signals it wants its models to win on the merits, not through coercion 
 
 
 
 
 Shut up and take our money: Amazon plows $1B+ into quashing datacenter dissent 
 Thou shalt love the datacenter! Verily, thou shalt rejoice in the house of the datacenter! 
 
 
 
 TOP STORIES 
 
 AI models keep posting screenshots showing sensitive data from inside tech companies 
 
 
 
 Astronomer watches Starlink satellites sinking to build a ‘planetary barometer’ 
 
 
 
 Stanford prof is beating the drum for a new protocol to replace TCP 
 
 
 EXCLUSIVE 
 Microsoft tells nonprofits their deleted M365 data isn't coming back 
 
 
 
 Google ending ChromeOS support two years early 
 
 
 
 Microsoft makes Windows settings backup the default in 26H2 
 
 
 
 
 
 AI 
 Anthropic's super bug-hunting model Mythos is hardcore good at math, as latest vuln under attack shows 
 Exploitation attempts came from China-hosted IP, VulnCheck researcher says 
 
 
 Power approval set to delay Oracle's Wisconsin AI datacenter 
 Grid connection awaits regulatory approval, putting planned 2027 customer delivery at risk 
 
 
 Nvidia debuts $4,999 DGX Spark with half the RAM and storage, amid memory crunch 
 Meanwhile 128 GB version jumps to $6,950, nearly 75% above its launch price 
 
 
 Pi coding agent pulls a 180 and adds MCP support 
 To maintain minimalism, a new harness layer has been folded into a separate component 
 
 
 Stanford prof is beating the drum for a new protocol to replace TCP 
 Homa is a rethink of networks for the AI age 
 
 
 
 
 Infosec 
 Security 
 Russians are posing as Signal support to launch phishing attacks 
 PLUS: US takes down Iranian propaganda sites; Marketing company asks 'Why Do We Have Your Information?' And more! 
 
 
 Security 
 Microsoft patches failed to fix on-prem SharePoint, which is now under zero-day attack 
 PLUS: China upgrades smartphone surveillance tools; Ring eases anti-snooping stance; and more 
 
 
 Black Hat and DEF CON 
 DEF CON Franklin project enlists hackers to harden critical infrastructure 
 Voting village reports have been so successful, says Jeff Moss, that the whole of DEF CON will now be included 
 
 
 Security 
 EQT buys majority share in Swiss cybersecurity biz Acronis 
 Went at equivalent of $3.5B+ valuation for entire firm, though portion sold not specified 
 
 
 Malware Month 
 Ten years since the first corp ransomware, Mikko Hyppönen sees no end in sight 
 On the plus side, infosec's a good bet for a long, stable career 
 
 
 
 
 FOSS 
 Firefox 157: Could bold new look be just what Mozilla needs?* 
 Yet another new version of Firefox, with a significant reskin 
 
 
 KDE turns 30 and someone's brought an AI-native desktop proposal 
 Akademy talk imagines Plasma assembling itself around a personal model of each user 
 
 
 Shopify extends lifeline to Tailwind as vibe coding erodes web dev platform's bottom line 
 Acquisition gives open source CSS framework 'a stable long-term home' 
 
 
 Switzerland tests a FOSS escape route from Microsoft 365 
 Swiss Army sticks a knife in American cloud apps with its own FOSS push 
 
 
 Feel peak Windows was 7? You might like Kumander Linux 
 Debian and Xfce – solid, sensible choices – with a pretty skin 
 
 
 Canonical shuttering some of its legacy chat channels 
 The Ubuntu Pastebin went in June, IRC gets demoted next