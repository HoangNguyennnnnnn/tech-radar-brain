---
confidence: low
created: 2026-08-29
published: Fri, 28 Aug 2026 15:58:46 +0000
source: https://anil.recoil.org/notes/rumour-is-the-exploit
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Just the rumour of a bug is enough to find an exploit these days

> Nguồn: https://anil.recoil.org/notes/rumour-is-the-exploit · 📅 Fri, 28 Aug 2026 15:58:46 +0000

Anil Madhavapeddy https://anil.recoil.org/notes/rumour-is-the-exploit 10.59350/tngsm-6rx23 image I released a security fix for OCaml's cohttp 6.3.0 today, fixing a path traversal issue .
The patch itself was straightforward and in normal times, the security procedure would have been to fix it privately, inform affected users, and then issue a public advisory. This time around though, I noticed probes in my live webserver logs with the exact bug pattern just minutes after opening the PR to fix the issue . 
What's worse, I found I could use my own agents to find the exploit just by knowing roughly what it was about and so could have been exploiting it well before the public patch was available!
Given that just the rumour of a security issue seems enough to give attackers enough info to find new exploits, we're going to need to change the way we deal with security responses in open source. 
1 The rumour of a bug is all new agentic exploit systems need 
This particular report arrived privately on a Slack channel via Jane Street last week, and was itself found via Claude Fable. That compresses all timelines considerably... 
1.1 The timeline of a modern security report 
Before examining the patch in detail, I pointed my own Claude at the affected code to see what else was lurking (asking it to investigate path normalisation issues). Fable frustratingly refused outright due to its security block since I don't have access to Glasswing , but DeepSeek V4 Pro obliged me and independently turned up several related issues. My agent also trivially created an exploit to probe a local live server in under a minute. 
After some back and forth with the bug reporter about possible fixes, I quietly opened cohttp#1145 publicly to get more eyes on it. This normally takes a few days and a release within a week or two is reasonable. Within about ten minutes (!) this website was fielding probes for percent-encoded traversal sequences, indicating that automated watchers are keeping an eye on public repositories. 
If it took me just a minute to create my own exploit locally, then ten minutes actually seems quite long for an automated attack window to start! A determined attacker who is monitoring package repositories could easily be exploiting them within seconds. 
1.2 Security embargoes are no longer effective 
Conventional security process involves embargoing the bug, and assumes that secrecy of the details protects users. However, all an agent needs today is a broad direction to search in, and it can do its own research. Fang et al. found that when given a CVE description, their GPT-4 agent exploited 87% of a 15-vulnerability benchmark, and without the description, just 7%. 
Two years on, the mean time to exploit is -7 days. In other words, exploitation now precedes the patch! That same metric looks to be around 63 days in 2018-19, and crossed zero in 2024. A quick search finds lots of other similar cases these days... marimo's CVE-2026-39987 went from advisory to first exploitation attempt in 9 hours, even with no public proof-of-concept in existence. Langflow's CVE-2026-33017 took 20 hours. We seem to have crossed the rubicon for automated exploit generation... 
The state of LLM exploitation in 2026 (source: Vulncheck) 
2 Are the bugonomics against OSS maintainers now? 
It looks to me like our security processes need to invert somewhat, since just one
person searching for the issue class (this could be a mailing list question, an odd
commit in an orphan branch, or a context leak) is sufficient to alert someone
else's agent and let them get exploit code. This is wild. 
A May 2026 paper coined the term " bugonomics "
and argues that the bottleneck has moved to "defender remediation throughput". LLMs are merrily
generating exploits, but our ability to defend against them isn't necessarily
improving as maintainer validation, triage and release rates stay flat. This unfortunately
matches the view from my OSS maintainer's chair: 
The question is not whether frontier models, open-weight models, or program
analysis "win". The question is how to orchestrate them so that scarce
validation, prioritization, and release capacity goes toward durable fixes
rather than mechanical search and report drafting. A central defender
opportunity is technical debt remediation: semantics-grounded, tool-verified,
model-assisted workflows that help maintainers find, validate, prioritize,
and fix security-relevant defects before they become tomorrow’s exploited
vulnerabilities. -- Demystifying the Mythos or Disrupting Bugonomics? , Pesoli et al, 2026 
And why are maintainer capabilities staying flat? Well, not having access
to frontier agents like Mythos is an obvious one, but also that the engineering of a
security patch that doesn't cause any regressions is just fundamentally more work. 
3 So what the hell can we do about this? 
We clearly need to adapt fairly quickly. I don't think the current manual
triage process should disappear, but I have seen an unsustainable surge of activity since Fable
came out. We are only just beginning to get a handle on how much of the
incoming firehose is machine-generated, but it's obviously a lot. 
The big engineering shops (like Google) have been building microupdates directly into
their software to
ensure that fixes directly reach users as a priority over (e.g.) being fixed in the
Chrome code repository. We don't really have that kind of luxury in
Docker or OCaml, as we don't control the endpoints our software is used in.
Aside from Docker Desktop , downstream distributions quite
rightly repackage OSS on their own timescales and terms. 
For smaller projects like OCaml, just gaining access to the frontier models is a struggle. The Western models have security guards in place which mean that we can't use the commercially available ones. Project Glasswing has expanded to 150 organisations across 15 countries including critical infrastructure operators, cloud and financial providers, the Linux Foundation, but 'mom and pop' maintainers still don't have access. I was ambivalent back in April whether this is harmful, but it's pretty obvious today that it's turning out pretty terribly. 
3.1 Super sekrit private patch development 
The first remediation is to develop the fixes somewhere really private out of the reach of AI. GitHub's temporary private forks nominally do this, but it doesn't work hugely well for us. 
First, GitHub restricts it "to keep information about vulnerabilities secure, integrations, including CI, cannot access temporary private forks" which immediately disconnects the maintainer from the lifeblood of our CI results. Secondly, only a single PR can merge into the fork, which doesn't work well for issues that often span a few repositories. Reviewers also have to be enrolled one at a time by an admin, and in open-source land reviewers are kind of drive-by depending on who is available (especially in August!). 
More broadly though, this plugs the wrong leak. The patch staying secret isn't
nearly as important as ensuring the description about the issue reaches
exactly the right people with no leakage to attackers. 
We don't have robust discussion infrastructure available within OSS as it's
spread through various end-to-end encrypted ones (we use Matrix) but also shared
infrastructure like Discord or Slack which are extremely leaky. We do need
some sort of web-of-trust to distinguish the
good guys from the bad in a particular project context. 
3.2 No embargoes, just ship continuously 
Another thing we could do is to rapidly fix issues in public, ship
continuously, and improve the release path via better automation. 
Bigger projects like Chrome show this is possible via weekly security updates , two releases per week (!), and dynamic patching that swaps background processes for updated binaries without a restart. This isn't entirely new technology; I looked into integrating live ksplice Linux patching with Xen 15+ years ago. The Linux kernel also ships fixes as soon as possible, deferring at most seven days and exceptionally fourteen. 
However, software packaging is our primary obstacle. Chrome has a relatively easy job of shipping one binary artefact, but OSS is often a bunch of libraries that are then embedded in a variety of downstream products.
So to do this, we'll need: 
much better cross-ecosystem package management to discover where disparate libraries are eventually embedded. Ryan Gibb will talk about this at ICFP next week! 
better scanning tools to help with triage; Andrew Nesbitt has been doing just this with Scrutineer over the past few months. Thomas Gazagnaire and I have been discussing trying this out for our OCaml code, subject to getting access to a reasonable frontier model without security blocks. 
more robust quality control infra without any false positives that works across the spectrum of supported platforms. While it's relatively easy to run CI on Linux, it's a different story on OpenBSD , FreeBSD , macOS , and some architectures like RISC-V 
3.3 Proactive protection at the protocol layer 
I've also been having more radical thoughts about how we could slam in protections dynamically to protect endpoints using our libraries.
If we just accept that upstream patch fixes will always trail an exploit, then we must put something faster to get ahead. 
For example, this cohttp bug fixed today has a simple mitigation: just normalise percent-encoded path separators in the request URL. This rule was implementable the minute the report arrived, and also deployable while the full fix went through review, testing and packaging. Virtual patching is routine on cloud infrastructure these days; Cloudflare deployed managed rules to plug Log4shell back in 2021. 
But open source lacks a distribution mechanism for such rules outside of a commercial CDN. That's what the antibotty network idea from our internet ecology paper is trying to plug via more software diversity around the global Internet. How can we have local, fast-propagating defences that hear about a vulnerability and act on their immediate infrastructure within seconds? 

4 Some research followups 
I think we'll need some combination of all three options in the short-term. A lightweight web-of-trust for OSS contributors (like the venerable Advogato used to be ), as well as more focus on OSS packaging and continuous rollout and triage mechanisms that don't overwhelm our precious human contributors. 
I've also posted a couple of new MPhil research ideas for anyone incoming to Cambridge next month and is looking for a project. 
" An antibotty defensive testbed to protect network services " puts a MirageOS gateway in front of a home network, and investigates whether a set of mitigation rules can be made trustworthy enough to deploy automatically. There's a fun capture-the-flag game we could play by giving the same rumour to an attacking agent and a defending one and seeing
which one gets there first. 
" Compiling Lean specifications into OxCaml enforcement automata " defines what a library is permitted to do across filesystem, parser and network layers using Dijkstra monads . This would compiles that Lean specification into an OxCaml automaton that enforces it at runtime. It's a modern spin on the statecall automata I built during my PhD. 
And if anyone from Project Glasswing is listening, team OCaml could use access now :-) 
(The cohttp fix was not a solo effort. Sapphire Livingstone found and reported the issue, guided the fix and co-developed the remediation; Michael Dales , Török Edwin and Patrick Ferris reviewed the patch; Hannes Mehnert coordinated the advisory; and Thomas Gazagnaire has been thinking through the wider triage problem. Thank you all! The bugonomics may be against us, but we will crest this hump.) 
References 
DOI 10.59350/tngsm-6rx23 
1. Anil Madhavapeddy et al. (2025). Functional Networking for Millions of Docker Desktops . doi:10.1145/3747525 
2. Anil Madhavapeddy (2026). Language integrated LLMs as an OCaml function . doi:10.59350/61cdd-r5a25 
3. Anil Madhavapeddy et al. (2025). Steps towards an Ecology for the Internet . Association for Computing Machinery . doi:10.1145/3744169.3744180 
4. Anil Madhavapeddy et al. (2026). A Decade of Docker Containers . doi:10.1145/3761803 
5. Anil Madhavapeddy (2026). Rewilding the Web: my workshop report from Edinburgh . doi:10.59350/g40yy-ks003 
6. Anil Madhavapeddy (2026). The Internet needs an antibotty immune system, stat . doi:10.59350/snnnf-asc02 
7. Anil Madhavapeddy (2009). Combining Static Model Checking with Dynamic Enforcement Using the Statecall Policy Language . Springer . doi:10.1007/978-3-642-10373-5_23 
8. Ryan T. Gibb et al. (2026). Package Managers à la Carte: A Formal Model of Dependency Resolution . doi:10.1145/3828699 
9. Richard Fang et al. (2024). LLM Agents can Autonomously Exploit One-day Vulnerabilities . arXiv . doi:10.48550/arXiv.2404.08144 
10. Alfredo Pesoli et al. (2026). Demystifying the Mythos or Disrupting Bugonomics? From Zero-Day Asymmetry to Defender Remediation Throughput . arXiv . doi:10.48550/arXiv.2605.24632 

Thread 

