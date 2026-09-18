---
type: rss-capture
created: 2026-09-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.crowdsec.net/blog/crowdsec-statement-source-code-exposure
published: "Thu, 17 Sep 2026 15:34:01 +0000"
---

# CrowdSec Source Code Leak

> Nguồn: https://www.crowdsec.net/blog/crowdsec-statement-source-code-exposure · 📅 Thu, 17 Sep 2026 15:34:01 +0000

On September 16, CrowdSec was informed of a source code leak involving our GitHub repository, which occurred in May 2026. Our team verified and confirmed the report. CrowdSec source code consists of two parts: a private one and another that hosts our Free Open Source Software (i.e., the Security Engine), which is public by design and therefore out of scope. The private part, though, contains the source code for our SaaS console, some AWS Cloud routines, some connectors, and automations. 
 The news headline claiming 300 different repositories is accurate (when you include the 130+ public ones), though that number mostly reflects the code’s subdivision rather than a specific volume. We do not confirm any “other file contained” or “internal development material”, since all the code is published in these repositories. The API related information is the token used by the CI/CD component itself. (see below) 
 No client data, login/password, name, organization, or anything else was leaked, and CrowdSec doesn’t store PII or client logs; the impact is limited to CrowdSec. Our team quickly hunted for any token, credential, or sensitive leak that could enable lateral movement but found none so far. 
 The code contained in these private repositories has value but cannot really harm CrowdSec, since our efficiency depends on our network effect and size, which code alone can’t replicate. We regularly audited the SaaS source code, and its leakage shouldn’t pose an immediate threat either. Most of the leaked code has evolved significantly over those four months, but we will closely monitor for any abnormal activity. Also, using it outside of CrowdSec seems unlikely because it only interacts with our data and tools and cannot really be leveraged in another context. 
 We will keep you updated as we continue investigating, but the Tanstack compromise is very likely to have been the leak vector (more about it here ), as in the case of the Mistral AI case. This component was used in our organization in May and appears to have been backdoored to extract an API key with authorization to read the private codebase. The leak was only exploitable during a short timeframe in May 2026. 
 We nevertheless immediately rotated all required tokens & credentials to prevent further incidents. 
 The team would like to thank Fuites Infos for their timely, professional outreach in reporting the issue. 
 
 
 
 
 Announcement Introducing Live Exploit Tracker: Know What’s Exploited, Act Faster 
 See which CVEs are actively exploited in the wild. Live Exploit Tracker helps you prioritize faster using real attack activity, IPs, and IoCs. 
 
 
 
 
 
 Announcement Protecting CAPI reliability: Introducing rate limiting on CrowdSec’s Central API 
 To keep CrowdSec’s Central API (CAPI) reliable as usage continues to grow, we’ve introduced rate limiting. This change helps prevent misconfigured or broken deployments from generating excessive traffic, ensuring fair access and consistent performance for everyone. 
 
 
 
 
 
 Announcement Explore and Prioritize Vulnerabilities with the CrowdSec CVE Explorer 
 Introducing our new CVE Explorer. Learn what it is and how it can help your organization prioritize threats and vulnerabilities.
