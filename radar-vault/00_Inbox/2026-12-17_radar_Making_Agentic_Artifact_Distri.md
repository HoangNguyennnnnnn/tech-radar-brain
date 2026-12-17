---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/making-agentic-artifact-distribution-more-secure-with-verifiable-oci-packaged-skills/
published: "2026-12-15T21:44:47Z"
---

# Making Agentic Artifact Distribution More Secure with Verifiable, OCI-Packaged Skills

> Nguồn: https://developer.nvidia.com/blog/making-agentic-artifact-distribution-more-secure-with-verifiable-oci-packaged-skills/ · 📅 2026-12-15T21:44:47Z

Agentic AI / Generative AI 
Making Agentic Artifact Distribution More Secure with Verifiable, OCI-Packaged Skills 
Dec 16, 2026 
By Shokoufeh Monejzi Kouchak , Nikhil Swaminathan , Moshe Abramovitch , Jason Dudash and Moon Chung 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA publishes verified plugins such as DOCA and FLARE on GitHub, each including a bundle signature, plugin card, and signed benchmark report. 
Enterprises can retrieve versioned skills as signed OCI packages from the NGC Catalog Registry to distribute approved releases through internal registries. 
NVIDIA has open-sourced the Agent Package Specification to enable other registries and agent harnesses to adopt the same secure distribution format. 
A walkthrough demonstrates retrieving the cuOpt Numerical Optimization API skill from NGC, verifying both the OCI package signature and the embedded skill signature, then installing the skill in a coding agent. 
The installed cuOpt skill guides an agent to generate and run a production-planning script that solves a small linear optimization problem and validates all constraints. 
Next Steps 
Try the cuOpt Numerical Optimization API skill in the NGC Catalog by selecting a release and following Get Skill → Agent Assisted or Manual to retrieve, verify, and install it. 
Use verified plugins by following the Plugin Catalog installation instructions to install and verify signed plugins such as NVIDIA DOCA and NVIDIA FLARE. 
Help shape the standard by reviewing and contributing to the Agent Package Specification . 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Every skill or plugin you install changes what your coding agent reads and runs, and it can include executable scripts. Before a team approves one, it needs to know who published it, whether the files match what the publisher signed, and whether developers are installing the exact version that was approved. 
To help teams verify what they install, NVIDIA publishes signed, evaluated plugins such as NVIDIA DOCA and NVIDIA FLARE from the NVIDIA Plugin Catalog on GitHub. Each verified plugin includes a signature for the bundle, a plugin card, and a signed benchmark report. 
For teams that need to distribute approved releases through an internal registry, NVIDIA also publishes selected skills as signed Open Container Initiative (OCI) packages in the NGC Catalog. This walkthrough shows how to retrieve the cuOpt Numerical Optimization API skill from NGC, verify both the package and skill signatures, and install the skill in a coding agent. 
By packaging each skill as a versioned OCI artifact, teams gain a specific, traceable release to review and approve. A single source of truth for these artifacts ensures that only approved skills reach developers’ agents. This walkthrough shows how to retrieve the cuOpt Numerical Optimization API skill from NGC, verify both the package and skill signatures, and install the skill in a coding agent. 
What NVIDIA has shipped 
Verified skills on GitHub 
NVIDIA has built and open-sourced SkillEvaluator to test skills for quality, security, and performance. It powers the validation pipeline for NVIDIA verified skills across NVIDIA software libraries. These skills are evaluated and cryptographically signed for distribution through GitHub , so developers can verify the publisher, review the skill’s measured effect on task results, and confirm that the files they install match the signed release. 
Evaluation provides evidence about a skill’s behavior and quality; signature verification checks publisher identity and content integrity against a trusted NVIDIA signing key or certificate. 
Verified plugins on GitHub 
NVIDIA verified plugins , including DOCA (nvidia-doca) and FLARE (nvidia-nvflare), bundle related skills into a single installation and include a signature for the full bundle, a plugin card, and a signed benchmark report. Developers can follow the catalog’s installation instructions, verify the bundle’s signature, and review its evaluation results. 
To verify a plugin, NVIDIA runs automated checks to validate the plugin structure and metadata and scan bundled components for security risks. Multiple coding agents then perform realistic tasks in isolated sandboxes, with and without the plugin. Runs are scored for security, correctness, discoverability, effectiveness, and efficiency. 
NVIDIA checks the plugin’s files and evaluation results before signing the bundle. Each verified plugin includes a signed benchmark report and a completed plugin card. 
Bringing OCI-based distribution to agentic artifacts 
Enterprises in regulated and air-gapped environments need to distribute approved skills and plugins through internal registries without letting agents access GitHub. NVIDIA is enabling this with OCI-based distribution through the NGC Catalog Registry , its registry for GPU-optimized software. 
The OCI defines open standards widely used to package and distribute container images. NVIDIA is applying those standards to skills, plugins, and other agentic artifacts. Each package contains a specific version of the skill or plugin, including its instructions and any supporting scripts and reference files. 
OCI packaging adds registry-based distribution and artifact-management workflows to the signed skills already available through GitHub. Figure 1, below, shows how the native files are packaged. Publishers can link each release to signatures, evaluation reports, a software bill of materials (SBOM) listing its software components, and Vulnerability Exploitability eXchange (VEX) statements describing whether known vulnerabilities affect it. 
Figure 1. An OCI package preserves native skill or plugin files and adds a manifest, package configuration, and a payload layer 
Teams can review the available evidence before approval and track which release each deployment uses. The NVIDIA registry supports the OCI Referrers API for discovering associated artifacts. Copying an approved release into a customer-controlled registry requires tooling that also transfers its required signatures and verification materials while preserving their relationships to the package. 
In a validated disconnected deployment, platform teams can make approved releases available through an internal registry, control which versions agents install, and review updates before distribution. The environment must also provide the required trust keys, verification tools, agent models, and runtime dependencies locally. Retrieving a skill package from NGC demonstrates the connected installation path; it does not by itself validate this disconnected workflow. 
An open specification for registries and agent harnesses 
To make this distribution approach available beyond NGC, NVIDIA has open-sourced the Agent Package Specification for other registries, marketplaces, and agent harnesses to adopt. The draft specification defines a common format for registries and marketplaces to distribute skills and plugins securely, and for agent harnesses to verify and install them. 
Registry owners and marketplace operators are invited to review the specification, test interoperability, and contribute. The proposed format is intended to help participating registries and compatible agents distribute and verify the same release. 
Retrieve, verify, and use a cuOpt skill from NGC 
Use the cuOpt Numerical Optimization API skill from NGC to generate and run a production-planning script. The problem is intentionally small to illustrate retrieval, verification, installation, and correct cuOpt API usage rather than measure solver performance. 
Prerequisites 
For the Agent Assisted path, use a coding agent that can run local command-line tools. For the Manual path, run the commands in Bash from a new working directory. Before you begin, make sure ORAS, Cosign 2.x, model_signing , curl , jq , shasum , awk , tar , and Node.js with npx are available. 
Installing the skill makes its guidance available to your agent. To run the generated Python example, prepare a separate environment with cuOpt solver version 26.10.1 , a supported NVIDIA GPU and driver, and the required Python dependencies. 
Select and install a verified release 
Open the cuOpt skill in NGC and select a release, such as 26.10.00. Review its description, license, evaluation information, and verification details. The generated Python example runs with cuOpt solver version 26.10.1 . 
Select Get Skill → Agent Assisted, copy the generated instructions, and paste them into your coding agent. The instructions direct the agent to retrieve the selected package using ORAS, check its digest, verify the package signature, extract the payload, and verify the included skill signature before installation. For more detail, see the NGC retrieval and verification guide . 
The two signatures cover different objects: the OCI signature authenticates the package manifest, while the skill signature verifies the included skill content. Stop if either check fails. 
For a manual installation, choose Get Skill → Manual and execute the release-specific commands in order. After both signature checks succeed, the package’s installation command adds the extracted skill to your selected agent. 
Run these commands in Bash from a new working directory. This example uses cuOpt skill release 26.10.00 and Cosign 2.x. 
Verify the cuOpt skill package — Bash 
(
set -euo pipefail

repo=nvcr.io/nvidia/skills/cuopt-numerical-optimization-api
version=26.10.00
digest=sha256:
digest+=df5c1f29aacfab5421dfe3dddac295aee306bbbbd433b38b70ae96c9d77e5a8d
layout=./cuopt-skill

# Download the pinned release and check the local manifest digest.
oras cp --to-oci-layout "$repo@$digest" "$layout:$version"
oras manifest fetch --oci-layout -o manifest.json "$layout:$version"
actual_digest="sha256:$(shasum -a 256 manifest.json | awk '{print $1}')"
if [[ "$actual_digest" != "$digest" ]]; then
printf 'Manifest digest mismatch\n' >&2
exit 1
fi
printf 'Manifest digest matched:\n%s\n' "$actual_digest"

# Verify the package signature before extracting the payload.
key=https://api.ngc.nvidia.com/v2/catalog/containers/public-key
cosign verify --key "$key" --insecure-ignore-tlog=true \
"$repo@$digest" >/dev/null
printf 'OCI package signature verified\n'

layer_digest=$(jq -er '.layers[0].digest' manifest.json)
mkdir extracted
tar -xzf "$layout/blobs/sha256/${layer_digest#sha256:}" -C extracted

# Verify the payload with the NVIDIA Agent root certificate.
curl -fsSL -o nv-agent-root-cert.pem \
https://raw.githubusercontent.com/NVIDIA/skills/main/nv-agent-root-cert.pem
model_signing verify certificate ./extracted/payload \
--signature ./extracted/payload/skill.oms.sig \
--certificate_chain nv-agent-root-cert.pem 

printf 'Embedded skill signature verified\n'
) 
If oras cp returns 401 Unauthorized , retry the verification block from a new working directory with a clean registry configuration. Release 26.10.00 can be pulled without signing in. 
Expected verification output — Text 
Manifest digest matched:
sha256:df5c1f29aacfab5421dfe3dddac295aee306bbbbd433b38b70ae96c9d77e5a8d
OCI package signature verified
Embedded skill signature verified 
Run the installation command only after the verification block succeeds. 
Install the verified skill — Bash 
npx skills add ./extracted/payload --global --copy 
Keep the verified digest and installation location with your project’s setup records. Reload skills or start a new agent session as required by your client. The selected package’s Get Skill instructions provide the complete procedure. 
Use the skill for a small production-planning task 
Give the agent the following task. 
Use the cuOpt Numerical Optimization API skill to write and run a Python production-planning example. 
A workshop produces products A and B. Each unit consumes one machine-hour, and four machine-hours are available. Product A contributes $3 per unit and product B contributes $2 per unit. Demand limits product A to two units. Both products must be produced in whole, nonnegative quantities. 
Maximize total contribution. Report the solver status, production quantities, and objective value, and check that the solution satisfies every constraint. 
Step 1: Review the generated Python model 
Using the cuOpt skill’s guidance, the agent generates a Python script that defines integer production quantities, adds the machine-hour and demand constraints, and maximizes total contribution. The following code excerpt is part of the generated production_planning.py script. It includes the imports and core optimization model; the complete script also includes solver-status handling, result reporting, and constraint checks. 
Generated Python script — excerpt 
from cuopt.linear_programming.problem import Problem, INTEGER, MAXIMIZE
from cuopt.linear_programming.solver_settings import SolverSettings
problem = Problem("WorkshopProduction")
a = problem.addVariable(lb=0, ub=2, vtype=INTEGER, name="A")
b = problem.addVariable(lb=0, vtype=INTEGER, name="B")
problem.addConstraint(a + b <= 4, name="machine_hours")
problem.setObjective(3*a + 2*b, sense=MAXIMIZE)
problem.solve(SolverSettings()) 
Step 2: Run the script and inspect the result 
Run python3 production_planning.py in a supported cuOpt environment. The complete script should report the solver status and validate machine-hour capacity, product A’s demand limit, and whole, nonnegative production quantities before presenting the result. 
Output from the cuOpt run (cuOpt 26.10.1 on an NVIDIA L40S GPU). 
Execution output — Text 
Status : Optimal
Production: A=2, B=2
Objective : $10.00
OK machine_hours (A+B<=4)
OK demand_A (A<=2)
OK A>=0, B>=0
OK A, B integral
OK objective = 3A+2B 
The agent-generated script returns an optimal plan: produce two units each of products A and B for a total contribution of $10. The plan uses all four available machine-hours, respects product A’s demand limit, and satisfies the integer and nonnegativity constraints. cuOpt solves this small example during presolve. 
For separate evaluations comparing agent performance with and without the skill, see the published skill benchmark report . Those results evaluate the skill’s contribution to agent behavior; this small example is a workflow demonstration. 
The same OCI packaging approach can support enterprise distribution beyond NGC. NVIDIA is working with Red Hat and JFrog on ways for teams to review a versioned skill or plugin alongside available signatures, SBOMs, and provenance, then approve the release before making it available to developers’ agents. 
Get started 
Try it: Open the cuOpt Numerical Optimization API skill in the NGC Catalog, select a release, and follow Get Skill → Agent Assisted or Manual to retrieve, verify, and install it. Then run the production-planning example in a prepared cuOpt environment. 
Use verified plugins: Follow the Plugin Catalog installation instructions to install and verify signed plugins such as NVIDIA DOCA and NVIDIA FLARE. 
Help shape the standard: Review and contribute to the Agent Package Specification . 