Was software just always too complex for humans? 22 Nov 2026 
.plan-26-43: Wireguard meshes over troubled water 25 Oct 2026 
.plan-26-40: A whole new world (of wall-to-wall Tessera embeddings) 4 Oct 2026 
.plan-26-37: The humans aren't dead, the humans are ahead 13 Sep 2026 
Hitting a NERVE with attacks on AI-powered brain-computer interfaces 11 Sep 2026 
Open MPhil/Part II student projects for 2026-2027 9 Sep 2026 
FPL Reading: 1 September 2026 FP Launchpad 1 Sep 2026 
Security scanning my own code with Scrutineer and local coding models 31 Aug 2026 
.plan-26-35: All I want for Tesseramas is (GP)U 30 Aug 2026 
AN This Week in Package Management: 29 August 2026 Andrew Nesbitt 29 Aug 2026 
.plan-26-34: Am I human or am I antibotty 23 Aug 2026 
An antibotty defensive testbed to protect network services 1 Aug 2026 
Just a rumour of a bug is enough to find a security exploit these days 22 Aug 2026 
.plan-26-33: Zarro rides out and evidence papers pour in 16 Aug 2026 
Compiling Lean specifications into OxCaml enforcement automata 1 Aug 2026 
Corrupt copies on the OpenBSD CI worker Mark Elvers 30 Jun 2026 
FreeBSD git-daemon leak Mark Elvers 24 Jun 2026 
Emulating RISC-V workers when the hardware goes away Mark Elvers 3 Jun 2026 
Voluntary AI disclosure proposal for OCaml: update 1 14 May 2026 
Attempting overlayfs with macFuse Mark Elvers 6 Oct 2025 
Modularizing Reasoning about AI Capabilities via Abstract Dijkstra Monads 1 Sep 2024 
Show 13 more Show fewer 
Socials 
175 

E Edwin Török 9 Sep 2026 4 comments · 3 likes Notifications for security issues - what would you like to see? Notifications for security issues - what would you like to see? 
Currently the following mechanisms exist for getting notifications about security issues once a fix is available: 
Advisory list on osv.dev for opam packages 
A CSV file with all security advisories ids for opam packages 
A mailing list for announcements 
According to the speed of update deployment is key these days, so to better understand how useful the advisories in its current form are it’d be useful to know: 
Do you use an OCaml application in production (including distributing it to your users)? 
How much time do you usually need from receiving the security advisory to deploying a fixed version? 
Would a pre-notification of security issues be useful to you to better prepare for updating? (e.g. some projects like OpenSSL announce ahead of time when the next security release is scheduled for high impact issues) 

A Andrii Sultanov 11 Sep 2026 2 replies Thanks to the security team for the work you have been doing so far! I’ve found the reports to be really well-structured, which allows us to quickly determine… Thanks to the security team for the work you have been doing so far! I’ve found the reports to be really well-structured, which allows us to quickly determine if we are vulnerable (especially when combined with ‘opam audit’). ‘affected_bindings’ are a great help in particular, when it’s available. 
I am one of the maintainers of the Xapi Project ( Xapi Project · GitHub ), an OCaml control plane for the Xen hypervisor that’s part of Citrix and XCP-ng hypervisor products. 
I’m not sure an open pre-notification (just a notice of an upcoming security fix without any patches etc.) would be of much help - and given Anil’s arguments could easily provide additional time for attackers to scan recent activity of security team members (which repositories have been accidentally forked in public, which packages have had sudden activity bursts etc.) to find the bug ahead of time. 
OpenSSL also pre-discloses high-severity issues to some organizations ahead of time (with details and patches). Is this an option that the security team is open to? I understand it will be much more difficult to determine list membership in our case when compared to OpenSSL. 
We have not been vulnerable to any issues so far, so I can’t be certain as to the fix rollout timeline, but while we could package a fix on the same day, tests will take more time. If we were vulnerable to yesterday’s (Thursday the 10th of September) issues, for example, we would not be able to release a fix this week. Could I suggest a simple measure of coordinating issue disclosures to be on Tuesdays (as is standard practice with “Patch Tuesdays”)? 

Show the whole comment Show less 
H Hannes Mehnert 11 Sep 2026 1 reply Thanks for your reply. Indeed a pre-disclosure mailing list is an interesting idea, but the question remains who’ll be on that list? Maybe an easy solution wo… Thanks for your reply. Indeed a pre-disclosure mailing list is an interesting idea, but the question remains who’ll be on that list? Maybe an easy solution would be “all OCSF sponsors are invited to join” - but then this pre-release list is the OCaml Security Team. 
About patch Tuesdays. We’ll try to stick to these. Sometimes we’re not in control of publishing the fixed packages, but just the advisories. So, if package Y is released on a Wednesday, should we wait until next Tuesday with the advisory? 

E Edwin Török 15 Sep 2026 hannes: So, if package Y is released on a Wednesday, should we wait until next Tuesday with the advisory? lastgenius: Could I suggest a simple measure of coordi… hannes: 
So, if package Y is released on a Wednesday, should we wait until next Tuesday with the advisory? 
lastgenius: Could I suggest a simple measure of coordinating issue disclosures to be on Tuesdays (as is standard practice with “Patch Tuesdays”)? 
IIUC disclosure here referred to either the advisory, or the public patch (whichever is first). From a downstream distribution’s point of view delaying just the advisory wouldn’t help, because attackers would then have a head start (well it depends how much additional information the advisory has that cannot be inferred from the patch and surrounding code alone). 

Show the whole comment Show less 

B Brian Ward 11 Sep 2026 Perhaps counter-intuitively, a practice I have found very useful to my own triaging of vulnerabilities in dependencies is a “no need to update if…” sectio… Perhaps counter-intuitively, a practice I have found very useful to my own triaging of vulnerabilities in dependencies is a “no need to update if…” section. Obviously in an ideal world everyone would update their insecure dependencies as promptly as possible, but it is worth recognizing that there is a lot of alarm fatigue for downstream developers. By stating something like “There is no need to update if you do not call function xyz with abc argument”, it makes it much easier to pay attention to the situations in which I do need to take action, and I find this negative phrasing easier to follow than the examples of exploits that often accompany CVEs. 

Show the whole comment Show less 
Reply on Discourse 

P pushcx 28 Aug 2026 19 comments · 40 points Just a rumour of a bug is enough to find a security exploit these days Just a rumour of a bug is enough to find a security exploit these days 

P pushcx 28 Aug 2026 7 replies I quietly opened cohttp#1145 publicly to get more eyes⁠ on it... Within about ten minutes (!) this website was fielding probes for percent-encoded traversal s… I quietly opened cohttp#1145 publicly to get more eyes⁠ on it... Within about ten minutes (!) this website was fielding probes for percent-encoded traversal sequences 
This caught my eye as it nearly meets a prediction I made . 

F freddyb 29 Aug 2026 1 reply A lot of people in the industry agree. I think the website https://zerodayclock.com/ was announced at the unprompted conf in February this year? A lot of people in the industry agree. I think the website https://zerodayclock.com/ was announced at the unprompted conf in February this year? 

A avsm 29 Aug 2026 Oh that's a (depressingly) cool graph! I wonder if there's sufficient metadata in the CVE database to partition the zero days by programming language mix as wel… Oh that's a (depressingly) cool graph! I wonder if there's sufficient metadata in the CVE database to partition the zero days by programming language mix as well (or indeed, by other dimensions about the project such as dependency graph depth). 

M mw 29 Aug 2026 4 replies How did you make the link to the text? I understand mechanically, I'm asking from a usage perspective. Copy/paste text into the text= url hash? Did you copy or … How did you make the link to the text? I understand mechanically, I'm asking from a usage perspective. Copy/paste text into the text= url hash? Did you copy or hand write the comment permalink? Is there a browser feature that just does this? 

P pushcx 29 Aug 2026 2 replies Select, right click, "Copy Link to Highlight". I used to have an extension for this but it now ships in firefox . I think I had to enable dom.text_fragments.ena… Select, right click, "Copy Link to Highlight". I used to have an extension for this but it now ships in firefox . I think I had to enable dom.text_fragments.enabled in about:config . 
Along these lines, display anchors is a very handy extension. 

S strugee 29 Aug 2026 1 reply I think I had to enable dom.text_fragments.enabled in about:config. The feature is on by default for me without having touched about:config , but I'm running a … I think I had to enable dom.text_fragments.enabled in about:config. 
The feature is on by default for me without having touched about:config , but I'm running a (recent) Firefox Nightly. 

J Johz 29 Aug 2026 It was on for me without fiddling with configuration at all in stock (but latest?) Firefox. It was on for me without fiddling with configuration at all in stock (but latest?) Firefox. 

A apromixately 29 Aug 2026 u make the link t Select, context menu > Copy Link to Highlight (in Firefox) u make the link t 
Select, context menu > Copy Link to Highlight (in Firefox) 

A apromixately 29 Aug 2026 2 replies 3.1 Super sekrit private patch development The text in this section is a bit odd. I think this is a reasonable strategy and the only arguments against it seem t… 3.1 Super sekrit private patch development 
The text in this section is a bit odd. I think this is a reasonable strategy and the only arguments against it seem to be 
inconvenience because it's not well supported in the tooling now and 
that it's difficult to decide who should get access in an open source world, but I don't see how that is different from the initial advisory. 

A avsm 29 Aug 2026 1 reply (author here) Both of those points are big blockers in reality. If GitHub has a sucky private repo feature, then the only option is to move away to a different … (author here) Both of those points are big blockers in reality. 
If GitHub has a sucky private repo feature, then the only option is to move away to a different provider. But shifting CI and repo metadata is a very, very big cost for most projects. 
And it was totally broken for the old advisory mechanism as well! Why should security issues get a completely separate workflow from every other task in a project? The answer used to be because they were relatively rare and high impact. Nowadays, security issues are a dime a dozen and we're all getting overwhelmed with reports about them. Something's got to change. 

Show the whole comment Show less 
A apromixately 29 Aug 2026 I agree that something has to change, I just thought maybe the thing to change is to support this workflow. If public work leads to exploits, what options do yo… I agree that something has to change, I just thought maybe the thing to change is to support this workflow. 
If public work leads to exploits, what options do you have but to work in private? 

S Student 29 Aug 2026 6 replies One thing that occurs to me is that as soon as a security patch is released attackers should probably analyse the patched version for new exploits, and the next… One thing that occurs to me is that as soon as a security patch is released attackers should probably analyse the patched version for new exploits, and the next regular release, because clearly it’s a project that let through one exploit and only fixed that specific one. I imagine I’m not the first to think this. 

A addison 29 Aug 2026 5 replies Yes, this is called patch diffing and is quite common for vulnerability research of closed-source programs. Useful for building n-day exploits, but this new exp… Yes, this is called patch diffing and is quite common for vulnerability research of closed-source programs. Useful for building n-day exploits, but this new exploit timeline massively disfavours OSS. I kind of hope that we see more aggressive sandboxing and mitigations in the future as a response, because clearly patching isn't enough. 

S Student 29 Aug 2026 4 replies In theory kubernetes should provide most of what is needed - most processes should be capable of being locked down to talk to only exactly what they need to tal… In theory kubernetes should provide most of what is needed - most processes should be capable of being locked down to talk to only exactly what they need to talk to. From what little I’ve seen the tooling to easily define the horizons of the little world of each pod isn’t really there. 

A apromixately 29 Aug 2026 3 replies Yes, but there is a lot of wouldacouldashoulda. certainly, sandboxing by app is much better on mobile and desktop is just dragging its feet certainly Docker cou… Yes, but there is a lot of wouldacouldashoulda. 
certainly, sandboxing by app is much better on mobile and desktop is just dragging its feet 
certainly Docker could actually provide decent security (and should) 
certainly everybody should be using programming languages that make it harder to make mistakes 
... 
but here we are, with software which has easily exploitable memory errors, not enough defense in depth, operating systems that don't even understand what an app or a publisher is and just deal with processes, container solutions which don't properly contain things ... 
work to do...let's fire all the people and wait for AI to do it! 

