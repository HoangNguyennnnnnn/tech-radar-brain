---
type: rss-capture
created: 2026-11-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20
published: "Sun, 22 Nov 2026 23:06:37 +0000"
---

# GL.iNet Security Notice 2026-11-20

> Nguồn: https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20 · 📅 Sun, 22 Nov 2026 23:06:37 +0000

GL.iNet Security Notice 2026-11-20 
 November 20, 2026 by GL.iNet 
 SECURITY NOTICE · CUSTOMER ADVISORY 
 GL.iNet Router and KVM Security Incident 
 Issued November 20, 2026 | 
 Last updated November 23, 2026 (UTC) 
 
 About the incident 
 On November 20, 2026, GL.iNet identified a vulnerability in its cloud remote management services. An unauthorized party exploited the vulnerability to access and install malicious software on some GL.iNet routers and KVM devices. 
 The attack path has been blocked. We fixed the cloud vulnerability and blocked the access used in this incident. Devices can no longer be newly infected through this attack path. The cloud-side fix alone does not remove malware from devices that were already infected; install the security firmware below to remove it. 
 Download and install the security update 
 Install the latest stable security firmware for your exact model as soon as possible, even if the checks below find no signs of infection. The security firmware update removes the malware identified in this incident without requiring a factory reset. You can keep your existing settings during the update. 
 Router security firmware downloads 
 GL-MG1300 , GL-MT3000 , GL-MT6000 (4.11.1 or later) 
 GL-E5800 (4.10.3 or later) 
 GL-BE3600 , GL-BE9300 (4.10.2 or later) 
 GL-BE14000 (4.9.3 or later) 
 GL-BE6500 , GL-MT3600BE , GL-MT5000 (4.9.1 or later) 
 GL-BE10000 (4.8.7 or later) 
 GL-AX1800 , GL-AXT1800 , GL-SFT1200 , GL-X3000 , GL-XE3000 (4.8.4 or later) 
 GL-MT2500 / GL-MT2500A , GL-X2000 (4.7.14 or later) 
 If your router is not listed, check the GL.iNet Download Center or email support@gl-inet.com . Do not install firmware for another model. An unlisted model is not necessarily unaffected. 
 KVM security firmware downloads 
 RM1 , RM1V2 , RM10 , RM10RC , RM1PE , RM4PE (1.10.3 or later) 
 RMQ1 (1.8.7 or later) 
 If you installed a security beta, upgrade to the latest stable firmware for your model. 
 What you should do 
 Follow the steps below to check your device. For both routers and KVM devices, look for the exact text crond -i /tmp/.log within the details of a running process. The process entry may contain other information. 
 If you find the indicator: Treat your device as infected. Install the latest stable security firmware for your model using the download links above. You can keep your settings during the upgrade. If your model is not listed, the upgrade fails, or the indicator is still present after the upgrade, contact support@gl-inet.com for recovery guidance. 
 If the check completes without finding the indicator: If you have no other reason to suspect infection, no factory reset or other cleanup is needed. The stable security update is still recommended. 
 If you cannot complete the check or are unsure about the result: Contact support@gl-inet.com for help. 
 How to check a GL.iNet router 
 Option 1: Use the web admin panel (LuCI) 
 In the router’s Admin Panel, go to System → Advanced Settings and sign in to LuCI. 
 In LuCI, open Status → Processes . 
 Press Ctrl+F ( Command+F on macOS) and search for tmp/.log . Check whether a matching process shows crond -i /tmp/.log . 
 Option 2: Use SSH 
 Sign in to your router via SSH and run the following command. If you are unfamiliar with SSH, please refer to our Router SSH Login Guide or contact our technical support team at support@gl-inet.com for assistance. 
 ps | grep tmp 
 Look for crond -i /tmp/.log in the output. A line showing only the grep command is not a match. 
 How to check a GL.iNet KVM 
 In the KVM web interface, go to Toolbox → Terminal → Access to open the device terminal. For step-by-step instructions on Comet Q (RMQ1), see the KVM Console Guide . Run the command for your model in the KVM’s terminal, not on the connected computer. 
 RMQ1: 
 ps -a | grep tmp 
 All other KVM models: 
 ps -aux | grep tmp 
 Look for crond -i /tmp/.log in the output. A line showing only the grep command is not a match. 
 If your KVM is infected, also check the connected computer 
 As a precaution, check for unfamiliar programs, browser extensions or user accounts; unexpected startup items or scheduled tasks; and unusual settings changes or network activity. Run a full scan with up-to-date security software. 
 Additional Security Check (Third-Party Tool) 
 As our investigation continues, additional indicators of compromise have been identified. The official quick checks described above may not detect every affected device. 
 Both checking approaches are available for GL.iNet routers and KVM devices: the official device-specific quick checks above and the optional third-party tool below. Follow the instructions appropriate for your device. The two approaches have different detection coverage, and neither can guarantee that a device is free of compromise. 
 For users who wish to perform a more comprehensive check, an independently developed community tool is available: 
 Community Security Check Tool (Unofficial) 
 Disclaimer: This is an independent third-party tool and is not developed, verified, maintained, endorsed, or supported by GL.iNet. GL.iNet does not control the tool's functionality, accuracy, security, availability, or data-handling practices, and cannot guarantee its results. Use of this tool is entirely optional and at the user's own discretion and risk. It is not part of GL.iNet's official support or remediation process. 
 Before using the tool, review its instructions and source code. It may run with administrative privileges and includes optional remediation, evidence-collection, and reporting functions. Users should evaluate those functions carefully before enabling them. The absence of findings does not guarantee that a device has never been compromised. 
 For official device recovery instructions and security firmware updates, please continue to follow GL.iNet's published guidance. 
 Firmware release, customer notifications, and investigation 
 Firmware release: Stable security firmware is available for the router and KVM models listed above. Use the download link for your exact model. 
 Customer notifications: We will notify customers we identify as affected by email at the address associated with their GL.iNet cloud account. These emails will include device-specific guidance. You do not need to wait for an email to check your device or install the update. 
 Ongoing investigation: We are still determining the scope of the incident, including whether computers connected to affected KVM devices were impacted. We will update this notice as we confirm new information. 
 Contact 
 For questions, please contact support@gl-inet.com . 
 To report a security issue, contact security@gl-inet.com . 
 We apologize for the concern this may cause and are committed to keeping you informed. 
 GL.iNet Security Team 
 
 
 About GL.iNet Founded in 2010, GL.iNet is a leading provider of innovative routers and networking solutions. From compact travel routers to cutting-edge remote KVMs, GL.iNet delivers award-winning networking technology designed for performance and security. 
 GL.iNet gives people and organizations the power to connect with confidence. By putting control in the hands of users, GL.iNet supports the productivity and collaboration that shape a Good Life. 
 
 Previous article GL.iNet Comet Q and Comet X Are Now Available at Micro Center