Discuss (0) 

Tags 

Agentic AI / Generative AI | Developer Tools & Techniques | Trustworthy AI / Cybersecurity | General | cuOpt | DOCA | FLARE | NGC | Intermediate Technical | News | Tutorial | NVIDIA Flare 

About the Authors 

About Shokoufeh Monejzi Kouchak 
Shokoufeh Monjezi Kouchak is a product manager leading NVIDIA's software registry. She focuses on OCI registries and how teams package and distribute software and AI artifacts, working across the ecosystem to make it easier to share and verify AI software across tools and platforms through open standards. She holds a PhD in Computer Engineering from Arizona State University. View all posts by Shokoufeh Monejzi Kouchak 

About Nikhil Swaminathan 
Nikhil Swaminathan leads a product management team improving developer experience and agentic developer tooling at NVIDIA, where he focuses on how developers and agents discover, understand, and adopt NVIDIA’s products. View all posts by Nikhil Swaminathan 

About Moshe Abramovitch 
Moshe Abramovitch is a product leader at NVIDIA, where he provides product leadership for agent resources such as skills, and how they are built, verified, published, and trusted across the developer ecosystem. His work sits at the intersection of agentic AI, developer experience, and the standards that make emerging technology safe to adopt at scale. Before NVIDIA, Moshe was a product leader at AWS and Microsoft, building cloud and developer platform products. He holds an MBA from the Fuqua School of Business at Duke University. View all posts by Moshe Abramovitch 

About Jason Dudash 
Jason Dudash is a technical product manager at NVIDIA focused on the developer experience across NVIDIA’s cloud platforms. He helps product teams make their software and AI models easier for developers to find and use through NVIDIA catalogs, open-source repositories, and cloud services. His technology interests include cloud-native architecture, Kubernetes, and AI-powered developer tools. He holds a B.S. in Computer Engineering and an M.S. in Computer Science from Virginia Tech. View all posts by Jason Dudash 

About Moon Chung 
Moon Chung is a senior product marketing manager at NVIDIA specializing in Enterprise AI. She has previously worked for Meta and Adobe, focusing on product strategy, product development, and go-to-market strategy. Moon holds an MBA degree from Duke University’s Fuqua School of Business. View all posts by Moon Chung 

Comments
