---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-08-21
---

# Bảo mật hệ thống và Đánh giá an ninh AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật hệ thống và Đánh giá an ninh AI]] · 3 nguồn · 🗓 2026-08-21

## Tổng hợp đầy đủ

- **[[Radar — Bảo mật hệ thống và Đánh giá an ninh AI|AI-Infra-Guard]] (A.I.G)**: Nền tảng bảo mật mã nguồn mở từ Tencent Zhuque Lab. Phiên bản v4.5.2 nâng cấp khả năng quét mã độc trong file bytecode `.pyc`, phòng chống tấn công chèn mã từ xa (RCE) qua MCP Server bằng cách thiết lập whitelist công cụ, đồng thời mở rộng thư viện lỗ hổng lên hơn 2000 quy tắc CVE và tích hợp các kỹ thuật tấn công bẻ khóa (jailbreak) đa lượt đối với LLM.
- **Strix**: Công cụ pentest tự động tích hợp trực tiếp vào quy trình CI/CD (như GitHub Actions). Khác với các công cụ phân tích tĩnh truyền thống dễ tạo ra cảnh báo giả, các agent của Strix chạy thử nghiệm động, tự thực hiện các bước trinh sát, khai thác và tạo ra các bằng chứng thực tế (PoC) kèm theo bản vá lỗi cho lập trình viên.
- **Zizmor**: Công cụ phân tích tĩnh chuyên biệt cho các hệ thống CI/CD (GitHub Actions, Dependabot). Zizmor giúp phát hiện các lỗ hổng nghiêm trọng như chèn template (template injection), rò rỉ thông tin đăng nhập (credential leakage), cấp quyền quá mức cho runner và các commit giả mạo.

## Nguồn (3)
- [[2026-08-21_radar_TencentAI-Infra-Guard|Tencent/AI-Infra-Guard]] · [link](https://github.com/Tencent/AI-Infra-Guard)
- [[2026-08-20_radar_zizmorcorezizmor|zizmorcore/zizmor]] · [link](https://github.com/zizmorcore/zizmor)
- [[2026-08-20_radar_usestrixstrix|usestrix/strix]] · [link](https://github.com/usestrix/strix)