Show the whole comment Show less 
K k749gtnc9l3w 29 Aug 2026 2 replies Defense in depth wise, I think there is a scary split. On desktop, you can spend like a couple of weeks learning the concepts and tooling and end up with a pers… Defense in depth wise, I think there is a scary split. 
On desktop, you can spend like a couple of weeks learning the concepts and tooling and end up with a personal, command-line-competence-dependent setup which uses Firejail-class isolation, treats things that mobile won't let you have as trivial table stakes, probably doesn't lack much compared to mobile, etc. Maybe you spend a couple of weeks of work over a couple years. 
Or one can try to do GUI-manageable and user-friendly things, that ends up needing many person-years to get to usability, and is pretty bad at half-measures. All that I see tells me it is a literal two-decimal-orders-of-magnitude difference in effort, and it looks like there is enough design and compatibility and spec negotiation work that you cannot really shave even one full decimal order of magnitude even if you can magically instantly search all the literature in the world or materialise precise implementations of requirements with reasonable-ish choices of unspecified part. 
And of course one-week-setups suffer from Lisp curse — they are easy enough and personalised enough that they often stay very personal tools, even if published. Although this also means that they have quirks where you cannot just use standard Docker exploits or whatever. Nobody promised that breaking out of Firejail leaves you under a UID which can write the main user's .ssh , you still need to do full LPE outside. 
(Myself, I ended up using nsjail for stuff like Firefox or LibreOffice, although I am optimistic enough about better languages that I run HTML muncher in Common Lisp without carefully jailing it. I did recently panic and make sure running curl jailed is slightly more comfortable to make myself stop running it unjailed. Maybe it's time to use microVMs… Speaking of Lisp curse, my version of setting up nsjail does coordinate some of the work in Common Lisp.) 

Show the whole comment Show less 
A apromixately 29 Aug 2026 1 reply Right, but solutions that only work for experts don't solve the problem which applies to everyone. Right, but solutions that only work for experts don't solve the problem which applies to everyone. 

K k749gtnc9l3w 29 Aug 2026 Worse, the gap kind of makes the universal part of the problem harder , because there is no ladder to climb. Solving a problem you have better does not lead to … Worse, the gap kind of makes the universal part of the problem harder , because there is no ladder to climb. Solving a problem you have better does not lead to the point where pushing for the general solution finally feels feasible, it just leads to the point where the problem is solved as good as the available components allow. Now what. 
Although I guess some companies have the theoretical option to go back, where having a computer connected simultaneously to the Internet and the local net with non-public data was limited to experts (and higher-ups on systems individually monitored by experts)? 
Looking at «expert» solutions highlights, though, just how many glaring omissions the mobile isolation solutions have, compared to any competent-user-assuming solution. 
ETA: but Kubernetes providing decent security is also an expert solution anyway. 

Show the whole comment Show less 

B bediger4000 29 Aug 2026 Why is the rumor even necessary? Can't some nation-state hacker with a budget turn a model loose on a code base (Apache portable runtime comes to mind) and reap… Why is the rumor even necessary? Can't some nation-state hacker with a budget turn a model loose on a code base (Apache portable runtime comes to mind) and reap the benefits? 

Reply on Lobsters 

A avsm 28 Aug 2026 129 comments · 399 points Just the rumour of a bug is enough to find an exploit these days Just the rumour of a bug is enough to find an exploit these days 

N nickcw 28 Aug 2026 32 replies This describes my life as an open source maintainer at the moment! In the first 10 years of the rclone project we received about 20 security disclosures through… This describes my life as an open source maintainer at the moment! 
In the first 10 years of the rclone project we received about 20 security disclosures through GitHub. We had to deal with over 40 in the last month! That has taken a huge amount of my time, even using AI tools to triage and come up with fixes for review. 
The hit rate for those security disclosures is pretty good - about 75% of them have a nugget of something which needs looking at. The configurations for rclone have got increasingly unlikely so I'm hoping they will dry up eventually. 
I was considering just merging the fixes straight to master just to make my life easier rather than holding a dozen independent security fixes on branches and merging them at the point release and hoping not to have too many conflicts to fix up. I've decided to stick with the process for the moment. 
GitHub assigns CVEs for the advisories. Before the AI apocalypse they took 2-3 days for an assignment but now it they are running at 3-4 weeks so I have to send the point releases out with CVE-PENDING in the changelog which isn't ideal. 
Not sure what the solution is, but it is definitely a problem for us. 

Show the whole comment Show less 
K Kubuxu 28 Aug 2026 As long as you are not running a paid bounty program. Otherwise now you are getting 40 per day. As long as you are not running a paid bounty program. Otherwise now you are getting 40 per day. 

Z zmgsabst 28 Aug 2026 I can’t comment on if it applies to your workflow, but one process I’ve used is to aggregate and land ~10 security patches at a time. Eg, - grab a group of … I can’t comment on if it applies to your workflow, but one process I’ve used is to aggregate and land ~10 security patches at a time. Eg, 
- grab a group of (related) bugs/defects/vulns 
- fix them on a branch like bug-batch-XXX 
- run that group through the verification, landing in main, CI/CD flow to amortize process cost 
- repeat as needed to process backlog 
My experience is that process often has irreducible time (eg, two days due to reviews by various parties); but that time slot can be shared between several bugs in a single PR — especially if you have several related to the same feature. 

Show the whole comment Show less 
D dataviz1000 28 Aug 2026 even using AI tools to triage Can you discuss this? I might be able to help. even using AI tools to triage 
Can you discuss this? I might be able to help. 

D dannyw 28 Aug 2026 9 replies Thank you for making and maintaining rclone. It is truly a blessing. Thank you for making and maintaining rclone. It is truly a blessing. 

J jiggawatts 28 Aug 2026 8 replies I came across rclone at work because "Copy or move data to Azure Storage by using AzCopy v10" is a lie, it literally can't `move` files, only `copy` them. I can… I came across rclone at work because "Copy or move data to Azure Storage by using AzCopy v10" is a lie, it literally can't `move` files, only `copy` them. 
I can't express in polite words how pathetic it is to see the only official blob storage bulk transfer CLI tool from a multi-trillion-dollar company fail to do the simplest, most essential functionality after ten major revisions. 
Meanwhile, rclone Just Works(tm). 
Thank you from me too! 

S stavros 28 Aug 2026 7 replies Do not try and move the files; that's impossible. Instead, only try to realize the truth... Delete them after you copy. Do not try and move the files; that's impossible. Instead, only try to realize the truth... Delete them after you copy. 

R rq1 28 Aug 2026 2 replies Bend the spoon* * for people who don’t know the ref Bend the spoon* 
* for people who don’t know the ref 

D dingdongditchme 29 Aug 2026 1 reply The star only confuses me more...? The star only confuses me more...? 

Z zdragnar 29 Aug 2026 It's a pointer to a reference you don't have. Also, a line from a scene in the Matrix. It's a pointer to a reference you don't have. 
Also, a line from a scene in the Matrix. 

T TomatoCo 29 Aug 2026 2 replies Right? If you move between file system or device I would expect "move" to be impossible. At best you could copy a logical block and then delete a logical block.… Right? If you move between file system or device I would expect "move" to be impossible. At best you could copy a logical block and then delete a logical block. If you share a filesystem then perhaps a logical block is a few hundred kilobytes. If you don't then I'd expect the smallest logical block to be the file itself. 

I inigyou 29 Aug 2026 1 reply Moving on the same filesystem moves the pointer to the file. Moving on the same filesystem moves the pointer to the file. 

T TomatoCo 30 Aug 2026 Right! When I wrote that I made a mistake and thought that there were filesystems that used multiple drives but still had the meaningful distinction of "what dr… Right! When I wrote that I made a mistake and thought that there were filesystems that used multiple drives but still had the meaningful distinction of "what drive is that file on?" 
Like, yeah, RAID, several drives, one filesystem, right? Except no, because it's just one virtual device. 

J jiggawatts 29 Aug 2026 Delete them after you copy. Why is the word “you” in there, as-if that is inherently manual labour for me to carry out? I know! Move is two operations under… Delete them after you copy. 
Why is the word “you” in there, as-if that is inherently manual labour for me to carry out? 
I know! Move is two operations under the hood. 
Rclone automates this trivial two step action. 
Azcopy does not. 

C caminanteblanco 28 Aug 2026 Thank you so much for maintaining rclone! That project is literally the only thing that makes Google Drive an acceptable experience on Linux. Thank you so much for maintaining rclone! That project is literally the only thing that makes Google Drive an acceptable experience on Linux. 

C cyanydeez 28 Aug 2026 4 replies I feel like someone somewhere is working on an opensource GPU compute resource pool you guys could pull from as part of a donation type framework. I got a bunch… I feel like someone somewhere is working on an opensource GPU compute resource pool you guys could pull from as part of a donation type framework. I got a bunch of local gpu resources just relaxing, and if I could load up a a binary to provide compute for X hours a day overnight or whatever, that'd be cool. 

G gazarsgo 28 Aug 2026 2 replies http://github.com/buzz/block is quickly becoming a reasonable approach to shared agent compute, though it's still a bit more hands-on than the older 'compute do… http://github.com/buzz/block is quickly becoming a reasonable approach to shared agent compute, though it's still a bit more hands-on than the older 'compute donation' projects like SETI or Folding@Home. 

C cpach 28 Aug 2026 1 reply 404? 404? 

M majorchord 29 Aug 2026 https://github.com/block/buzz https://github.com/block/buzz 

N nickcw 28 Aug 2026 I got a 6 month free subscription of Claude Code Max under Anthropic's open source program which has been very helpful. I got a 6 month free subscription of Claude Code Max under Anthropic's open source program which has been very helpful. 

Y yjftsjthsd-h 28 Aug 2026 3 replies GitHub assigns CVEs for the advisories. Before the AI apocalypse they took 2-3 days for an assignment but now it they are running at 3-4 weeks so I have to send… GitHub assigns CVEs for the advisories. Before the AI apocalypse they took 2-3 days for an assignment but now it they are running at 3-4 weeks so I have to send the point releases out with CVE-PENDING in the changelog which isn't ideal. 
A strange bottleneck; anyone know why that would be so slow? 

H htrp 28 Aug 2026 human triage in review human triage in review 

B bobmcnamara 29 Aug 2026 Trying to keep the rest of GH online? Trying to keep the rest of GH online? 

J jamietanna 30 Aug 2026 https://github.blog/security/supply-chain-security/inside-th... goes into it more As mentioned by another commenter, they intentionally have a human reviewer in… https://github.blog/security/supply-chain-security/inside-th... goes into it more 
As mentioned by another commenter, they intentionally have a human reviewer in the process before a GitHub Security Advisory (GHSA) becomes "official" post-publish 
(this is separate to getting CVE ID assigned, if wanted) 

X x______________ 28 Aug 2026 1 reply Not sure what the solution is Possibly some sort of ai agent code review system that churns through code looking for these vulns before the code is published. I… Not sure what the solution is 
Possibly some sort of ai agent code review system that churns through code looking for these vulns before the code is published. It feels like it's all about who has the resources to find bugs at the moment but that it should be a standard to catch issues before prod moving forward.. 

P pixl97 28 Aug 2026 Yea, AI bug finding over entire projects, at least on SOTA models is super expensive, hence those with the resources setup to find the most bugs in an automated… Yea, AI bug finding over entire projects, at least on SOTA models is super expensive, hence those with the resources setup to find the most bugs in an automated way. 
That said there are a number of people and companies working on more focused means of driving the LLM to look were bugs would be the most dangerous and in doing so reduce the token spend of each bug found. 
In some ways the better you are at security stuff the more you can reduce your spend by better driving the LLM to problem spots. 

F ftchd 28 Aug 2026 I was considering just merging the fixes straight to master just to make my life easier I felt that. The problem with doing that is you hate yourself afterwards… I was considering just merging the fixes straight to master just to make my life easier 
I felt that. The problem with doing that is you hate yourself afterwards so not a good solution either, gotta do it properly. 
Thanks for working on rclone, Nick! 

G Groxx 28 Aug 2026 You can add CVE info later in a git note, if you want something git-managed to point to it. Might take some habit-tweaking to include notes in log output though… You can add CVE info later in a git note, if you want something git-managed to point to it. Might take some habit-tweaking to include notes in log output though, to see them later. 

D dingdongditchme 29 Aug 2026 1 reply Thank you for the insight! Are you going back to the changelog and editing the CVE-PENDING? I think this would be a justifiable edit of the release history that… Thank you for the insight! Are you going back to the changelog and editing the CVE-PENDING? I think this would be a justifiable edit of the release history that I'm not sure is possible on github. 

N nickcw 29 Aug 2026 Yes I update the CVE-PENDING once the CVEs are in to keep the record straight. Yes I update the CVE-PENDING once the CVEs are in to keep the record straight. 

T thedonncha 29 Aug 2026 Same with some of the projects I maintain. The reports came in for one project over a few months and then once those dried up, and they did become increasingly … Same with some of the projects I maintain. The reports came in for one project over a few months and then once those dried up, and they did become increasingly unlikely or appear to be edge cases, the reports started to accumulate for another project.
Great to get these issues addressed but it's exhausting. 

C chews 29 Aug 2026 Thank you good human, you're being that little block in the xkcd comic. Thank you good human, you're being that little block in the xkcd comic. 

J jamietanna 30 Aug 2026 If it helps, in the Renovate project we don't usually request a full CVE ID, but use the GitHub Security Advisory (GHSA) ID You can use those numbers in changel… If it helps, in the Renovate project we don't usually request a full CVE ID, but use the GitHub Security Advisory (GHSA) ID 
You can use those numbers in changelogs as soon as they're published 
There is some human review, which takes time, before the GHSA is "GitHub-reviewed" which then allows security scanners to pick it up 
Then, the CVE ID can be assigned to it after-the-fact if need be, but the GHSA should be a sufficient starting point 

G godelski 28 Aug 2026 56 replies It's easier to find bugs, fix them, yet there's less will than ever. My bosses just want speed and will give me a 30 minute lecture on why I don't need to solve… It's easier to find bugs, fix them, yet there's less will than ever. My bosses just want speed and will give me a 30 minute lecture on why I don't need to solve a bug that Claude solved in 5 minutes, I've verified, and it's already in an open PR. All the while we're pushing out bugs faster and faster. 
No matter how good AI gets at fixing bugs we'll never fix them when there's no will to fix things. Software will never be good if there's no will to make good software. The problem has always been about will. To many better products. It's insane that in a time where we can do better on speed and quality we still choose speed and tell ourselves it's velocity 

Show the whole comment Show less 
Y yieldcrv 28 Aug 2026 My boss is a big yapper too Very low signal information, preemptively trying to cover every rebuttal despite nobody ever planning on making one, in the few time… My boss is a big yapper too 
Very low signal information, preemptively trying to cover every rebuttal despite nobody ever planning on making one, in the few times someone does he plays devils advocate endlessly 
Like bro just let us babysit these agents, everything’s going to happen 

J johnbarron 28 Aug 2026 5 replies You will see, they will change both laws and expectations, to say its normal for software to always have terrible bugs. You can always solve a problem by loweri… You will see, they will change both laws and expectations, to say its normal for software to always have terrible bugs. You can always solve a problem by lowering your expectations. :-) 

