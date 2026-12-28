---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-19
---

# Bảo mật mã nguồn và An ninh mạng bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI]] · 3 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Khung tham chiếu của Anthropic**: Dự án "Defending Code Reference Harness" cung cấp một triển khai tham chiếu cho quy trình phát hiện và vá lỗ hổng tự động ([[Radar — AI trong Kỹ thuật phần mềm và Tự động hóa|recon]] -> find -> triage -> report -> patch) sử dụng [[Radar — Anthropic thử nghiệm tính năng Resumable Messages trên Claude API|Claude API]]. Anthropic cũng cung cấp giải pháp trả phí Claude Security để quét và quản lý vòng đời lỗ hổng trên nhiều dự án.
- **Thư viện kỹ năng bảo mật**: Dự án cộng đồng "Anthropic Cybersecurity Skills" chứa 817 kỹ năng bảo mật cấp sản xuất, được ánh xạ theo 6 khung tiêu chuẩn (MITRE ATT&CK, NIST CSF 2.0, MITRE ATLAS, D3FEND, NIST AI RMF, MITRE F3) và tương thích với hơn 26 nền tảng AI (Claude Code, Cursor, Gemini CLI...). Thư viện bao gồm cả các kỹ thuật tấn công (red-team) và phòng thủ.
- **Quét bảo mật quy mô lớn**: `deepsec` của [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] là một công cụ quét [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] bảo mật vận hành bởi [[AI Agent]], được thiết kế để chạy song song trên nhiều máy trạm (worker) nhằm xử lý các kho mã nguồn lớn. Công cụ này sử dụng các mô hình AI tốt nhất ở mức độ suy nghĩ tối đa (thinking level), hỗ trợ tiếp tục quét từ điểm dừng trước đó nếu bị gián đoạn và lưu trữ kết quả trong thư mục cục bộ `.deepsec/`.

## Nguồn (3)
- [[2026-08-18_radar_anthropicsdefending-code-refer|anthropics/defending-code-reference-harness]] · [link](https://github.com/anthropics/defending-code-reference-harness)
- [[2026-08-18_radar_mukul975Anthropic-Cybersecurit|mukul975/Anthropic-Cybersecurity-Skills]] · [link](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)
- [[2026-08-15_radar_vercel-labsdeepsec|vercel-labs/deepsec]] · [link](https://github.com/vercel-labs/deepsec)