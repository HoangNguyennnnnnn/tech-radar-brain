---
type: note
aliases:
- iDroid
- Dossier
- ai-goofish-monitor
- usque-app
- Cisco CVE
- .NET RCE
- Linux Memory
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-25'
---

# Nền tảng Hệ thống, Tiện ích Lập trình và Tự tối ưu Năng lượng

> 📄 Thông tin · 8 nguồn · 🗓 🆕 Mới 2026-12-10

## Điểm chính

- Dự án iDroid cho phép chạy hệ điều hành iOS nguyên bản như một ứng dụng trên Android (chip arm64) mà không cần root hay giả lập CPU.
- Công bố lỗ hổng RCE nghiêm trọng trên Cisco Secure Email Gateway (đang bị khai thác thực tế) và .NET Framework.
- Dossier ra mắt ứng dụng tự host giúp tạo CV và thư xin việc tùy chỉnh theo hồ sơ cá nhân bảo mật.
- Nghiên cứu kỹ thuật về tối ưu hóa bộ nhớ [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] (swap, zram, zswap) để đối phó với tình trạng khan hiếm RAM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nền tảng Hệ thống, Tiện ích Lập trình và Tự tối ưu Năng lượng (chi tiết)|Nền tảng Hệ thống, Tiện ích Lập trình và Tự tối ưu Năng lượng — chi tiết]]

## Nguồn (8)
- [[2026-12-10_radar_Cisco_Secure_Email_Gateway_una|Cisco Secure Email Gateway: unauthenticated root RCE under active exploitation]] · [link](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW) · 📅 Thu, 10 Dec 2026 00:10:33 +0000
- [[2026-12-10_radar_NET_Framework_flaw_lets_unauth|.NET Framework flaw lets unauthenticated attackers run code]] · [link](https://radar.cloudflare.com/zero-wire/dotnet-framework-aspnet-iis-rce) · 📅 Wed, 09 Dec 2026 21:03:04 +0000
- [[2026-12-10_radar_Run_iOS_27_as_an_App_on_Androi|Run iOS 27 as an App on Android]] · [link](https://github.com/tiann/iDroid) · 📅 Thu, 10 Dec 2026 04:39:10 +0000
- [[2026-12-10_radar_Usagi-orgai-goofish-monitor|Usagi-org/ai-goofish-monitor]] · [link](https://github.com/Usagi-org/ai-goofish-monitor)
- [[2026-12-10_radar_AienTechdossier|AienTech/dossier]] · [link](https://github.com/AienTech/dossier)
- [[2026-12-10_radar_monkeytypegamemonkeytype|monkeytypegame/monkeytype]] · [link](https://github.com/monkeytypegame/monkeytype)
- [[2026-12-10_radar_GeorgeXie2333usque-app|GeorgeXie2333/usque-app]] · [link](https://github.com/GeorgeXie2333/usque-app)
- [[2026-12-10_radar_Surviving_the_RAMpocalypse_swa|Surviving the RAMpocalypse: swap, zram and zswap on Linux]] · [link](https://blog.bosscher.ch/posts/linux_memory_hierarchy/) · 📅 Tue, 08 Dec 2026 13:18:55 +0000

## Liên quan
- [[Radar — Dự án phần mềm và phần cứng mã nguồn mở]]
- [[Radar — Phát triển Phần mềm, Hệ điều hành và Công cụ Lập trình]]