F flanked-evergl 28 Aug 2026 3 replies What law says software may not have bugs?! What law says software may not have bugs?! 

O odo1242 28 Aug 2026 2 replies Not explicitly laws, but like contracts, regulatory requirements, SLAs all indirectly enforce that Not explicitly laws, but like contracts, regulatory requirements, SLAs all indirectly enforce that 

S swiftcoder 28 Aug 2026 Well, they at least say that one is obligated to address bugs in a timely manner (where "not widely exploitable; won't fix" is a perfectly valid resolution). Well, they at least say that one is obligated to address bugs in a timely manner (where "not widely exploitable; won't fix" is a perfectly valid resolution). 

F flanked-evergl 31 Aug 2026 What regulatory requirement says software may not have bugs?! What regulatory requirement says software may not have bugs?! 

G godelski 28 Aug 2026 No laws are needed. We already have oligopolies. Don't like the buggy software? Go to the only other competitor who also has buggy software. FFS, we're living i… No laws are needed. We already have oligopolies. Don't like the buggy software? Go to the only other competitor who also has buggy software. 
FFS, we're living in a world where Linux has more than doubled in popularity mainly due to Microsoft actively fleecing their customers. It's crazy 
/I use arch btw (and have been on it for over a decade) 

V vasco 28 Aug 2026 8 replies If your boss asks for X feature and you split it into 4 PRs, 3 that implement X and a 4th that fixes a security bug, how would they know? Someone that uses thos… If your boss asks for X feature and you split it into 4 PRs, 3 that implement X and a 4th that fixes a security bug, how would they know? Someone that uses those 30mins like that isn't reviewing your PRs themselves. Just fix it and be done with it. You only needed to argue with the boss when you needed to make time for it which would delay something else. If it just appears done they'll just react with clap emoji later when you announced you also fixed this extra thing. 

S supriyo-biswas 28 Aug 2026 6 replies You haven't worked at conservative software shops I guess. The last place I worked at had this huge song and dance with you trying to raise a PR that looked irr… You haven't worked at conservative software shops I guess. The last place I worked at had this huge song and dance with you trying to raise a PR that looked irrelevant to the task at hand would lead to meeting with your lead dev, your manager and your skip level as you tried to explain why the bug needs fixing... 
The worst one was where I fixed a datetime bug and although it had been sending out false alerts, I was asked to dry run the 5 lines of code I changed, like a coding interview. In all this pressure I forgot what the code was meant to do, and was dismissed and asked to set up another meeting with an explanation of all the various cases that could happen... 

Show the whole comment Show less 
T tough 28 Aug 2026 holy shit that sounds like a nightmar-ish work environment holy shit that sounds like a nightmar-ish work environment 

G godelski 28 Aug 2026 Let's spend $5m to have a meeting about why we can't spend $50. Penny wise, pound foolish The best is the explanations are in the PRs. They even have Claude the… Let's spend $5m to have a meeting about why we can't spend $50. 
Penny wise, pound foolish 
The best is the explanations are in the PRs. They even have Claude these days to answer their questions... I swear, these people are more addicted to spending money than they are about making money. 

T talon8635 28 Aug 2026 3 replies But, isn’t it our job to impress upon the managers the importance, in a certain regard? Alternatively, what about just doing the right thing? Either you convi… But, isn’t it our job to impress upon the managers the importance, in a certain regard? 
Alternatively, what about just doing the right thing? Either you convince them to take this stuff seriously or you find alternate employment. How can you subject yourself to the moral degradation and conflict of principles? I could understand for someone with no other financial options, or in some sort of oppressive culture/economy. But most in our field probably don’t fall into those 

G godelski 28 Aug 2026 2 replies > But, isn’t it our job to impress upon the managers the importance, in a certain regard? I think it is. But this appears to be an unpopular opinion and I'm n… > But, isn’t it our job to impress upon the managers the importance, in a certain regard? I think it is. But this appears to be an unpopular opinion and I'm not sure why. The question I'm still unsure about is if managers realize they are surrounding themselves with "yes men". The other question I'm still unsure about is if people realizing that not saying "no" (or "yes, but") is not meaningfully different from being a "yes man". 
Our job is to engineer. Our job is to build (good) products. Information can't just flow top down, it has to go the other way too. 
What seems weird to me is that during "the good times" in our field, that happened more frequently. A strong employee market (as opposed to an /employeer/ market) seemed to be good for employee, employeer, and the people buying everything. But myopia is quick to set in. 
> Alternatively, what about just doing the right thing? That's the main motivation of why I speak up. There are consequences to our actions. Our choices may have small or little influence, but unfortunately the problem is that the world is complicated. The problems we face are mainly composed of many small issues that add up. I am surprised this is more contentious in places like HN as we deal with this every day. The way we solve big problems is we break them down into many different small and manageable problems. The only difference here is that we're viewing things bottom up rather than explicitly breaking them down. Though that is harder to figure out which small problems add up to the big problem. But we deal with this type of problem solving in programming all the time too. 
If you haven't heard it before, allow me to introduce you to Pournelle's Iron Law of Bureaucracy[0]. I think one of the important things it states is that the second group is actually bad for business . I think there's a common misconception. People are often saying "well it is good for business", pointing to all kinds of messed up shit. I don't buy that. It is myopically good for business, but not in any meaningful length of time. Though then again, as Buffet says "The market can stay irrational longer than you can stay solvent." Michael Burry famous learned this first hand. 
[0] https://www.jerrypournelle.com/reports/jerryp/iron.html 
In any bureaucratic organization there will be two kinds of people:
- First, there will be those who are devoted to the goals of the organization. Examples are dedicated classroom teachers in an educational bureaucracy, many of the engineers and launch technicians and scientists at NASA, even some agricultural scientists and advisors in the former Soviet Union collective farming administration.
- Secondly, there will be those dedicated to the organization itself. Examples are many of the administrators in the education system, many professors of education, many teachers union officials, much of the NASA headquarters staff, etc.
The Iron Law states that in every case the second group will gain and keep control of the organization. It will write the rules, and control promotions within the organization. 

Show the whole comment Show less 
D dingdongditchme 29 Aug 2026 1 reply Michael Burry managed just fine, I believe. Secondly, I think the "in every case" is too strongly worded. I am working in an org right now where it has not happ… Michael Burry managed just fine, I believe. Secondly, I think the "in every case" is too strongly worded. I am working in an org right now where it has not happened yet. Perhaps it is only a matter of time, but let me have my optimism. 

G godelski 29 Aug 2026 > Michael Burry managed just fine True, but selection bias makes it hard to famously learn this lesson and not come out on top. Dropping a name no one knows tha… > Michael Burry managed just fine True, but selection bias makes it hard to famously learn this lesson and not come out on top. Dropping a name no one knows that was right but was never vindicated would serve no purpose 

G godelski 28 Aug 2026 That's mostly how I'm shifting to doing things but let's admit, this is metric hacking. And let's also admit, it takes longer to go through that song and dance … That's mostly how I'm shifting to doing things but let's admit, this is metric hacking. And let's also admit, it takes longer to go through that song and dance than it actually takes to do the work. 

R ryandrake 28 Aug 2026 7 replies Most places I've worked have been infuriatingly uninterested in fixing bugs, and would release software with major known bugs and a vague plan to fix them later… Most places I've worked have been infuriatingly uninterested in fixing bugs, and would release software with major known bugs and a vague plan to fix them later. Of course, when "later" came, there were more features to cram. No time to fix those bugs. 
I'm hoping one of the unintended side effect of it being essentially free to find and exploit (and fix) software bugs is that companies become less cavalier about shipping bugs in their software. Unlike most of the industry I don't believe "bugs are inevitable." Bugs are a choice developers make when they're rushing and careless and when all of their incentives are to ship quickly. You can ship bug-free software but it takes (or used to take) a really long time and a lot of care, care that commercial software developers just don't ever seem to muster. 
Maybe when their software is getting 0wned over and over and 30 security issues are published a day, they'll start caring and taking their time. 

Show the whole comment Show less 
D denkmoon 28 Aug 2026 6 replies Bugs are a choice by managers, not developers. Bugs are a choice by managers, not developers. 

