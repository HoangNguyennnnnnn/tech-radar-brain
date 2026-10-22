---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-08-22
---

# Bảo mật hệ thống và Đánh giá an ninh AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật hệ thống và Đánh giá an ninh AI]] · 4 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp đầy đủ thông tin cũ và mới theo đúng các yêu cầu của bạn:

- **[[Radar — Bảo mật hệ thống và Đánh giá an ninh AI|AI-Infra-Guard]] (A.I.G)**: Nền tảng bảo mật mã nguồn mở và [[Radar — Bảo mật hệ thống và Đánh giá an ninh AI|Red Teaming]] từ [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU|Tencent]] Zhuque Lab. Hệ thống tích hợp nhiều khả năng quét an ninh tự động bao gồm ClawScan (quét bảo mật OpenClaw), Agent Scan, quét lỗ hổng hạ tầng AI, quét MCP Server & Agent Skills, và đánh giá Jailbreak. Phiên bản v4.5.2 nâng cấp khả năng quét mã độc và phát hiện bypass trong file bytecode `.pyc`, phòng chống charset smuggling, ngăn chặn tấn công chèn mã từ xa (RCE) qua MCP Server bằng cách thiết lập whitelist công cụ trong chế độ động, đồng thời mở rộng thư viện lỗ hổng lên hơn 2000 quy tắc CVE và tích hợp các kỹ thuật tấn công bẻ khóa (jailbreak) đa lượt đối với LLM.
- **Strix**: Agent kiểm thử xâm nhập (pentest) tự động hoạt động như hacker thực thụ, tích hợp trực tiếp vào quy trình CI/CD (như GitHub Actions) để chặn code không an toàn trước khi đưa lên môi trường production. Khác với các công cụ phân tích tĩnh truyền thống dễ tạo ra cảnh báo giả, các agent của Strix chạy thử nghiệm và thực thi code động, tự thực hiện các bước trinh sát, khai thác, tìm kiếm và xác thực lỗ hổng bằng các bằng chứng thực tế (PoC) kèm theo bản vá lỗi cho lập trình viên.
- **Zizmor**: Công cụ phân tích tĩnh chuyên biệt cho các hệ thống CI/CD (GitHub Actions, Dependabot). Zizmor giúp phát hiện các lỗ hổng nghiêm trọng như chèn template (template injection), rò rỉ thông tin đăng nhập (credential leakage), cấp quyền quá mức cho runner và các commit giả mạo.
- **OBLITERATUS**: Bộ công cụ mã nguồn mở thực hiện kỹ thuật "abliteration" - xác định và loại bỏ các biểu diễn nội bộ chịu trách nhiệm từ chối phản hồi của LLM mà không cần huấn luyện lại hoặc tinh chỉnh (fine-tuning). Dự án thu thập dữ liệu benchmark ẩn danh từ cộng đồng để phục vụ nghiên cứu hướng từ chối trên các kiến trúc mô hình khác nhau.

## Nguồn (4)
- [[2026-08-22_radar_elder-pliniusOBLITERATUS|elder-plinius/OBLITERATUS]] · [link](https://github.com/elder-plinius/OBLITERATUS)
- [[2026-08-21_radar_TencentAI-Infra-Guard|Tencent/AI-Infra-Guard]] · [link](https://github.com/Tencent/AI-Infra-Guard)
- [[2026-08-20_radar_usestrixstrix|usestrix/strix]] · [link](https://github.com/usestrix/strix)
- [[2026-08-20_radar_zizmorcorezizmor|zizmorcore/zizmor]] · [link](https://github.com/zizmorcore/zizmor)