---
type: rss-capture
created: 2026-07-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.theregister.com/systems/2026/07/20/windows-server-update-services-buckle-under-microsofts-metadata-mountain/5274843
published: "Mon, 20 Jul 2026 16:14:00 +0200"
---

# Windows Server Update Services buckle under Microsoft's metadata mountain

> Nguồn: https://www.theregister.com/systems/2026/07/20/windows-server-update-services-buckle-under-microsofts-metadata-mountain/5274843 · 📅 Mon, 20 Jul 2026 16:14:00 +0200

Microsoft's aging Windows Server Update Services (WSUS) has hit "severe degradation," leaving some organizations facing painfully slow synchronizations or timeouts when fetching updates. According to Microsoft, "a buildup of publishing metadata" has meant that "organizations might experience increased synchronization times or sync operation timeouts on WSUS servers." We're told the problem isn't related to the recent Patch Tuesday update, but Microsoft noted "heightened impact observed starting July 13, 2026." Administrators use WSUS to deploy and manage the distribution of updates and features in an enterprise environment. It was deprecated some time ago, but remains a supported part of Windows and, as such, receives fixes and security updates, even though there will be no new features. Microsoft's advice in October 2024 was to move to an alternative, such as one of its cloud-based options. However, administrators tend to opt for an "if it ain't broke" approach and the service was still flagged as supported and suitable for production deployments. However, failed synchronization could delay organizations' ability to test and deploy patches, leaving systems exposed for longer. Microsoft has not yet published a workaround for affected servers. For new and rebuilt installations, it deployed a mitigation on July 18 that restored normal synchronization, noting: "This mitigation prevents newly installed or rebuilt WSUS servers from encountering this issue." For existing affected WSUS servers, though, "Microsoft is working on mitigation steps to help customers safely remove the affected metadata from their environments. We will provide more information when this guidance is available." Microsoft's affected platform list spans pretty much every desktop and server operating system still supported by WSUS, from the newest and shiniest Windows 11 26H1 all the way back to Windows 10 1607 and Windows Server 2012. There isn't much administrators can do at this stage other than wait and see, since the problem appears to be on Microsoft's end. At present, it could be categorized as a headache, and perhaps a symptom of Microsoft's inattention to the service. However, should it linger and begin having a more severe impact on an enterprise's patch cycle, action will be required. ®