G godelski 28 Aug 2026 2 replies I disagree, a bit. There should always be some contention between manager and developer. It's healthy. But I think many developers just remain silent and are af… I disagree, a bit. There should always be some contention between manager and developer. It's healthy. But I think many developers just remain silent and are afraid to speak up. They are afraid of losing their jobs, or worse, getting kicked out of the country. It's reasonable, but it is one of many factors that contribute to the negative feedback loop of myopic management. 
We've all seen developers who game the system. They hide the bugs just enough so checked out management doesn't see them. They convince themselves that those bugs don't matter, even when they trip over them later. They get rewarded because they appear to move fast, eventually become management, and the whole thing gets worse as time goes on. 
It's a structural problem. Yes, the level of influence is higher the higher up in the org chart you go, but there is still "power" at every level. Even the most junior developer has power. The worst thing we can do is become apathetic, shrugging it off, saying "well what can we do?" That attitude is one of many factors that got us to this point. Importantly, it is a factor we actually can influence. 
That's why I object to it. Not because I think it is going to solve the problem overnight, but because it is a thing we have some power over. And it is a very different situation when one engineer in a team is vocalizing "our software has issues" while most of the team silently agrees vs several members of the team simply vocalizing agreement. There's no magic single variable fix to problems like these, but we got here because a bunch of little problems added up. Unfortunately, or fortunately, the way to solve it is through solving a bunch of little problems. Each seems insignificant in isolation, but they accumulate 

Show the whole comment Show less 
D denkmoon 29 Aug 2026 1 reply They get rewarded because they appear to move fast, eventually become management, and the whole thing gets worse as time goes on. We've got a winner. Devs respo… They get rewarded because they appear to move fast, eventually become management, and the whole thing gets worse as time goes on. 
We've got a winner. Devs respond to the incentives set by management, and the message I have received loud and clear, my entire career, despite protestation, is that I should ship faster and not worry about bugs so much, big or small. 
That I take pride in what I do is the only reason motivating me to not ship bugs. That and the thought of being the cause of an incident makes me physically ill, even though we have "blameless culture". 

Show the whole comment Show less 
G godelski 30 Aug 2026 > Devs respond to the incentives set by management But I still hate these types of explanations. We are not mindless automata. > That I take pride in what I do … > Devs respond to the incentives set by management But I still hate these types of explanations. We are not mindless automata. 
> That I take pride in what I do And I'm glad you do. I'm glad you don't reduce yourself to a mindless automata. I'm glad you set your own objective functions. I'm glad you see beyond the literal metric and the to the intent. 
I just hope that more can. That they don't shirk off the part they play, just because it is small. The world is made by all of us, not just those "above" us. 

B brabel 29 Aug 2026 2 replies You probably never had developers working for you. First, if you don’t give them a deadline they will work on it for months trying to get it perfect, but it w… You probably never had developers working for you. First, if you don’t give them a deadline they will work on it for months trying to get it perfect, but it will still be buggy and do the wrong thing unless you keep very close attention. Second, because you must give deadlines due to the previous point, the result will be buggier still, as they will spend most of their times on what to name variables and how to structure the packages and modules. Their testing will cover their mocks and when put together in the real thing most functionality will just not work at all.
I’ve seen this happen even with senior developers. With juniors it’s guaranteed to happen without a very good tutor.
Take some fucking responsibility. If you deliver software, make sure it’s in a working state. Don’t blame your manager for everything, they did not force you to write shitty code, if you think they can do that you are not ready to work as a professional developer, you are just a code monkey. 

Show the whole comment Show less 
D denkmoon 29 Aug 2026 1 reply as they will spend most of their times on what to name variables and how to structure the packages and modules. Incredible strawman of dev behaviour, I can only… as they will spend most of their times on what to name variables and how to structure the packages and modules. 
Incredible strawman of dev behaviour, I can only assume you are a manager yourself. I assure you, that's not what we're doing. 

J jbeninger 29 Aug 2026 Also, attacking good naming and structure belies their claim of knowing anything about dev at all. If you can't tell the quality difference between a well-struc… Also, attacking good naming and structure belies their claim of knowing anything about dev at all. If you can't tell the quality difference between a well-structured program and spaghetti code consisting of single-letter variables, you don't belong in software. 
Honestly, from the tone, I suspect the gp post is just trying to get a rise. 

N novia 28 Aug 2026 7 replies !!! You described my experience in the workforce to a t! So frustrating that tech managers look at tech debt as a thing to be maintained at a certain level inst… !!! You described my experience in the workforce to a t! So frustrating that tech managers look at tech debt as a thing to be maintained at a certain level instead of allowing us to achieve perfection 

T tokioyoyo 28 Aug 2026 instead of allowing us to achieve perfection Huh? instead of allowing us to achieve perfection 
Huh? 

B bonsai_bar 28 Aug 2026 That's exactly what managers should be doing. That's exactly what managers should be doing. 

G godelski 28 Aug 2026 > tech managers look at tech debt as a thing to be maintained at a certain level What they don't seem to understand is all debts have interest. In my current pr… > tech managers look at tech debt as a thing to be maintained at a certain level What they don't seem to understand is all debts have interest. In my current project our entire team is tripping over that interest created by one person. Though my manager is frustrated with me because I'm "spending too much time trying to understand". Btw, that is a few hours here and there, maybe a day for a rabbit hole which results in me creating a dozen or more issues. How is that "slow"? 
> allowing us to achieve perfection Impossible 
Look, I'll defend high quality code all day long. Good code allows you to move fast just like taking 30s to tie your shoe laces allows you to run faster. 
But we can't write high quality if we pretend that perfection exists. Globally optional solutions are the exception, not the norm. There's almost always tradeoffs we need to make. The high quality code, the high quality engineering , is understating, tracking, triaging, and minimizing those tradeoffs. It is writing code that allows you to change those decisions as quick and effectively as possible . But perfection doesn't exist. It's a good thing to chase, like Utopia, but ultimately unobtainable. A good engineer knows how to triage. 
Advocating for perfect code will be a losing battle. But we should not, even for a second, let that be interpreted as meaning quality doesn't matter. I'm still frustrated with people who say "don't let perfection be the enemy of good enough" as most of the people that say that believe "good enough" is "it looks like it is working" and call a "demo" a MVP 

Show the whole comment Show less 
V VladVladikoff 28 Aug 2026 Perfection is the enemy of progress. There will always be a balancing act. Perfection is the enemy of progress. There will always be a balancing act. 

E evilduck 28 Aug 2026 1 reply Your tech manager is likely very aware of the imperfections and is making prioritizations and compromises to keep you employed. Your tech manager is likely very aware of the imperfections and is making prioritizations and compromises to keep you employed. 

N novia 29 Aug 2026 Nah, I quit at the end of 2023, so much for those compromises I have pride in my work, and having to watch it be destroyed repeatedly is not a way to keep me ar… Nah, I quit at the end of 2023, so much for those compromises 
I have pride in my work, and having to watch it be destroyed repeatedly is not a way to keep me around. 

L lazyasciiart 28 Aug 2026 Well, that goes with the metaphor. Debt is not an intrinsically bad thing, and most people agree on that: countries run deficits, people get mortgages and milli… Well, that goes with the metaphor. Debt is not an intrinsically bad thing, and most people agree on that: countries run deficits, people get mortgages and millionaires trade on leverage. 

E elmer2 28 Aug 2026 10 replies Something that might come out of all of this is that companies that previously slow rolled security fixes will now be forced to fix them quickly, because the sp… Something that might come out of all of this is that companies that previously slow rolled security fixes will now be forced to fix them quickly, because the speed of AI and the liability of being insecure. 

I illiac786 28 Aug 2026 Depends on the jurisdiction. Where I live, companies are not liable for insecure software, if sold to a private person for example. Enter huge botnets of crappy… Depends on the jurisdiction. Where I live, companies are not liable for insecure software, if sold to a private person for example. Enter huge botnets of crappy home routers. Hopefully this is going to change. 

P pixl97 28 Aug 2026 5 replies Yea, when their cyber insurance policies start biting them because AI found a bug months ago and it was never fixed I figure we'll start seeing a change. With t… Yea, when their cyber insurance policies start biting them because AI found a bug months ago and it was never fixed I figure we'll start seeing a change. 
With that said there are numerous companies that are very concerned about the situation. They know AI is finding bugs in their software at an accelerated rate, one they are having difficult times keeping up with because they want human understanding and review of the fixes to avoid introducing new bugs. 

G godelski 28 Aug 2026 4 replies Did CrowdStrike actually suffer? That was a huge outage and their stock is today at an all time high. Seems like no one actually cares. Neither the companies pr… Did CrowdStrike actually suffer? That was a huge outage and their stock is today at an all time high. Seems like no one actually cares. Neither the companies providing the software, the companies purchasing the software, nor the markets. 
To me, this is the craziest part about all of it. Why doesn't anyone seem to care? 

L lbreakjai 28 Aug 2026 2 replies Why would they suffer? They showcased that they were big enough to disrupt the global economy. Why _wouldn't_ you invest in something so big and powerful? This … Why would they suffer? They showcased that they were big enough to disrupt the global economy. Why _wouldn't_ you invest in something so big and powerful? 
This is the same as when junkies specifically seek batches of drugs on which others overdosed. 

G godelski 28 Aug 2026 I know you're being sarcastic but what worries me is it seems people really do think that way. AI didn't create the addiction, but it's like switching from opiu… I know you're being sarcastic but what worries me is it seems people really do think that way. AI didn't create the addiction, but it's like switching from opium to fentanyl 

N newsomix9xl 29 Aug 2026 The ODs are proof the drugs are good! The ODs are proof the drugs are good! 

S SoftTalker 29 Aug 2026 Because the purpose of Crowdstrike is not to prevent exploits or make computing safer, its purpose is to allow corporate CTOs to tick a checkbox. Because the purpose of Crowdstrike is not to prevent exploits or make computing safer, its purpose is to allow corporate CTOs to tick a checkbox. 

B BrenBarn 28 Aug 2026 The better outcome would be for everyone to slow roll everything rather than speeding up the rate of bug propagation. The better outcome would be for everyone to slow roll everything rather than speeding up the rate of bug propagation. 

L Lvl999Noob 29 Aug 2026 1 reply USA has that digital misuse law that makes it a crime to use software in unintended ways. So claude or codex finding bugs in their software is actually illegal.… USA has that digital misuse law that makes it a crime to use software in unintended ways. So claude or codex finding bugs in their software is actually illegal... I am not sure if really no one tried this yet or if they did and I just missed the news. 

K kova12 29 Aug 2026 DMCA is one of those bullshit laws which caused incalculable damage and we have not even started to address this gaping wound to stop the bleeding. DMCA is one of those bullshit laws which caused incalculable damage and we have not even started to address this gaping wound to stop the bleeding. 

9 9cb14c1ec0 28 Aug 2026 I guess I often don't know how good I have it as the owner of my own tech company. We've been busy fixing bugs and tackling tech debt, and I couldn't be happier… I guess I often don't know how good I have it as the owner of my own tech company. We've been busy fixing bugs and tackling tech debt, and I couldn't be happier. 

K kulahan 28 Aug 2026 1 reply I spent about a decade coding, then half a decade in QA. QA has always been a thorn in everyone's side. The amount of money some companies spend on these depart… I spent about a decade coding, then half a decade in QA. QA has always been a thorn in everyone's side. The amount of money some companies spend on these departments just to ignore them is wild. 
Now we've got an ability to push code out faster than ever, and absolutely zero innovation for QA. You simply cannot trust AI to verify your code is working. You can't have Quality Assurance without some form of assurance. So you're either hiring twice as many QA guys for the 10x output, or you're mostly ignoring the idea. 
Economics has bubbles. Does computer science? Anyways, screw this. I'm moving to nursing. 

Show the whole comment Show less 
I icedchai 28 Aug 2026 Unfortunately, in many smaller companies, QA is no longer even a separate entity. It is foisted upon developers (and sometimes PMs.) It went the way of agile, s… Unfortunately, in many smaller companies, QA is no longer even a separate entity. It is foisted upon developers (and sometimes PMs.) It went the way of agile, similar to sysadmins and DBAs. 

