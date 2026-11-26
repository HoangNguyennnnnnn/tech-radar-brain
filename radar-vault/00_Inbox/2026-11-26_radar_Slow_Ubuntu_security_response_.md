---
type: rss-capture
created: 2026-11-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.openwall.com/lists/oss-security/2026/11/25/9
published: "Wed, 25 Nov 2026 20:38:00 +0000"
---

# Slow Ubuntu security response times

> Nguồn: https://www.openwall.com/lists/oss-security/2026/11/25/9 · 📅 Wed, 25 Nov 2026 20:38:00 +0000

Products Openwall GNU/*/Linux server OS Linux Kernel Runtime Guard John the Ripper password cracker Free & Open Source for any platform in the cloud Pro for Linux Pro for macOS Wordlists for password cracking passwdqc policy enforcement Free & Open Source for Unix Pro for Windows (Active Directory) yescrypt KDF & password hashing yespower Proof-of-Work (PoW) crypt_blowfish password hashing phpass ditto in PHP tcb better password shadowing Pluggable Authentication Modules scanlogd port scan detector popa3d tiny POP3 daemon blists web interface to mailing lists msulogin single user mode login php_mt_seed mt_rand() cracker Services Publications Articles Presentations Resources Mailing lists Community wiki Source code repositories (GitHub) File archive & mirrors How to verify digital signatures OVE IDs What's new 
 Hash Suite - Windows password security audit tool. GUI, reports in PDF. [<prev] [next>] [day] [month] [year] [list] Message-ID: <20261125172638.73c0a05b@hboeck.de>
Date: Wed, 25 Nov 2026 17:26:38 +0100
From: Hanno Böck <hanno@...eck.de>
To: oss-security@...ts.openwall.com
Subject: Slow Ubuntu security response times

Hello,

Lately, I'm observing that Ubuntu's response to severe security flaws
is concerning.

On November 16th, details about a remote memory corruption called
NoisyTCP (CVE-2026-99288) in the Linux kernel's TCP stack were
published: https://www.openwall.com/lists/oss-security/2026/11/15/2 Today, nine days later, Ubuntu still has not published a fix yet: https://ubuntu.com/security/CVE-2026-99288 Other distros had a fix already available when the details were
published.

Likewise, a KVM host escape (CVE-2026-99312) affecting AMD
virtualization published on Nov 18th has no fix yet either [3]: https://ubuntu.com/security/CVE-2026-99312 Ubuntu has been slow in patching another remote TCP corruption
(CVE-2026-98432) lately, where it took multiple weeks until a fix was
available. See also: https://chalmovsky.com/posts/wtf-ubuntu Recent news indicates that this is might be exploited in the wild: https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign I think everyone understands that these times aren't easy for security
teams. Nevertheless, remote corruption vulnerabilities in the Linux
kernel are the kind of thing where I expect updates to be available
within hours, not days or weeks.

On a recent Ubuntu LTS system, the kernel version is 7.0.0-44. This
seems to indicate that Ubuntu is not relying on longterm supported
kernels from kernel.org, but is instead backporting patches to an old
kernel version. On a Debian stable system, the kernel version is
6.12.118+deb13, indicating that it's based on a very recent longterm
kernel from kernel.org. I would consider the backporting strategy for
the kernel to be hardly viable and probably everyone should base their
Linux kernels on longterm releases supported by the Linux kernel
developers.

-- 
Hanno Böck - Independent security researcher https://itsec.hboeck.de/ https://badkeys.info/ Powered by blists - more mailing lists Please check out the Open Source Software Security Wiki , which is counterpart to this mailing list . Confused about mailing lists and their use? Read about mailing lists on Wikipedia and check out these guidelines on proper formatting of your messages .