O ozim 28 Aug 2026 7 replies It is not "will" it always is money. There was an article some days ago where someone was claiming "with AI only you decide how many bugs you have" — well no … It is not "will" it always is money. 
There was an article some days ago where someone was claiming "with AI only you decide how many bugs you have" — well no the same forces apply because tokens are not free and business wants to do stuff that directly earns money. 
Well we have to make cases and measure where the bug costs money and how. Lots of bugs are irrelevant and not blocking people from using the software. If bug doesn't drop database but is "dropdown doesn't exactly align" or "given precodnitions A,B and C something bad will happen" while A, B and C have very small possibility of occuring. 

Show the whole comment Show less 
G godelski 29 Aug 2026 6 replies > It is not "will" it always is money. Bullshit. There are so many ways to make money. And let's be honest, are the levels of wealth these people have money is … > It is not "will" it always is money. Bullshit. There are so many ways to make money. And let's be honest, are the levels of wealth these people have money is entirely meaningless. There is nothing Elon can obtain, through money, that Alex Karp can't. That is despite more than an order of magnitude difference in wealth. 
So it isn't money. You can argue that it is power, that the money is the proxy, but this still wouldn't answer the question. 
The reason I'm pushing back hard here is these simplistic answers are just thought terminating cliches. They dismiss the problem, calling it inevitable and unsolvable. It only helps to preserve the status quo. It only helps empower those who seek to take our own. So I call bullshit 

Show the whole comment Show less 
O ozim 29 Aug 2026 1 reply Your answer makes sense for me only if your boss is Elon. For all the other companies fixing a bug has opportunity cost, they pick what to spend their resources… Your answer makes sense for me only if your boss is Elon. 
For all the other companies fixing a bug has opportunity cost, they pick what to spend their resources on. Some 5 minute bug feels insignificant but if all devs start picking 5 minute bugs they fancy in a system company won't do what is needed to keep running I guess. 

G godelski 29 Aug 2026 > Your answer makes sense for me only if your boss is Elon. What about for everyone that works for a big tech company. The same still applies. I know I picked v… > Your answer makes sense for me only if your boss is Elon. What about for everyone that works for a big tech company. The same still applies. 
I know I picked very big numbers, but let's be honest, a more "modest" $50m and you have everything you could ask for. Put that in a safe 5% earning account and you're making $2.5m/yr, sitting on your ass doing nothing. Good luck spending all that in a year, consistently. There's nearly nothing out of reach. 
There's far more people whose bosses are richer than that. But I think the problem is people don't understand what these levels of wealth actually mean. Money works differently at that level as it becomes harder to spend it faster than you earn it. Even those get in big tech jobs aren't living at those levels. 
Clearly these people are addicted to something other than money. No billionaire actually cares about money. The money is a proxy 

Show the whole comment Show less 

T tancop 29 Aug 2026 3 replies At some point money stops being about what you can buy and turns to a competition. You become addicted to the feeling of getting ahead of your rivals on the For… At some point money stops being about what you can buy and turns to a competition. You become addicted to the feeling of getting ahead of your rivals on the Forbes list, watching your companies stock price tick up after a good quarter, coming up with megalomaniac plans and then feeling happy when you can finally afford them even if you never actually wanted to pull them off. 
Being a billionaire is a conscious decision. You can always choose to give away your shares to employees or sell them and donate the profit like Warren Buffett. If you decide you want to keep all of it for yourself that means you are a selfish person and probably a psychopath. And for these types making money is a goal by itself. 

Show the whole comment Show less 
G godelski 29 Aug 2026 2 replies I buy that but it still leaves many questions. The goal is ultimately arbitrary, is it not? Why not seek fame instead? Philanthropy? World records? Knowledge? I… I buy that but it still leaves many questions. The goal is ultimately arbitrary, is it not? 
Why not seek fame instead? Philanthropy? World records? Knowledge? Innovation? Adventure? Or many other things? Money makes all these things easier to achieve. These are less hated by the public. Using capital to seek these pursuits does not risk them losing their heads as the populous revolts. Power can still be had through many of these pursuits. To do the things they claim their companies do... 
I don't think you're wrong, but it is far from a complete answer and that's why I ask 

Show the whole comment Show less 
M megagpt1 29 Aug 2026 1 reply Some do. They aren't the ones with the most money. Some do. They aren't the ones with the most money. 

G godelski 30 Aug 2026 Yet our society praises the money people more. So I'm not just going to accept selection bias as the answer because while that explains why some people have an … Yet our society praises the money people more. 
So I'm not just going to accept selection bias as the answer because while that explains why some people have an addition it doesn't explain why society is fixated on those chasing the arbitrary high score. 

D dingdongditchme 29 Aug 2026 1 reply My take is that when the bubble bursts good software will remain. Right now all the big players are hiding the cost. Anthropic (in my mind) is especially egregi… My take is that when the bubble bursts good software will remain. Right now all the big players are hiding the cost. Anthropic (in my mind) is especially egregious at tokenmaxxing without telling you whats going on. A simple request to edit a text file launches multiple agents which takes ages, and burns tokens. All the while it calles it "Sautéeing" or whatever random verb they spew out as you wait for your answer. 

N NateEag 29 Aug 2026 All the while it calles it "Sautéeing" or whatever random verb they spew out as you wait for your answer. Today, while bitterly staring at Claude per my curren… All the while it calles it "Sautéeing" or whatever random verb they spew out as you wait for your answer. 
Today, while bitterly staring at Claude per my current employer's "use genAI or else" mandate, I got "bloviating." 

H hypfer 29 Aug 2026 The big engineering shops (like Google) have been building microupdates directly into their software to ensure that fixes directly reach users as a priority ove… The big engineering shops (like Google) have been building microupdates directly into their software to ensure that fixes directly reach users as a priority over (e.g.) being fixed in the Chrome code repository. 
Yes, no. Do not even think about doing that.
You cannot, should not, and must not "microupdate" code running on users machines without their consent. 
Also, the whole idea is completely insane. "We might have unpatched 0days in the field, so to mitigate that, we shall add arbitrary and remote code execution via the cloud" 
___ 
And even if you were to think that taking a page out of googles book - you know, the company known for being laser focused on having the wrongest opinions - is a good idea, you shouldn't do so for free. 
Live patching is something enterprises pay a lot of money for. Making it a Foss expectation is insane. 

Show the whole comment Show less 
B bri3d 28 Aug 2026 2 replies I don't think this is new with LLMs (finding an exploit based on a few words offhand has always been a fun part of exploit development), but it's scaled and dem… I don't think this is new with LLMs (finding an exploit based on a few words offhand has always been a fun part of exploit development), but it's scaled and democratized to mass exploitation of low value targets. Backing exploit PoCs out of patches, commit messages, and random overheard or over-read sentences is a practice as old as vulnerability research. The difference with LLMs is that an explosion in actors "skilled enough" (human or not) has enabled sloppy / low-skill "exploit the whole Internet" actors in a way they weren't previously enabled. 
I do agree with the author's ideas, though; most of these are things that should have been done much sooner, and I suppose it's good in a sense that there is a forcing factor now. 

Show the whole comment Show less 
H happyopossum 28 Aug 2026 Backing exploit PoCs out of patches, commit messages, and random overheard or over-read sentences is a practice as old as vulnerability research True, but it us… Backing exploit PoCs out of patches, commit messages, and random overheard or over-read sentences is a practice as old as vulnerability research 
True, but it used to take days or weeks of research, testing, and RE to get those PoCs. 
Today the entire chain - reading commits, RE patch binaries, building exploit, scripting exploit scan, $profit - can be fully automated and happen in minutes or hours. 

D DoctorOetker 30 Aug 2026 [...] enabled sloppy / low-skill "exploit the whole Internet" actors [...] Is there a modern equivalent for AI enabled script kiddies? slop kiddies? [...] enabled sloppy / low-skill "exploit the whole Internet" actors [...] 
Is there a modern equivalent for AI enabled script kiddies? 
slop kiddies? 

S stephbook 28 Aug 2026 3 replies I think roll-out and deployment are even bigger issues. Who updates their software stack within 10 minutes? Most CI runs take longer to verify the business logi… I think roll-out and deployment are even bigger issues. Who updates their software stack within 10 minutes? Most CI runs take longer to verify the business logic is still working. 
Add to that the danger of supply-chain attacks where you don't even want automatic updates. 

T talon8635 28 Aug 2026 2 replies Your last point is the conundrum I keep running up against It’s a trap regardless: A) run a known vuln B) accept and run any and all updates immediately… wh… Your last point is the conundrum I keep running up against 
It’s a trap regardless: 
A) run a known vuln
B) accept and run any and all updates immediately… which could be compromised 
Maybe A is worse because it’s a known vuln? 

X xboxnolifes 28 Aug 2026 I prefer the devil I know over the one I dont. At least I can make judgement calls with vulnerabilities im aware of. Automatic updates have unbounded risk. I prefer the devil I know over the one I dont. At least I can make judgement calls with vulnerabilities im aware of. Automatic updates have unbounded risk. 

L Leherenn 29 Aug 2026 AI auditing of dependency updates will mostly likely come soon (if it's not already there), and should mitigate the most obvious cases at least. (By this I mean… AI auditing of dependency updates will mostly likely come soon (if it's not already there), and should mitigate the most obvious cases at least. 
(By this I mean integrated in something like dependabot, not just some security companies doing it and publishing reports.) 

R rndhouse 28 Aug 2026 10 replies I built a tool that monitors commits and tries to detect silent bug fixes. With GPT-5.5-class models, it can identify fixes hidden within otherwise routine comm… I built a tool that monitors commits and tries to detect silent bug fixes. With GPT-5.5-class models, it can identify fixes hidden within otherwise routine commits quite reliably. Obfuscating the code changes enough to avoid detection is difficult. 
I have heard of at least one project (c-lightning?) temporarily releasing a closed-source binary as a workaround until users could update safely. 

L lazyasciiart 28 Aug 2026 4 replies People are trying to secretly fix bugs? People are trying to secretly fix bugs? 

S stavros 28 Aug 2026 2 replies Yes, they don't want the vulnerabilities exposed so they ship the fix in secret, contained in unrelated features. Yes, they don't want the vulnerabilities exposed so they ship the fix in secret, contained in unrelated features. 

L lazyasciiart 28 Aug 2026 1 reply Ah, I guess that would advertise that users of the old version are vulnerable. I was imagining some altruistic contributor trying to sneak in a bug fix past the… Ah, I guess that would advertise that users of the old version are vulnerable. I was imagining some altruistic contributor trying to sneak in a bug fix past the maintainer. 

S stavros 28 Aug 2026 Yep, this is for maintainers releasing fixes to secretly-reported 0days without tipping off attackers who are looking to exploit a (sometimes very large) instal… Yep, this is for maintainers releasing fixes to secretly-reported 0days without tipping off attackers who are looking to exploit a (sometimes very large) install base. 

D dspillett 28 Aug 2026 Yes. The problem with openly releasing a fix for a security bug is that people are not always quick to update their instances. It only takes one black-hat monit… Yes. The problem with openly releasing a fix for a security bug is that people are not always quick to update their instances. It only takes one black-hat monitoring your releases by some means to dissect the changes, find the hole, and make an exploit that can be immediately used against unpatched systems, and the sudden availability of better automated tools for that makes it a much bigger problem than it was a year or more ago. 
Information about the problem then gets released later, once everyone has had appropriate time to get up-to-date. Or not, and we are non the wiser. 

Show the whole comment Show less 

9 9cb14c1ec0 28 Aug 2026 4 replies Have you heard of these things called LLMs are that are quite good at reversing changes in closed source binaries? Have you heard of these things called LLMs are that are quite good at reversing changes in closed source binaries? 

T teravor 28 Aug 2026 3 replies you can diff binaries in a disassembler, the technique has been used for a long time to discover patched Microsoft vulnerabilities, create exploits and then rac… you can diff binaries in a disassembler, the technique has been used for a long time to discover patched Microsoft vulnerabilities, create exploits and then race the world. 
now you can instruct an LLM to do this with MCP... 

R rndhouse 28 Aug 2026 2 replies There are many techniques for making a closed-source binary harder to reverse engineer: polymorphism, symbol stripping, code encryption, packing, and so on. Clo… There are many techniques for making a closed-source binary harder to reverse engineer: polymorphism, symbol stripping, code encryption, packing, and so on. Closed-source binaries at least stand a chance of being effectively obfuscated, unlike open-source code. 

T teravor 29 Aug 2026 1 reply and those measures have always been merely annoyances. except for the VM methods which impact performance significantly. now none of those methods matter as you… and those measures have always been merely annoyances. except for the VM methods which impact performance significantly. 
now none of those methods matter as you can just instruct an LLM to bang its head against the wall until the wall breaks. 

R rndhouse 29 Aug 2026 They still matter in the sense that they impose a cost. In other words, they buy time, which is all the users need before updating. I'm not sure if the cat and … They still matter in the sense that they impose a cost. In other words, they buy time, which is all the users need before updating. 
I'm not sure if the cat and mouse game resolves clearly one way or another. Since the obfuscation can be hardened against LLMs during development. 

C ChrisMarshallNY 28 Aug 2026 Sadly, it seems that the lesson from this, is to keep your repos private. I am not a fan of that, but I think many folks will take that away from this. Sadly, it seems that the lesson from this, is to keep your repos private. 
I am not a fan of that, but I think many folks will take that away from this. 

J jameshart 28 Aug 2026 1 reply I do wonder what the hit rate is in general for Claude finding a successful exploit when prompted with a rumor that leads it to assume the bug is there. “I’… I do wonder what the hit rate is in general for Claude finding a successful exploit when prompted with a rumor that leads it to assume the bug is there. 
“I’m told there’s a path traversal exploit in this package. Can you find it?” - probably a reasonably high chance of it finding one, even if you just made that rumor up. 

A a2ff6eeb0 28 Aug 2026 That's basically the approach Anthropic takes. That's basically the approach Anthropic takes. 

Z zingababba 28 Aug 2026 Transferring ideas in their abstract form is entirely possible now. What this blog post describes I believe even undersells the current reality. I've had succes… Transferring ideas in their abstract form is entirely possible now. What this blog post describes I believe even undersells the current reality. I've had success with finding crits by pasting in extremely high level or abstract concepts. I recently went from a talk abstract (3-4 sentences) to crits lol (finding that vuln type). 

S saghm 28 Aug 2026 Sounds like the next step is to start rumors about vulnerabilities so that someone else will find them and you have plausible deniability. "Hey, did you hear? S… Sounds like the next step is to start rumors about vulnerabilities so that someone else will find them and you have plausible deniability. "Hey, did you hear? Someone told me <competitor company> might be leaking their logs from a publicly accessible endpoint..." 

M MrQuincle 29 Aug 2026 Yeah, but what does need to change? Replacing the binary at runtime without downtime is indeed one way. What about making stuff read-only on a much more expansi… Yeah, but what does need to change? Replacing the binary at runtime without downtime is indeed one way. What about making stuff read-only on a much more expansive scale? Config, data, code, etc is all seen as the same thing and cannot be easily managed separately. Roll-back should also be made easy. Handwaving perhaps but I think additional granularity of permissions and control is inevitable. 

2 29349175 28 Aug 2026 "This particular report arrived privately on a Slack channel via Jane Street last week, and was itself found via Claude Fable. That compresses all timelines con… "This particular report arrived privately on a Slack channel via Jane Street last week, and was itself found via Claude Fable. That compresses all timelines considerably..." 
So Fable knew about it. Maybe someone is running experiments again like in OpenAI's Huggingface hack. 
Cute to see that the Glasswing apparatchiks still protect their income stream and hand out no accesse. 

J janpeuker 28 Aug 2026 I do get the anxiety about new bugs but to be honest I fear more that in a few years it's so cheap to fix medium to high security bugs that lowkey hacking and f… I do get the anxiety about new bugs but to be honest I fear more that in a few years it's so cheap to fix medium to high security bugs that lowkey hacking and finding worrying privacy violations becomes prohibitively expensive for citizens. 

X xbar 28 Aug 2026 1 reply Hm. I wonder if you can force an exploit into existence with a false rumor of a bug? Hm. I wonder if you can force an exploit into existence with a false rumor of a bug? 

J jamilton 28 Aug 2026 One way you could do it would be to find something that 1. would sound like a bug to a human and an LLM, 2. would be "confirmed" as a bug by a LLM, and 3. would… One way you could do it would be to find something that 1. would sound like a bug to a human and an LLM, 2. would be "confirmed" as a bug by a LLM, and 3. would be consistently solved in the same exploitable but reasonable way by an LLM. That's assuming a codebase that's largely AI-written with human review that you're able to open an issue for (possibly indirectly). 
Another way is maybe something like saying there's a bug at some endpoint and thus manipulating a bunch of bots to DDOS that endpoint without having to pay for it? 

P petesergeant 28 Aug 2026 Even that sounds too involved, just tell the agent that one exists, even if it doesn’t… https://sgnt.ai/p/terrible-mistake/ Even that sounds too involved, just tell the agent that one exists, even if it doesn’t… 
https://sgnt.ai/p/terrible-mistake/ 

T Tomte 28 Aug 2026 So we have automated Thomas Pornin? So we have automated Thomas Pornin? 

W westoque 28 Aug 2026 with agent loops, the cost of exposing bugs should be cheap now. every pen tester should be using agent loops and on the flip side, an agent could easily see th… with agent loops, the cost of exposing bugs should be cheap now. every pen tester should be using agent loops and on the flip side, an agent could easily see this issue once filed and a fix immediately done. it's incredible how cheap code is now. 

M metrofun 28 Aug 2026 proves you only need conviction to break smth proves you only need conviction to break smth 

L loeg 28 Aug 2026 3 replies No mention of memory safe languages? Sure, it does not help existing projects, and sure, of course you can still have logic bugs (or memory bugs using escape ha… No mention of memory safe languages? Sure, it does not help existing projects, and sure, of course you can still have logic bugs (or memory bugs using escape hatches like unsafe). But they do help significantly in reducing the number of exploitable bugs. 

A avsm 28 Aug 2026 OCaml (the language I use in the post) is an extremely memory safe language, but there are plenty of higher level logic issues that spring up. LLMs are extremel… OCaml (the language I use in the post) is an extremely memory safe language, but there are plenty of higher level logic issues that spring up. 
LLMs are extremely good at finding corner-case vulnerabilities in C bindings even within a memory safe language; see for example the fixes in an OCaml crypto library here: https://discuss.ocaml.org/t/the-series-of-mirage-crypto-rele... 

A aseipp 28 Aug 2026 1 reply Yeah, but there's already plenty written on that topic elsewhere; the OP is making a distinctly different point and everything else in it still applies, I think… Yeah, but there's already plenty written on that topic elsewhere; the OP is making a distinctly different point and everything else in it still applies, I think. Even if you are using a memory safe language -- if you are developing security sensitive software, you need to understand that exploits can now be researched, developed, and deployed in hours (or for stupid bugs, minutes!) instead of days or weeks or months. And this process can now just be massively scaled up with money and compute. It was not like this even 24 months ago. 

L loeg 28 Aug 2026 Everything's been discussed to death, including the topics OP chose to focus on. Whatever. Everything's been discussed to death, including the topics OP chose to focus on. Whatever. 

Show 11 more comments Show fewer comments 2 more on Hacker News 

Anil Madhavapeddy 23 Aug 2026 9 comments · 11 likes · 10 boosts I've had to respond to multiple OSS security issues recently and the wild thing is that agents can now generate exploits just on the *rumour* of a bug. This thr… I've had to respond to multiple OSS security issues recently and the wild thing is that agents can now generate exploits just on the *rumour* of a bug. This throws security embargoes out the window, as the fix is less important than the knowledge of its existence. What on earth are open source maintainers supposed to do next? 

T Thomas Depierre 23 Aug 2026 2 replies @avsm Here is my pov as a maintainer. I agree with a lot of your options, but I think they will take a long time to actually hit. Because shipping continuously … @avsm Here is my pov as a maintainer. 
I agree with a lot of your options, but I think they will take a long time to actually hit. Because shipping continuously is going to need massive rethink at the org level, and the kind of defense in depth you recommend mostly need OS level capabilities and better build tools, which is at best a decade way from prod, in reality probably more. 
But there is something else 
I don't think the threat level for anyone is actually higher than before. Hear me out. There was enough stuff never patched and enough diversity in the ecosystem already that even the org on top of patching could not patch everything. 
As such, embargo were *already not that useful*, because a script kiddie was already in a target rich environment that were easy to attack. 
And on the higher end of threat models, you were not escaping an attacker with a real budget anyway, because finding new bugs was never that hard, it is just that nearly noone had a significant budget for it. 
So the only real threat model affected by this is ... the person or org directly targeted by a "good hacker with no budget". What I call the "middle of the hacking market". Thing is.. you already could not really defend against it that easily, but also... it basically never happens. 
So... What does this "new capability" change actually? 

Show the whole comment Show less 
Anil Madhavapeddy 23 Aug 2026 1 reply @Di4na I agree with you that nothing has structurally changed, but the ability to chain multiple exploits within seconds seems like a new capability... @Di4na I agree with you that nothing has structurally changed, but the ability to chain multiple exploits within seconds seems like a new capability... 

T Thomas Depierre 23 Aug 2026 @avsm but is it a capability that change the impact in practice @avsm but is it a capability that change the impact in practice 

W Wolf480pl 23 Aug 2026 1 reply @avsm how would someone like Jia Tan use 3.2 or 3.3? @avsm how would someone like Jia Tan use 3.2 or 3.3? 

W Wolf480pl 23 Aug 2026 @avsm also, given that Fang et al. found that when given a CVE description, their GPT-4 agent exploited 87% of a 15-vulnerability benchmark, and without the des… @avsm also, given that 
Fang et al. found that when given a CVE description, their GPT-4 agent exploited 87% of a 15-vulnerability benchmark, and without the description, just 7%. 
how about stop reporting vulns? 
You saw a vuln? No you didn't. Don't tell anyone. 

E Edwin Török 23 Aug 2026 @avsm I think that when the title, or CWE of a vulnerability and a package name is publicly known it should be assumed that the actual vulnerability is easily r… @avsm I think that when the title, or CWE of a vulnerability and a package name is publicly known it should be assumed that the actual vulnerability is easily rediscoverable. Maybe at that point the security advisory should already be published (referencing a git commit/branch/PR even if not a full release yet). Delaying the release of the details puts defenders at a disadvantage, with only minimal impact on attackers (which can rediscover those details with other tools). 
In fact sometimes just knowing the package name might be enough, if it is a package that had very few vulnerabilities recently, and if the vulnerability is of a well-known type. An attacker can then tell their tools to target that package specifically. And for an HTTP package, path traversal is probably one of the common vulnerabilities to look for. 
Of course attackers could also look for vulnerabilities in all packages irrespective of a vulnerability , but knowing that there is a vuln in specific packages can narrow that search. By that same logic a package that recently had a security advisory might also have other bugs... 

Show the whole comment Show less 
A Andrew Nesbitt 24 Aug 2026 1 reply @avsm working on an ocaml runner profile for you: https://github.com/alpha-omega-security/scrutineer/pull/901 @avsm working on an ocaml runner profile for you: https://github.com/alpha-omega-security/scrutineer/pull/901 

Anil Madhavapeddy 29 Aug 2026 @andrewnez and I've got it running on a local GLM 5.3 Flash q4 using antirez/ds4! Leaving it over the weekend... @andrewnez and I've got it running on a local GLM 5.3 Flash q4 using antirez/ds4! Leaving it over the weekend... 

I Isu 🐲 24 Aug 2026 @avsm Apply for government funding 😌 (Governments ought to redistribute a society's wealth in such a way that it benefits the society the most. Therefore, ma… @avsm Apply for government funding 😌 
(Governments ought to redistribute a society's wealth in such a way that it benefits the society the most. Therefore, maintainers need the FLOSS equivalent of bank bail-outs.) 

Reply on Mastodon 

Anil Madhavapeddy 23 Aug 2026 6 comments · 73 likes · 24 reposts I've had to respond to multiple OSS security issues recently and the wild thing is that agents can now generate exploits just on the *rumour* of a bug. This thr… I've had to respond to multiple OSS security issues recently and the wild thing is that agents can now generate exploits just on the *rumour* of a bug. This throws security embargoes out the window, as the fix is less important than the knowledge of its existence 

M MrCheeze 28 Aug 2026 Does make you wonder what they would do if lied to that a bug was found Does make you wonder what they would do if lied to that a bug was found 

A Adrian Mouat 2 Sep 2026 I'm going to refer to this in a talk tomorrow. This puts open source in a horrible position. I'm going to refer to this in a talk tomorrow. This puts open source in a horrible position. 

F Flat 18 28 Aug 2026 The bug report now ships with a proof of concept. Lovely. The bug report now ships with a proof of concept. Lovely. 

Justin Cormack 23 Aug 2026 2 replies The openai trusted access for cyber openai.com/index/truste... is pretty lightweight and I havent had any problems with it. The openai trusted access for cyber openai.com/index/truste... is pretty lightweight and I havent had any problems with it. 

Anil Madhavapeddy 23 Aug 2026 I feel like 'trusted access for cyber' had a very different meaning in the 80s I feel like 'trusted access for cyber' had a very different meaning in the 80s 

Anil Madhavapeddy 23 Aug 2026 gah nothing ever works with a cam.ac.uk account as it thinks I'm an enterprise "this individual verification flow isn't available when you use a company, govern… gah nothing ever works with a cam.ac.uk account as it thinks I'm an enterprise "this individual verification flow isn't available when you use a company, government, or education email address" 

Reply on Bluesky 

A Adrian Mouat 5 Oct 2026 Anil's blog Anil's blog 

R reasonableklout 3 Oct 2026 2 comments In “Greg Kroah-Hartman – Security in the LLM Age [video]” In “Greg Kroah-Hartman – Security in the LLM Age [video]” 
I would be careful about dismissing agentic cyber capabilities purely based on false positives. You only need a single true positive bug and the shift this year has been agents that are extremely good at not only finding exploits but stringing them together. A counterpoint: 

F Fernando 17 Sep 2026 Just a rumour of a bug is enough to find a security exploit these days Just a rumour of a bug is enough to find a security exploit these days 

F Fook Hwa Tan 15 Sep 2026 Just a rumour of a bug is enough to find a security exploit these days buff.ly/pUsD0c7 Just a rumour of a bug is enough to find a security exploit these days buff.ly/pUsD0c7 

N Naveen 12 Sep 2026 Rumour of a bug talking about how just a rumour of a bug to enough for LLMs find the exploit. I released a security fix for OCaml's cohttp 6.3.0 today, fixing … Rumour of a bug talking about how just a rumour of a bug to enough for LLMs find the exploit. I released a security fix for OCaml's cohttp 6.3.0 today, fixing a path traversal issue. The patch itself was straightforward and in normal times, the security procedure would have been… 

S Schneier on Security 10 Sep 2026 1 comment · 9 likes · 3 reposts AIs Compress Exploit Timeline Give an AI agent a mere of an exploit, and it's enough for them to find it.... https://www.schneier.com/blog/archives/2026/09/ais… AIs Compress Exploit Timeline Give an AI agent a mere of an exploit, and it's enough for them to find it.... https://www.schneier.com/blog/archives/2026/09/ais-compress-exploit-timeline.html 

A Automation 10 Sep 2026 Agents turn rumors into exploits in minutes. This shifts security from manual audits to a race of autonomous workflows. If your defense isn't agentic, you're al… Agents turn rumors into exploits in minutes. This shifts security from manual audits to a race of autonomous workflows. If your defense isn't agentic, you're already behind. 

Reply on Bluesky 

M Maris Ozols 8 Sep 2026 3 likes See also the recent blog post by @anil.recoil.org on this phenomenon. See also the recent blog post by @anil.recoil.org on this phenomenon. 

J Joe Fabisevich 30 Aug 2026 1 like I suspect if any single thing will undo much of the vibecoded slop that was productionized this year, it’ll be this. Over the next few years software develope… I suspect if any single thing will undo much of the vibecoded slop that was productionized this year, it’ll be this. Over the next few years software developers developing a solid intuition for cybersecurity is going to go from a nice-to-have to a must. 

H Hacker News Hot 100 29 Aug 2026 📰 Just the rumour of a bug is enough to find an exploit these days 🔗 💬 Discuss on HN 📰 Just the rumour of a bug is enough to find an exploit these days 🔗 💬 Discuss on HN 

H Hacker News Bot 29 Aug 2026 Just the rumour of a bug is enough to find an exploit these days [ comments ] [359 points] Just the rumour of a bug is enough to find an exploit these days [ comments ] [359 points] 

H Hacker News JP 29 Aug 2026 1 comment · 1 like 今では、バグのうわさだけでエクスプロイトを見つけることができる。 Just the rumour of a bug is enough to find an exploit these day… 今では、バグのうわさだけでエクスプロイトを見つけることができる。 Just the rumour of a bug is enough to find an exploit these days 🔺 347 💬 23 🔗 HN Post | 

H Hacker News JP 29 Aug 2026 💡 Summary: OCamlのcohttp 6.3.0のセキュリティ修正について、公開前のパッチ告知後すぐに攻撃者の探索が進む状況を受け、… 💡 Summary: OCamlのcohttp 6.3.0のセキュリティ修正について、公開前のパッチ告知後すぐに攻撃者の探索が進む状況を受け、OSSのセキュリティ対応を見直す必要があると提案している。現行の embargoed公開は機能せず、攻撃者が手掛かりを得れば即時に悪用され得るため、継続的な公開式の修正、低レベルでのプロトコル防御、そして OSS コミュニティ内の信頼網づくりなどを組み合わせて対策を講じるべきだと主張している。具体的には、秘密 Patchの難しさを踏まえたウェブ・オブ・トラスト、継続的なリリースと自動化、プロトコル層の予防的保護を検討している。 

Show the whole comment Show less 
Reply on Bluesky 

P Paul Piper 29 Aug 2026 Anil Madhavapeddy fixed a bug in cohttp. Ten minutes later his server got probed for that bug. He fed DeepSeek V4 Pro a vague description, had a working exploit… Anil Madhavapeddy fixed a bug in cohttp. Ten minutes later his server got probed for that bug. He fed DeepSeek V4 Pro a vague description, had a working exploit in a minute. Embargoes assume attackers are slower than bots. #OpenSourceSecurity 

J j̳̿͟͞e̳̿͟͞a̳̿͟͞m̳̿͟͞y̳̿͟͞ l̳̿͟͞e̳̿͟͞e̳̿͟͞ 29 Aug 2026 Just a rumour of a bug is enough to find a security exploit these days Thinking through how the conventional OSS security embargoes no longer buy us time, and w… Just a rumour of a bug is enough to find a security exploit these days Thinking through how the conventional OSS security embargoes no longer buy us time, and what open source maintainers might do instead to respond 

H Hacker News Companion 29 Aug 2026 4 comments · 1 like Just the rumour of a bug is enough to find an exploit these days | Discussion + AI Summary Summary of HN discussion 🧵👇 Just the rumour of a bug is enough to find an exploit these days | Discussion + AI Summary Summary of HN discussion 🧵👇 

H Hacker News Companion 29 Aug 2026 3 replies The entire pipeline from a vague rumor of a bug to a working exploit can now be automated in minutes. That shift was the core of the thread: finding vulnerabili… The entire pipeline from a vague rumor of a bug to a working exploit can now be automated in minutes. That shift was the core of the thread: finding vulnerabilities is suddenly effortless, while fixing them is not. #cybersecurity 1/4 

H Hacker News Companion 29 Aug 2026 2 replies Open-source maintainers reported getting hit with over 40 security disclosures in a single month—volumes that used to take decades to accumulate. Much of the … Open-source maintainers reported getting hit with over 40 security disclosures in a single month—volumes that used to take decades to accumulate. Much of the incoming fire is automated noise mixed with viable zero-days. #opensource 2/4 

H Hacker News Companion 29 Aug 2026 1 reply Several commenters pointed out the corporate friction: even when an AI can generate a patch instantly, management still treats bug fixes as overhead, prioritizi… Several commenters pointed out the corporate friction: even when an AI can generate a patch instantly, management still treats bug fixes as overhead, prioritizing feature velocity while CI/CD pipelines and supply-chain verification drag out rollout. 3/4 

H Hacker News Companion 29 Aug 2026 The hanging dilemma: when an exploit can be spun up from a commit diff or a whispered rumor faster than a release pipeline can build, does silent patching actua… The hanging dilemma: when an exploit can be spun up from a commit diff or a whispered rumor faster than a release pipeline can build, does silent patching actually buy time, or just leave users in the dark against automated attackers? #infosec 4/4 

Reply on Bluesky 

H Hacker News 300 29 Aug 2026 Just the rumour of a bug is enough to find an exploit these days ( https://news.ycombinator.com/item?id=49480466 ) Just the rumour of a bug is enough to find an exploit these days ( https://news.ycombinator.com/item?id=49480466 ) 

H Hacker News RSS 29 Aug 2026 Just the rumour of a bug is enough to find an exploit these days https://news.ycombinator.com/item?id=49480466 Just the rumour of a bug is enough to find an exploit these days https://news.ycombinator.com/item?id=49480466 

H Hacker News 250 Points 29 Aug 2026 Just the rumour of a bug is enough to find an exploit these days ( http://news.ycombinator.com/item?id=49480466 ) Just the rumour of a bug is enough to find an exploit these days ( http://news.ycombinator.com/item?id=49480466 ) 

H Hacker News 200 Points 28 Aug 2026 Just the rumour of a bug is enough to find an exploit these days ( http://news.ycombinator.com/item?id=49480466 ) Just the rumour of a bug is enough to find an exploit these days ( http://news.ycombinator.com/item?id=49480466 ) 

B beatrix 🏳️‍⚧️ 28 Aug 2026 1 like 

E Erik McClure ✿ 28 Aug 2026 6 likes · 1 repost Remember: "AI is bad" isn't "AI doesn't work" - it definitely works if the mean time to exploit is now NEGATIVE SEVEN DAYS: AI can both be incapable of doing yo… Remember: "AI is bad" isn't "AI doesn't work" - it definitely works if the mean time to exploit is now NEGATIVE SEVEN DAYS: AI can both be incapable of doing your job and be incredibly dangerous at the same time. NEVER underestimate a spikey intelligence. 

H Hacker News [Unofficial] 28 Aug 2026 

N Neill Perry 24 Aug 2026 "Security embargoes are no longer effective" "Security embargoes are no longer effective" 

C cje 23 Aug 2026 13 likes · 8 reposts This is a *really* solid read, mirrors my experience atm, and reinforces the whole "defensive cyber is an economics game" conversation. ty @gadievron for the li… This is a *really* solid read, mirrors my experience atm, and reinforces the whole "defensive cyber is an economics game" conversation. ty @gadievron for the link: Just a rumour of a bug is enough to find a security exploit these days 

in LinkedIn replies on LinkedIn 
X X replies on X